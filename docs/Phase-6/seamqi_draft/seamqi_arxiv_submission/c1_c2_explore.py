"""
Verification of Candidate 1 (incremental-forecast closed form) and
Candidate 2 (KL closed form) on random tripartite Gaussians and on
partitioned VAR(1) instances.

Candidate 1 (regression / incremental forecast):
   E[C | A, B]  =  V_CB V_B^{-1} · B  +  Γ^T Cov(A|B)^{-1} · (A - V_AB V_B^{-1} · B)
   Cov(incremental signal) = Γ^T Cov(A|B)^{-1} Γ
   (1/N) tr[that] = σ²_C.

Candidate 2 (KL closed form):
   Conjecture: KL( V_ABC || R(V_B) ) = I_M(A:C|B)_{V_ABC}
   where R(V_B) is the LHAW Gaussian recovery channel evaluated at the
   reference (i.e., V_ABC with (A,C) block replaced by V_AB V_B^{-1} V_BC).

   Rationale: R(V_B) saturates the LHAW condition, so its precision
   matrix has zero (A,C) block. Consequently
   tr( R(V_B)^{-1} · (V_ABC - R(V_B)) ) = 0 by block algebra, and the
   Gaussian-KL formula collapses to (1/2) log det(R(V_B)/V_ABC), which
   equals I_M(A:C|B) by Schur-determinant cancellation.
"""

import numpy as np
from scipy.linalg import solve_discrete_lyapunov


def sample_var1(K, rho_target, rng):
    A_raw = rng.standard_normal((K, K))
    rho = max(abs(np.linalg.eigvals(A_raw)))
    A = A_raw * (rho_target / rho)
    W = rng.standard_normal((K, K))
    Sigma_eps = W @ W.T + 0.1 * np.eye(K)
    Sigma_f = solve_discrete_lyapunov(A, Sigma_eps)
    Sigma_f = 0.5 * (Sigma_f + Sigma_f.T)
    return A, Sigma_eps, Sigma_f


def construct_VABC(Sigma_f, A, K_loc):
    K = A.shape[0]
    loc = slice(0, K_loc)
    rem = slice(K_loc, K)
    V_A = Sigma_f[loc, loc]
    V_B = Sigma_f[rem, rem]
    V_C = Sigma_f[rem, rem]
    V_AB = Sigma_f[loc, rem]
    A_Sigma = A @ Sigma_f
    Sigma_At = Sigma_f @ A.T
    V_BC = Sigma_At[rem, rem]
    V_AC = Sigma_At[loc, rem]
    return V_A, V_B, V_C, V_AB, V_BC, V_AC


def assemble_VABC(V_A, V_B, V_C, V_AB, V_BC, V_AC):
    return np.block([
        [V_A,      V_AB,    V_AC],
        [V_AB.T,   V_B,     V_BC],
        [V_AC.T,   V_BC.T,  V_C]
    ])


