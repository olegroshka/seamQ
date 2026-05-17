"""
B-scout ablations: pressure-test the σ²_C-based operator-norm recovery-error
bound across dimensions, spectral radii, partition fractions, A-matrix
structures, innovation conditioning, and seeds.

Tests to run:
  1. Structured K-sweep: K ∈ {4, 8, 16, 32, 64}, 600 each (3000 total).
     Within each K: K_loc/K ∈ {0.25, 0.5, 0.75}, ρ uniform on [0.1, 0.95].
  2. ρ stratification: hold K=16, K_loc=8 fixed, sweep ρ ∈ {0.05, 0.25, 0.5,
     0.75, 0.9, 0.99} with 200 instances each.
  3. A-matrix structure: dense Gaussian (default), diagonal A, symmetric A,
     sparse A. K=16 fixed, 300 each.
  4. Σ_ε conditioning: well-conditioned (Σ_ε = I), default, anisotropic
     (Σ_ε with one large eigenvalue). K=16, 200 each.
  5. Seed sensitivity: replay 1000 instances with 3 different seeds,
     compare summary stats.

For each test, report:
  - Quantiles (median, 90, 95, 99, max) of slackness = bound / true.
  - Win rate vs triangle bound, vs Frobenius bound.
  - Theoretical sanity check: bound >= Frobenius always.
"""

import numpy as np
from scipy.linalg import solve_discrete_lyapunov
import matplotlib.pyplot as plt
import csv
from collections import defaultdict


def sample_var1(K, rho_target, A_kind='dense', sigma_eps_kind='default', rng=None):
    """Sample a stable VAR(1) instance with specified structural options."""
    if rng is None:
        rng = np.random.default_rng()

    # A matrix
    if A_kind == 'dense':
        A_raw = rng.standard_normal((K, K))
    elif A_kind == 'diagonal':
        A_raw = np.diag(rng.standard_normal(K))
    elif A_kind == 'symmetric':
        A_raw = rng.standard_normal((K, K))
        A_raw = 0.5 * (A_raw + A_raw.T)
    elif A_kind == 'sparse':
        A_raw = rng.standard_normal((K, K))
        mask = rng.random((K, K)) < 0.3
        A_raw = A_raw * mask
    else:
        raise ValueError(f'unknown A_kind {A_kind}')

    eigvals = np.linalg.eigvals(A_raw)
    rho_raw = max(abs(eigvals))
    if rho_raw < 1e-10:
        A_raw = rng.standard_normal((K, K))
        eigvals = np.linalg.eigvals(A_raw)
        rho_raw = max(abs(eigvals))
    A = A_raw * (rho_target / rho_raw)

    # Σ_ε
    if sigma_eps_kind == 'identity':
        Sigma_eps = np.eye(K)
    elif sigma_eps_kind == 'default':
        W = rng.standard_normal((K, K))
        Sigma_eps = W @ W.T + 0.1 * np.eye(K)
    elif sigma_eps_kind == 'anisotropic':
        eigs = np.ones(K)
        eigs[0] = K  # one large eigenvalue
        Q, _ = np.linalg.qr(rng.standard_normal((K, K)))
        Sigma_eps = Q @ np.diag(eigs) @ Q.T
        Sigma_eps = 0.5 * (Sigma_eps + Sigma_eps.T)
    else:
        raise ValueError(f'unknown sigma_eps_kind {sigma_eps_kind}')

    Sigma_f = solve_discrete_lyapunov(A, Sigma_eps)
    Sigma_f = 0.5 * (Sigma_f + Sigma_f.T)
    return A, Sigma_eps, Sigma_f


