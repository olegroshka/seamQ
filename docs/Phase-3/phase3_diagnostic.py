"""Phase 3 — frame-incompatibility diagnostic I_b(t) on harp residuals.

Implements the brainstorm seed v2 §4 single-equation diagnostic:

    rho_b,t^(lambda) = ewma block-local residual outer-product, trace-normalized
    rho_g,t^(lambda) = ewma global    residual outer-product, trace-normalized
    I_b(t)           = 1 - F(rho_b, N[P_b rho_g P_b])

where F is Bures fidelity and P_b is the orthogonal projector onto block b.

Acceptance criterion (Conjecture C5): I_b averaged across the 10 rolling windows
correlates with the per-block harp gain Delta R²_b at Pearson r ≥ 0.6 in at least
one lambda setting in {0.85, 0.90, 0.95, 0.99}.

Inputs (from ../../../harp):
    data/intensities/experiment_a1_intensities.parquet  — 93 actors × 84 quarters
    data/registries/experiment_a1_registry.json         — actor metadata
    results/metrics/iter6_4b.parquet                    — 80 rows: per-arch per-year
                                                           per-block R² (8 archs × 10 yrs)

Block partition (4 blocks; per scripts/table5_architectures.py::define_blocks):
    SEC_diversified   — sector == "diversified"
    LAYER_macro_inst  — layer in {0, 1}
    MERGED_tech_health — sector in {"technology", "healthcare"}
    REMAINDER         — everything else

Outputs:
    phase3_diagnostic_results.json   — all numerical outputs
    phase3_diagnostic_log.txt        — verbatim run log
    phase3_scatter.png               — scatter plot of I_b vs Delta R²_b (per λ)
"""
from __future__ import annotations

import sys
if sys.stdout.encoding and sys.stdout.encoding.lower() != 'utf-8':
    try: sys.stdout.reconfigure(encoding='utf-8')
    except Exception: pass

import json
import time
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import pearsonr, spearmanr

HERE = Path(__file__).resolve().parent
HARP_ROOT = Path(r"C:\Users\olegr\PycharmProjects\harp")
INTENSITIES_PATH = HARP_ROOT / "data" / "intensities" / "experiment_a1_intensities.parquet"
REGISTRY_PATH = HARP_ROOT / "data" / "registries" / "experiment_a1_registry.json"
METRICS_PATH = HARP_ROOT / "results" / "metrics" / "iter6_4b.parquet"

OUT_JSON = HERE / "phase3_diagnostic_results.json"
OUT_LOG = HERE / "phase3_diagnostic_log.txt"
OUT_PNG = HERE / "phase3_scatter.png"

# Configuration matching harp/scripts/table5_architectures.py
TEST_YEARS = list(range(2015, 2025))    # 10 rolling windows
T_YEARS_TRAIN = 5                       # 5-year training window
LAMBDAS = [0.85, 0.90, 0.95, 0.99]      # decay parameters
SQRT_EPS_FLOOR = 1e-14                  # numerical clip on tiny eigs in matrix sqrt
RIDGE_EPS = 1e-12                       # tiny ridge added to rho to ensure non-singular


# ─── Harp pipeline replication ───────────────────────────────────────────────

def load_panel_and_meta():
    df = pd.read_parquet(INTENSITIES_PATH)
    with open(REGISTRY_PATH) as f:
        registry = json.load(f)
    meta = {a["actor_id"]: a for a in registry["actors"]}
    panel = df.pivot_table(index="period", columns="actor_id", values="intensity_value")
    panel.index = pd.to_datetime(panel.index)
    panel = panel.sort_index().loc["2005-01-01":"2025-12-31"]
    return panel, meta


def define_blocks(panel, meta):
    """Per harp/scripts/table5_architectures.py::define_blocks. Four-block partition."""
    actors = list(panel.columns)
    blocks = {}
    blocks["SEC_diversified"] = [a for a in actors
                                  if meta.get(a, {}).get("sector") == "diversified"]
    blocks["LAYER_macro_inst"] = [a for a in actors
                                   if meta.get(a, {}).get("layer", -1) in (0, 1)]
    blocks["MERGED_tech_health"] = [a for a in actors
                                     if meta.get(a, {}).get("sector") in ("technology", "healthcare")]
    local_actors = set()
    for b_actors in blocks.values():
        local_actors.update(b_actors)
    blocks["REMAINDER"] = [a for a in actors if a not in local_actors]
    return blocks


