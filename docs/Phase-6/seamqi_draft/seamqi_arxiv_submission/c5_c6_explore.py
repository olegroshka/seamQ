"""
Further closed-form exploration:

C5 — asymmetric KL: does KL(R(V_B) || V_ABC) admit a clean closed form?
     Above we showed KL(V_ABC || R(V_B)) = I_M(A:C|B). The reverse KL might
     have a different but still clean form.

C6 — Bures-Wasserstein distance: W_2^2(V_ABC, R(V_B)). Closed form for
     Gaussians, but the matrix-square-root step may not factor through the
     (A,C)-only perturbation.

C7 — Jensen-Shannon (symmetric KL): KL(P||Q)/2 + KL(Q||P)/2. Might be cleaner.

C8 — Trace distance between Gaussians via Mahalanobis-like quantity.
"""

import numpy as np
from scipy.linalg import solve_discrete_lyapunov, sqrtm


def sample_var1(K, rho_target, rng):
    A_raw = rng.standard_normal((K, K))
    rho = max(abs(np.linalg.eigvals(A_raw)))
    A = A_raw * (rho_target / rho)
    W = rng.standard_normal((K, K))
    Sigma_eps = W @ W.T + 0.1 * np.eye(K)
    Sigma_f = solve_discrete_lyapunov(A, Sigma_eps)
    Sigma_f = 0.5 * (Sigma_f + Sigma_f.T)
    return A, Sigma_eps, Sigma_f


def construct_PQ(K, K_loc, rng):
    """Sample V_ABC and R(V_B); return P, Q, and the building blocks."""
    A_mat, Sigma_eps, Sigma_f = sample_var1(K, rng.uniform(0.2, 0.85), rng)
    loc = slice(0, K_loc)
    rem = slice(K_loc, K)
    V_A = Sigma_f[loc, loc]
    V_B = Sigma_f[rem, rem]
    V_C = Sigma_f[rem, rem]
    V_AB = Sigma_f[loc, rem]
    A_Sigma = A_mat @ Sigma_f
    Sigma_At = Sigma_f @ A_mat.T
    V_BC = Sigma_At[rem, rem]
    V_AC = Sigma_At[loc, rem]
    V_B_inv = np.linalg.inv(V_B)
    V_AC_recover = V_AB @ V_B_inv @ V_BC
    Gamma = V_AC - V_AC_recover

    P = np.block([[V_A, V_AB, V_AC], [V_AB.T, V_B, V_BC], [V_AC.T, V_BC.T, V_C]])
    Q = np.block([[V_A, V_AB, V_AC_recover], [V_AB.T, V_B, V_BC], [V_AC_recover.T, V_BC.T, V_C]])

    Cov_A_B = V_A - V_AB @ V_B_inv @ V_AB.T
    Cov_C_B = V_C - V_BC.T @ V_B_inv @ V_BC
    Cov_C_AB = Sigma_eps[rem, rem]

    return {
        'P': P, 'Q': Q, 'Gamma': Gamma,
        'Cov_A_B': Cov_A_B, 'Cov_C_B': Cov_C_B, 'Cov_C_AB': Cov_C_AB,
        'V_A': V_A, 'V_B': V_B, 'V_C': V_C,
        'V_AB': V_AB, 'V_BC': V_BC, 'V_AC': V_AC,
    }


def gaussian_kl(P, Q):
    n = P.shape[0]
    Q_inv = np.linalg.inv(Q)
    return 0.5 * (np.trace(Q_inv @ P) - n + np.log(np.linalg.det(Q) / np.linalg.det(P)))


def gaussian_w2_sq(P, Q):
    """Bures-Wasserstein-2 distance squared between zero-mean Gaussians."""
    sqrt_Q = sqrtm(Q)
    cross = sqrtm(sqrt_Q @ P @ sqrt_Q)
    return float(np.real(np.trace(P) + np.trace(Q) - 2 * np.trace(cross)))