def compute_bounds(A, Sigma_eps, Sigma_f, K_loc):
    """Return dict of (true sigma_max, optA bound, Frobenius bound, triangle bound,
    σ²_C, cond(Cov(A|B)), λ_max(Cov(A|B)), etc.)."""
    K = A.shape[0]
    loc = slice(0, K_loc)
    rem = slice(K_loc, K)

    V_A = Sigma_f[loc, loc]
    V_B = Sigma_f[rem, rem]
    V_AB = Sigma_f[loc, rem]
    V_BA = V_AB.T
    A_Sigma_f = A @ Sigma_f
    Sigma_f_At = Sigma_f @ A.T
    V_BC = Sigma_f_At[rem, rem]
    V_CB = V_BC.T
    V_AC = Sigma_f_At[loc, rem]

    V_B_inv = np.linalg.inv(V_B)
    Gamma = V_AC - V_AB @ V_B_inv @ V_BC

    sigma_max_Gamma = np.linalg.norm(Gamma, ord=2)
    frob = np.linalg.norm(Gamma, ord='fro')

    Cov_A_B = V_A - V_AB @ V_B_inv @ V_BA
    Cov_A_B_inv = np.linalg.inv(Cov_A_B)
    N_total = K
    sigma_C_sq = np.trace(Gamma.T @ Cov_A_B_inv @ Gamma) / N_total
    eigs_Cov_AB = np.linalg.eigvalsh(Cov_A_B)
    lam_max = eigs_Cov_AB.max()
    lam_min = eigs_Cov_AB.min()
    cond = lam_max / lam_min

    bound_optA = np.sqrt(lam_max * N_total * sigma_C_sq) if sigma_C_sq > 0 else 0.0
    bound_triangle = (np.linalg.norm(V_AC, ord=2)
                      + np.linalg.norm(V_AB, ord=2)
                      * np.linalg.norm(V_B_inv, ord=2)
                      * np.linalg.norm(V_BC, ord=2))

    return {
        'sigma_max_Gamma': float(sigma_max_Gamma),
        'frobenius': float(frob),
        'sigma_C_sq': float(sigma_C_sq),
        'bound_optA': float(bound_optA),
        'bound_triangle': float(bound_triangle),
        'lam_max_Cov_AB': float(lam_max),
        'lam_min_Cov_AB': float(lam_min),
        'cond_Cov_AB': float(cond),
    }


def summarize(slackness, label=''):
    """Print quantiles of a slackness array. Handles empty input."""
    s = np.asarray(slackness)
    if s.size == 0:
        print(f"  {label:30s}  EMPTY (no valid instances)")
        return None
    qs = {
        'median': float(np.median(s)),
        'mean': float(np.mean(s)),
        'p90': float(np.percentile(s, 90)),
        'p95': float(np.percentile(s, 95)),
        'p99': float(np.percentile(s, 99)),
        'max': float(np.max(s)),
    }
    print(f"  {label:30s}  med={qs['median']:.3f}  mean={qs['mean']:.3f}  "
          f"p90={qs['p90']:.3f}  p95={qs['p95']:.3f}  p99={qs['p99']:.3f}  max={qs['max']:.3f}")
    return qs


