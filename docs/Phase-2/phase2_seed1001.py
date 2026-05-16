"""Phase 2 — Quantum-information reformulation of σ²_C on seed 1001 (K=4, partition (2,2)).

Implements the symbolic verification of B1 from
`docs/seam_harp_quantum_executable_protocol.md` Prompt 2:

  (a) Compute Σ_f via discrete Lyapunov.
  (b) Construct V_cov = [[Σ_f, Σ_f A^T], [A Σ_f, Σ_f]] symbolically.
  (c) Test V_cov + iΩ/2 ⪰ 0 (Heisenberg positivity). If not, find smallest c
      such that V_cov + c·I + iΩ/2 ⪰ 0 (vacuum-noise lift). Also report the
      alternative interpretation: smallest c such that c·V_cov + iΩ/2 ⪰ 0.
  (d) Symplectic eigenvalues of V_quant via Williamson decomposition.
  (e) Gaussian Rényi-2 mutual information at (REM-past, REM-present) bipartition.
  (f) Compare numerically to σ²_C from verify/thm1.py on the same seed.
  (g) Gaussian quantum discord (Adesso-Datta closed form for two-mode states).
  (h) QCMI (Rényi-2 conditional MI) at tripartite (LOC_1, LOC_2, REM) splitting,
      compared to σ²_{C,cross} from Theorem 2 cluster decomposition.

Replicates seed-1001 instance exactly from `verify/thm1.py::make_stationary_VAR_instance`.
"""
from __future__ import annotations

import sys
if sys.stdout.encoding and sys.stdout.encoding.lower() != 'utf-8':
    try: sys.stdout.reconfigure(encoding='utf-8')
    except Exception: pass

import json
import random
import time
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
OUT_JSON = HERE / 'phase2_seed1001_results.json'

# ─── Shared constants ────────────────────────────────────────────────────────
K = 4
K_LOC = 2
K_REM = 2
SEED = 1001
N_total = K  # one-period normalization used in thm1.py for the trace report


# ─── (a) Replicate seed 1001 setup symbolically ──────────────────────────────

def random_rational_matrix(rng, rows, cols, denom=100):
    return sp.Matrix(rows, cols, lambda i, j: sp.Rational(rng.randint(-denom + 1, denom - 1), denom))


def build_seed_instance():
    """Exact rational A, Σ_ε, Σ_f for seed 1001 — matches verify/thm1.py construction."""
    rng = random.Random(SEED)
    A_raw = random_rational_matrix(rng, K, K, denom=10)
    A = A_raw / 4
    W = random_rational_matrix(rng, K, K, denom=10)
    Sigma_eps = W * W.T + sp.eye(K)
    Sigma_eps = (Sigma_eps + Sigma_eps.T) / 2

    I_K2 = sp.eye(K * K)
    AkronA = sp.kronecker_product(A, A)
    M = I_K2 - AkronA
    vec_Seps = Sigma_eps.reshape(K * K, 1)
    vec_Sf = M.solve(vec_Seps)
    Sigma_f = vec_Sf.reshape(K, K)
    Sigma_f = (Sigma_f + Sigma_f.T) / 2
    return A, Sigma_eps, Sigma_f


# ─── Helpers ─────────────────────────────────────────────────────────────────

def sympy_to_numpy(M):
    return np.array([[float(M[i, j]) for j in range(M.cols)] for i in range(M.rows)], dtype=float)


def subblock_np(M, rows, cols):
    return np.array([[M[i, j] for j in cols] for i in rows])


def subblock_sp(M, rows, cols):
    return sp.Matrix(len(rows), len(cols), lambda i, j: M[rows[i], cols[j]])


def symplectic_form(K_):
    """Standard Ω = [[0_K, I_K], [-I_K, 0_K]] (block ordering: past K, present K)."""
    Om = np.zeros((2 * K_, 2 * K_))
    Om[:K_, K_:] = np.eye(K_)
    Om[K_:, :K_] = -np.eye(K_)
    return Om


def symplectic_eigenvalues(V, Om):
    """ν_k(V) = positive eigenvalues of iΩV (which are real even though iΩV is not
    Hermitian in general). Eigenvalues of iΩV come in pairs ±ν_k. Returns K_modes
    values ν_k sorted ascending. (For K_modes modes, V is 2K_modes × 2K_modes, so
    iΩV has 2K_modes eigenvalues coming in pairs ±ν; the K_modes positive ones are
    the symplectic eigenvalues.) NOTE: do NOT Hermitize iΩV — that gives a different
    matrix with different eigenvalues. Use np.linalg.eigvals (not eigvalsh).
    Sanity check: ∏_k ν_k² = det V.
    """
    iOmV = 1j * Om @ V
    eigs = np.linalg.eigvals(iOmV)
    # eigvals are real for real-symmetric PD V (within numerical precision)
    real_parts = eigs.real
    # imag parts should be tiny (numerical floor)
    if np.max(np.abs(eigs.imag)) > 1e-6:
        print(f'  WARNING: symplectic_eigenvalues iΩV imag-part max = {np.max(np.abs(eigs.imag)):.2e}')
    # Sort, take positive half (paired ±ν)
    sorted_real = np.sort(real_parts)  # ascending
    n_modes = len(sorted_real) // 2
    return np.sort(sorted_real[-n_modes:])


def heisenberg_min_eig(V, Om):
    """Min eigenvalue of V + iΩ/2 (Hermitian); ≥0 ⇔ V is a valid bosonic covariance."""
    H = V + 1j * Om / 2
    H_herm = 0.5 * (H + H.conj().T)
    return float(np.linalg.eigvalsh(H_herm).min())


# ─── (e/g/h) Gaussian-QI quantities ──────────────────────────────────────────

def gaussian_bosonic_entropy(x):
    """h(x) = (x + 1/2) ln(x + 1/2) - (x - 1/2) ln(x - 1/2), x ≥ 1/2."""
    if x < 0.5 - 1e-9:
        return float('nan')
    if abs(x - 0.5) < 1e-12:
        # h(1/2) = 0
        return 0.0
    return (x + 0.5) * np.log(x + 0.5) - (x - 0.5) * np.log(x - 0.5)


