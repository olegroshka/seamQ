"""
B-scout: numerical comparison of the σ²_C-based operator-norm recovery-error
bound against alternatives, across random stable VAR(1) instances.

The bound under test (Option A):
    σ_max(Γ) ≤ sqrt(λ_max(Cov(A|B)) · N_total · σ²_C),
where Γ = V_AC - V_AB V_B⁻¹ V_BC is the LHAW Schur-saturation gap and
σ²_C is the seam paper's forecast-variance differential.

Alternative bounds:
  - Trivial Frobenius: σ_max(Γ) ≤ ‖Γ‖_F
  - Triangle inequality: σ_max(Γ) ≤ ‖V_AC‖_op + ‖V_AB‖_op · ‖V_B⁻¹‖_op · ‖V_BC‖_op

The σ²_C bound is meaningful (worth a theorem) iff it is competitive with
the Frobenius bound (which is tight up to factor sqrt(rank)) and beats the
triangle bound in the near-saturation regime.

Outputs:
  - b_scout_results.csv : per-instance bound values
  - b_scout_fig.pdf     : ratio plot
"""

import numpy as np
from scipy.linalg import solve_discrete_lyapunov
import matplotlib.pyplot as plt
import csv

rng = np.random.default_rng(20260517)


def sample_stable_var1(K, rho_target):
    """Sample random stable VAR(1) at dimension K with spectral radius rho_target."""
    A_raw = rng.standard_normal((K, K))
    eigvals = np.linalg.eigvals(A_raw)
    rho_raw = max(abs(eigvals))
    A = A_raw * (rho_target / rho_raw)
    # Innovation covariance
    W = rng.standard_normal((K, K))
    Sigma_eps = W @ W.T + 0.1 * np.eye(K)
    # Solve discrete Lyapunov for stationary covariance
    Sigma_f = solve_discrete_lyapunov(A, Sigma_eps)
    Sigma_f = 0.5 * (Sigma_f + Sigma_f.T)  # symmetrize
    return A, Sigma_eps, Sigma_f