def run_main_sweep(seed=20260517):
    """Test 1: structured K × K_loc/K × ρ sweep, 3000 instances."""
    print("\n=== Test 1: Structured K-sweep (3000 instances) ===")
    rng = np.random.default_rng(seed)
    Ks = [4, 8, 16, 32, 64]
    K_loc_fractions = [0.25, 0.5, 0.75]
    n_per_cell = 200  # 5 × 3 × 200 = 3000

    rows = []
    for K in Ks:
        for frac in K_loc_fractions:
            K_loc = max(1, min(K - 1, int(round(K * frac))))
            for _ in range(n_per_cell):
                rho = rng.uniform(0.1, 0.95)
                try:
                    A, Sig_eps, Sig_f = sample_var1(K, rho, rng=rng)
                    q = compute_bounds(A, Sig_eps, Sig_f, K_loc)
                except (np.linalg.LinAlgError, ValueError):
                    continue
                q['K'] = K
                q['K_loc'] = K_loc
                q['K_loc_frac'] = frac
                q['rho'] = rho
                rows.append(q)

    slack_optA = [r['bound_optA'] / max(r['sigma_max_Gamma'], 1e-15) for r in rows]
    slack_frob = [r['frobenius'] / max(r['sigma_max_Gamma'], 1e-15) for r in rows]
    slack_tri = [r['bound_triangle'] / max(r['sigma_max_Gamma'], 1e-15) for r in rows]

    print(f"\n  Total instances: {len(rows)}")
    print("  Slackness (bound / true σ_max(Γ)):")
    summarize(slack_optA, 'Theorem 5 bound')
    summarize(slack_frob, 'Frobenius bound')
    summarize(slack_tri,  'Triangle bound')

    # Theory check: Theorem 5 bound should be >= Frobenius bound
    violations = sum(1 for r in rows if r['bound_optA'] + 1e-9 < r['frobenius'])
    print(f"\n  Theory check: Theorem 5 ≥ Frobenius violated in "
          f"{violations}/{len(rows)} instances "
          f"({100*violations/len(rows):.1f}% — should be ~0 modulo float noise)")

    wins_tri = sum(1 for s_a, s_t in zip(slack_optA, slack_tri) if s_a < s_t)
    print(f"  Theorem 5 < Triangle in {100*wins_tri/len(rows):.1f}% of instances")

    # Stratified by K
    print("\n  Stratified by K (Theorem 5 slackness):")
    for K in Ks:
        sub = [r['bound_optA'] / max(r['sigma_max_Gamma'], 1e-15) for r in rows if r['K'] == K]
        summarize(sub, f'K={K} (n={len(sub)})')

    # Stratified by K_loc fraction
    print("\n  Stratified by K_loc/K (Theorem 5 slackness):")
    for frac in K_loc_fractions:
        sub = [r['bound_optA'] / max(r['sigma_max_Gamma'], 1e-15) for r in rows
               if abs(r['K_loc_frac'] - frac) < 1e-9]
        summarize(sub, f'K_loc/K={frac} (n={len(sub)})')

    # Stratified by ρ bin
    print("\n  Stratified by ρ (Theorem 5 slackness):")
    rho_bins = [(0.1, 0.3), (0.3, 0.5), (0.5, 0.7), (0.7, 0.85), (0.85, 0.95)]
    for lo, hi in rho_bins:
        sub = [r['bound_optA'] / max(r['sigma_max_Gamma'], 1e-15)
               for r in rows if lo <= r['rho'] < hi]
        summarize(sub, f'ρ∈[{lo:.2f},{hi:.2f}) (n={len(sub)})')

    # Correlation drivers
    print("\n  Correlation of slackness with regime drivers (Pearson):")
    slack_arr = np.asarray(slack_optA)
    for key in ['K', 'rho', 'cond_Cov_AB', 'sigma_C_sq', 'lam_max_Cov_AB']:
        vals = np.asarray([r[key] for r in rows])
        if vals.std() > 0:
            corr = np.corrcoef(slack_arr, vals)[0, 1]
            print(f"    slack vs {key:20s}  r={corr:+.3f}")

    return rows


def run_rho_sweep(seed=20260518):
    """Test 2: hold K, K_loc fixed, sweep ρ aggressively to test edge cases."""
    print("\n=== Test 2: ρ stratification (K=16, K_loc=8) ===")
    rng = np.random.default_rng(seed)
    K = 16
    K_loc = 8
    n_per_rho = 200
    rhos = [0.05, 0.25, 0.5, 0.75, 0.9, 0.99]

    print("  Slackness (Theorem 5 bound / true σ_max(Γ)):")
    for rho in rhos:
        sub = []
        for _ in range(n_per_rho):
            try:
                A, Sig_eps, Sig_f = sample_var1(K, rho, rng=rng)
                q = compute_bounds(A, Sig_eps, Sig_f, K_loc)
            except (np.linalg.LinAlgError, ValueError):
                continue
            sub.append(q['bound_optA'] / max(q['sigma_max_Gamma'], 1e-15))
        summarize(sub, f'ρ={rho:.2f} (n={len(sub)})')


