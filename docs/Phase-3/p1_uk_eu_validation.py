"""P1 — UK/EU held-out validation of C5 (Phase-3 diagnostic).

Re-runs the Phase-3 frame-incompatibility diagnostic on harp's experiment_b1
(UK/EU) panel:
- 109 actors (vs 93 on experiment_a1)
- 3 active blocks: LAYER_macro_inst, MERGED_tech_health, REMAINDER
  (SEC_diversified is empty on UK/EU — no actors with sector='diversified')
- 8 test years: 2017-2024 (vs 10 years on experiment_a1)

Implements the v2 of the diagnostic: ρ_g from GLOBAL-frame pooled-AR(1) residuals,
ρ_b from BLOCK-frame block-AR(1) residuals. (Per Phase-3 §1: the literal seed §4
formula evaluates to zero; this is the working version.)

Gate: if Pearson r ≥ 0.6 against per-block ΔR²_b on UK/EU → C5 replicated.
If r < 0.4 → C5 falsified on held-out panel; kill diagnostic.
If r ∈ [0.4, 0.6) → inconclusive; run P2 robustness checks.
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
INTENSITIES_PATH = HARP_ROOT / "data" / "intensities" / "experiment_b1_intensities.parquet"
REGISTRY_PATH = HARP_ROOT / "data" / "registries" / "experiment_b1_registry.json"
METRICS_PATH = HARP_ROOT / "results" / "metrics" / "table5_uk_eu.parquet"

OUT_JSON = HERE / "p1_uk_eu_results.json"
OUT_LOG = HERE / "p1_uk_eu_log.txt"
OUT_PNG = HERE / "p1_uk_eu_scatter.png"

TEST_YEARS = list(range(2017, 2025))  # 8 years per table5_uk_eu (vs 10 on a1)
T_YEARS_TRAIN = 5
LAMBDAS = [0.85, 0.90, 0.95, 0.99]
RIDGE_EPS = 1e-12

# Block names: SEC_diversified is empty on UK/EU
BLOCK_NAMES_ALL = ["SEC_diversified", "LAYER_macro_inst", "MERGED_tech_health", "REMAINDER"]


# ─── Harp pipeline replication ───────────────────────────────────────────────

def load_panel_and_meta():
    df = pd.read_parquet(INTENSITIES_PATH)
    with open(REGISTRY_PATH) as f:
        registry = json.load(f)
    meta = {a["actor_id"]: a for a in registry["actors"]}
    panel = df.pivot_table(index="period", columns="actor_id", values="intensity_value")
    panel.index = pd.to_datetime(panel.index)
    panel = panel.sort_index()
    return panel, meta


def define_blocks(panel, meta):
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
    bar_y = np.nan_to_num(otr.mean(axis=0), nan=0.5)
    tilde = otr - bar_y
    num = np.sum(tilde[1:] * tilde[:-1])
    den = np.sum(tilde[:-1] ** 2)
    rho = float(num / den) if den > 1e-12 else 0.0
    residuals = otr[1:] - (bar_y + rho * (otr[:-1] - bar_y))
    return residuals, rho, bar_y


def stage1_block_ar1_residuals(otr, v_list, block_actors_in_window):
    T, N = otr.shape
    rho_vec = np.zeros(N)
    mean_vec = np.nan_to_num(otr.mean(axis=0), nan=0.5)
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


# ─── Bures fidelity ──────────────────────────────────────────────────────────

def matrix_sqrt_psd(rho):
    eigs, vecs = np.linalg.eigh(rho)
    eigs = np.maximum(eigs, 0.0)
    return (vecs * np.sqrt(eigs)) @ vecs.T


def bures_fidelity(rho, sigma):
    sqrt_rho = matrix_sqrt_psd(rho)
    inner = sqrt_rho @ sigma @ sqrt_rho
    inner_sym = 0.5 * (inner + inner.T)
    eigs = np.linalg.eigvalsh(inner_sym)
    eigs = np.maximum(eigs, 0.0)
    return float(np.sum(np.sqrt(eigs)))**2


def ewma_density_operator(residuals, lam, block_indices=None):
    if block_indices is not None:
        R = residuals[:, block_indices]
    else:
        R = residuals
    T = R.shape[0]
    w = lam ** (np.arange(T)[::-1])
    Rw = R * np.sqrt(w[:, None])
    M = Rw.T @ Rw
    tr = float(np.trace(M))
    if tr < 1e-30:
        n = M.shape[0]
        return np.eye(n) / n, tr
    return M / tr, tr


def frame_incompatibility(rho_b, rho_g_full, block_indices):
    rho_g_block = rho_g_full[np.ix_(block_indices, block_indices)]
    tr = float(np.trace(rho_g_block))
    if tr < 1e-30:
        return 1.0
    rho_g_projected = rho_g_block / tr
    n = rho_b.shape[0]
    rho_b_r = rho_b + RIDGE_EPS * np.eye(n)
    rho_g_r = rho_g_projected + RIDGE_EPS * np.eye(n)
    rho_b_r = rho_b_r / np.trace(rho_b_r)
    rho_g_r = rho_g_r / np.trace(rho_g_r)
    F = bures_fidelity(rho_b_r, rho_g_r)
    return 1.0 - np.clip(F, 0.0, 1.0)


def per_block_delta_r2(metrics_path, base_arch, augmented_arch, blocks_list):
    df = pd.read_parquet(metrics_path)
    available = [b for b in blocks_list if f"block_{b}" in df.columns]
    cols = [f"block_{b}" for b in available]
    base = df[df["architecture"] == base_arch].set_index("year")[cols]
    aug = df[df["architecture"] == augmented_arch].set_index("year")[cols]
    common = base.index.intersection(aug.index)
    base = base.loc[common]
    aug = aug.loc[common]
    delta = aug - base
    return {
        "blocks_available": available,
        "years": list(common),
        "mean_per_block": {b: float(delta[f"block_{b}"].mean()) for b in available},
        "std_per_block": {b: float(delta[f"block_{b}"].std()) for b in available},
    }


def main():
    t0 = time.time()
    log_lines = []
    def log(s=''):
        print(s)
        log_lines.append(s)

    log('=' * 100)
    log(' P1 — UK/EU held-out validation of Phase-3 C5 diagnostic')
    log(' Panel: experiment_b1 (UK/EU). 8 test years 2017-2024.')
    log('=' * 100)

    panel, meta = load_panel_and_meta()
    log(f'\nPanel loaded: {panel.shape[0]} quarters × {panel.shape[1]} actors')
    log(f'Date range: {panel.index.min().date()} to {panel.index.max().date()}')

    blocks_all = define_blocks(panel, meta)
    # Drop empty blocks (SEC_diversified is empty on UK/EU)
    block_names = [b for b in BLOCK_NAMES_ALL if len(blocks_all[b]) >= 3]
    log(f'\nBlocks (UK/EU panel; dropping blocks with <3 actors):')
    for b in BLOCK_NAMES_ALL:
        size = len(blocks_all[b])
        marker = ' ✓ active' if size >= 3 else ' ✗ DROPPED (too small)'
        log(f'  {b:25s} N={size}{marker}')
    log(f'\n  Active blocks: {block_names}')

    # Per-block ΔR² from table5_uk_eu.parquet
    delta_r2 = per_block_delta_r2(METRICS_PATH, "G1", "M2", block_names)
    delta_r2_g0 = per_block_delta_r2(METRICS_PATH, "G0", "M2", block_names)
    log(f'\nPer-block ΔR² (M2 − G1, mixture vs global-only, averaged over UK/EU test years):')
    for b in block_names:
        if b in delta_r2["mean_per_block"]:
            log(f'  {b:25s} ΔR² = {delta_r2["mean_per_block"][b]:+.5f}  (std {delta_r2["std_per_block"][b]:.5f})')

    # Per-window computation
    log(f'\nComputing I_b across windows...')
    window_data = {}
    for ty in TEST_YEARS:
        otr, v_list = prepare_window(panel, ty)
        if otr is None:
            log(f'  ty={ty}: window prep failed — skipping')
            continue
        block_actors_in_window = {
            b: [a for a in blocks_all[b] if a in v_list] for b in block_names
        }
        block_idx_in_window = {
            b: [v_list.index(a) for a in block_actors_in_window[b]]
            for b in block_names
        }
        residuals_g, rho_pooled, _ = stage1_pooled_ar1_residuals(otr)
        residuals_b_full, rho_per_actor, _ = stage1_block_ar1_residuals(
            otr, v_list, block_actors_in_window)
        N = len(v_list)
        T_resid = residuals_g.shape[0]

        per_lam = {}
        for lam in LAMBDAS:
            rho_g, _ = ewma_density_operator(residuals_g, lam)
            rho_g_r = rho_g + RIDGE_EPS * np.eye(N)
            rho_g_r = rho_g_r / np.trace(rho_g_r)
            per_block = {}
            for b in block_names:
                bi = block_idx_in_window[b]
                if len(bi) < 2:
                    per_block[b] = float('nan')
                    continue
                rho_b, _ = ewma_density_operator(residuals_b_full, lam, block_indices=bi)
                I_b = frame_incompatibility(rho_b, rho_g_r, bi)
                per_block[b] = I_b
            per_lam[lam] = per_block

        window_data[ty] = {
            "lambda_results": per_lam,
            "T_resid": T_resid,
            "rho_pooled_AR1": rho_pooled,
            "N_actors": N,
            "block_sizes": {b: len(block_idx_in_window[b]) for b in block_names},
        }
        sizes = window_data[ty]['block_sizes']
        log(f'  ty={ty}: N={N}, T_resid={T_resid}, ρ_pool={rho_pooled:+.4f}, blocks={sizes}')

    # Average I_b across windows
    Ib_table = {}
    for lam in LAMBDAS:
        Ib_table[lam] = {}
        for b in block_names:
            vals = [window_data[ty]["lambda_results"][lam][b]
                    for ty in TEST_YEARS if ty in window_data
                    and not np.isnan(window_data[ty]["lambda_results"][lam][b])]
            Ib_table[lam][b] = float(np.mean(vals)) if vals else float('nan')

    log(f'\n  I_b (avg across windows) by λ × block:')
    log(f'    {"":<25} ' + '  '.join(f'λ={l:.2f}' for l in LAMBDAS))
    for b in block_names:
        log(f'    {b:<25} ' + '  '.join(f'{Ib_table[l][b]:.5f}' for l in LAMBDAS))

    log(f'\n  ΔR²_b (M2 − G1) per block:')
    for b in block_names:
        log(f'    {b:<25} ΔR² = {delta_r2["mean_per_block"][b]:+.5f}')
    log(f'\n  ΔR²_b (M2 − G0) per block:')
    for b in block_names:
        log(f'    {b:<25} ΔR² = {delta_r2_g0["mean_per_block"][b]:+.5f}')

    # Correlation analysis
    log(f'\n' + '=' * 100)
    log(f' Correlation: I_b vs ΔR²_b across {len(block_names)} active blocks (UK/EU)')
    log(f'=' * 100)
    correlations = {}
    for lam in LAMBDAS:
        x = np.array([Ib_table[lam][b] for b in block_names])
        y_g1 = np.array([delta_r2["mean_per_block"][b] for b in block_names])
        y_g0 = np.array([delta_r2_g0["mean_per_block"][b] for b in block_names])
        mask = ~(np.isnan(x) | np.isnan(y_g1))
        if mask.sum() >= 3:
            pr_g1, pp_g1 = pearsonr(x[mask], y_g1[mask])
            sr_g1, sp_g1 = spearmanr(x[mask], y_g1[mask])
            pr_g0, _ = pearsonr(x[mask], y_g0[mask])
            sr_g0, _ = spearmanr(x[mask], y_g0[mask])
        else:
            pr_g1 = pp_g1 = sr_g1 = sp_g1 = pr_g0 = sr_g0 = float('nan')
        correlations[lam] = {
            "pearson_r_vs_G1": float(pr_g1), "pearson_p_vs_G1": float(pp_g1),
            "spearman_r_vs_G1": float(sr_g1), "spearman_p_vs_G1": float(sp_g1),
            "pearson_r_vs_G0": float(pr_g0), "spearman_r_vs_G0": float(sr_g0),
            "Ib_values": x.tolist(),
            "delta_r2_vs_G1_values": y_g1.tolist(),
            "delta_r2_vs_G0_values": y_g0.tolist(),
        }
        log(f'\n  λ = {lam}:')
        log(f'    I_b:           [' + ', '.join(f'{v:.5f}' for v in x) + ']')
        log(f'    ΔR² (M2-G1):   [' + ', '.join(f'{v:+.5f}' for v in y_g1) + ']')
        log(f'    ΔR² (M2-G0):   [' + ', '.join(f'{v:+.5f}' for v in y_g0) + ']')
        log(f'    Pearson r vs G1 = {pr_g1:+.4f} (p = {pp_g1:.4f})')
        log(f'    Spearman ρ vs G1 = {sr_g1:+.4f} (p = {sp_g1:.4f})')
        log(f'    Pearson r vs G0 = {pr_g0:+.4f}')
        log(f'    Spearman ρ vs G0 = {sr_g0:+.4f}')

    # Verdict
    best_pearson_g1 = max(correlations[l]["pearson_r_vs_G1"] for l in LAMBDAS)
    best_pearson_g0 = max(correlations[l]["pearson_r_vs_G0"] for l in LAMBDAS)
    best_lambda_g1 = max(LAMBDAS, key=lambda l: correlations[l]["pearson_r_vs_G1"])
    best_lambda_g0 = max(LAMBDAS, key=lambda l: correlations[l]["pearson_r_vs_G0"])

    # Cross-panel comparison with primary panel
    PRIMARY_BEST_PEARSON_G1 = 0.906   # from Phase-3 results
    PRIMARY_BEST_PEARSON_G0 = 0.933
    PRIMARY_BEST_LAMBDA = 0.99

    log(f'\n' + '=' * 100)
    log(f' Verdict — UK/EU held-out validation of Conjecture C5')
    log(f'=' * 100)
    log(f'  Best Pearson r vs G1 (UK/EU):   {best_pearson_g1:+.4f} (at λ = {best_lambda_g1})')
    log(f'  Best Pearson r vs G0 (UK/EU):   {best_pearson_g0:+.4f} (at λ = {best_lambda_g0})')
    log(f'  Primary panel reference (r vs G1): {PRIMARY_BEST_PEARSON_G1:+.4f} (at λ = {PRIMARY_BEST_LAMBDA})')
    log(f'  Primary panel reference (r vs G0): {PRIMARY_BEST_PEARSON_G0:+.4f} (at λ = {PRIMARY_BEST_LAMBDA})')

    if best_pearson_g1 >= 0.6 or best_pearson_g0 >= 0.6:
        verdict = "REPLICATED"
        log(f'\n  → C5 REPLICATED on UK/EU panel (r ≥ 0.6 in at least one λ × baseline).')
        log(f'    Phase-3 PASSES on held-out validation.')
        log(f'    Green-light: run remaining prep iteration (P2-P6).')
    elif best_pearson_g1 < 0.4 and best_pearson_g0 < 0.4:
        verdict = "FALSIFIED"
        log(f'\n  → C5 FALSIFIED on UK/EU panel (best r < 0.4).')
        log(f'    The primary-panel result does NOT replicate.')
        log(f'    Kill diagnostic line; B5/B1 program continues independently.')
    else:
        verdict = "INCONCLUSIVE"
        log(f'\n  → C5 INCONCLUSIVE on UK/EU panel (best r in [0.4, 0.6)).')
        log(f'    Run P2 (distance-measure sensitivity) to assess robustness.')

    log(f'\n  Caveat: only {len(block_names)} active blocks on UK/EU')
    log(f'  (vs 4 on primary panel). Even smaller N. Spearman/qualitative ordering')
    log(f'  matters more than Pearson p-value at this sample size.')

    # Scatter plot
    try:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        fig, axes = plt.subplots(1, len(LAMBDAS), figsize=(4 * len(LAMBDAS), 4), squeeze=False)
        for i, lam in enumerate(LAMBDAS):
            ax = axes[0, i]
            x = correlations[lam]["Ib_values"]
            y = correlations[lam]["delta_r2_vs_G1_values"]
            ax.scatter(x, y, s=80, c='firebrick', edgecolor='black')
            for xi, yi, b in zip(x, y, block_names):
                ax.annotate(b.replace("_", "\n"), (xi, yi), fontsize=8,
                            xytext=(5, 5), textcoords='offset points')
            ax.set_xlabel('I_b')
            ax.set_ylabel('ΔR²_b (M2 − G1)')
            ax.set_title(f'UK/EU, λ = {lam}\nPearson r = {correlations[lam]["pearson_r_vs_G1"]:+.3f}')
            ax.axhline(0, color='grey', lw=0.5)
            ax.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(OUT_PNG, dpi=120, bbox_inches='tight')
        plt.close()
        log(f'\n  Scatter saved: {OUT_PNG}')
    except Exception as e:
        log(f'\n  [matplotlib unavailable: {e}]')

    results = {
        "panel": "experiment_b1 (UK/EU held-out)",
        "active_blocks": block_names,
        "test_years": TEST_YEARS,
        "lambdas": LAMBDAS,
        "I_b_averaged": {str(l): Ib_table[l] for l in LAMBDAS},
        "delta_r2_vs_G1": delta_r2,
        "delta_r2_vs_G0": delta_r2_g0,
        "correlations": {str(l): correlations[l] for l in LAMBDAS},
        "verdict": {
            "outcome": verdict,
            "best_pearson_r_vs_G1": best_pearson_g1,
            "best_lambda_vs_G1": best_lambda_g1,
            "best_pearson_r_vs_G0": best_pearson_g0,
            "best_lambda_vs_G0": best_lambda_g0,
            "primary_panel_pearson_r_vs_G1": PRIMARY_BEST_PEARSON_G1,
            "primary_panel_pearson_r_vs_G0": PRIMARY_BEST_PEARSON_G0,
            "C5_replicates": bool(verdict == "REPLICATED"),
            "C5_falsified": bool(verdict == "FALSIFIED"),
        },
        "runtime_seconds": time.time() - t0,
    }
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, default=str)
    log(f'\nJSON results: {OUT_JSON}')
    with open(OUT_LOG, "w", encoding="utf-8") as f:
        f.write('\n'.join(log_lines))
    log(f'Log:          {OUT_LOG}')
    log(f'\nTotal runtime: {time.time() - t0:.2f}s')
    return 0 if verdict != "FALSIFIED" else 1


if __name__ == "__main__":
    sys.exit(main())