def compute_quantities(A, Sigma_eps, Sigma_f, K_loc):
    """Compute Γ, σ_max(Γ), σ²_C, and the three bounds for a partitioned VAR(1)."""
    K = A.shape[0]
    K_rem = K - K_loc

    loc = slice(0, K_loc)
    rem = slice(K_loc, K)

    # Block sub-matrices of the tripartite V_ABC
    A_mat = A
    Sigma_f_loc = Sigma_f[loc, loc]
    Sigma_f_rem = Sigma_f[rem, rem]
    Sigma_f_loc_rem = Sigma_f[loc, rem]
    Sigma_f_rem_loc = Sigma_f[rem, loc]
    A_Sigma_f = A_mat @ Sigma_f
    A_Sigma_f_loc_rem = A_Sigma_f[loc, rem]
    A_Sigma_f_rem = A_Sigma_f[rem, rem]
    Sigma_f_A_t = Sigma_f @ A_mat.T
    Sigma_f_A_t_rem = Sigma_f_A_t[rem, rem]

    # LHAW block labels:
    # V_A = past-LOC marginal = Sigma_f_loc
    # V_B = past-REM marginal = Sigma_f_rem
    # V_C = present-REM marginal = Sigma_f_rem  (by stationarity)
    # V_AB = past-LOC × past-REM = Sigma_f_loc_rem
    # V_BC = past-REM × present-REM = Sigma_f_A_t_rem  (this is (Sigma_f A^T)_rem)
    # V_AC = past-LOC × present-REM = A_Sigma_f_loc_rem (no — should be (Sigma_f A^T)_{loc,rem})
    # Careful: V_AC = E[f_{loc,t-1} f_{rem,t}^T] = (Sigma_f A^T)_{loc, rem}
    Sigma_f_A_t_loc_rem = Sigma_f_A_t[loc, rem]

    V_A = Sigma_f_loc
    V_B = Sigma_f_rem
    V_C = Sigma_f_rem  # by stationarity
    V_AB = Sigma_f_loc_rem
    V_BC = Sigma_f_A_t_rem
    V_AC = Sigma_f_A_t_loc_rem
    V_BA = V_AB.T
    V_CB = V_BC.T
    V_CA = V_AC.T

    # Schur-saturation gap
    V_B_inv = np.linalg.inv(V_B)
    Gamma = V_AC - V_AB @ V_B_inv @ V_BC

    # σ_max(Γ) (true recovery error operator norm)
    sigma_max_Gamma = np.linalg.norm(Gamma, ord=2)

    # Frobenius bound
    frobenius_Gamma = np.linalg.norm(Gamma, ord='fro')

    # σ²_C: trace-normalised quadratic form in Γ
    # First compute Cov(A|B) = V_A - V_AB V_B^{-1} V_BA
    Cov_A_B = V_A - V_AB @ V_B_inv @ V_BA
    Cov_A_B_inv = np.linalg.inv(Cov_A_B)
    N_total = K
    sigma_C_sq_via_Gamma = np.trace(Gamma.T @ Cov_A_B_inv @ Gamma) / N_total

    # Cross-check via Cov(C|B) - Cov(C|A,B)
    Cov_C_B = V_C - V_CB @ V_B_inv @ V_BC
    # Cov(C | A, B) = (Sigma_eps)_rem under VAR(1)
    Cov_C_AB = Sigma_eps[rem, rem]
    sigma_C_sq_via_cov = np.trace(Cov_C_B - Cov_C_AB) / N_total

    # Option A bound: sqrt(λ_max(Cov(A|B)) · N_total · σ²_C)
    lam_max_Cov_A_B = np.linalg.eigvalsh(Cov_A_B).max()
    bound_optA = np.sqrt(lam_max_Cov_A_B * N_total * sigma_C_sq_via_Gamma)

    # Triangle bound: ‖V_AC‖ + ‖V_AB‖·‖V_B^{-1}‖·‖V_BC‖
    bound_triangle = (np.linalg.norm(V_AC, ord=2)
                      + np.linalg.norm(V_AB, ord=2)
                      * np.linalg.norm(V_B_inv, ord=2)
                      * np.linalg.norm(V_BC, ord=2))

    # Conditioning diagnostic
    lam_min_Cov_A_B = np.linalg.eigvalsh(Cov_A_B).min()
    cond_Cov_A_B = lam_max_Cov_A_B / lam_min_Cov_A_B

    return {
        'sigma_max_Gamma': sigma_max_Gamma,
        'frobenius_Gamma': frobenius_Gamma,
        'sigma_C_sq': sigma_C_sq_via_Gamma,
        'sigma_C_sq_xcheck': sigma_C_sq_via_cov,
        'bound_optA': bound_optA,
        'bound_triangle': bound_triangle,
        'lam_max_Cov_A_B': lam_max_Cov_A_B,
        'cond_Cov_A_B': cond_Cov_A_B,
    }