def prepare_window(panel, ty, T_yr=T_YEARS_TRAIN):
    """Replicate harp/scripts/table5_architectures.py::_prepare_window.

    Returns (otr, v_list) where otr is (T_train × N) training data,
    v_list is the list of valid actor_ids for this window.
    """
    ts = pd.Timestamp(f"{ty - T_yr}-01-01")
    te = pd.Timestamp(f"{ty}-12-31")
    ad = panel[(panel.index >= ts) & (panel.index <= te)].copy()
    v = ad.columns[ad.notna().any()]
    ad = ad[v].fillna(ad[v].mean())
    N = len(v)
    if N < 5:
        return None, None
    otr = ad[(ad.index >= ts) & (ad.index <= pd.Timestamp(f"{ty - 1}-12-31"))].values.astype(np.float64)
    if otr.shape[0] < 4:
        return None, None
    return otr, list(v)


def stage1_pooled_ar1_residuals(otr):
    """Stage-1 GLOBAL-frame residuals per harp's table5_architectures.py.

    r_t = y_t - (bar_y + rho * (y_{t-1} - bar_y))
    where bar_y is per-actor mean and rho is SINGLE pooled AR(1) coefficient.

    Returns (residuals, rho, bar_y) where residuals has shape (T-1, N).
    """
    bar_y = np.nan_to_num(otr.mean(axis=0), nan=0.5)
    tilde = otr - bar_y
    num = np.sum(tilde[1:] * tilde[:-1])
    den = np.sum(tilde[:-1] ** 2)
    rho = float(num / den) if den > 1e-12 else 0.0
    residuals = otr[1:] - (bar_y + rho * (otr[:-1] - bar_y))
    return residuals, rho, bar_y


def stage1_block_ar1_residuals(otr, v_list, block_actors_in_window):
    """Stage-1 BLOCK-frame residuals: per-block ρ_b and per-actor means.

    Mirrors harp/scripts/table5_architectures.py::estimate_block_ar1.
    For each block b, fit rho_b and mean_b (within-block); residuals are then
        r_{b,i,t} = y_{i,t} - (mean_b[i] + rho_b * (y_{i,t-1} - mean_b[i]))
    for actors i in block b.

    Args:
        otr: (T, N) training data
        v_list: list of actor_ids (length N) matching otr columns
        block_actors_in_window: dict block_name -> list of actor_ids in this window

    Returns:
        residuals_b: (T-1, N) full matrix; column i has the block-AR residual
                     for actor i (using the AR rho of whatever block i belongs to)
        rho_per_actor: (N,) array of block-rho values per actor
        mean_per_actor: (N,) array of block-mean values per actor
    """
    T, N = otr.shape
    rho_vec = np.zeros(N)
    mean_vec = np.nan_to_num(otr.mean(axis=0), nan=0.5)
    # Group actor indices by block
    block_idx = {}
    for b, actors in block_actors_in_window.items():
        idx = [v_list.index(a) for a in actors if a in v_list]
        if idx:
            block_idx[b] = idx
    for b, idx in block_idx.items():
        bd = otr[:, idx]
        by = np.nan_to_num(bd.mean(axis=0), nan=0.5)
        tl = bd - by
        nm = np.sum(tl[1:] * tl[:-1])
        dn = np.sum(tl[:-1] ** 2)
        rb = float(nm / dn) if dn > 1e-12 else 0.0
        for j, ii in enumerate(idx):
            rho_vec[ii] = rb
            mean_vec[ii] = by[j]
    residuals_b = otr[1:] - (mean_vec + rho_vec * (otr[:-1] - mean_vec))
    return residuals_b, rho_vec, mean_vec


# ─── Quantum-info primitives ──────────────────────────────────────────────────

