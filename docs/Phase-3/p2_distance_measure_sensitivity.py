"""P2 — Distance-measure sensitivity of the Phase-3 C5 diagnostic.

Re-runs the Phase-3 frame-incompatibility diagnostic with three different distance
measures in place of Bures fidelity:
- D1 = 1 - F_Bures           (the original Phase-3 definition)
- D2 = (1/2) tr|rho_b - sigma|  (trace distance)
- D3 = S(rho_b || sigma)        (quantum relative entropy)
where sigma = N[P_b rho_g P_b].

Runs on BOTH the primary (experiment_a1) and UK/EU (experiment_b1) panels for
maximum cross-validation. Reports per-metric Pearson and Spearman correlations.

Decision criterion:
- All three metrics give r ≥ 0.6 on at least one panel: C5 robust to metric choice.
- Only Bures gives r ≥ 0.6: result is Bures-specific; flag as fragile.
- None give r ≥ 0.6: C5 weaker than reported (would contradict P1).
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
from scipy.linalg import logm

HERE = Path(__file__).resolve().parent
HARP_ROOT = Path(r"C:\Users\olegr\PycharmProjects\harp")

OUT_JSON = HERE / "p2_distance_sensitivity_results.json"
OUT_LOG = HERE / "p2_distance_sensitivity_log.txt"

LAMBDAS = [0.85, 0.90, 0.95, 0.99]
RIDGE_EPS = 1e-12

BLOCK_NAMES_ALL = ["SEC_diversified", "LAYER_macro_inst", "MERGED_tech_health", "REMAINDER"]


# ─── Panel configs ───────────────────────────────────────────────────────────

PANELS = {
    "primary_US": {
        "intensities": HARP_ROOT / "data" / "intensities" / "experiment_a1_intensities.parquet",
        "registry": HARP_ROOT / "data" / "registries" / "experiment_a1_registry.json",
        "metrics": HARP_ROOT / "results" / "metrics" / "iter6_4b.parquet",
        "test_years": list(range(2015, 2025)),
    },
    "uk_eu": {
        "intensities": HARP_ROOT / "data" / "intensities" / "experiment_b1_intensities.parquet",
        "registry": HARP_ROOT / "data" / "registries" / "experiment_b1_registry.json",
        "metrics": HARP_ROOT / "results" / "metrics" / "table5_uk_eu.parquet",
        "test_years": list(range(2017, 2025)),
    },
}


# ─── Pipeline (replicated; could be imported but kept local for self-containment) ──

def load_panel_and_meta(intensities_path, registry_path):
    df = pd.read_parquet(intensities_path)
    with open(registry_path) as f:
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


def prepare_window(panel, ty, T_yr=5):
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
    return otr[1:] - (bar_y + rho * (otr[:-1] - bar_y)), rho


def stage1_block_ar1_residuals(otr, v_list, block_actors_in_window):
    T, N = otr.shape
    rho_vec = np.zeros(N)
    mean_vec = np.nan_to_num(otr.mean(axis=0), nan=0.5)
    for b, actors in block_actors_in_window.items():
        idx = [v_list.index(a) for a in actors if a in v_list]
        if not idx:
            continue
        bd = otr[:, idx]
        by = np.nan_to_num(bd.mean(axis=0), nan=0.5)
        tl = bd - by
        nm = np.sum(tl[1:] * tl[:-1])
        dn = np.sum(tl[:-1] ** 2)
        rb = float(nm / dn) if dn > 1e-12 else 0.0
        for j, ii in enumerate(idx):
            rho_vec[ii] = rb
            mean_vec[ii] = by[j]
    return otr[1:] - (mean_vec + rho_vec * (otr[:-1] - mean_vec))


def ewma_density_operator(residuals, lam, block_indices=None):
    R = residuals if block_indices is None else residuals[:, block_indices]
    T = R.shape[0]
    w = lam ** (np.arange(T)[::-1])
    Rw = R * np.sqrt(w[:, None])
    M = Rw.T @ Rw
    tr = float(np.trace(M))
    if tr < 1e-30:
        n = M.shape[0]
        return np.eye(n) / n
    return M / tr


# ─── Three distance / divergence measures ─────────────────────────────────────

def matrix_sqrt_psd(rho):
    eigs, vecs = np.linalg.eigh(rho)
    eigs = np.maximum(eigs, 0.0)
    return (vecs * np.sqrt(eigs)) @ vecs.T


def bures_incompatibility(rho_b, rho_g):
    """I_b^Bures = 1 - F_Bures(rho_b, rho_g). Range [0, 1]."""
    sqrt_rho = matrix_sqrt_psd(rho_b)
    inner = sqrt_rho @ rho_g @ sqrt_rho
    inner_sym = 0.5 * (inner + inner.T)
    eigs = np.linalg.eigvalsh(inner_sym)
    eigs = np.maximum(eigs, 0.0)
    F = float(np.sum(np.sqrt(eigs)))**2
    return 1.0 - np.clip(F, 0.0, 1.0)


def trace_distance(rho_b, rho_g):
    """D_tr(rho_b, rho_g) = (1/2) tr|rho_b - rho_g|. Range [0, 1]."""
    diff = rho_b - rho_g
    diff_sym = 0.5 * (diff + diff.T)
    eigs = np.linalg.eigvalsh(diff_sym)
    return 0.5 * float(np.sum(np.abs(eigs)))


def quantum_relative_entropy(rho_b, rho_g):
    """S(rho_b || rho_g) = tr(rho_b log rho_b) - tr(rho_b log rho_g). Non-negative.

    Uses spectral log; clips eigenvalues below tiny floor to avoid -inf.
    """
    eps = 1e-12
    eigs_b, vecs_b = np.linalg.eigh(rho_b)
    eigs_b = np.clip(eigs_b, eps, None)
    log_rho_b = (vecs_b * np.log(eigs_b)) @ vecs_b.T

    eigs_g, vecs_g = np.linalg.eigh(rho_g)
    eigs_g = np.clip(eigs_g, eps, None)
    log_rho_g = (vecs_g * np.log(eigs_g)) @ vecs_g.T

    val = float(np.trace(rho_b @ (log_rho_b - log_rho_g)))
    return max(val, 0.0)  # clip negative numerical noise


def frame_incompatibility(rho_b, rho_g_full, block_indices, distance_fn):
    rho_g_block = rho_g_full[np.ix_(block_indices, block_indices)]
    tr = float(np.trace(rho_g_block))
    if tr < 1e-30:
        return float('nan')
    rho_g_projected = rho_g_block / tr
    n = rho_b.shape[0]
    rho_b_r = rho_b + RIDGE_EPS * np.eye(n)
    rho_g_r = rho_g_projected + RIDGE_EPS * np.eye(n)
    rho_b_r = rho_b_r / np.trace(rho_b_r)
    rho_g_r = rho_g_r / np.trace(rho_g_r)
    return distance_fn(rho_b_r, rho_g_r)


# ─── Per-block ΔR² from harp ─────────────────────────────────────────────────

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
    return {b: float((delta[f"block_{b}"]).mean()) for b in available}


# ─── Main computation per panel and per distance ─────────────────────────────

DISTANCES = {
    "bures_incompat": bures_incompatibility,
    "trace_distance": trace_distance,
    "rel_entropy":    quantum_relative_entropy,
}


def run_panel(panel_name, cfg, log):
    panel, meta = load_panel_and_meta(cfg["intensities"], cfg["registry"])
    blocks_all = define_blocks(panel, meta)
    block_names = [b for b in BLOCK_NAMES_ALL if len(blocks_all[b]) >= 3]
    log(f'\n--- Panel: {panel_name} ({panel.shape[1]} actors, {len(block_names)} active blocks) ---')
    log(f'  Active blocks: {block_names}')

    delta_r2_g1 = per_block_delta_r2(cfg["metrics"], "G1", "M2", block_names)
    delta_r2_g0 = per_block_delta_r2(cfg["metrics"], "G0", "M2", block_names)

    # I_b per (distance, lambda, block) averaged across windows
    Ib_table = {dn: {lam: {b: [] for b in block_names} for lam in LAMBDAS} for dn in DISTANCES}

    for ty in cfg["test_years"]:
        otr, v_list = prepare_window(panel, ty)
        if otr is None:
            continue
        block_actors_in_window = {b: [a for a in blocks_all[b] if a in v_list] for b in block_names}
        block_idx_in_window = {b: [v_list.index(a) for a in block_actors_in_window[b]] for b in block_names}
        residuals_g, _ = stage1_pooled_ar1_residuals(otr)
        residuals_b = stage1_block_ar1_residuals(otr, v_list, block_actors_in_window)
        N = len(v_list)
        for lam in LAMBDAS:
            rho_g = ewma_density_operator(residuals_g, lam)
            rho_g_r = (rho_g + RIDGE_EPS * np.eye(N))
            rho_g_r = rho_g_r / np.trace(rho_g_r)
            for b in block_names:
                bi = block_idx_in_window[b]
                if len(bi) < 2:
                    continue
                rho_b = ewma_density_operator(residuals_b, lam, block_indices=bi)
                for dn, dfn in DISTANCES.items():
                    Ib = frame_incompatibility(rho_b, rho_g_r, bi, dfn)
                    if not np.isnan(Ib):
                        Ib_table[dn][lam][b].append(Ib)

    Ib_avg = {dn: {lam: {b: float(np.mean(Ib_table[dn][lam][b]))
                          if Ib_table[dn][lam][b] else float('nan')
                          for b in block_names}
                    for lam in LAMBDAS}
                for dn in DISTANCES}

    correlations = {}
    for dn in DISTANCES:
        correlations[dn] = {}
        for lam in LAMBDAS:
            x = np.array([Ib_avg[dn][lam][b] for b in block_names])
            y_g1 = np.array([delta_r2_g1.get(b, np.nan) for b in block_names])
            y_g0 = np.array([delta_r2_g0.get(b, np.nan) for b in block_names])
            mask = ~(np.isnan(x) | np.isnan(y_g1))
            if mask.sum() >= 3:
                pr_g1, pp_g1 = pearsonr(x[mask], y_g1[mask])
                sr_g1, sp_g1 = spearmanr(x[mask], y_g1[mask])
                pr_g0, _ = pearsonr(x[mask], y_g0[mask])
                sr_g0, _ = spearmanr(x[mask], y_g0[mask])
            else:
                pr_g1 = pp_g1 = sr_g1 = sp_g1 = pr_g0 = sr_g0 = float('nan')
            correlations[dn][lam] = {
                "pearson_r_vs_G1": float(pr_g1),
                "spearman_r_vs_G1": float(sr_g1),
                "pearson_r_vs_G0": float(pr_g0),
                "spearman_r_vs_G0": float(sr_g0),
                "Ib_values": x.tolist(),
                "delta_r2_vs_G1_values": y_g1.tolist(),
                "delta_r2_vs_G0_values": y_g0.tolist(),
            }

    return {"block_names": block_names, "Ib_avg": Ib_avg, "correlations": correlations,
            "delta_r2_vs_G1": delta_r2_g1, "delta_r2_vs_G0": delta_r2_g0}


def main():
    t0 = time.time()
    log_lines = []
    def log(s=''):
        print(s)
        log_lines.append(s)

    log('=' * 100)
    log(' P2 — Distance-measure sensitivity of C5 diagnostic')
    log(' Three metrics: Bures incompatibility | trace distance | quantum relative entropy')
    log(' On both panels: primary (experiment_a1, US) and UK/EU (experiment_b1)')
    log('=' * 100)

    panel_results = {}
    for name, cfg in PANELS.items():
        panel_results[name] = run_panel(name, cfg, log)

    log(f'\n' + '=' * 100)
    log(f' Per-metric, per-panel best Pearson r (across λ):')
    log(f'=' * 100)
    log(f'\n  {"":<20} {"Bures":<24} {"Trace dist.":<24} {"Rel. entropy":<24}')
    log(f'  {"":<20} {"vs G1":<11} {"vs G0":<12} {"vs G1":<11} {"vs G0":<12} {"vs G1":<11} {"vs G0":<12}')
    for pn in PANELS:
        pr = panel_results[pn]
        row = [f'  {pn:<20}']
        for dn in DISTANCES:
            best_g1 = max(pr["correlations"][dn][l]["pearson_r_vs_G1"] for l in LAMBDAS)
            best_g0 = max(pr["correlations"][dn][l]["pearson_r_vs_G0"] for l in LAMBDAS)
            row.append(f'{best_g1:+.4f}     {best_g0:+.4f}     ')
        log(''.join(row))

    log(f'\n  Per-metric, per-panel best Spearman ρ (across λ):')
    log(f'  {"":<20} {"Bures":<24} {"Trace dist.":<24} {"Rel. entropy":<24}')
    log(f'  {"":<20} {"vs G1":<11} {"vs G0":<12} {"vs G1":<11} {"vs G0":<12} {"vs G1":<11} {"vs G0":<12}')
    for pn in PANELS:
        pr = panel_results[pn]
        row = [f'  {pn:<20}']
        for dn in DISTANCES:
            best_g1 = max(pr["correlations"][dn][l]["spearman_r_vs_G1"] for l in LAMBDAS)
            best_g0 = max(pr["correlations"][dn][l]["spearman_r_vs_G0"] for l in LAMBDAS)
            row.append(f'{best_g1:+.4f}     {best_g0:+.4f}     ')
        log(''.join(row))

    # Verdict
    log(f'\n' + '=' * 100)
    log(f' Verdict — distance-measure sensitivity (P2)')
    log(f'=' * 100)

    metric_passes_panel = {}
    for pn in PANELS:
        for dn in DISTANCES:
            best_r = max(
                max(panel_results[pn]["correlations"][dn][l]["pearson_r_vs_G1"] for l in LAMBDAS),
                max(panel_results[pn]["correlations"][dn][l]["pearson_r_vs_G0"] for l in LAMBDAS),
            )
            metric_passes_panel[(pn, dn)] = best_r >= 0.6

    log(f'\n  Pass (r ≥ 0.6 on either baseline G1 or G0) by panel × metric:')
    for pn in PANELS:
        passes = [dn for dn in DISTANCES if metric_passes_panel[(pn, dn)]]
        log(f'    {pn:<20}: passes = {passes}')

    n_robust = sum(1 for k in metric_passes_panel.values() if k)
    n_total = len(metric_passes_panel)
    if n_robust == n_total:
        log(f'\n  → ALL ({n_robust}/{n_total}) panel × metric combinations pass.')
        log(f'    C5 is ROBUST to distance-measure choice.')
        verdict = "robust"
    elif metric_passes_panel[("primary_US", "bures_incompat")] and metric_passes_panel[("uk_eu", "bures_incompat")] \
            and n_robust < n_total:
        log(f'\n  → Bures passes on both panels; some other metrics fail on some panels.')
        log(f'    C5 is BURES-SENSITIVE: the Bures fidelity choice carries information')
        log(f'    that other distances miss. Worth investigating in P6 (Bures-Wasserstein geometry).')
        verdict = "bures_sensitive"
    elif n_robust >= 4:
        log(f'\n  → Most ({n_robust}/{n_total}) combinations pass.')
        log(f'    C5 is MOSTLY ROBUST with isolated weakness.')
        verdict = "mostly_robust"
    else:
        log(f'\n  → Only {n_robust}/{n_total} pass. C5 is FRAGILE to metric choice.')
        verdict = "fragile"

    results = {
        "panels": list(PANELS.keys()),
        "distances": list(DISTANCES.keys()),
        "lambdas": LAMBDAS,
        "panel_results": {pn: panel_results[pn] for pn in PANELS},
        "verdict": verdict,
        "robust_combinations": n_robust,
        "total_combinations": n_total,
        "runtime_seconds": time.time() - t0,
    }
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, default=str)
    log(f'\nJSON: {OUT_JSON}')
    with open(OUT_LOG, "w", encoding="utf-8") as f:
        f.write('\n'.join(log_lines))
    log(f'Log:  {OUT_LOG}')
    log(f'\nTotal runtime: {time.time() - t0:.2f}s')
    return 0


if __name__ == "__main__":
    sys.exit(main())