def candidate_1_verify(n_trials=20, K=10, K_loc=4, rng=None):
    """Verify the incremental-forecast formula numerically."""
    if rng is None:
        rng = np.random.default_rng(42)
    print("\n=== Candidate 1: incremental-forecast closed form ===")
    print(f"  E[C | A, B]  =  V_CB V_B^{{-1}} B  +  Γ^T Cov(A|B)^{{-1}} (A - V_AB V_B^{{-1}} B)")
    print(f"  Cov(incremental signal) = Γ^T Cov(A|B)^{{-1}} Γ\n")

    max_mean_err = 0
    max_cov_err = 0
    max_trace_err = 0
    for trial in range(n_trials):
        A_mat, Sigma_eps, Sigma_f = sample_var1(K, rng.uniform(0.2, 0.85), rng)
        V_A, V_B, V_C, V_AB, V_BC, V_AC = construct_VABC(Sigma_f, A_mat, K_loc)
        V_B_inv = np.linalg.inv(V_B)
        Gamma = V_AC - V_AB @ V_B_inv @ V_BC
        Cov_A_B = V_A - V_AB @ V_B_inv @ V_AB.T
        Cov_A_B_inv = np.linalg.inv(Cov_A_B)

        # Sample a realization (A_real, B_real) jointly Gaussian
        joint_AB = np.block([[V_A, V_AB], [V_AB.T, V_B]])
        ab_sample = rng.multivariate_normal(np.zeros(joint_AB.shape[0]), joint_AB)
        A_real = ab_sample[:K_loc]
        B_real = ab_sample[K_loc:]

        # Conjectured closed form
        mu_restricted = V_BC.T @ V_B_inv @ B_real  # V_CB V_B^{-1} B (V_CB = V_BC^T)
        A_residual = A_real - V_AB @ V_B_inv @ B_real
        mu_incremental = Gamma.T @ Cov_A_B_inv @ A_residual
        mu_predicted = mu_restricted + mu_incremental

        # Direct computation: μ = [V_CA V_CB] · inv([V_A V_AB; V_BA V_B]) · [A; B]
        joint_inv = np.linalg.inv(joint_AB)
        cross = np.hstack([V_AC.T, V_BC.T])  # V_CA, V_CB
        mu_direct = cross @ joint_inv @ ab_sample

        max_mean_err = max(max_mean_err, np.max(np.abs(mu_predicted - mu_direct)))

        # Cov(incremental signal): should equal Γ^T Cov(A|B)^{-1} Γ
        # incremental signal = Γ^T Cov(A|B)^{-1} (A_residual)
        # Cov(A_residual) = Cov(A|B) = V_A - V_AB V_B^{-1} V_BA
        # ⇒ Cov(signal) = Γ^T Cov(A|B)^{-1} · Cov(A|B) · Cov(A|B)^{-1} · Γ = Γ^T Cov(A|B)^{-1} Γ
        cov_signal_pred = Gamma.T @ Cov_A_B_inv @ Gamma

        # σ²_C as trace
        sigma_C_sq = np.trace(cov_signal_pred) / K
        # Cross-check via direct: Cov(C|B) - Cov(C|A,B)
        Cov_C_B = V_C - V_BC.T @ V_B_inv @ V_BC
        Cov_C_AB = Sigma_eps[K_loc:, K_loc:]
        sigma_C_sq_direct = np.trace(Cov_C_B - Cov_C_AB) / K
        max_trace_err = max(max_trace_err, abs(sigma_C_sq - sigma_C_sq_direct))

    print(f"  Mean closed-form agreement on {n_trials} trials, K={K}, K_loc={K_loc}:")
    print(f"     max |μ_closed_form - μ_direct|     = {max_mean_err:.3e}")
    print(f"     max |σ²_C via Γ - σ²_C via Cov diff| = {max_trace_err:.3e}")
    return max_mean_err, max_trace_err


def candidate_2_verify(n_trials=20, K=10, K_loc=4, rng=None):
    """Verify KL(V_ABC || R(V_B)) = I_M(A:C|B) numerically."""
    if rng is None:
        rng = np.random.default_rng(123)
    print("\n=== Candidate 2: KL closed form ===")
    print(f"  Conjecture: KL( V_ABC || R(V_B) )  =  I_M(A:C|B)_{{V_ABC}}\n")

    max_rel_err = 0
    rows = []
    for trial in range(n_trials):
        A_mat, Sigma_eps, Sigma_f = sample_var1(K, rng.uniform(0.2, 0.85), rng)
        V_A, V_B, V_C, V_AB, V_BC, V_AC = construct_VABC(Sigma_f, A_mat, K_loc)
        V_B_inv = np.linalg.inv(V_B)
        # True V_ABC
        P = assemble_VABC(V_A, V_B, V_C, V_AB, V_BC, V_AC)
        # R(V_B): replace V_AC with V_AB V_B^{-1} V_BC (the Petz prediction)
        V_AC_recover = V_AB @ V_B_inv @ V_BC
        Q = assemble_VABC(V_A, V_B, V_C, V_AB, V_BC, V_AC_recover)

        # Check positivity
        if min(np.linalg.eigvalsh(Q)) <= 0:
            continue

        # KL(P || Q) for zero-mean Gaussians: (1/2)[tr(Q^{-1} P) - n + log(det Q / det P)]
        n_total = P.shape[0]
        Q_inv = np.linalg.inv(Q)
        kl_direct = 0.5 * (np.trace(Q_inv @ P) - n_total
                          + np.log(np.linalg.det(Q) / np.linalg.det(P)))

        # I_M(A:C|B) = (1/2) log[det V_AB · det V_BC / (det V_B · det V_ABC)]
        joint_AB = np.block([[V_A, V_AB], [V_AB.T, V_B]])
        joint_BC = np.block([[V_B, V_BC], [V_BC.T, V_C]])
        I_M = 0.5 * np.log(np.linalg.det(joint_AB) * np.linalg.det(joint_BC)
                          / (np.linalg.det(V_B) * np.linalg.det(P)))

        rel_err = abs(kl_direct - I_M) / max(abs(I_M), 1e-15)
        max_rel_err = max(max_rel_err, rel_err)
        rows.append((kl_direct, I_M, rel_err))

    print(f"  Numerical check on {n_trials} trials, K={K}, K_loc={K_loc}:")
    print(f"  {'KL(P||Q)':>15s}  {'I_M(A:C|B)':>15s}  {'rel.err':>12s}")
    for kl, im, err in rows[:10]:
        print(f"  {kl:15.8e}  {im:15.8e}  {err:12.3e}")
    print(f"  {'':15s}  {'':15s}  {'-' * 12}")
    print(f"  Max rel.err over {len(rows)} trials: {max_rel_err:.3e}")

    # Also check the "trace = 0" intermediate step
    print(f"\n  Intermediate: tr(Q^{{-1}} (P - Q)) [should be 0]:")
    rng2 = np.random.default_rng(456)
    max_trace = 0
    for _ in range(20):
        A_mat, Sigma_eps, Sigma_f = sample_var1(K, rng2.uniform(0.2, 0.85), rng2)
        V_A, V_B, V_C, V_AB, V_BC, V_AC = construct_VABC(Sigma_f, A_mat, K_loc)
        V_B_inv = np.linalg.inv(V_B)
        V_AC_recover = V_AB @ V_B_inv @ V_BC
        P = assemble_VABC(V_A, V_B, V_C, V_AB, V_BC, V_AC)
        Q = assemble_VABC(V_A, V_B, V_C, V_AB, V_BC, V_AC_recover)
        if min(np.linalg.eigvalsh(Q)) <= 0:
            continue
        Q_inv = np.linalg.inv(Q)
        tr_val = np.trace(Q_inv @ (P - Q))
        max_trace = max(max_trace, abs(tr_val))
    print(f"  max |tr(Q^{{-1}}(P-Q))| over 20 trials = {max_trace:.3e}")

    return max_rel_err