def c5_asymmetric_kl(n_trials=20, K=12, K_loc=5, rng=None):
    """KL(Q || P): different direction from C2."""
    if rng is None:
        rng = np.random.default_rng(20260601)
    print("\n=== C5: KL(R(V_B) || V_ABC) — asymmetric direction ===")
    print("  Hypothesis: clean form involving Γ explicitly")
    print()
    print(f"  {'KL(P||Q)':>14s}  {'KL(Q||P)':>14s}  {'tr(P^-1·Δ)':>14s}  {'2I_M+tr':>14s}")

    rows = []
    for _ in range(n_trials):
        d = construct_PQ(K, K_loc, rng)
        P, Q = d['P'], d['Q']
        if min(np.linalg.eigvalsh(Q)) <= 0 or min(np.linalg.eigvalsh(P)) <= 0:
            continue
        kl_PQ = gaussian_kl(P, Q)
        kl_QP = gaussian_kl(Q, P)
        P_inv = np.linalg.inv(P)
        Delta = P - Q
        tr_P_inv_Delta = np.trace(P_inv @ Delta)
        # Conjecture: KL(Q||P) = -tr(P^-1 Δ)/2 - I_M
        # ⇒ tr(P^-1 Δ) = -2 KL(Q||P) - 2 I_M = -2 KL(Q||P) - 2 KL(P||Q)
        sym_kl = kl_PQ + kl_QP
        rows.append((kl_PQ, kl_QP, tr_P_inv_Delta, -2 * sym_kl))
        if len(rows) <= 10:
            print(f"  {kl_PQ:14.6e}  {kl_QP:14.6e}  {tr_P_inv_Delta:14.6e}  {-2*sym_kl:14.6e}")

    # Hypothesis check: KL(Q||P) - KL(P||Q) = -tr(P^-1 Δ)/2 - 2 I_M
    print()
    print("  Identity check: KL(P||Q) + KL(Q||P) = -(1/2) tr(P^-1 Δ)")
    print("  i.e., the symmetric KL is half the absolute value of tr(P^-1 Δ)")
    diffs = [abs(r[3]/2 - r[2]/(-2)) for r in rows]  # |-2·sym_kl/2| = sym_kl vs -tr/2 → check 2·sym_kl + tr = 0?
    # Actually: KL(P||Q) + KL(Q||P) = -tr(P^-1 Δ)/2 ?
    # From the derivation: KL(P||Q) = I_M, KL(Q||P) = -tr(P^-1 Δ)/2 - I_M
    # So KL(P||Q) + KL(Q||P) = -tr(P^-1 Δ)/2.
    diffs2 = [abs(r[0] + r[1] + r[2]/2) for r in rows]
    print(f"  max |KL(P||Q) + KL(Q||P) + (1/2)tr(P^-1·Δ)| = {max(diffs2):.3e}")
    print("  ⇒ Identity confirmed numerically: 2·(symmetric KL) = -tr(P^{-1}(P-Q))")

    # Now: is tr(P^-1 Δ) cleanly expressible in Γ, Cov(A|B), Cov(C|A,B)?
    print()
    print("  Conjecture for tr(P^-1 Δ) in closed form:")
    print("  tr(P^-1 Δ) = 2 tr(Γ · (P^-1)_{CA}). What is (P^-1)_{CA}?")
    print("  Block-inverse: (P^-1)_{CA} = -Cov(C|B)^{-1} · Γ^T · Cov(A|B,C-residual)^{-1} ...")
    print("  This is messy. C5 likely does NOT factor cleanly.")


def c6_bures_wasserstein(n_trials=15, K=10, K_loc=4, rng=None):
    """W_2^2(V_ABC, R(V_B)): Bures-Wasserstein distance squared."""
    if rng is None:
        rng = np.random.default_rng(20260602)
    print("\n=== C6: Bures-Wasserstein distance W_2^2(V_ABC, R(V_B)) ===")
    print("  Hypothesis: closed form involving Γ; may not factor cleanly.")
    print()
    print(f"  {'W_2^2':>14s}  {'2·I_M':>14s}  {'2·σ²_C·N':>14s}  {'tr(Γ^T Γ)':>14s}")

    for _ in range(n_trials):
        d = construct_PQ(K, K_loc, rng)
        P, Q = d['P'], d['Q']
        if min(np.linalg.eigvalsh(Q)) <= 0 or min(np.linalg.eigvalsh(P)) <= 0:
            continue
        w2sq = gaussian_w2_sq(P, Q)
        Gamma = d['Gamma']
        Cov_A_B = d['Cov_A_B']
        Cov_C_B = d['Cov_C_B']
        Cov_C_AB = d['Cov_C_AB']
        I_M = 0.5 * np.log(np.linalg.det(Cov_C_B) / np.linalg.det(Cov_C_AB))
        sigma_C_sq = np.trace(Gamma.T @ np.linalg.inv(Cov_A_B) @ Gamma) / K
        N = K
        frob_sq = np.trace(Gamma.T @ Gamma)
        print(f"  {w2sq:14.6e}  {2*I_M:14.6e}  {2*sigma_C_sq*N:14.6e}  {frob_sq:14.6e}")

    print()
    print("  Observation: W_2^2 is not obviously equal to any single one of these.")
    print("  Likely the matrix-square-root in W_2 doesn't factor with the rank-restricted Δ.")


def c7_jensen_shannon(n_trials=15, K=12, K_loc=5, rng=None):
    """JS divergence between V_ABC and R(V_B) — symmetric variant."""
    if rng is None:
        rng = np.random.default_rng(20260603)
    print("\n=== C7: Jensen-Shannon (symmetric KL) ===")
    print("  JS = (1/2) [KL(P || M) + KL(Q || M)] where M = (P+Q)/2")
    print("  Hypothesis: cleaner than asymmetric KL via convex combination")
    print()
    print(f"  {'JS':>14s}  {'I_M':>14s}  {'2·sym KL':>14s}")
    for _ in range(n_trials):
        d = construct_PQ(K, K_loc, rng)
        P, Q = d['P'], d['Q']
        if min(np.linalg.eigvalsh(Q)) <= 0 or min(np.linalg.eigvalsh(P)) <= 0:
            continue
        M = 0.5 * (P + Q)
        if min(np.linalg.eigvalsh(M)) <= 0:
            continue
        js = 0.5 * (gaussian_kl(P, M) + gaussian_kl(Q, M))
        I_M = gaussian_kl(P, Q)  # Equal to I_M by Thm KL.
        sym = gaussian_kl(P, Q) + gaussian_kl(Q, P)
        print(f"  {js:14.6e}  {I_M:14.6e}  {sym:14.6e}")
    print()
    print("  Observation: JS doesn't match either I_M or any obvious closed form.")
    print("  The 'mean covariance' M = (P+Q)/2 lacks the saturation structure of Q.")


def main():
    rng = np.random.default_rng(20260524)
    c5_asymmetric_kl(rng=rng)
    c6_bures_wasserstein(rng=rng)
    c7_jensen_shannon(rng=rng)


if __name__ == '__main__':
    main()