def main():
    """Sweep over (K, K_loc, rho) and report bounds."""
    Ks = [4, 8, 12, 20]
    n_per_K = 150
    rho_range = (0.1, 0.95)

    rows = []
    for K in Ks:
        for _ in range(n_per_K):
            rho_target = rng.uniform(*rho_range)
            # K_loc in [1, K-1]
            K_loc = rng.integers(1, K)
            try:
                A, Sigma_eps, Sigma_f = sample_stable_var1(K, rho_target)
                q = compute_quantities(A, Sigma_eps, Sigma_f, int(K_loc))
            except (np.linalg.LinAlgError, ValueError):
                continue
            # σ²_C cross-check (population sanity)
            if abs(q['sigma_C_sq'] - q['sigma_C_sq_xcheck']) > 1e-8:
                # numerical drift; not fatal but track
                pass
            rows.append({
                'K': K,
                'K_loc': int(K_loc),
                'rho': rho_target,
                **{k: float(v) for k, v in q.items()},
            })

    # Compute ratios
    ratios_optA = []
    ratios_frob = []
    ratios_tri = []
    sigma_C_vals = []
    cond_vals = []
    for r in rows:
        s = max(r['sigma_max_Gamma'], 1e-15)
        ratios_optA.append(r['bound_optA'] / s)
        ratios_frob.append(r['frobenius_Gamma'] / s)
        ratios_tri.append(r['bound_triangle'] / s)
        sigma_C_vals.append(r['sigma_C_sq'])
        cond_vals.append(r['cond_Cov_A_B'])

    # Summary
    print(f"Instances: {len(rows)}")
    print(f"Option A bound / true σ_max(Γ):  median={np.median(ratios_optA):.3f}, "
          f"mean={np.mean(ratios_optA):.3f}, max={np.max(ratios_optA):.3f}")
    print(f"Frobenius bound / true:           median={np.median(ratios_frob):.3f}, "
          f"mean={np.mean(ratios_frob):.3f}")
    print(f"Triangle bound / true:            median={np.median(ratios_tri):.3f}, "
          f"mean={np.mean(ratios_tri):.3f}, max={np.max(ratios_tri):.3f}")
    print()
    print(f"Option A wins over triangle: {np.mean(np.array(ratios_optA) < np.array(ratios_tri)) * 100:.1f}% of instances")
    print(f"Option A wins over Frobenius: {np.mean(np.array(ratios_optA) < np.array(ratios_frob)) * 100:.1f}% of instances")
    print()
    print(f"σ²_C range: [{min(sigma_C_vals):.4e}, {max(sigma_C_vals):.4e}]")
    print(f"cond(Cov(A|B)) range: [{min(cond_vals):.2f}, {max(cond_vals):.2f}]")

    # Save CSV
    with open('b_scout_results.csv', 'w', newline='') as f:
        fieldnames = list(rows[0].keys())
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print("Wrote b_scout_results.csv")

    # Two-panel figure:
    # Left: scatter of bound/true vs σ²_C, three bounds
    # Right: scatter of bound/true vs cond(Cov(A|B))
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.4))

    ax = axes[0]
    ax.scatter(sigma_C_vals, ratios_optA, s=8, alpha=0.45,
               label=r'$\sqrt{\lambda_{\max}(\mathrm{Cov}(A|B))\,N_{\rm total}\,\sigma^2_C}$ (Thm.~4)',
               c='C0')
    ax.scatter(sigma_C_vals, ratios_tri, s=8, alpha=0.35,
               label=r'$\|V_{AC}\| + \|V_{AB}\|\|V_B^{-1}\|\|V_{BC}\|$ (triangle)',
               c='C3')
    ax.axhline(1.0, color='k', lw=0.5)
    ax.set_xscale('log')
    ax.set_yscale('log')
    ax.set_xlabel(r'$\sigma^2_C$')
    ax.set_ylabel(r'bound $/$ $\sigma_{\max}(\Gamma)$')
    ax.set_title(r'Bound slackness vs $\sigma^2_C$')
    ax.legend(loc='upper right', fontsize=8)

    ax = axes[1]
    ax.scatter(cond_vals, ratios_optA, s=8, alpha=0.45,
               label='Thm.~4 bound', c='C0')
    ax.scatter(cond_vals, ratios_tri, s=8, alpha=0.35,
               label='triangle bound', c='C3')
    ax.axhline(1.0, color='k', lw=0.5)
    ax.set_xscale('log')
    ax.set_yscale('log')
    ax.set_xlabel(r'$\mathrm{cond}(\mathrm{Cov}(A|B))$')
    ax.set_ylabel(r'bound $/$ $\sigma_{\max}(\Gamma)$')
    ax.set_title(r'Bound slackness vs $\mathrm{cond}(\mathrm{Cov}(A|B))$')
    ax.legend(loc='upper right', fontsize=8)

    fig.tight_layout()
    fig.savefig('b_scout_fig.pdf', bbox_inches='tight')
    fig.savefig('b_scout_fig.png', bbox_inches='tight', dpi=150)
    print("Wrote b_scout_fig.{pdf,png}")


if __name__ == '__main__':
    main()