def candidate_2_implications(K=20, K_loc=10, rng=None):
    """Explore implications of KL = I_M for sharper bounds."""
    if rng is None:
        rng = np.random.default_rng(789)
    print("\n=== Candidate 2 implications: KL = I_M ⇒ Pinsker-type bound ===")
    print("  By Pinsker: ||P - Q||_TV ≤ √(KL/2) = √(I_M/2)")
    print("  For Gaussians, TV doesn't directly give operator-norm, but the")
    print("  KL = I_M identity ties relative entropy to LHAW Markov gap.")
    print()
    print("  Numerical: how does the elementary 'Theorem 5' bound on σ_max(Γ)")
    print("  compare to a candidate Pinsker-style chain")
    print("  σ_max(Γ) ≤ ||V_ABC - R(V_B)||_? ≤ f(KL)?")
    print()
    print(f"  K={K}, K_loc={K_loc}, n=100 trials")
    print(f"  {'I_M':>12s}  {'σ²_C':>12s}  {'σ_max(Γ)':>12s}  {'Thm.5 bnd':>12s}  {'√(2 I_M)':>12s}")

    for _ in range(15):
        A_mat, Sigma_eps, Sigma_f = sample_var1(K, rng.uniform(0.2, 0.85), rng)
        V_A, V_B, V_C, V_AB, V_BC, V_AC = construct_VABC(Sigma_f, A_mat, K_loc)
        V_B_inv = np.linalg.inv(V_B)
        Gamma = V_AC - V_AB @ V_B_inv @ V_BC
        sigma_max_Gamma = np.linalg.norm(Gamma, ord=2)
        Cov_A_B = V_A - V_AB @ V_B_inv @ V_AB.T
        Cov_A_B_inv = np.linalg.inv(Cov_A_B)
        sigma_C_sq = np.trace(Gamma.T @ Cov_A_B_inv @ Gamma) / K
        lam_max = np.linalg.eigvalsh(Cov_A_B).max()
        thm5 = np.sqrt(lam_max * K * sigma_C_sq)

        Cov_C_B = V_C - V_BC.T @ V_B_inv @ V_BC
        Cov_C_AB = Sigma_eps[K_loc:, K_loc:]
        # I_M via log-det formula
        I_M = 0.5 * np.log(np.linalg.det(Cov_C_B) / np.linalg.det(Cov_C_AB))
        sqrt_2IM = np.sqrt(2 * I_M)

        print(f"  {I_M:12.4e}  {sigma_C_sq:12.4e}  {sigma_max_Gamma:12.4e}  "
              f"{thm5:12.4e}  {sqrt_2IM:12.4e}")


def main():
    rng = np.random.default_rng(20260524)
    candidate_1_verify(n_trials=50, K=12, K_loc=5, rng=rng)
    candidate_2_verify(n_trials=30, K=12, K_loc=5, rng=rng)
    candidate_2_implications(K=24, K_loc=12, rng=rng)


if __name__ == '__main__':
    main()
