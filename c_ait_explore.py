"""
Numerical verification of the AIT / MDL readings.

(1) MDL / BIC threshold for LHAW saturation. Hypothesis:
    Under nested-model BIC, the LHAW-saturated Q is preferred over the
    unconstrained P (with the same other marginals) iff
        2 N · I_M_empirical  <  n_A · n_C · log N
    where N is the sample size, n_A · n_C is the number of parameters
    dropped under the LHAW constraint.

    This is just BIC applied to the Gaussian-graphical-model nested test
    A ⊥ C | B. We confirm the threshold gives the correct ordering of
    log-likelihood differences.

(2) Information bottleneck reading. Verify:
        I_M(A:C|B) = I(A,B ; C) - I(B ; C)
    i.e. I_M is the information loss when B alone replaces (A,B) as the
    forecasting representation.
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


def make_VABC(A, Sigma_eps, Sigma_f, K_loc):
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
    P = np.block([[V_A, V_AB, V_AC],
                  [V_AB.T, V_B, V_BC],
                  [V_AC.T, V_BC.T, V_C]])
    V_AC_rec = V_AB @ np.linalg.inv(V_B) @ V_BC
    Q = np.block([[V_A, V_AB, V_AC_rec],
                  [V_AB.T, V_B, V_BC],
                  [V_AC_rec.T, V_BC.T, V_C]])
    return P, Q, V_A, V_B, V_C, V_AB, V_BC, V_AC


def gaussian_log_likelihood(samples, Sigma):
    """Mean log-likelihood per sample under N(0, Sigma)."""
    N, n = samples.shape
    Sigma_inv = np.linalg.inv(Sigma)
    sign, logdet = np.linalg.slogdet(Sigma)
    quad = np.einsum('ni,ij,nj->n', samples, Sigma_inv, samples)
    return -0.5 * (np.mean(quad) + logdet + n * np.log(2 * np.pi))


def verify_mdl_threshold():
    """Sample many (V_ABC, N) configs, check BIC ordering vs threshold."""
    print("=== MDL / BIC threshold verification ===\n")
    rng = np.random.default_rng(20260606)

    K = 8
    K_loc = 3
    n_A = K_loc
    n_C = K - K_loc

    print(f"K={K}, K_loc={K_loc}; LHAW drops n_A·n_C = {n_A*n_C} parameters")
    print()
    print(f"{'N':>6}  {'I_M':>10}  {'thresh':>10}  {'2N·I_M':>10}  {'BIC_P-BIC_Q':>12}  {'Pred':>5}  {'Obs':>5}")

    n_correct = 0
    n_total = 0
    for trial in range(80):
        # Sample a true VAR(1) with random I_M
        A_mat, Sigma_eps, Sigma_f = sample_var1(K, rng.uniform(0.2, 0.85), rng)
        P, Q, V_A, V_B, V_C, V_AB, V_BC, V_AC = make_VABC(A_mat, Sigma_eps, Sigma_f, K_loc)

        if min(np.linalg.eigvalsh(P)) <= 0 or min(np.linalg.eigvalsh(Q)) <= 0:
            continue

        # Sample data from true V_ABC
        N = rng.choice([50, 100, 200, 500, 1000, 5000, 20000])
        try:
            samples = rng.multivariate_normal(np.zeros(P.shape[0]), P, size=N)
        except np.linalg.LinAlgError:
            continue

        # Empirical covariance and empirical I_M
        S_emp = samples.T @ samples / N

        # Use plug-in MLE: under model 1 (free), MLE = S_emp.
        # Under model 2 (LHAW-saturated), MLE is the projection onto LHAW.
        # For exactness we use the analytic projection: replace V_AC block of S_emp
        # with V_AB V_B^{-1} V_BC computed from S_emp.
        loc = slice(0, K_loc)
        rem1 = slice(K_loc, K_loc + (K - K_loc))
        rem2 = slice(K_loc + (K - K_loc), 2 * (K - K_loc) + K_loc)
        # Indices: A = 0..K_loc; B = K_loc..K_loc+n_B; C = K_loc+n_B..end
        n_B = K - K_loc
        idx_A = slice(0, n_A)
        idx_B = slice(n_A, n_A + n_B)
        idx_C = slice(n_A + n_B, n_A + n_B + n_C)
        S_VB = S_emp[idx_B, idx_B]
        S_VAB = S_emp[idx_A, idx_B]
        S_VBC = S_emp[idx_B, idx_C]
        S_VAC_rec = S_VAB @ np.linalg.inv(S_VB) @ S_VBC
        S_LHAW = S_emp.copy()
        S_LHAW[idx_A, idx_C] = S_VAC_rec
        S_LHAW[idx_C, idx_A] = S_VAC_rec.T

        # Empirical I_M from S_emp
        S_VABC = S_emp
        S_joint_AB = S_emp[:n_A + n_B, :n_A + n_B]
        S_joint_BC = S_emp[n_A:, n_A:]
        try:
            I_M_emp = 0.5 * np.log(
                (np.linalg.det(S_joint_AB) * np.linalg.det(S_joint_BC))
                / (np.linalg.det(S_VB) * np.linalg.det(S_VABC))
            )
        except (np.linalg.LinAlgError, ValueError):
            continue

        # BIC: -2 log L_max + k log N. log L_max = N · log_lik(S_MLE).
        # For Gaussian MLE: -2 log L_max = N · (log det Σ_MLE + n) approximately,
        # but a simpler formula via the difference: log L_2 - log L_1 = -N · KL(S_emp || S_LHAW)
        # because L_2(S_emp) = product of N(0, S_LHAW) values, and the MLE of S_emp under
        # the LHAW family is the projection.
        # log L_1 - log L_2 = N · I_M_emp (since KL(S_emp || S_LHAW) = I_M_emp).
        # BIC_1 = -2 N log L_1 + k_1 log N
        # BIC_2 = -2 N log L_2 + k_2 log N
        # Δ BIC = BIC_2 - BIC_1 = -2N (log L_2 - log L_1) + (k_2 - k_1) log N
        #                       = -2N (-I_M_emp) + (-n_A·n_C) log N
        #                       = 2N · I_M_emp - n_A·n_C · log N
        # So LHAW preferred (Δ BIC < 0) iff 2N · I_M_emp < n_A·n_C · log N. ✓

        # Confirm directly with log-likelihoods:
        if I_M_emp < 0:
            continue
        ll_free = gaussian_log_likelihood(samples, S_emp)
        ll_lhaw = gaussian_log_likelihood(samples, S_LHAW)
        log_lik_diff = ll_free - ll_lhaw  # per sample
        total_log_lik_diff = N * log_lik_diff  # should equal N · I_M_emp approximately
        # Note: log L_1 - log L_2 = -N · KL(S_emp || S_LHAW)
        # For MLE under Gaussian, -log L(S_emp under model Σ) = (N/2)(log det Σ + tr(Σ^{-1} S_emp) + n log(2π))
        # MLE under Σ_LHAW gives -log L = (N/2)(log det S_LHAW + tr(S_LHAW^{-1} S_emp) + n log(2π))
        # And log L difference = (N/2)(log det S_LHAW - log det S_emp + tr((S_LHAW^{-1} - S_emp^{-1}) S_emp))
        # = (N/2)(log det S_LHAW - log det S_emp + tr(S_LHAW^{-1} S_emp - I))
        # = N · KL(S_emp || S_LHAW) (when we substitute the MLE Σ_1 = S_emp).
        # So total_log_lik_diff = N · I_M_emp (KL between S_emp and S_LHAW = I_M_emp by Theorem KL applied to S_emp).

        threshold = n_A * n_C * np.log(N) / 2
        delta_bic_predicted = 2 * N * I_M_emp - 2 * threshold  # twice for the factor convention
        # i.e., Δ BIC = BIC_LHAW - BIC_free
        # negative => LHAW preferred

        # Directly compute Δ BIC:
        # BIC_free  = -2 · N · ll_free  + k_1 · log N
        # BIC_LHAW  = -2 · N · ll_lhaw + k_2 · log N, k_2 = k_1 - n_A·n_C
        # Δ BIC = -2N(ll_lhaw - ll_free) + (k_2 - k_1) log N
        #       = -2N · log_lik_diff · (-1) - n_A·n_C · log N
        #       wait. log_lik_diff = ll_free - ll_lhaw
        # Δ BIC = -2N·(-log_lik_diff) - n_A·n_C log N = 2N · log_lik_diff - n_A·n_C log N
        delta_bic_direct = 2 * N * log_lik_diff - n_A * n_C * np.log(N)

        # Prediction: LHAW preferred iff Δ BIC < 0 iff 2N·I_M_emp < n_A·n_C · log N
        # iff I_M_emp < threshold/N (with the right factor):
        I_M_threshold = n_A * n_C * np.log(N) / (2 * N)

        pred_lhaw = I_M_emp < I_M_threshold
        obs_lhaw = delta_bic_direct < 0

        n_total += 1
        if pred_lhaw == obs_lhaw:
            n_correct += 1

        if trial < 20:
            print(f"{N:>6d}  {I_M_emp:>10.5f}  {I_M_threshold:>10.5f}  "
                  f"{2*N*I_M_emp:>10.2f}  {delta_bic_direct:>12.3f}  "
                  f"{'LHAW' if pred_lhaw else 'free':>5}  "
                  f"{'LHAW' if obs_lhaw else 'free':>5}")

    print(f"\nMDL threshold prediction matches BIC ordering: {n_correct}/{n_total}")
    print(f"(Threshold criterion: I_M_empirical < (n_A · n_C · log N) / (2N) ⇒ LHAW preferred)")


def verify_info_bottleneck():
    """Verify I_M = I(A,B;C) - I(B;C)."""
    print("\n=== Information bottleneck verification ===\n")
    print("Check: I_M(A:C|B) = I(A,B; C) - I(B; C)")
    print("(The information about C lost when B replaces (A,B).)\n")
    print(f"{'I_M':>10}  {'I(A,B;C)-I(B;C)':>18}  {'rel.err':>10}")

    rng = np.random.default_rng(20260607)
    max_err = 0
    for _ in range(15):
        K = rng.choice([6, 10, 14])
        K_loc = max(1, K // 2)
        A_mat, Sigma_eps, Sigma_f = sample_var1(K, rng.uniform(0.2, 0.85), rng)
        P, Q, V_A, V_B, V_C, V_AB, V_BC, V_AC = make_VABC(A_mat, Sigma_eps, Sigma_f, K_loc)
        if min(np.linalg.eigvalsh(P)) <= 0:
            continue
        n_A = K_loc
        n_B = K - K_loc
        n_C = K - K_loc

        V_AB_joint = np.block([[V_A, V_AB], [V_AB.T, V_B]])
        # I(A,B; C) for Gaussians: (1/2) log[det V_(AB) · det V_C / det V_ABC]
        I_AB_C = 0.5 * np.log(np.linalg.det(V_AB_joint) * np.linalg.det(V_C)
                             / np.linalg.det(P))
        # I(B; C) for Gaussians: (1/2) log[det V_B · det V_C / det V_BC]
        V_BC_joint = np.block([[V_B, V_BC], [V_BC.T, V_C]])
        I_B_C = 0.5 * np.log(np.linalg.det(V_B) * np.linalg.det(V_C)
                            / np.linalg.det(V_BC_joint))
        # I_M
        I_M = 0.5 * np.log(np.linalg.det(V_AB_joint) * np.linalg.det(V_BC_joint)
                          / (np.linalg.det(V_B) * np.linalg.det(P)))

        diff = I_AB_C - I_B_C
        err = abs(diff - I_M) / max(abs(I_M), 1e-15)
        max_err = max(max_err, err)
        print(f"{I_M:>10.5f}  {diff:>18.5f}  {err:>10.3e}")
    print(f"\nMax relative error: {max_err:.3e}")


if __name__ == '__main__':
    verify_mdl_threshold()
    verify_info_bottleneck()