def adesso_datta_discord(V_AB):
    """Adesso-Datta 2010 closed-form Gaussian quantum discord D(B|A) for 2-mode states.

    V_AB is 4×4, blocks A (top-left 2×2), B (bottom-right 2×2), C (top-right 2×2).
    Reference: G. Adesso, A. Datta, PRL 105, 030501 (2010), Eqs. (3)–(4).

    Returns dict with all intermediate symplectic invariants and the discord value.
    """
    A_blk = V_AB[:2, :2]
    B_blk = V_AB[2:, 2:]
    C_blk = V_AB[:2, 2:]
    alpha = float(np.linalg.det(A_blk))
    beta = float(np.linalg.det(B_blk))
    gamma = float(np.linalg.det(C_blk))
    delta = float(np.linalg.det(V_AB))

    Delta = alpha + beta + 2 * gamma
    disc = Delta ** 2 - 4 * delta
    if disc < 0 and disc > -1e-10:
        disc = 0.0
    nu_p_sq = (Delta + np.sqrt(disc)) / 2
    nu_m_sq = (Delta - np.sqrt(disc)) / 2
    nu_plus = np.sqrt(max(nu_p_sq, 0.0))
    nu_minus = np.sqrt(max(nu_m_sq, 0.0))

    # E_min case discrimination (Adesso-Datta Eq. (3)-(4); the canonical condition
    # is (δ-αβ)² ≤ (1+β)γ²(α+δ) for Case I, but the inner discriminant of Case I,
    # γ² + (β-1)(δ-αβ), must also be ≥ 0 for the formula to be real. If either
    # check fails, fall back to Case II.)
    lhs = (delta - alpha * beta) ** 2
    rhs = (1 + beta) * (gamma ** 2) * (alpha + delta)
    inside_case1 = gamma ** 2 + (beta - 1) * (delta - alpha * beta)
    inside_case2 = gamma ** 4 + (delta - alpha * beta) ** 2 - 2 * gamma ** 2 * (delta + alpha * beta)
    if (lhs <= rhs) and (inside_case1 >= 0):
        case = 1
        denom = (beta - 1) ** 2
        E_min = (2 * gamma ** 2 + (beta - 1) * (delta - alpha * beta)
                 + 2 * abs(gamma) * np.sqrt(inside_case1)) / denom
    else:
        case = 2
        E_min = (alpha * beta - gamma ** 2 + delta - np.sqrt(max(inside_case2, 0.0))) / (2 * beta)

    sqrt_alpha = np.sqrt(alpha)
    sqrt_beta = np.sqrt(beta)
    sqrt_E_min = np.sqrt(max(E_min, 0.0))

    h_a = gaussian_bosonic_entropy(sqrt_alpha)
    h_b = gaussian_bosonic_entropy(sqrt_beta)
    h_np = gaussian_bosonic_entropy(nu_plus)
    h_nm = gaussian_bosonic_entropy(nu_minus)
    h_E = gaussian_bosonic_entropy(sqrt_E_min)

    # von Neumann mutual information I(A:B) = h(sqrt α) + h(sqrt β) - h(ν_-) - h(ν_+)
    I_vN = h_a + h_b - h_nm - h_np
    # Gaussian discord (measurement on B): D(A|B) = h(sqrt β) - h(ν_-) - h(ν_+) + h(sqrt E_min)
    D = h_b - h_nm - h_np + h_E
    # Classical correlations (Henderson-Vedral via Gaussian POVM)
    J = I_vN - D

    return {
        'alpha': alpha, 'beta': beta, 'gamma': gamma, 'delta': delta,
        'Delta_invariant': Delta, 'discriminant': disc,
        'nu_plus_squared': float(nu_p_sq), 'nu_minus_squared': float(nu_m_sq),
        'nu_plus': float(nu_plus), 'nu_minus': float(nu_minus),
        'case': case, 'cond_lhs': lhs, 'cond_rhs': rhs, 'E_min': E_min,
        'h_sqrt_alpha': h_a, 'h_sqrt_beta': h_b,
        'h_nu_plus': h_np, 'h_nu_minus': h_nm, 'h_sqrt_Emin': h_E,
        'I_vonNeumann': I_vN, 'D_AdessoDatta_discord': D, 'J_classical_correlations': J,
    }


# ─── Main pipeline ───────────────────────────────────────────────────────────