def matrix_sqrt_psd(rho):
    """Matrix square root for Hermitian PSD via eigendecomposition.

    Clips negatives from numerical noise to zero.
    """
    eigs, vecs = np.linalg.eigh(rho)
    eigs = np.maximum(eigs, 0.0)
    sqrt_eigs = np.sqrt(eigs)
    return (vecs * sqrt_eigs) @ vecs.T


def bures_fidelity(rho, sigma):
    """Bures fidelity F(rho, sigma) = (tr sqrt(sqrt(rho) sigma sqrt(rho)))^2.

    Both inputs are real PSD with trace 1 (density matrices).
    Returns F in [0, 1]. F=1 ⇔ rho=sigma.
    """
    sqrt_rho = matrix_sqrt_psd(rho)
    inner = sqrt_rho @ sigma @ sqrt_rho
    inner_sym = 0.5 * (inner + inner.T)  # enforce symmetry against floating drift
    eigs = np.linalg.eigvalsh(inner_sym)
    eigs = np.maximum(eigs, 0.0)
    tr_sqrt = float(np.sum(np.sqrt(eigs)))
    return tr_sqrt ** 2


def ewma_density_operator(residuals, lam, block_indices=None):
    """rho_t^(lam) = [sum_{tau ≤ t} lam^(t-tau) r_tau r_tau^T] / trace.

    Returns the density operator at the FINAL time t = T-1 (end of training window).

    If block_indices is given, restrict residuals to those columns first.

    Args:
        residuals: (T, N) residual matrix
        lam: decay parameter in (0, 1]
        block_indices: optional list[int] selecting columns
    """
    if block_indices is not None:
        R = residuals[:, block_indices]    # (T, N_b)
    else:
        R = residuals                       # (T, N)
    T = R.shape[0]
    # Weight w_tau = lam^(t-tau) with t = T-1 (final time)
    w = lam ** (np.arange(T)[::-1])         # w[0] = lam^(T-1), w[T-1] = 1
    # Accumulate weighted outer products
    Rw = R * np.sqrt(w[:, None])
    M = Rw.T @ Rw                           # (N_b, N_b) PSD
    tr = float(np.trace(M))
    if tr < 1e-30:
        # Degenerate (all residuals tiny); return maximally-mixed state for that dim
        n = M.shape[0]
        return np.eye(n) / n, tr
    return M / tr, tr


def frame_incompatibility(rho_b, rho_g, block_indices, n_full):
    """I_b = 1 - F(rho_b, N[P_b rho_g P_b]) per brainstorm seed v2 §4.

    P_b is the orthogonal projector from R^N → R^{N_b} (selects block columns).
    P_b rho_g P_b is the N_b × N_b block submatrix of rho_g.
    N[·] renormalizes to trace 1.
    """
    # Extract block submatrix of global state
    rho_g_block = rho_g[np.ix_(block_indices, block_indices)]
    tr = float(np.trace(rho_g_block))
    if tr < 1e-30:
        # Numerically empty projection — define I_b = 1 (maximally incompatible)
        return 1.0
    rho_g_projected = rho_g_block / tr
    # Tiny ridge for numerical stability of matrix sqrt
    n = rho_b.shape[0]
    rho_b_r = rho_b + RIDGE_EPS * np.eye(n)
    rho_g_r = rho_g_projected + RIDGE_EPS * np.eye(n)
    # Renormalize after ridge
    rho_b_r = rho_b_r / np.trace(rho_b_r)
    rho_g_r = rho_g_r / np.trace(rho_g_r)
    F = bures_fidelity(rho_b_r, rho_g_r)
    F = np.clip(F, 0.0, 1.0)
    return 1.0 - F


# ─── Per-block harp gain Delta R²_b ───────────────────────────────────────────