def run_A_structure_sweep(seed=20260519):
    """Test 3: A-matrix structure variants."""
    print("\n=== Test 3: A-matrix structure (K=16, K_loc=8, ρ uniform on [0.1, 0.95]) ===")
    rng = np.random.default_rng(seed)
    K = 16
    K_loc = 8
    n_per_kind = 300
    A_kinds = ['dense', 'diagonal', 'symmetric', 'sparse']

    print("  Slackness (Theorem 5 bound / true σ_max(Γ)):")
    for kind in A_kinds:
        sub = []
        gammas = []
        small_gamma_count = 0
        for _ in range(n_per_kind):
            rho = rng.uniform(0.1, 0.95)
            try:
                A, Sig_eps, Sig_f = sample_var1(K, rho, A_kind=kind, rng=rng)
                q = compute_bounds(A, Sig_eps, Sig_f, K_loc)
            except (np.linalg.LinAlgError, ValueError):
                continue
            gammas.append(q['sigma_max_Gamma'])
            if q['sigma_max_Gamma'] < 1e-12:
                small_gamma_count += 1
                continue
            sub.append(q['bound_optA'] / q['sigma_max_Gamma'])
        n_total = n_per_kind
        if sub:
            summarize(sub, f"A={kind} (n={len(sub)}/{n_total}, "
                            f"near-zero Γ: {small_gamma_count})")
        else:
            print(f"  A={kind:8s}: all {small_gamma_count}/{n_total} "
                  f"instances had σ_max(Γ) < 1e-12 "
                  f"(median: {np.median(gammas):.2e}, max: {np.max(gammas):.2e}) "
                  f"--- theoretical: Γ ≡ 0 for this A structure.")


def run_sigeps_sweep(seed=20260520):
    """Test 4: Σ_ε conditioning."""
    print("\n=== Test 4: Σ_ε conditioning (K=16, K_loc=8) ===")
    rng = np.random.default_rng(seed)
    K = 16
    K_loc = 8
    n_per_kind = 200
    kinds = ['identity', 'default', 'anisotropic']

    print("  Slackness (Theorem 5 bound / true σ_max(Γ)):")
    for kind in kinds:
        sub = []
        for _ in range(n_per_kind):
            rho = rng.uniform(0.1, 0.95)
            try:
                A, Sig_eps, Sig_f = sample_var1(K, rho, sigma_eps_kind=kind, rng=rng)
                q = compute_bounds(A, Sig_eps, Sig_f, K_loc)
            except (np.linalg.LinAlgError, ValueError):
                continue
            sub.append(q['bound_optA'] / max(q['sigma_max_Gamma'], 1e-15))
        summarize(sub, f"Σ_ε={kind} (n={len(sub)})")


def run_seed_sensitivity():
    """Test 5: vary the master seed across three runs and compare headline."""
    print("\n=== Test 5: Seed sensitivity (3 seeds × 1000 instances each) ===")
    seeds = [42, 20260517, 31415926]
    K = 16
    K_loc = 8
    n = 1000
    print("  Headline (median, max) of Theorem 5 slackness per seed:")
    for seed in seeds:
        rng = np.random.default_rng(seed)
        sub = []
        for _ in range(n):
            rho = rng.uniform(0.1, 0.95)
            try:
                A, Sig_eps, Sig_f = sample_var1(K, rho, rng=rng)
                q = compute_bounds(A, Sig_eps, Sig_f, K_loc)
            except (np.linalg.LinAlgError, ValueError):
                continue
            sub.append(q['bound_optA'] / max(q['sigma_max_Gamma'], 1e-15))
        s = np.asarray(sub)
        print(f"  seed={seed:>10d}  n={len(sub):>4d}  median={np.median(s):.3f}  "
              f"mean={np.mean(s):.3f}  p99={np.percentile(s,99):.3f}  max={s.max():.3f}")


