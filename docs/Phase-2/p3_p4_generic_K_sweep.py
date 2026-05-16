"""P3 + P4 — Generic-K V_cov Heisenberg-positivity + sigma_C / I_2 ratio scaling.

P3 (Q-i): Does V_cov = [[Sigma_f, Sigma_f A^T], [A Sigma_f, Sigma_f]] remain Heisenberg-positive
across random stable VAR(1) instances? Phase-2 found seed-1001 PASSES; the open question is
whether it's generic. Sample 100-500 random instances at K in {4, 6, 8, 12} and scatter
min_nu(V_cov) vs spectral radius rho(A) and condition number cond(Sigma_eps).

P4 (Q-ii): How does sigma_C / I_2(past_LOC : present_REM | past_REM) scale with signal
strength (the eigenvalues of M := DeltaVar * (Sigma_eps)_REM^{-1})? Phase-2 found ratio
0.943 on seed 1001 with lambda_max(M) = 0.139. Tested across instances:
- Weak-signal limit (lambda_max -> 0): ratio should -> 1 by Taylor.
- Strong-signal limit: ratio departs from 1 in a characterizable way.

OUTPUTS:
- p3_p4_results.json: all per-instance numerical data + summary
- p3_p4_log.txt: verbatim run log
- p3_heisenberg_scatter.png: min_nu vs rho(A), cond(Sigma_eps)
- p4_ratio_scaling_scatter.png: sigma_C / I_2 vs lambda_max(M)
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
from scipy.linalg import solve_discrete_lyapunov

HERE = Path(__file__).resolve().parent
OUT_JSON = HERE / "p3_p4_results.json"
OUT_LOG = HERE / "p3_p4_log.txt"
OUT_HEISENBERG_PNG = HERE / "p3_heisenberg_scatter.png"
OUT_RATIO_PNG = HERE / "p4_ratio_scaling_scatter.png"

# Sweep configuration
K_VALUES = [4, 6, 8, 12]
N_INSTANCES_PER_K = 150  # 150 * 4 = 600 instances total
SEED_BASE = 20260516


# ─── VAR(1) instance generator ────────────────────────────────────────────────

def generate_random_VAR(rng, K, target_rho=None):
    """Generate a stable VAR(1) instance (A, Sigma_eps, Sigma_f) numerically.

    A: K x K with random Gaussian entries, scaled to a target spectral radius.
    Sigma_eps: K x K = W W^T + 0.1 I, positive definite.
    Sigma_f: solves the discrete Lyapunov equation.

    If target_rho is None, draw rho uniformly from [0.1, 0.95].
    """
    if target_rho is None:
        target_rho = rng.uniform(0.1, 0.95)
    A_raw = rng.standard_normal((K, K))
    # Rescale to target spectral radius
    cur_rho = float(np.abs(np.linalg.eigvals(A_raw)).max())
    if cur_rho > 1e-9:
        A = A_raw * (target_rho / cur_rho)
    else:
        A = A_raw
    W = rng.standard_normal((K, K))
    Sigma_eps = W @ W.T + 0.1 * np.eye(K)
    Sigma_eps = 0.5 * (Sigma_eps + Sigma_eps.T)
    try:
        Sigma_f = solve_discrete_lyapunov(A, Sigma_eps)
        Sigma_f = 0.5 * (Sigma_f + Sigma_f.T)
    except Exception:
        return None
    # Sanity: Sigma_f should be PD
    eigs = np.linalg.eigvalsh(Sigma_f)
    if eigs.min() < -1e-8:
        return None
    return A, Sigma_eps, Sigma_f, target_rho


def symplectic_form_block_ordering(K):
    """Omega = [[0_K, I_K], [-I_K, 0_K]] for K-mode system in (q_1..q_K, p_1..p_K) ordering."""
    Om = np.zeros((2*K, 2*K))
    Om[:K, K:] = np.eye(K)
    Om[K:, :K] = -np.eye(K)
    return Om


def symplectic_eigenvalues(V, Om):
    """Positive eigenvalues of i*Omega*V; come in pairs +/- nu_k. Returns K largest."""
    iOmV = 1j * Om @ V
    eigs = np.linalg.eigvals(iOmV)
    real_parts = np.sort(eigs.real)
    n_modes = len(real_parts) // 2
    return np.sort(real_parts[-n_modes:])


def heisenberg_min_eig(V, Om):
    """Min eig of V + i*Omega/2 (Hermitian). >= 0 iff V is a valid bosonic covariance."""
    H = V + 1j * Om / 2
    H_herm = 0.5 * (H + H.conj().T)
    return float(np.linalg.eigvalsh(H_herm).min())


def compute_sigma_C_and_I2(A, Sigma_eps, Sigma_f, K_LOC):
    """Compute Phase-2 quantities for an instance.

    Returns dict with sigma_C, I_2, ratio, lambda_max(M), and intermediate matrices.
    """
    K = A.shape[0]
    K_REM = K - K_LOC
    N_total = K
    # Forward Schur (= thm1.py Var_restricted)
    Sigma_f_REM = Sigma_f[K_LOC:, K_LOC:]
    A_Sigma_f = A @ Sigma_f
    Sigma_f_AT = Sigma_f @ A.T
    A_Sigma_f_REM = A_Sigma_f[K_LOC:, K_LOC:]
    Sigma_f_AT_REM = Sigma_f_AT[K_LOC:, K_LOC:]
    try:
        Sigma_f_REM_inv = np.linalg.inv(Sigma_f_REM)
    except np.linalg.LinAlgError:
        return None
    Cov_C_given_B = Sigma_f_REM - A_Sigma_f_REM @ Sigma_f_REM_inv @ Sigma_f_AT_REM
    Sigma_eps_REM = Sigma_eps[K_LOC:, K_LOC:]
    DeltaVar_REM = Cov_C_given_B - Sigma_eps_REM
    try:
        Sigma_eps_REM_inv = np.linalg.inv(Sigma_eps_REM)
    except np.linalg.LinAlgError:
        return None
    M = DeltaVar_REM @ Sigma_eps_REM_inv
    eigs_M = np.linalg.eigvals(M).real  # should be real (symmetric M up to similarity)
    lambda_max_M = float(np.max(np.abs(eigs_M)))
    # sigma_C
    trace_DeltaVar = float(np.trace(DeltaVar_REM))
    sigma_C = trace_DeltaVar / N_total
    # I_2 via Schur identity
    try:
        det_Cov_C_B = float(np.linalg.det(Cov_C_given_B))
        det_Sigma_eps_REM = float(np.linalg.det(Sigma_eps_REM))
        if det_Cov_C_B <= 0 or det_Sigma_eps_REM <= 0:
            return None
        I_2 = 0.5 * np.log(det_Cov_C_B / det_Sigma_eps_REM)
    except (np.linalg.LinAlgError, ValueError):
        return None
    ratio = float('nan') if abs(I_2) < 1e-15 else sigma_C / I_2
    # Linear approx of I_2: (1/2) tr[M]
    I_2_linear = 0.5 * float(np.trace(M))
    return {
        "sigma_C": sigma_C,
        "I_2": I_2,
        "I_2_linear_approx": I_2_linear,
        "ratio_sigma_C_over_I_2": ratio,
        "trace_DeltaVar": trace_DeltaVar,
        "trace_M": float(np.trace(M)),
        "lambda_max_M": lambda_max_M,
        "eigs_M": eigs_M.tolist(),
        "det_Cov_C_B": det_Cov_C_B,
        "det_Sigma_eps_REM": det_Sigma_eps_REM,
    }


# ─── Main sweep ───────────────────────────────────────────────────────────────

def main():
    t0 = time.time()
    log_lines = []
    def log(s=''):
        print(s)
        log_lines.append(s)

    log('=' * 100)
    log(' P3 + P4 — Generic-K V_cov Heisenberg + sigma_C / I_2 ratio scaling')
    log(f' Sweep: {N_INSTANCES_PER_K} instances per K in {K_VALUES} = {N_INSTANCES_PER_K * len(K_VALUES)} total')
    log('=' * 100)

    all_instances = []  # list of dicts
    rng = np.random.default_rng(SEED_BASE)
    n_attempts = 0
    n_succeeded = 0

    for K in K_VALUES:
        for K_LOC in [K // 2]:  # equal partition
            K_REM = K - K_LOC
            log(f'\nSweep at K={K}, K_LOC={K_LOC}, K_REM={K_REM}:')
            n_this_K = 0
            n_pass_heisenberg = 0
            attempts_this_K = 0
            while n_this_K < N_INSTANCES_PER_K and attempts_this_K < N_INSTANCES_PER_K * 3:
                attempts_this_K += 1
                n_attempts += 1
                inst = generate_random_VAR(rng, K)
                if inst is None:
                    continue
                A, Sigma_eps, Sigma_f, rho_A = inst
                Om = symplectic_form_block_ordering(K)
                # Build V_cov
                V_cov = np.zeros((2*K, 2*K))
                V_cov[:K, :K] = Sigma_f
                V_cov[:K, K:] = Sigma_f @ A.T
                V_cov[K:, :K] = A @ Sigma_f
                V_cov[K:, K:] = Sigma_f
                V_cov = 0.5 * (V_cov + V_cov.T)
                # P3: Heisenberg positivity
                min_eig_H = heisenberg_min_eig(V_cov, Om)
                nus = symplectic_eigenvalues(V_cov, Om)
                min_nu = float(nus.min())
                is_heisenberg = min_nu >= 0.5 - 1e-9
                # Other P3 stats
                cond_Sigma_eps = float(np.linalg.cond(Sigma_eps))
                # P4: sigma_C, I_2, ratio
                p4 = compute_sigma_C_and_I2(A, Sigma_eps, Sigma_f, K_LOC)
                if p4 is None:
                    continue
                inst_record = {
                    "K": K, "K_LOC": K_LOC, "K_REM": K_REM,
                    "rho_A": rho_A,
                    "cond_Sigma_eps": cond_Sigma_eps,
                    "min_eig_Heisenberg": min_eig_H,
                    "min_nu_Vcov": min_nu,
                    "all_nu_Vcov": nus.tolist(),
                    "is_heisenberg_positive": bool(is_heisenberg),
                    **p4,
                }
                all_instances.append(inst_record)
                n_this_K += 1
                n_succeeded += 1
                if is_heisenberg:
                    n_pass_heisenberg += 1
            log(f'  Generated {n_this_K} valid instances (of {attempts_this_K} attempts).')
            log(f'  Heisenberg-positive: {n_pass_heisenberg} / {n_this_K} '
                f'({100.0 * n_pass_heisenberg / n_this_K:.1f}%)')

    # ── P3 summary ──
    log(f'\n' + '=' * 100)
    log(f' P3 (Q-i) — V_cov generic Heisenberg-positivity')
    log(f'=' * 100)
    log(f'\n  Total valid instances: {n_succeeded}')
    n_all_heisenberg = sum(1 for x in all_instances if x["is_heisenberg_positive"])
    log(f'  Heisenberg-positive: {n_all_heisenberg} / {n_succeeded} = {100.0 * n_all_heisenberg / n_succeeded:.1f}%')
    for K in K_VALUES:
        instK = [x for x in all_instances if x["K"] == K]
        npK = sum(1 for x in instK if x["is_heisenberg_positive"])
        log(f'    K={K}: {npK} / {len(instK)} = {100.0 * npK / len(instK):.1f}%')
    log(f'')
    log(f'  Range of min_nu(V_cov): [{min(x["min_nu_Vcov"] for x in all_instances):.4f}, '
        f'{max(x["min_nu_Vcov"] for x in all_instances):.4f}]')
    log(f'  Heisenberg bound = 0.5; passing instances have min_nu >= 0.5')
    if n_all_heisenberg == n_succeeded:
        log(f'\n  → 100% of instances are Heisenberg-positive.')
        log(f'    Feasibility theorem holds empirically; provable conjecture.')
        p3_verdict = "all_heisenberg_positive"
    elif n_all_heisenberg / n_succeeded >= 0.95:
        log(f'\n  → >=95% of instances are Heisenberg-positive.')
        log(f'    Generic with characterizable failure region.')
        p3_verdict = "mostly_heisenberg_positive"
    elif n_all_heisenberg / n_succeeded >= 0.5:
        log(f'\n  → Heisenberg-positivity is common but not generic.')
        p3_verdict = "common_but_not_generic"
    else:
        log(f'\n  → Heisenberg-positivity is the exception.')
        p3_verdict = "rare"

    # ── P4 summary ──
    log(f'\n' + '=' * 100)
    log(f' P4 (Q-ii) — sigma_C / I_2 ratio scaling vs signal strength')
    log(f'=' * 100)
    finite_ratio = [x for x in all_instances if np.isfinite(x.get("ratio_sigma_C_over_I_2", np.nan))]
    log(f'\n  Instances with finite ratio: {len(finite_ratio)} / {n_succeeded}')
    ratios = np.array([x["ratio_sigma_C_over_I_2"] for x in finite_ratio])
    lams = np.array([x["lambda_max_M"] for x in finite_ratio])
    log(f'  Range of ratio sigma_C / I_2: [{ratios.min():.4f}, {ratios.max():.4f}]')
    log(f'  Range of lambda_max(M): [{lams.min():.6e}, {lams.max():.6e}]')
    log(f'  Mean ratio: {ratios.mean():.4f} (std {ratios.std():.4f})')
    log(f'  Mean lambda_max(M): {lams.mean():.4f} (std {lams.std():.4f})')

    # Bin by lambda_max(M) to check Taylor convergence ratio -> 1 as lambda_max -> 0
    bins = [(0, 0.01), (0.01, 0.05), (0.05, 0.1), (0.1, 0.3), (0.3, 0.6), (0.6, 1.0), (1.0, np.inf)]
    log(f'\n  Binned by lambda_max(M):')
    log(f'  {"lambda_max range":<18} {"n":<5} {"mean ratio":<12} {"std ratio":<12}')
    for lo, hi in bins:
        mask = (lams >= lo) & (lams < hi)
        if mask.sum() >= 3:
            log(f'  [{lo:.3f}, {hi:.3f})   {mask.sum():<5d} '
                f'{ratios[mask].mean():.4f}      {ratios[mask].std():.4f}')

    # Linear approximation accuracy: (1/2) tr[M] should approximate I_2 well when lambda_max is small
    log(f'')
    log(f'  Linear approximation accuracy (relative error |I_2_linear - I_2| / I_2):')
    for lo, hi in bins:
        mask = (lams >= lo) & (lams < hi)
        if mask.sum() >= 3:
            I2_vals = np.array([x["I_2"] for x in finite_ratio])[mask]
            I2_lin_vals = np.array([x["I_2_linear_approx"] for x in finite_ratio])[mask]
            rel_err = np.abs(I2_lin_vals - I2_vals) / np.abs(I2_vals)
            log(f'  [{lo:.3f}, {hi:.3f})   {mask.sum():<5d} median rel.err = {np.median(rel_err):.4e}')

    p4_verdict = "weak_signal_taylor_holds"
    weak_bin = (lams >= 0) & (lams < 0.05)
    if weak_bin.sum() >= 5:
        weak_ratios = ratios[weak_bin]
        if np.abs(weak_ratios - 1.0).mean() < 0.1:
            log(f'\n  → Weak-signal limit (lambda_max < 0.05): mean ratio = {weak_ratios.mean():.4f}, |ratio-1| ~ {np.abs(weak_ratios - 1.0).mean():.4f}.')
            log(f'    Taylor expansion sigma_C ~ I_2 holds at weak signal.')
        else:
            log(f'\n  → Weak-signal ratio NOT close to 1: mean = {weak_ratios.mean():.4f}. Investigate.')
            p4_verdict = "weak_signal_anomaly"

    # ── Save outputs ──
    results = {
        "K_values": K_VALUES,
        "n_instances_per_K": N_INSTANCES_PER_K,
        "total_instances": n_succeeded,
        "fraction_heisenberg_positive_overall": n_all_heisenberg / n_succeeded,
        "fraction_heisenberg_positive_by_K": {
            str(K): sum(1 for x in all_instances if x["K"] == K and x["is_heisenberg_positive"]) /
                    max(1, sum(1 for x in all_instances if x["K"] == K))
            for K in K_VALUES
        },
        "p3_verdict": p3_verdict,
        "p4_verdict": p4_verdict,
        "ratio_statistics": {
            "mean": float(ratios.mean()),
            "std": float(ratios.std()),
            "min": float(ratios.min()),
            "max": float(ratios.max()),
        },
        "lambda_max_statistics": {
            "mean": float(lams.mean()),
            "std": float(lams.std()),
            "min": float(lams.min()),
            "max": float(lams.max()),
        },
        "instances": all_instances[:200],  # cap to first 200 to keep JSON small
        "runtime_seconds": time.time() - t0,
    }
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, default=str)
    log(f'\nJSON: {OUT_JSON}')

    # ── Plots ──
    try:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt

        # P3 plot
        fig, axes = plt.subplots(1, 2, figsize=(13, 5))
        cmap = plt.get_cmap("viridis")
        K_to_color = {K: cmap(i / max(1, len(K_VALUES) - 1)) for i, K in enumerate(K_VALUES)}
        for K in K_VALUES:
            instK = [x for x in all_instances if x["K"] == K]
            xs = [x["rho_A"] for x in instK]
            ys = [x["min_nu_Vcov"] for x in instK]
            axes[0].scatter(xs, ys, s=10, color=K_to_color[K], alpha=0.6, label=f"K={K}")
            xs2 = [x["cond_Sigma_eps"] for x in instK]
            axes[1].scatter(xs2, ys, s=10, color=K_to_color[K], alpha=0.6, label=f"K={K}")
        axes[0].axhline(0.5, color='red', linestyle='--', label='Heisenberg bound (1/2)')
        axes[0].set_xlabel('rho(A) spectral radius')
        axes[0].set_ylabel('min nu(V_cov)')
        axes[0].set_title('P3: V_cov Heisenberg-positivity vs spectral radius')
        axes[0].legend()
        axes[0].grid(True, alpha=0.3)
        axes[1].axhline(0.5, color='red', linestyle='--', label='Heisenberg bound (1/2)')
        axes[1].set_xlabel('cond(Sigma_eps)')
        axes[1].set_ylabel('min nu(V_cov)')
        axes[1].set_xscale('log')
        axes[1].set_title('P3: V_cov Heisenberg-positivity vs noise conditioning')
        axes[1].legend()
        axes[1].grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(OUT_HEISENBERG_PNG, dpi=120, bbox_inches='tight')
        plt.close()
        log(f'P3 scatter: {OUT_HEISENBERG_PNG}')

        # P4 plot
        fig, ax = plt.subplots(1, 1, figsize=(8, 6))
        for K in K_VALUES:
            instK = [x for x in all_instances if x["K"] == K]
            xs = [x["lambda_max_M"] for x in instK if np.isfinite(x["ratio_sigma_C_over_I_2"])]
            ys = [x["ratio_sigma_C_over_I_2"] for x in instK if np.isfinite(x["ratio_sigma_C_over_I_2"])]
            ax.scatter(xs, ys, s=12, color=K_to_color[K], alpha=0.6, label=f"K={K}")
        ax.axhline(1.0, color='red', linestyle='--', label='ratio = 1 (weak-signal Taylor limit)')
        ax.set_xlabel('lambda_max(M) where M = DeltaVar (Sigma_eps)_REM^{-1}')
        ax.set_ylabel('sigma_C / I_2(A:C|B)')
        ax.set_title('P4: ratio scaling vs signal strength')
        ax.set_xscale('log')
        ax.legend()
        ax.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(OUT_RATIO_PNG, dpi=120, bbox_inches='tight')
        plt.close()
        log(f'P4 scatter: {OUT_RATIO_PNG}')
    except Exception as e:
        log(f'\n[plot error: {e}]')

    with open(OUT_LOG, "w", encoding="utf-8") as f:
        f.write('\n'.join(log_lines))
    log(f'Log:  {OUT_LOG}')
    log(f'\nTotal runtime: {time.time() - t0:.2f}s')


if __name__ == "__main__":
    main()