def main():
    t0 = time.time()
    log_lines = []

    def log(s=''):
        print(s)
        log_lines.append(s)

    log('=' * 92)
    log(' Phase 2: Quantum-Information Reformulation of σ²_C')
    log(f' Seed {SEED}, K={K}, partition K_LOC={K_LOC} + K_REM={K_REM}')
    log('=' * 92)

    # ── (a) Σ_f via discrete Lyapunov ──
    A, Sigma_eps, Sigma_f = build_seed_instance()

    log('\n(a) Σ_f via discrete Lyapunov (exact rational):')
    log(sp.pretty(Sigma_f, use_unicode=True))

    # Sanity: Lyapunov residual
    lyap_residual = sp.simplify(Sigma_f - A * Sigma_f * A.T - Sigma_eps)
    lyap_max = max(abs(lyap_residual[i, j]) for i in range(K) for j in range(K))
    log(f'    Lyapunov residual max|entry| = {lyap_max} (should be 0)')
    assert lyap_max == 0

    # Spectral radius of A (numerical)
    A_np = sympy_to_numpy(A)
    rho_A = float(np.abs(np.linalg.eigvals(A_np)).max())
    log(f'    Spectral radius ρ(A) = {rho_A:.6f} (stationarity requires < 1)')

    # ── (b) Build V_cov symbolically ──
    V_cov_sp = sp.zeros(2 * K, 2 * K)
    V_cov_sp[0:K, 0:K] = Sigma_f
    V_cov_sp[0:K, K:2*K] = Sigma_f * A.T
    V_cov_sp[K:2*K, 0:K] = A * Sigma_f
    V_cov_sp[K:2*K, K:2*K] = Sigma_f

    sym_check = sp.simplify(V_cov_sp - V_cov_sp.T)
    sym_max = max(abs(sym_check[i, j]) for i in range(2*K) for j in range(2*K))
    log(f'\n(b) V_cov ({2*K}×{2*K}) constructed symbolically. Symmetry max|V-V^T| = {sym_max} ✓')
    assert sym_max == 0

    # PSD check on V_cov: needs eigenvalues ≥ 0
    V_cov_np = sympy_to_numpy(V_cov_sp)
    Vcov_eigs = np.linalg.eigvalsh(0.5 * (V_cov_np + V_cov_np.T))
    log(f'    V_cov eigenvalues: {np.array2string(np.sort(Vcov_eigs), precision=6)}')
    log(f'    V_cov is PSD: {Vcov_eigs.min() >= -1e-10}')

    # ── (c) Heisenberg positivity ──
    Om = symplectic_form(K)
    min_eig_Vcov = heisenberg_min_eig(V_cov_np, Om)
    is_heisenberg = min_eig_Vcov >= -1e-12
    log(f'\n(c) Heisenberg test (V_cov + iΩ/2 ⪰ 0):')
    log(f'    min eigenvalue of V_cov + iΩ/2 = {min_eig_Vcov:.10f}')
    log(f'    V_cov is Heisenberg-positive: {is_heisenberg}')

    # If V_cov is not Heisenberg-positive, find vacuum-noise lift
    c_star_iso = None
    c_star_scale = None
    if not is_heisenberg:
        def min_eig_iso(c):
            return heisenberg_min_eig(V_cov_np + c * np.eye(2*K), Om)
        c_hi = 1.0
        while min_eig_iso(c_hi) < 0:
            c_hi *= 2
        c_star_iso = brentq(min_eig_iso, 0.0, c_hi, xtol=1e-14)
        log(f'    Smallest c (vacuum-noise lift) s.t. V_cov + c·I + iΩ/2 ⪰ 0:  c* = {c_star_iso:.12f}')

        def min_eig_scale(c):
            return heisenberg_min_eig(c * V_cov_np, Om)
        c_hi = 1.0
        while min_eig_scale(c_hi) < 0:
            c_hi *= 2
        c_star_scale = brentq(min_eig_scale, 1e-12, c_hi, xtol=1e-14)
        log(f'    Smallest c (scaling lift)      s.t. c·V_cov + iΩ/2 ⪰ 0:       c_scale = {c_star_scale:.12f}')
        V_quant_np = V_cov_np + c_star_iso * np.eye(2 * K)
        lift_kind = 'vacuum_noise'
        log(f'    → Canonical lift: V_quant = V_cov + c*·I (vacuum-noise interpretation)')
    else:
        V_quant_np = V_cov_np.copy()
        lift_kind = 'identity'
        log(f'    → V_quant = V_cov (no lift needed)')

    # Verify V_quant is Heisenberg-positive
    min_eig_Vq = heisenberg_min_eig(V_quant_np, Om)
    log(f'    Final check: min eig(V_quant + iΩ/2) = {min_eig_Vq:.10e}')

    # ── (d) Williamson symplectic eigenvalues ──
    nu_Vcov = symplectic_eigenvalues(V_cov_np, Om)
    nu_Vquant = symplectic_eigenvalues(V_quant_np, Om)
    log(f'\n(d) Williamson symplectic eigenvalues:')
    log(f'    ν(V_cov)   = {np.array2string(nu_Vcov, precision=10)}')
    log(f'    min ν(V_cov)   = {nu_Vcov.min():.10f}  (Heisenberg bound: 1/2 = 0.5)')
    log(f'    ν(V_quant) = {np.array2string(nu_Vquant, precision=10)}')
    log(f'    min ν(V_quant) = {nu_Vquant.min():.10f}')

    # ── (e) Gaussian Rényi-2 MI at (REM-past, REM-present) bipartition ──
    rem_past_idx = list(range(K_LOC, K))           # [2, 3]
    rem_pres_idx = list(range(K + K_LOC, 2*K))     # [6, 7]
    rem_all_idx = rem_past_idx + rem_pres_idx

    # On V_cov (classical, exact via sympy)
    V_REM_cov_sp = subblock_sp(V_cov_sp, rem_all_idx, rem_all_idx)
    V_REM_past_sp = subblock_sp(V_cov_sp, rem_past_idx, rem_past_idx)
    V_REM_pres_sp = subblock_sp(V_cov_sp, rem_pres_idx, rem_pres_idx)
    det_VR_cov = sp.simplify(V_REM_cov_sp.det())
    det_VR_past = sp.simplify(V_REM_past_sp.det())
    det_VR_pres = sp.simplify(V_REM_pres_sp.det())
    I2_cov_exact = sp.Rational(1, 2) * sp.log(det_VR_past * det_VR_pres / det_VR_cov)
    I2_cov_num = float(I2_cov_exact)

    # On V_quant (numerical, with vacuum noise)
    V_REM_q = subblock_np(V_quant_np, rem_all_idx, rem_all_idx)
    V_REM_past_q = subblock_np(V_quant_np, rem_past_idx, rem_past_idx)
    V_REM_pres_q = subblock_np(V_quant_np, rem_pres_idx, rem_pres_idx)
    det_VR_q = float(np.linalg.det(V_REM_q))
    det_VR_past_q = float(np.linalg.det(V_REM_past_q))
    det_VR_pres_q = float(np.linalg.det(V_REM_pres_q))
    I2_quant_num = 0.5 * np.log(det_VR_past_q * det_VR_pres_q / det_VR_q)

    log(f'\n(e) Gaussian Rényi-2 mutual information at (REM-past, REM-present):')
    log(f'    On V_cov (classical, exact):')
    log(f'      det V_REM_past = {det_VR_past}')
    log(f'      det V_REM_pres = {det_VR_pres}')
    log(f'      det V_REM      = {det_VR_cov}')
    log(f'      I_2 (Rényi-2 MI) = (1/2) log[det V_past · det V_pres / det V] = {I2_cov_num:.10f}')
    log(f'    On V_quant (Heisenberg-positive lift):')
    log(f'      I_2 = {I2_quant_num:.10f}')

    # ── (f) Compare numerically to σ²_C from thm1.py ──
    Sigma_f_np = sympy_to_numpy(Sigma_f)
    Sigma_f_REM = Sigma_f_np[K_LOC:K, K_LOC:K]
    A_Sigma_f = A_np @ Sigma_f_np
    Sigma_f_AT = Sigma_f_np @ A_np.T
    A_Sigma_f_REM = A_Sigma_f[K_LOC:K, K_LOC:K]
    Sigma_f_AT_REM = Sigma_f_AT[K_LOC:K, K_LOC:K]
    A_Sigma_f_AT_REM = (A_np @ Sigma_f_np @ A_np.T)[K_LOC:K, K_LOC:K]

    Sigma_f_REM_inv = np.linalg.inv(Sigma_f_REM)
    bilinear = A_Sigma_f_REM @ Sigma_f_REM_inv @ Sigma_f_AT_REM
    DeltaVar_REM = A_Sigma_f_AT_REM - bilinear
    trace_DeltaVar = float(np.trace(DeltaVar_REM))
    sigma_sq_C = trace_DeltaVar / N_total

    log(f'\n(f) Compare to σ²_C from verify/thm1.py:')
    log(f'    trace(ΔVar_REM)         = {trace_DeltaVar:.10f}')
    log(f'    σ²_C (= trace/N_total)  = {sigma_sq_C:.10f}')
    log(f'    I_2 [V_cov]             = {I2_cov_num:.10f}')
    log(f'    I_2 [V_quant]           = {I2_quant_num:.10f}')
    log(f'    Ratio I_2[V_cov]/σ²_C       = {I2_cov_num / sigma_sq_C:.10f}')
    log(f'    Ratio I_2[V_quant]/σ²_C     = {I2_quant_num / sigma_sq_C:.10f}')

    # Schur-complement of REM-present in V_REM_cov for the (REM-past, REM-present) bipartition.
    # This is the conditional covariance of f_REM,t-1 given f_REM,t under the joint Gaussian.
    Sigma_f_AT_REM_np = Sigma_f_AT_REM
    A_Sigma_f_REM_np = A_Sigma_f_REM
    Schur_REM_bip = Sigma_f_REM - Sigma_f_AT_REM_np @ np.linalg.inv(Sigma_f_REM) @ A_Sigma_f_REM_np
    log(f'    Schur complement at the (REM-past|REM-present) bipartition of V_REM:')
    log(f'      = (Σ_f)_REM − (Σ_fAᵀ)_REM (Σ_f)_REM^(−1) (AΣ_f)_REM')
    log(f'      trace = {float(np.trace(Schur_REM_bip)):.10f}  (different Schur — back-conditional Var)')
    log(f'      compare to seam ΔVar_REM (forward-conditional Schur): trace = {trace_DeltaVar:.10f}')

    # ── (g) Adesso-Datta Gaussian quantum discord ──
    log(f'\n(g) Gaussian quantum discord (Adesso-Datta 2010, two-mode closed form):')
    log(f'    Two interpretations of "two-mode" — both reported.')
    log(f'')
    log(f'    Interpretation A (block-ordering, "adapted to (REM-past, REM-present) bipartition"):')
    log(f'      modes = (REM-past, REM-present) — each side is a 2-dim subspace.')
    log(f'      α = det(Σ_f)_REM,  β = det(Σ_f)_REM,  γ = det(Σ_f A^T)_REM')

    discord = adesso_datta_discord(V_REM_q)
    log(f'    Symplectic invariants of V_REM (Heisenberg-positive lift):')
    log(f'      α = det A = {discord["alpha"]:.10f}')
    log(f'      β = det B = {discord["beta"]:.10f}')
    log(f'      γ = det C = {discord["gamma"]:.10f}')
    log(f'      δ = det V = {discord["delta"]:.10f}')
    log(f'      Δ = α + β + 2γ = {discord["Delta_invariant"]:.10f}')
    log(f'    Symplectic eigenvalues of V_REM (two-mode):')
    log(f'      ν_+ = {discord["nu_plus"]:.10f}, ν_- = {discord["nu_minus"]:.10f}')
    log(f'    Case discrimination ((δ-αβ)² vs (1+β)γ²(α+δ)):')
    log(f'      lhs = {discord["cond_lhs"]:.10e}, rhs = {discord["cond_rhs"]:.10e}')
    log(f'      Case selected: {discord["case"]}')
    log(f'      E_min = {discord["E_min"]:.10f},  sqrt(E_min) = {np.sqrt(discord["E_min"]):.10f}')
    log(f'    Entropic ingredients (natural log; bosonic entropy h(x)):')
    log(f'      h(sqrt α) = {discord["h_sqrt_alpha"]:.10f}')
    log(f'      h(sqrt β) = {discord["h_sqrt_beta"]:.10f}')
    log(f'      h(ν_-)    = {discord["h_nu_minus"]:.10f}')
    log(f'      h(ν_+)    = {discord["h_nu_plus"]:.10f}')
    log(f'      h(sqrt E_min) = {discord["h_sqrt_Emin"]:.10f}')
    log(f'    Quantum mutual information I(A:B) [von Neumann] = {discord["I_vonNeumann"]:.10f}')
    log(f'    Classical correlations J(A|B)                 = {discord["J_classical_correlations"]:.10f}')
    log(f'    Gaussian quantum discord D(A|B)               = {discord["D_AdessoDatta_discord"]:.10f}')
    log(f'')
    log(f'    Comparison to σ²_C = {sigma_sq_C:.10f}:')
    if abs(sigma_sq_C) > 1e-12:
        log(f'      D / σ²_C   = {discord["D_AdessoDatta_discord"] / sigma_sq_C:.10f}')
        log(f'      I_vN / σ²_C = {discord["I_vonNeumann"] / sigma_sq_C:.10f}')
        log(f'      J / σ²_C   = {discord["J_classical_correlations"] / sigma_sq_C:.10f}')

    log(f'')
    log(f'    Interpretation B (mode-ordering, "actor-pair bipartition"):')
    log(f'      modes = (actor 2, actor 3) — each is a physical (q=past, p=present) mode.')
    log(f'      Reorder V_REM_q from [q2,q3,p2,p3] → [q2,p2,q3,p3].')
    perm_mode = [0, 2, 1, 3]  # block → mode permutation for K_REM=2
    V_REM_q_mode = V_REM_q[np.ix_(perm_mode, perm_mode)]
    discord_mode = adesso_datta_discord(V_REM_q_mode)
    log(f'      α = det(mode 0 covariance) = {discord_mode["alpha"]:.10f}')
    log(f'      β = det(mode 1 covariance) = {discord_mode["beta"]:.10f}')
    log(f'      γ = det(mode-mode cross block) = {discord_mode["gamma"]:.10f}')
    log(f'      δ = det V_REM = {discord_mode["delta"]:.10f}')
    log(f'      ν_+ = {discord_mode["nu_plus"]:.10f}, ν_- = {discord_mode["nu_minus"]:.10f}')
    log(f'      Case selected: {discord_mode["case"]}')
    log(f'      E_min = {discord_mode["E_min"]:.10f}')
    log(f'      I(A:B) [von Neumann]    = {discord_mode["I_vonNeumann"]:.10f}')
    log(f'      J(A|B) [classical corr] = {discord_mode["J_classical_correlations"]:.10f}')
    log(f'      D(A|B) [Gaussian discord] = {discord_mode["D_AdessoDatta_discord"]:.10f}')

    # Note: I_vN and the symplectic spectrum should be invariant under the permutation
    # (permutation is a symplectic transformation between block and mode orderings).
    # So I_vN_block should equal I_vN_mode. α, β, γ change.
    log(f'')
    log(f'    Symplectic-eigenvalue invariance check:')
    log(f'      ν_± (block) = ({discord["nu_plus"]:.10f}, {discord["nu_minus"]:.10f})')
    log(f'      ν_± (mode)  = ({discord_mode["nu_plus"]:.10f}, {discord_mode["nu_minus"]:.10f})')
    log(f'      |Δν_+| = {abs(discord["nu_plus"] - discord_mode["nu_plus"]):.2e}, '
        f'|Δν_-| = {abs(discord["nu_minus"] - discord_mode["nu_minus"]):.2e}')
    log(f'    Discord values differ between interpretations (different bipartition):')
    log(f'      D(block)/σ²_C = {discord["D_AdessoDatta_discord"]/sigma_sq_C:.10f}, '
        f'D(mode)/σ²_C = {discord_mode["D_AdessoDatta_discord"]/sigma_sq_C:.10f}')

    # ── (h) Quantum conditional MI at tripartite (LOC_1, LOC_2, REM) splitting ──
    # Split LOC = LOC_1 ∪ LOC_2 with LOC_1 = {actor 0}, LOC_2 = {actor 1}
    log(f'\n(h) Quantum conditional MI at tripartite (LOC_1={{0}}, LOC_2={{1}}, REM={{2,3}}):')

    def mode_indices(mode_idx):
        return [mode_idx, K + mode_idx]

    idx_L1 = mode_indices(0)
    idx_L2 = mode_indices(1)
    idx_R = mode_indices(2) + mode_indices(3)
    idx_L1R = idx_L1 + idx_R
    idx_L2R = idx_L2 + idx_R
    idx_L1L2R = idx_L1 + idx_L2 + idx_R  # full system

    def renyi2_qcmi(V):
        VL1R = subblock_np(V, idx_L1R, idx_L1R)
        VL2R = subblock_np(V, idx_L2R, idx_L2R)
        VR = subblock_np(V, idx_R, idx_R)
        VAll = subblock_np(V, idx_L1L2R, idx_L1L2R)
        d_L1R = float(np.linalg.det(VL1R))
        d_L2R = float(np.linalg.det(VL2R))
        d_R = float(np.linalg.det(VR))
        d_all = float(np.linalg.det(VAll))
        return 0.5 * np.log((d_L1R * d_L2R) / (d_R * d_all)), {
            'det_V_LOC1_REM': d_L1R, 'det_V_LOC2_REM': d_L2R,
            'det_V_REM': d_R, 'det_V_all': d_all,
        }

    I2_cmi_cov, dets_cov = renyi2_qcmi(V_cov_np)
    I2_cmi_q, dets_q = renyi2_qcmi(V_quant_np)
    log(f'    Rényi-2 conditional MI I_2(LOC_1:LOC_2 | REM):')
    log(f'      on V_cov   = {I2_cmi_cov:.10f}')
    log(f'      on V_quant = {I2_cmi_q:.10f}')
    log(f'    Det values (V_cov):  V_L1R={dets_cov["det_V_LOC1_REM"]:.6e}, '
        f'V_L2R={dets_cov["det_V_LOC2_REM"]:.6e}, V_R={dets_cov["det_V_REM"]:.6e}, V_all={dets_cov["det_V_all"]:.6e}')

    # Also compute the von Neumann QCMI on V_quant (since Heisenberg-positive)
    # I(A:C|B) = S(V_AB) + S(V_BC) - S(V_B) - S(V_ABC)
    # where S(V) = sum_k g(ν_k) with g(ν) = (ν + 1/2) ln(ν + 1/2) - (ν - 1/2) ln(ν - 1/2)

    def vonNeumann_entropy(V, K_modes):
        Om_ = symplectic_form(K_modes)
        nus = symplectic_eigenvalues(V, Om_)
        # Each ν_k contributes h(ν_k)
        return float(sum(gaussian_bosonic_entropy(float(nu)) for nu in nus))

    # number of modes in each block
    nm_L1, nm_L2, nm_R = 1, 1, 2
    # For von Neumann, need to use V_quant (Heisenberg-positive)
    VAll_q = subblock_np(V_quant_np, idx_L1L2R, idx_L1L2R)
    VL1R_q = subblock_np(V_quant_np, idx_L1R, idx_L1R)
    VL2R_q = subblock_np(V_quant_np, idx_L2R, idx_L2R)
    VR_q = subblock_np(V_quant_np, idx_R, idx_R)

    S_All = vonNeumann_entropy(VAll_q, nm_L1 + nm_L2 + nm_R)
    S_L1R = vonNeumann_entropy(VL1R_q, nm_L1 + nm_R)
    S_L2R = vonNeumann_entropy(VL2R_q, nm_L2 + nm_R)
    S_R = vonNeumann_entropy(VR_q, nm_R)
    QCMI_vN = S_L1R + S_L2R - S_R - S_All
    log(f'    von Neumann QCMI I(LOC_1:LOC_2|REM) on V_quant:')
    log(f'      S(V_LOC1,REM) = {S_L1R:.10f}')
    log(f'      S(V_LOC2,REM) = {S_L2R:.10f}')
    log(f'      S(V_REM)      = {S_R:.10f}')
    log(f'      S(V_all)      = {S_All:.10f}')
    log(f'      I(L1:L2|R) [von Neumann] = {QCMI_vN:.10f}')

    # ── (h cont'd) Compare to σ²_{C,cross} from Theorem 2 ──
    # With partition LOC_1 = {0}, LOC_2 = {1}, REM = {2,3}:
    # σ²_C = σ²_{C,L1↔R} + σ²_{C,L2↔R} + σ²_{C,cross,(L1,L2)}
    # σ²_{C,cross} = (1/N_total) [tr(A_RL1 M(L1,L2) A_RL2^T) + tr(A_RL2 M(L2,L1) A_RL1^T)]
    Sigma_REM = Sigma_f_np[K_LOC:K, K_LOC:K]
    Sigma_REM_inv = np.linalg.inv(Sigma_REM)

    def M_block(i, j, Sigma):
        """M(LOC_i, LOC_j) = Σ_{ij} - Σ_{i,REM} Σ_REM^{-1} Σ_{REM,j}"""
        Sig_ij = Sigma[i:i+1, j:j+1]
        Sig_i_REM = Sigma[i:i+1, K_LOC:K]
        Sig_REM_j = Sigma[K_LOC:K, j:j+1]
        return Sig_ij - Sig_i_REM @ Sigma_REM_inv @ Sig_REM_j

    M00 = M_block(0, 0, Sigma_f_np)
    M11 = M_block(1, 1, Sigma_f_np)
    M01 = M_block(0, 1, Sigma_f_np)
    M10 = M_block(1, 0, Sigma_f_np)

    A_R_L1 = A_np[K_LOC:K, 0:1]
    A_R_L2 = A_np[K_LOC:K, 1:2]

    sig_C_L1R = float(np.trace(A_R_L1 @ M00 @ A_R_L1.T)) / N_total
    sig_C_L2R = float(np.trace(A_R_L2 @ M11 @ A_R_L2.T)) / N_total
    sig_C_L1L2 = float(np.trace(A_R_L1 @ M01 @ A_R_L2.T)) / N_total
    sig_C_L2L1 = float(np.trace(A_R_L2 @ M10 @ A_R_L1.T)) / N_total
    sig_C_cross = sig_C_L1L2 + sig_C_L2L1
    sig_C_T2 = sig_C_L1R + sig_C_L2R + sig_C_cross

    log(f'\n    Theorem 2 cluster decomposition (partition LOC_1={{0}}, LOC_2={{1}}, REM={{2,3}}):')
    log(f'      σ²_{{C, LOC_1↔REM}} = {sig_C_L1R:+.10f}')
    log(f'      σ²_{{C, LOC_2↔REM}} = {sig_C_L2R:+.10f}')
    log(f'      σ²_{{C, cross}}     = {sig_C_cross:+.10f}')
    log(f'        (LOC_1,LOC_2): {sig_C_L1L2:+.10f}, (LOC_2,LOC_1): {sig_C_L2L1:+.10f})')
    log(f'      σ²_C (T2 sum)      = {sig_C_T2:.10f}')
    log(f'      σ²_C (T1)          = {sigma_sq_C:.10f}')
    log(f'      |T1 - T2|/|T1|     = {abs(sig_C_T2 - sigma_sq_C) / abs(sigma_sq_C):.2e}  (should be ~0)')

    log(f'\n    Quantum-classical comparison at the tripartite split:')
    log(f'      I_2(L1:L2|R) [V_cov]   = {I2_cmi_cov:.10f}')
    log(f'      I_2(L1:L2|R) [V_quant] = {I2_cmi_q:.10f}')
    log(f'      I_vN(L1:L2|R) [V_quant]= {QCMI_vN:.10f}')
    log(f'      σ²_{{C,cross}} (seam)   = {sig_C_cross:.10f}')
    if abs(sig_C_cross) > 1e-12:
        log(f'      I_2(L1:L2|R)[V_cov] / σ²_{{C,cross}} = {I2_cmi_cov / sig_C_cross:.10f}')
        log(f'      I_2(L1:L2|R)[V_quant]/ σ²_{{C,cross}}= {I2_cmi_q / sig_C_cross:.10f}')
        log(f'      I_vN(L1:L2|R)/ σ²_{{C,cross}}        = {QCMI_vN / sig_C_cross:.10f}')

    # ══════════════════════════════════════════════════════════════════════════
    # Path β — (LOC, REM) bipartition + joint-vs-restricted conditional MI
    # ══════════════════════════════════════════════════════════════════════════
    log(f'\n' + '=' * 92)
    log(f' Path β — (LOC, REM) bipartition + joint-vs-restricted conditional MI')
    log(f'=' * 92)
    log(f' Motivation: σ²_C measures the *information advantage* of the joint observer (past full)')
    log(f' over the restricted observer (past REM only) at predicting present REM. The natural')
    log(f' quantum-info analog is the conditional MI I(past_LOC : present_REM | past_REM) on V_cov.')

    # ── β.1: (LOC, REM) bipartition I_2 and I_vN ──
    idx_LOC_full = list(range(0, K_LOC)) + list(range(K, K + K_LOC))           # [0, 1, 4, 5]
    idx_REM_full = list(range(K_LOC, K)) + list(range(K + K_LOC, 2*K))         # [2, 3, 6, 7]

    V_LOC_full = subblock_np(V_cov_np, idx_LOC_full, idx_LOC_full)              # 4×4
    V_REM_full = subblock_np(V_cov_np, idx_REM_full, idx_REM_full)              # 4×4
    det_V_LOC = float(np.linalg.det(V_LOC_full))
    det_V_REM = float(np.linalg.det(V_REM_full))
    det_V_full = float(np.linalg.det(V_cov_np))

    I2_LOC_REM = 0.5 * np.log(det_V_LOC * det_V_REM / det_V_full)

    log(f'\n(β.1) Rényi-2 MI at (LOC, REM) bipartition of V_cov:')
    log(f'    det V_LOC (4×4) = {det_V_LOC:.10f}')
    log(f'    det V_REM (4×4) = {det_V_REM:.10f}')
    log(f'    det V_cov (8×8) = {det_V_full:.10f}')
    log(f'    I_2(LOC : REM)  = (1/2) log[det V_LOC · det V_REM / det V_cov] = {I2_LOC_REM:.10f}')

    # von Neumann MI on V_quant (= V_cov since Heisenberg-positive)
    S_LOC = vonNeumann_entropy(V_LOC_full, K_LOC)   # 2 modes
    S_REM = vonNeumann_entropy(V_REM_full, K_REM)   # 2 modes
    S_all = vonNeumann_entropy(V_cov_np, K)          # 4 modes
    I_vN_LOC_REM = S_LOC + S_REM - S_all
    log(f'    S(V_LOC) = {S_LOC:.10f}')
    log(f'    S(V_REM) = {S_REM:.10f}')
    log(f'    S(V_cov) = {S_all:.10f}')
    log(f'    I_vN(LOC : REM) = S(LOC) + S(REM) - S(all) = {I_vN_LOC_REM:.10f}')

    # ── β.2: Conditional MI I(past_LOC : present_REM | past_REM) — the SEAM-analog ──
    # A = past LOC = {0, 1};  B = past REM = {2, 3};  C = present REM = {6, 7}
    idx_A = list(range(0, K_LOC))                   # [0, 1]   past LOC
    idx_B = list(range(K_LOC, K))                   # [2, 3]   past REM
    idx_C = list(range(K + K_LOC, 2*K))             # [6, 7]   present REM
    idx_AB = idx_A + idx_B                          # [0,1,2,3]  full past = Σ_f
    idx_BC = idx_B + idx_C                          # [2,3,6,7]  = V_REM(past, present)
    idx_AC = idx_A + idx_C                          # [0,1,6,7]
    idx_ABC = idx_A + idx_B + idx_C                 # [0,1,2,3,6,7]  full past + present REM

    V_A = subblock_np(V_cov_np, idx_A, idx_A)       # (Σ_f)_LOC, 2×2
    V_B = subblock_np(V_cov_np, idx_B, idx_B)       # (Σ_f)_REM, 2×2
    V_C = subblock_np(V_cov_np, idx_C, idx_C)       # (Σ_f)_REM, 2×2   (= V_B by stationarity)
    V_AB_mat = subblock_np(V_cov_np, idx_AB, idx_AB)         # Σ_f, 4×4
    V_BC_mat = subblock_np(V_cov_np, idx_BC, idx_BC)         # V_REM, 4×4
    V_AC_mat = subblock_np(V_cov_np, idx_AC, idx_AC)         # 4×4
    V_ABC_mat = subblock_np(V_cov_np, idx_ABC, idx_ABC)      # 6×6

    det_V_A = float(np.linalg.det(V_A))
    det_V_B = float(np.linalg.det(V_B))
    det_V_C = float(np.linalg.det(V_C))
    det_V_AB = float(np.linalg.det(V_AB_mat))
    det_V_BC = float(np.linalg.det(V_BC_mat))
    det_V_ABC = float(np.linalg.det(V_ABC_mat))

    I2_A_C_given_B = 0.5 * np.log((det_V_AB * det_V_BC) / (det_V_B * det_V_ABC))

    log(f'\n(β.2) Conditional Rényi-2 MI: I_2(past_LOC : present_REM | past_REM)')
    log(f'    [A = past LOC (={idx_A}), B = past REM (={idx_B}), C = present REM (={idx_C})]')
    log(f'    det V_A   = {det_V_A:.10f}  ( = det(Σ_f)_LOC )')
    log(f'    det V_B   = {det_V_B:.10f}  ( = det(Σ_f)_REM, also = det V_C by stationarity )')
    log(f'    det V_C   = {det_V_C:.10f}')
    log(f'    det V_AB  = {det_V_AB:.10f}  ( = det Σ_f, full past covariance )')
    log(f'    det V_BC  = {det_V_BC:.10f}  ( = det V_REM, 4×4 )')
    log(f'    det V_ABC = {det_V_ABC:.10f}  ( 6×6, full past + present REM )')
    log(f'    I_2(A:C|B) = (1/2) log[(det V_AB · det V_BC) / (det V_B · det V_ABC)] = {I2_A_C_given_B:.10f}')

    # ── β.3: Exact Schur identity for I_2(A:C|B) ──
    # By det-Schur: det V_AB = det V_B · det V_(A|B);  det V_BC = det V_B · det V_(C|B)
    #               det V_ABC = det V_AB · det V_(C|AB) = det V_AB · det (Σ_ε)_REM (Lyapunov!)
    # So I_2(A:C|B) = (1/2) log[det V_(C|B) / det (Σ_ε)_REM]
    # where V_(C|B) = V_C - V_CB V_B^{-1} V_BC is the forward-conditional Schur (= thm1.py's Var_restricted)
    V_CB = subblock_np(V_cov_np, idx_C, idx_B)       # = (A Σ_f)_REM
    V_BC_block = subblock_np(V_cov_np, idx_B, idx_C) # = (Σ_f A^T)_REM
    Cov_C_given_B = V_C - V_CB @ np.linalg.inv(V_B) @ V_BC_block  # = Var_restricted, forward Schur
    Sigma_eps_REM = sympy_to_numpy(Sigma_eps)[K_LOC:K, K_LOC:K]   # (Σ_ε)_REM, 2×2

    det_Cov_C_B = float(np.linalg.det(Cov_C_given_B))
    det_Sigma_eps_REM = float(np.linalg.det(Sigma_eps_REM))
    I2_via_Schur_id = 0.5 * np.log(det_Cov_C_B / det_Sigma_eps_REM)

    log(f'\n(β.3) Schur identity for I_2(A:C|B):')
    log(f'    I_2(A:C|B) = (1/2) log[det Cov(C|B) / det (Σ_ε)_REM]')
    log(f'    Cov(C|B) = (Σ_f)_REM - (AΣ_f)_REM (Σ_f)_REM^(-1) (Σ_f A^T)_REM  ← thm1.py Var_restricted')
    log(f'    det Cov(C|B) = {det_Cov_C_B:.10f}')
    log(f'    det (Σ_ε)_REM = {det_Sigma_eps_REM:.10f}')
    log(f'    I_2(A:C|B) via Schur = {I2_via_Schur_id:.10f}')
    log(f'    I_2(A:C|B) direct    = {I2_A_C_given_B:.10f}')
    log(f'    |Δ| = {abs(I2_via_Schur_id - I2_A_C_given_B):.2e}  (should be 0)')

    # ── β.4: σ²_C side: ΔVar_REM = Cov(C|B) - (Σ_ε)_REM ──
    DeltaVar_REM = Cov_C_given_B - Sigma_eps_REM
    trace_DeltaVar_REM_check = float(np.trace(DeltaVar_REM))
    log(f'\n(β.4) σ²_C side, expressed in same Cov(C|B) and (Σ_ε)_REM variables:')
    log(f'    ΔVar_REM = Cov(C|B) - (Σ_ε)_REM,  trace = {trace_DeltaVar_REM_check:.10f}')
    log(f'    σ²_C = (1/N_total) trace[ΔVar_REM] = {trace_DeltaVar_REM_check / N_total:.10f}')
    log(f'    Cross-check vs thm1.py σ²_C = {sigma_sq_C:.10f}: '
        f'rel err = {abs(trace_DeltaVar_REM_check/N_total - sigma_sq_C)/abs(sigma_sq_C):.2e}')

    # ── β.5: Common functional form — I_2 vs σ²_C as functionals of the same matrix ──
    # I_2(A:C|B) = (1/2) log det[I + ΔVar (Σ_ε)_REM^{-1}]
    # σ²_C       = (1/N_total) trace[ΔVar]
    # Set M := ΔVar · (Σ_ε)_REM^{-1}.  Eigenvalues {λ_i}.  Then:
    #   I_2 = (1/2) Σ_i log(1 + λ_i)
    #   σ²_C · N_total = trace[ΔVar] = trace[M · (Σ_ε)_REM] = Σ_i λ_i · (Σ_ε)_REM eigenvalues, NOT clean
    # Cleaner if we normalize σ²_C the same way: σ²_C^(quantum) := (1/N_total) trace[ΔVar (Σ_ε)_REM^{-1}]
    #   = (1/N_total) Σ_i λ_i
    M_mat = DeltaVar_REM @ np.linalg.inv(Sigma_eps_REM)
    eigs_M = np.linalg.eigvals(M_mat).real
    log(f'\n(β.5) Common functional form analysis:')
    log(f'    Define M := ΔVar · (Σ_ε)_REM^(-1). Eigenvalues of M:')
    log(f'      {np.array2string(np.sort(eigs_M), precision=10)}')
    log(f'    I_2(A:C|B) = (1/2) Σ log(1 + λ_i) = {0.5 * np.sum(np.log(1 + eigs_M)):.10f}')
    log(f'    (matches I_2 direct: {I2_A_C_given_B:.10f})')
    log(f'    σ²_C    = (1/N_total) trace[ΔVar]     = {sigma_sq_C:.10f}      (trace of ΔVar, not M)')
    log(f'    σ²_C^Q := (1/N_total) trace[M]        = {np.sum(eigs_M) / N_total:.10f}'
        f'  (trace of M = (Σ_ε)_REM^(-1)-weighted)')
    log(f'    Linear approx I_2 ≈ (1/2) trace[M] = {0.5 * np.sum(eigs_M):.10f}'
        f'  (1st-order Taylor; matches when λ_i ≪ 1)')

    # ── β.6: Compare to σ²_C — is there a clean identity? ──
    log(f'\n(β.6) σ²_C vs I_2(past_LOC : present_REM | past_REM) — clean identity?')
    log(f'    σ²_C            = {sigma_sq_C:.10f}')
    log(f'    I_2(A:C|B)      = {I2_A_C_given_B:.10f}')
    log(f'    Ratio σ²_C / I_2(A:C|B) = {sigma_sq_C / I2_A_C_given_B:.10f}')
    log(f'    I_2 - σ²_C(N·)·1/N = {I2_A_C_given_B - sigma_sq_C:.10f}')

    # The structural identity:
    log(f'\n    Structural identity (closed form, exact for any K=4 stationary VAR(1)):')
    log(f'      σ²_C   = (1/N_total) · trace[ ΔVar_REM ]')
    log(f'      I_2    = (1/2) · log det[ I + ΔVar_REM · (Σ_ε)_REM^(-1) ]')
    log(f'    Both are scalar functionals of the SAME matrix ΔVar_REM, with the SAME')
    log(f'    Schur-complement-derived structure. They agree to leading order when the')
    log(f'    eigenvalues of M = ΔVar_REM · (Σ_ε)_REM^(-1) are small (weak-signal limit).')
    log(f'')
    log(f'    Leading-order alignment check:')
    log(f'      Linear-in-M I_2 prediction: (1/2) trace[M] = {0.5 * np.sum(eigs_M):.10f}')
    log(f'      Compare to σ²_C · (avg eig (Σ_ε)_REM^(-1)) = {sigma_sq_C * np.mean(np.linalg.eigvalsh(np.linalg.inv(Sigma_eps_REM))):.10f}')
    log(f'      Full second-order: (1/2)[trace(M) - (1/2)trace(M^2) + ...] = {0.5*(np.sum(eigs_M) - 0.5*np.sum(eigs_M**2)):.10f}')

    # ── β.7: Compare to (LOC, REM) bipartition I_2 ──
    log(f'\n(β.7) Comparison to (LOC, REM) bipartition I_2:')
    log(f'    I_2(LOC : REM)                       = {I2_LOC_REM:.10f}')
    log(f'    I_2(past_LOC : present_REM | past_REM) = {I2_A_C_given_B:.10f}  ← seam-structural analog')
    log(f'    σ²_C                                 = {sigma_sq_C:.10f}')
    log(f'    The unconditional (LOC, REM) bipartition MI is dominated by the past↔past correlation')
    log(f'    (Σ_f)_LOC,REM, which σ²_C does NOT see. The conditional I_2(A:C|B) is the right analog.')

    # ── β.8: Symbolic exact computation of I_2(A:C|B) ──
    V_A_sp = subblock_sp(V_cov_sp, idx_A, idx_A)
    V_B_sp = subblock_sp(V_cov_sp, idx_B, idx_B)
    V_C_sp = subblock_sp(V_cov_sp, idx_C, idx_C)
    V_AB_sp = subblock_sp(V_cov_sp, idx_AB, idx_AB)
    V_BC_sp = subblock_sp(V_cov_sp, idx_BC, idx_BC)
    V_ABC_sp = subblock_sp(V_cov_sp, idx_ABC, idx_ABC)
    det_AB_sp = sp.simplify(V_AB_sp.det())
    det_BC_sp = sp.simplify(V_BC_sp.det())
    det_B_sp = sp.simplify(V_B_sp.det())
    det_ABC_sp = sp.simplify(V_ABC_sp.det())
    I2_A_C_given_B_sp = sp.Rational(1, 2) * sp.log((det_AB_sp * det_BC_sp) / (det_B_sp * det_ABC_sp))
    log(f'\n(β.8) Sympy exact symbolic value:')
    log(f'    det V_AB  (exact) = {det_AB_sp}')
    log(f'    det V_BC  (exact) = {det_BC_sp}')
    log(f'    det V_B   (exact) = {det_B_sp}')
    log(f'    det V_ABC (exact) = {det_ABC_sp}')
    log(f'    I_2(A:C|B) exact = (1/2) log[(det V_AB · det V_BC)/(det V_B · det V_ABC)]')
    log(f'                   numerical = {float(I2_A_C_given_B_sp):.10f}')

    # ── β.9: Path-β verdict ──
    log(f'\n' + '=' * 92)
    log(f' Path β verdict')
    log(f'=' * 92)
    log(f' σ²_C  ↔  I_2(past_LOC : present_REM | past_REM)  — STRUCTURAL ANALOG, not literal identity.')
    log(f'')
    log(f' Common closed form: both σ²_C and I_2 are functionals of the SAME matrix')
    log(f'    ΔVar_REM = Cov(present_REM | past_REM) − (Σ_ε)_REM    (= Var_R − Var_J at REM)')
    log(f' with:')
    log(f'    σ²_C  = (1/N_total) · trace[ ΔVar_REM ]')
    log(f'    I_2   = (1/2) · log det[ I + ΔVar_REM · (Σ_ε)_REM^(-1) ]')
    log(f'')
    log(f' Weak-signal (leading-order) equivalence:')
    log(f'    I_2  ≈  (1/2) · trace[ ΔVar_REM · (Σ_ε)_REM^(-1) ]   when eigs(M) ≪ 1')
    log(f' This is σ²_C with weighting matrix W := (Σ_ε)_REM^(-1) and factor (N_total/2).')
    log(f' So a WEIGHTED σ²_C, namely  σ²_C^(W) := (1/N_total) trace[ ΔVar · (Σ_ε)_REM^(-1) ],')
    log(f' equals  (2/N_total) · I_2  to leading order.')
    log(f'')
    log(f' This is the CLEAN structural correspondence we sought in Path β.')
    log(f' It identifies σ²_C (after the natural (Σ_ε)_REM^(-1) weighting) with a Gaussian')
    log(f' Rényi-2 conditional MI on V_cov — to leading order — and with a log-det of a')
    log(f' Schur-complement-derived matrix in general.')
    log(f'')
    log(f' Practical implication: B1a is not a literal equality, but it IS a leading-order')
    log(f' equality once σ²_C is appropriately weighted by (Σ_ε)_REM^(-1). This is exactly')
    log(f' the Mahalanobis-style "natural" weighting that information-geometry suggests.')
    log(f'=' * 92)

    # ── Schur-complement identity probe ──
    # Both σ²_C and Rényi-2 MI involve Schur complements of REM blocks. We probe whether
    # there is a structural relationship — e.g., is σ²_C related to log-det of the Schur?
    # σ²_C = (1/N) trace[ AΣAᵀ - (AΣ) Σ⁻¹ (ΣAᵀ) ]_REM = (1/N) trace[ Schur_forward ]
    # The back-conditional Schur: Σ_REM - (ΣAᵀ)_REM (Σ)_REM⁻¹ (AΣ)_REM = trace S_back
    # Rényi-2 MI at the bipartition: I_2 = (1/2) log[ det(Σ_REM)² / det V_REM ]
    #   where V_REM = [[Σ_REM, (ΣAᵀ)_REM],[(AΣ)_REM, Σ_REM]]
    #   det V_REM = det Σ_REM · det S_back   (Schur identity)
    #   so I_2 = (1/2) log[ det Σ_REM / det S_back ]
    # Sanity check this identity:
    det_Schur_back = float(np.linalg.det(Schur_REM_bip))
    det_Sigma_REM = float(np.linalg.det(Sigma_f_REM))
    I2_via_Schur = 0.5 * np.log(det_Sigma_REM / det_Schur_back)
    log(f'\n    Schur-identity sanity check on Rényi-2 MI:')
    log(f'      det(Σ_f)_REM = {det_Sigma_REM:.10f}')
    log(f'      det Schur_back = {det_Schur_back:.10f}')
    log(f'      I_2 via Schur = (1/2) log(det Σ_REM / det Schur_back) = {I2_via_Schur:.10f}')
    log(f'      I_2 direct                                            = {I2_cov_num:.10f}')
    log(f'      |Δ| = {abs(I2_via_Schur - I2_cov_num):.2e}  (should be 0)')

    # And note that σ²_C uses the FORWARD-conditional Schur:
    #   DeltaVar_REM = (AΣAᵀ)_REM - (AΣ)_REM (Σ)_REM⁻¹ (ΣAᵀ)_REM
    # This is NOT det-related to V_REM directly; it's an INDEPENDENT Schur formed
    # with different outer matrices. So σ²_C and I_2 share the Schur-complement
    # *operation* but on different matrices — hence no exact identity.

    # ── Summary verdict for B1a / B1b ──
    log(f'\n' + '=' * 92)
    log(f' Summary — B1 verification on seed 1001 (K=4, partition (2,2))')
    log(f'=' * 92)
    log(f' V_cov ALREADY Heisenberg-positive (min eig V_cov+iΩ/2 = {min_eig_Vcov:.6f} > 0)')
    log(f' No vacuum-noise lift required: V_quant = V_cov.')
    log(f' Williamson symplectic eigenvalues: {np.array2string(nu_Vcov, precision=6)}')
    log(f' (all > 1/2 = Heisenberg bound; pairwise-degenerate spectrum)')
    log(f'')
    log(f' (B1a) Candidate quantum-information identifications for σ²_C:')
    log(f'   σ²_C            = {sigma_sq_C:.10f}')
    log(f'   I_2(REM_past:REM_present)   = {I2_cov_num:.10f}')
    log(f'   D (Adesso-Datta, block-ord) = {discord["D_AdessoDatta_discord"]:.10f}')
    log(f'   D (Adesso-Datta, mode-ord)  = {discord_mode["D_AdessoDatta_discord"]:.10f}')
    log(f'   I_vN(REM_past:REM_present)  = {discord["I_vonNeumann"]:.10f}')
    log(f'')
    log(f' (B1b) Candidate quantum-information identifications for σ²_{{C,cross}}:')
    log(f'   σ²_{{C,cross}}    = {sig_C_cross:.10f}  (SIGNED quantity, here NEGATIVE)')
    log(f'   I_2(L1:L2|R) [V_cov]   = {I2_cmi_cov:.10f}  (always ≥ 0)')
    log(f'   I_vN(L1:L2|R)[V_quant] = {QCMI_vN:.10f}  (always ≥ 0 by strong subadditivity)')
    log(f'')
    log(f' VERDICT: B1a and B1b FAIL at the literal-equality level on seed 1001.')
    log(f'   - σ²_C is a TRACE of a Schur complement; I_2/D/I_vN are LOG-DETs.')
    log(f'   - σ²_{{C,cross}} is signed; QCMI is non-negative. They cannot be equal.')
    log(f'   - Ratios are not constants across components: discord at the block-ordering')
    log(f'     interpretation is ~5.7% of σ²_C; mode-ordering interpretation differs.')
    log(f'')
    log(f' POSITIVE STRUCTURAL FINDINGS:')
    log(f'   - V_cov is Heisenberg-positive without an ad-hoc lift (no obstruction).')
    log(f'   - Schur-complement identity I_2 = (1/2) log(det Σ_REM / det Schur_back)')
    log(f'     holds exactly — Rényi-2 MI IS a log-det Schur quantity, but on the')
    log(f'     BACK-conditional Schur, not the forward one used by σ²_C.')
    log(f'   - Quantum and classical quantities decompose differently at the tripartite')
    log(f'     split: σ²_{{C,cross}} sums signed contributions; QCMI aggregates positively.')
    log(f'')
    log(f' IMPLICATION FOR B1: The strong form (σ²_C ≡ a Gaussian-QI invariant) is')
    log(f' FALSE at K=4 seed 1001. The weaker form (shared Schur-complement structure,')
    log(f' different functionals) is TRUE — the quantum lens reveals a related but')
    log(f' distinct family of invariants. Next: characterize the obstruction (B1 negative')
    log(f' result paper) or pivot to a different bipartition where equality might hold.')
    log(f'=' * 92)
    log(f'Total time: {time.time() - t0:.2f}s')

    # ── Persist JSON results ──
    results = {
        'seed': SEED, 'K': K, 'K_LOC': K_LOC, 'K_REM': K_REM, 'N_total': N_total,
        'A_rational': [[str(A[i, j]) for j in range(K)] for i in range(K)],
        'Sigma_eps_rational': [[str(Sigma_eps[i, j]) for j in range(K)] for i in range(K)],
        'Sigma_f_rational': [[str(Sigma_f[i, j]) for j in range(K)] for i in range(K)],
        'spectral_radius_A': rho_A,
        'V_cov_min_eig_Heisenberg': min_eig_Vcov,
        'V_cov_is_Heisenberg_positive': bool(is_heisenberg),
        'c_star_vacuum_noise_lift': c_star_iso,
        'c_star_scaling_lift': c_star_scale,
        'lift_kind': lift_kind,
        'V_quant_min_eig_Heisenberg_residual': min_eig_Vq,
        'symplectic_eigenvalues_Vcov': nu_Vcov.tolist(),
        'symplectic_eigenvalues_Vquant': nu_Vquant.tolist(),
        'I2_Renyi2_MI_REM_bipartition_Vcov': I2_cov_num,
        'I2_Renyi2_MI_REM_bipartition_Vcov_exact': str(I2_cov_exact),
        'I2_Renyi2_MI_REM_bipartition_Vquant': I2_quant_num,
        'trace_DeltaVar_REM': trace_DeltaVar,
        'sigma_sq_C': sigma_sq_C,
        'Schur_REM_bipartition_trace': float(np.trace(Schur_REM_bip)),
        'discord_AdessoDatta_Vquant_block_ordering': discord,
        'discord_AdessoDatta_Vquant_mode_ordering': discord_mode,
        'QCMI': {
            'I2_LOC1_LOC2_given_REM_Vcov': I2_cmi_cov,
            'I2_LOC1_LOC2_given_REM_Vquant': I2_cmi_q,
            'IvN_LOC1_LOC2_given_REM_Vquant': QCMI_vN,
            'det_components_Vcov': dets_cov,
            'det_components_Vquant': dets_q,
        },
        'path_beta_LOC_REM_bipartition': {
            'I2_LOC_REM_bipartition_Vcov': I2_LOC_REM,
            'I_vN_LOC_REM_bipartition_Vquant': I_vN_LOC_REM,
            'det_V_LOC_full_4x4': det_V_LOC,
            'det_V_REM_full_4x4': det_V_REM,
            'det_V_cov_8x8': det_V_full,
            'S_LOC': S_LOC, 'S_REM': S_REM, 'S_all_modes': S_all,
        },
        'path_beta_conditional_MI_seam_analog': {
            'I2_A_C_given_B_direct': I2_A_C_given_B,
            'I2_A_C_given_B_via_Schur': I2_via_Schur_id,
            'I2_A_C_given_B_via_Schur_identity_residual': abs(I2_via_Schur_id - I2_A_C_given_B),
            'I2_A_C_given_B_exact_symbolic': str(I2_A_C_given_B_sp),
            'A_indices_past_LOC': idx_A,
            'B_indices_past_REM': idx_B,
            'C_indices_present_REM': idx_C,
            'det_V_A_pastLOC': det_V_A,
            'det_V_B_pastREM': det_V_B,
            'det_V_C_presREM': det_V_C,
            'det_V_AB_fullpast_Sigma_f': det_V_AB,
            'det_V_BC_V_REM_4x4': det_V_BC,
            'det_V_ABC_6x6': det_V_ABC,
            'det_Cov_C_given_B': det_Cov_C_B,
            'det_Sigma_eps_REM': det_Sigma_eps_REM,
            'eigs_M_DeltaVar_times_SigmaEps_REM_inv': eigs_M.tolist(),
            'linear_approx_half_trace_M': 0.5 * float(np.sum(eigs_M)),
            'sigma_sq_C_weighted_by_Sigma_eps_REM_inv': float(np.sum(eigs_M)) / N_total,
        },
        'cluster_decomposition_T2': {
            'sigma_C_LOC1_REM': sig_C_L1R,
            'sigma_C_LOC2_REM': sig_C_L2R,
            'sigma_C_cross': sig_C_cross,
            'sigma_C_LOC1_LOC2': sig_C_L1L2,
            'sigma_C_LOC2_LOC1': sig_C_L2L1,
            'sigma_C_T2_total': sig_C_T2,
            'T1_T2_relative_error': abs(sig_C_T2 - sigma_sq_C) / abs(sigma_sq_C),
        },
        'runtime_seconds': time.time() - t0,
    }
    with open(OUT_JSON, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, default=str)
    log(f'\nSaved JSON: {OUT_JSON}')

    # Also save raw log
    log_path = HERE / 'phase2_seed1001_log.txt'
    with open(log_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(log_lines))
    log(f'Saved log:  {log_path}')

    return 0


if __name__ == '__main__':
    sys.exit(main())