def make_extended_figure(rows):
    """Three-panel extended figure: slackness vs K (boxplot), vs ρ, vs cond."""
    fig, axes = plt.subplots(1, 3, figsize=(14, 4.4))

    slack_optA = np.asarray([r['bound_optA'] / max(r['sigma_max_Gamma'], 1e-15) for r in rows])
    slack_tri = np.asarray([r['bound_triangle'] / max(r['sigma_max_Gamma'], 1e-15) for r in rows])
    Ks = sorted(set(r['K'] for r in rows))
    sigma_C = np.asarray([r['sigma_C_sq'] for r in rows])
    cond = np.asarray([r['cond_Cov_AB'] for r in rows])

    # Panel 1: boxplot of Theorem 5 slackness vs K
    ax = axes[0]
    data_K = [slack_optA[np.asarray([r['K'] for r in rows]) == K] for K in Ks]
    ax.boxplot(data_K, labels=[str(K) for K in Ks], showfliers=True)
    ax.axhline(1.0, color='k', lw=0.5)
    ax.set_xlabel(r'$K$')
    ax.set_ylabel(r'Thm.~5 slackness  $=$ bound$/\sigma_{\max}(\Gamma)$')
    ax.set_yscale('log')
    ax.set_title('Slackness by dimension')

    # Panel 2: scatter vs σ²_C
    ax = axes[1]
    ax.scatter(sigma_C, slack_optA, s=6, alpha=0.35, c='C0', label='Thm.~5')
    ax.scatter(sigma_C, slack_tri, s=6, alpha=0.25, c='C3', label='triangle')
    ax.axhline(1.0, color='k', lw=0.5)
    ax.set_xscale('log')
    ax.set_yscale('log')
    ax.set_xlabel(r'$\sigma^2_C$')
    ax.set_ylabel(r'bound / $\sigma_{\max}(\Gamma)$')
    ax.set_title(r'Slackness vs $\sigma^2_C$')
    ax.legend(loc='upper right', fontsize=8)

    # Panel 3: scatter vs cond(Cov(A|B))
    ax = axes[2]
    ax.scatter(cond, slack_optA, s=6, alpha=0.35, c='C0', label='Thm.~5')
    ax.scatter(cond, slack_tri, s=6, alpha=0.25, c='C3', label='triangle')
    ax.axhline(1.0, color='k', lw=0.5)
    ax.set_xscale('log')
    ax.set_yscale('log')
    ax.set_xlabel(r'$\mathrm{cond}(\mathrm{Cov}(A|B))$')
    ax.set_ylabel(r'bound / $\sigma_{\max}(\Gamma)$')
    ax.set_title('Slackness vs Cov(A|B) conditioning')
    ax.legend(loc='upper right', fontsize=8)

    fig.tight_layout()
    fig.savefig('b_scout_fig_ablations.pdf', bbox_inches='tight')
    fig.savefig('b_scout_fig_ablations.png', bbox_inches='tight', dpi=150)
    print("Wrote b_scout_fig_ablations.{pdf,png}")


def main():
    print("=" * 70)
    print("B-scout ablations: pressure-testing Theorem 5 bound")
    print("=" * 70)
    rows = run_main_sweep()
    run_rho_sweep()
    run_A_structure_sweep()
    run_sigeps_sweep()
    run_seed_sensitivity()
    make_extended_figure(rows)

    # Save CSV
    with open('b_scout_ablations_results.csv', 'w', newline='') as f:
        fields = ['K', 'K_loc', 'K_loc_frac', 'rho', 'sigma_max_Gamma',
                  'frobenius', 'sigma_C_sq', 'bound_optA', 'bound_triangle',
                  'lam_max_Cov_AB', 'lam_min_Cov_AB', 'cond_Cov_AB']
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for r in rows:
            writer.writerow({k: r[k] for k in fields})
    print(f"\nWrote b_scout_ablations_results.csv ({len(rows)} rows)")


if __name__ == '__main__':
    main()