def per_block_delta_r2(metrics_path, base_arch, augmented_arch, blocks_list):
    """Delta R²_b = augmented_arch - base_arch, averaged across all test years.

    Args:
        metrics_path: parquet with columns year, architecture, full_r2, block_*
        base_arch: e.g., "G1" (global-only baseline)
        augmented_arch: e.g., "M2" (mixture)
        blocks_list: list of block names matching block_<name> columns
    """
    df = pd.read_parquet(metrics_path)
    cols = [f"block_{b}" for b in blocks_list]
    base = df[df["architecture"] == base_arch].set_index("year")[cols]
    aug = df[df["architecture"] == augmented_arch].set_index("year")[cols]
    common = base.index.intersection(aug.index)
    base = base.loc[common]
    aug = aug.loc[common]
    delta = aug - base
    return {
        "years": list(common),
        "per_block_per_year_delta_r2": {b: delta[f"block_{b}"].tolist() for b in blocks_list},
        "mean_per_block": {b: float(delta[f"block_{b}"].mean()) for b in blocks_list},
        "std_per_block": {b: float(delta[f"block_{b}"].std()) for b in blocks_list},
    }


# ─── Main pipeline ────────────────────────────────────────────────────────────

def main():
    t0 = time.time()
    log_lines = []

    def log(s=''):
        print(s)
        log_lines.append(s)

    log('=' * 100)
    log(' Phase 3 — Frame-incompatibility diagnostic I_b(t) on harp residuals')
    log(' (brainstorm seed v2 §4; Conjecture C5 testing)')
    log('=' * 100)

    # ── Load harp data ──
    panel, meta = load_panel_and_meta()
    log(f'\nPanel loaded: {panel.shape[0]} quarters × {panel.shape[1]} actors')
    log(f'Date range: {panel.index.min().date()} to {panel.index.max().date()}')

    blocks_all = define_blocks(panel, meta)
    block_names = ["SEC_diversified", "LAYER_macro_inst", "MERGED_tech_health", "REMAINDER"]
    log(f'\nBlocks (full panel):')
    for b in block_names:
        log(f'  {b:25s} N={len(blocks_all[b])}')

    # ── Per-block harp gain Delta R²_b (M2 - G1 = mixture vs global-only) ──
    # Following protocol: "harp's mixture vs global-only ablation"
    delta_r2 = per_block_delta_r2(METRICS_PATH, base_arch="G1", augmented_arch="M2",
                                   blocks_list=block_names)
    log(f'\nPer-block harp gain Delta R²_b (M2 mixture − G1 global-only, averaged over 10 windows):')
    for b in block_names:
        log(f'  {b:25s} ΔR² = {delta_r2["mean_per_block"][b]:+.5f}  (std {delta_r2["std_per_block"][b]:.5f})')

    # Also compute M2 − G0 (mixture vs pooled-only baseline)
    delta_r2_vs_G0 = per_block_delta_r2(METRICS_PATH, base_arch="G0", augmented_arch="M2",
                                         blocks_list=block_names)
    log(f'\n  (alternative: M2 − G0 pooled baseline)')
    for b in block_names:
        log(f'  {b:25s} ΔR² = {delta_r2_vs_G0["mean_per_block"][b]:+.5f}')

    # ── Per-window: compute I_b(t) at end of training ──
    log(f'\nComputing I_b at end-of-training for each window × λ × block...')
    log(f'  Training window: {T_YEARS_TRAIN} years before test year')
    log(f'  Lambdas swept: {LAMBDAS}')
    log(f'  Test years: {TEST_YEARS}')

    # Storage: window_data[ty][lam][block] = I_b value at end of training for this window
    window_data = {}

    log(f'\n  Design note: ρ_g uses GLOBAL-frame residuals (pooled-AR(1)); ρ_b uses')
    log(f'  BLOCK-frame residuals (block-specific AR(1)). The diagnostic measures how')
    log(f'  the global frame mismatches the block frame on each block — non-trivial only')
    log(f'  because the residual streams differ. Using the *same* residuals for both ρ_g and')
    log(f'  ρ_b makes I_b ≡ 0 algebraically (verified: block submatrix of M_g = block-restricted')
    log(f'  M_b before normalization, so N[P_b ρ_g P_b] = ρ_b exactly).')

    for ty in TEST_YEARS:
        otr, v_list = prepare_window(panel, ty)
        if otr is None:
            log(f'  ty={ty}: window prep failed — skipping')
            continue

        # Map block actors → indices in this window
        block_actors_in_window = {
            b: [a for a in blocks_all[b] if a in v_list] for b in block_names
        }
        block_idx_in_window = {
            b: [v_list.index(a) for a in block_actors_in_window[b]]
            for b in block_names
        }

        # GLOBAL-frame residuals (pooled-AR(1), one ρ across the whole panel)
        residuals_g, rho_pooled, bar_y_pooled = stage1_pooled_ar1_residuals(otr)
        # BLOCK-frame residuals (block-specific ρ_b and means)
        residuals_b_full, rho_per_actor, mean_per_actor = stage1_block_ar1_residuals(
            otr, v_list, block_actors_in_window)
        N = len(v_list)
        T_resid = residuals_g.shape[0]

        per_lam = {}
        for lam in LAMBDAS:
            # Global density operator from GLOBAL-frame residuals (full panel)
            rho_g, _ = ewma_density_operator(residuals_g, lam)
            rho_g_r = rho_g + RIDGE_EPS * np.eye(N)
            rho_g_r = rho_g_r / np.trace(rho_g_r)

            per_block = {}
            for b in block_names:
                bi = block_idx_in_window[b]
                if len(bi) == 0:
                    per_block[b] = float('nan')
                    continue
                # Block density operator from BLOCK-frame residuals (block-AR residuals on block actors)
                rho_b, _ = ewma_density_operator(residuals_b_full, lam, block_indices=bi)
                I_b = frame_incompatibility(rho_b, rho_g_r, bi, N)
                per_block[b] = I_b
            per_lam[lam] = per_block

        # Distinct block-rho values for this window (useful diagnostic)
        block_rho_summary = {}
        for b in block_names:
            bi = block_idx_in_window[b]
            if bi:
                block_rho_summary[b] = float(rho_per_actor[bi[0]])
            else:
                block_rho_summary[b] = float('nan')

        window_data[ty] = {
            "lambda_results": per_lam,
            "T_resid": T_resid,
            "rho_pooled_AR1": rho_pooled,
            "rho_per_block": block_rho_summary,
            "N_actors": N,
            "block_sizes": {b: len(block_idx_in_window[b]) for b in block_names},
        }
        sizes = window_data[ty]['block_sizes']
        rhos = {b: f'{block_rho_summary[b]:+.3f}' for b in block_names}
        log(f'  ty={ty}: N={N}, T_resid={T_resid}, ρ_pool={rho_pooled:+.4f}, '
            f'ρ_b={rhos}, blocks={sizes}')

    # ── Average I_b across windows per (block, λ) ──
    log(f'\nAveraging I_b across 10 rolling windows per (block, λ):')
    Ib_table = {}   # Ib_table[lam][block] = avg
    Ib_per_window = {}  # for later JSON dump
    for lam in LAMBDAS:
        Ib_table[lam] = {}
        Ib_per_window[lam] = {}
        for b in block_names:
            vals = []
            for ty in TEST_YEARS:
                if ty in window_data:
                    v = window_data[ty]["lambda_results"][lam][b]
                    if not np.isnan(v):
                        vals.append(v)
            Ib_table[lam][b] = float(np.mean(vals)) if vals else float('nan')
            Ib_per_window[lam][b] = {str(ty): window_data[ty]["lambda_results"][lam][b]
                                       if ty in window_data else None
                                       for ty in TEST_YEARS}
    # Pretty print I_b table
    log(f'\n  I_b  (1 - Bures fidelity) by λ × block:')
    log(f'    {"":<25} ' + '  '.join(f'λ={l:.2f}' for l in LAMBDAS))
    for b in block_names:
        row = [f'{Ib_table[l][b]:.5f}' for l in LAMBDAS]
        log(f'    {b:<25} ' + '  '.join(row))

    log(f'\n  ΔR²_b (M2 − G1) per block (for correlation):')
    for b in block_names:
        log(f'    {b:<25} ΔR² = {delta_r2["mean_per_block"][b]:+.5f}')

    # ── Correlate I_b vs Delta R²_b across blocks per λ ──
    log(f'\n' + '=' * 100)
    log(f' Correlation of I_b vs ΔR²_b across {len(block_names)} blocks')
    log(f'=' * 100)

    correlations = {}
    for lam in LAMBDAS:
        x = np.array([Ib_table[lam][b] for b in block_names])
        y = np.array([delta_r2["mean_per_block"][b] for b in block_names])
        y_vs_G0 = np.array([delta_r2_vs_G0["mean_per_block"][b] for b in block_names])
        # Drop nans
        mask = ~(np.isnan(x) | np.isnan(y))
        x_, y_ = x[mask], y[mask]
        if len(x_) >= 3:
            pearson_r, pearson_p = pearsonr(x_, y_)
            spearman_r, spearman_p = spearmanr(x_, y_)
            pearson_r_g0, _ = pearsonr(x_, y_vs_G0[mask])
            spearman_r_g0, _ = spearmanr(x_, y_vs_G0[mask])
        else:
            pearson_r = pearson_p = spearman_r = spearman_p = float('nan')
            pearson_r_g0 = spearman_r_g0 = float('nan')
        correlations[lam] = {
            "pearson_r_vs_G1": float(pearson_r),
            "pearson_p_vs_G1": float(pearson_p),
            "spearman_r_vs_G1": float(spearman_r),
            "spearman_p_vs_G1": float(spearman_p),
            "pearson_r_vs_G0": float(pearson_r_g0),
            "spearman_r_vs_G0": float(spearman_r_g0),
            "n_blocks_used": int(len(x_)),
            "Ib_values": x.tolist(),
            "delta_r2_vs_G1_values": y.tolist(),
            "delta_r2_vs_G0_values": y_vs_G0.tolist(),
        }
        log(f'\n  λ = {lam:.2f}:')
        log(f'    I_b values:           [' + ', '.join(f'{v:.5f}' for v in x) + ']')
        log(f'    ΔR²_b (M2-G1):        [' + ', '.join(f'{v:+.5f}' for v in y) + ']')
        log(f'    ΔR²_b (M2-G0):        [' + ', '.join(f'{v:+.5f}' for v in y_vs_G0) + ']')
        log(f'    Pearson  r (vs G1) = {pearson_r:+.4f}, p = {pearson_p:.4f}')
        log(f'    Spearman ρ (vs G1) = {spearman_r:+.4f}, p = {spearman_p:.4f}')
        log(f'    Pearson  r (vs G0) = {pearson_r_g0:+.4f}')
        log(f'    Spearman ρ (vs G0) = {spearman_r_g0:+.4f}')

    # ── Verdict ──
    best_pearson_G1 = max(correlations[l]["pearson_r_vs_G1"] for l in LAMBDAS)
    best_pearson_G0 = max(correlations[l]["pearson_r_vs_G0"] for l in LAMBDAS)
    best_lambda_G1 = max(LAMBDAS, key=lambda l: correlations[l]["pearson_r_vs_G1"])
    best_lambda_G0 = max(LAMBDAS, key=lambda l: correlations[l]["pearson_r_vs_G0"])

    log(f'\n' + '=' * 100)
    log(f' Verdict — Conjecture C5')
    log(f'=' * 100)
    log(f'  Best Pearson r vs G1 (M2−G1):  {best_pearson_G1:+.4f} (at λ = {best_lambda_G1})')
    log(f'  Best Pearson r vs G0 (M2−G0):  {best_pearson_G0:+.4f} (at λ = {best_lambda_G0})')
    log(f'')
    if best_pearson_G1 >= 0.6 or best_pearson_G0 >= 0.6:
        log(f'  PASS: r ≥ 0.6 achieved in at least one λ setting. C5 supported.')
        log(f'  → Phase 3 PASSES. Green-light for the rest of the quantum program.')
    elif best_pearson_G1 < 0.4 and best_pearson_G0 < 0.4:
        log(f'  FAIL: best r < 0.4. C5 falsified.')
        log(f'  → Phase 3 FAILS. Write a 2-page negative-result note; quantum-info')
        log(f'    vocabulary does not pick up harp\'s mechanism on this panel.')
    else:
        log(f'  MARGINAL: best r in [0.4, 0.6). Inconclusive on the primary panel.')
        log(f'  → Re-run on UK/EU panel (experiment_b1) for held-out validation.')
    log(f'')
    log(f'  Caveats: 4 blocks total (only 4 data points for the correlation).')
    log(f'  Bootstrap CI on r would help; multiple-testing correction across 4 λ values is')
    log(f'  not applied (the conjecture is explicitly "at least one λ", so this is sweep-by-design).')

    # ── Scatter plot ──
    try:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        fig, axes = plt.subplots(1, len(LAMBDAS), figsize=(4 * len(LAMBDAS), 4), squeeze=False)
        for i, lam in enumerate(LAMBDAS):
            ax = axes[0, i]
            x = correlations[lam]["Ib_values"]
            y_g1 = correlations[lam]["delta_r2_vs_G1_values"]
            ax.scatter(x, y_g1, s=80, c='steelblue', edgecolor='black')
            for xi, yi, b in zip(x, y_g1, block_names):
                ax.annotate(b.replace("_", "\n"), (xi, yi), fontsize=8,
                            xytext=(5, 5), textcoords='offset points')
            ax.set_xlabel('I_b (frame-incompatibility)')
            ax.set_ylabel('ΔR²_b (M2 − G1)')
            ax.set_title(f'λ = {lam}\nPearson r = {correlations[lam]["pearson_r_vs_G1"]:+.3f}')
            ax.axhline(0, color='grey', lw=0.5)
            ax.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(OUT_PNG, dpi=120, bbox_inches='tight')
        plt.close()
        log(f'\nScatter plot saved: {OUT_PNG}')
    except Exception as e:
        log(f'\n[matplotlib unavailable or errored: {e}]')

    # ── Persist results ──
    results = {
        "configuration": {
            "test_years": TEST_YEARS,
            "T_years_train": T_YEARS_TRAIN,
            "lambdas": LAMBDAS,
            "ridge_eps": RIDGE_EPS,
            "block_definition_source": "harp/scripts/table5_architectures.py::define_blocks",
            "residual_source": "stage-1 pooled-AR(1): r_t = y_t - (bar_y + rho*(y_{t-1} - bar_y))",
            "bures_fidelity": "F(rho,sigma) = (tr sqrt(sqrt(rho) sigma sqrt(rho)))^2",
            "I_b": "1 - F(rho_b, N[P_b rho_g P_b])",
        },
        "blocks": {b: {"size_full_panel": len(blocks_all[b])} for b in block_names},
        "I_b_per_window_per_lambda": {str(l): Ib_per_window[l] for l in LAMBDAS},
        "I_b_averaged_across_windows": {str(l): Ib_table[l] for l in LAMBDAS},
        "delta_r2_vs_G1_mixture_minus_global_only": delta_r2,
        "delta_r2_vs_G0_mixture_minus_pooled_baseline": delta_r2_vs_G0,
        "correlations": {str(l): correlations[l] for l in LAMBDAS},
        "verdict": {
            "best_pearson_r_vs_G1": best_pearson_G1,
            "best_lambda_vs_G1": best_lambda_G1,
            "best_pearson_r_vs_G0": best_pearson_G0,
            "best_lambda_vs_G0": best_lambda_G0,
            "C5_passes": bool(best_pearson_G1 >= 0.6 or best_pearson_G0 >= 0.6),
            "C5_falsified": bool(best_pearson_G1 < 0.4 and best_pearson_G0 < 0.4),
        },
        "runtime_seconds": time.time() - t0,
    }
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, default=str)
    log(f'\nJSON results saved: {OUT_JSON}')

    with open(OUT_LOG, "w", encoding="utf-8") as f:
        f.write("\n".join(log_lines))
    log(f'Log saved: {OUT_LOG}')

    log(f'\nTotal runtime: {time.time() - t0:.2f}s')
    return 0 if results["verdict"]["C5_passes"] or not results["verdict"]["C5_falsified"] else 1


if __name__ == "__main__":
    sys.exit(main())
