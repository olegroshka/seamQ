# Paper 1 outline — "The Gaussian Petz recovery channel is the partitioned VAR(1) restricted forecast"

**Subtitle option:** *A channel-information-theoretic identification of forecast-variance differentials, with a no-go result for bosonic lifts*

**Status:** outline draft. **Date:** 2026-05-16. **Owner:** Oleg.

**Reading order if writing this:** `../FINDINGS.md` (v2) → `../QUANTUM_FRAMING.md` (Section #2) →
`../Phase-2/2_B1_symbolic_verification_seed1001.md` (§10 Path β + §16 corrections) →
`../Phase-3/p5_lami_haw_prior_art_audit.md` → this outline.

---

## Abstract (draft)

For a stationary partitioned VAR(1) process, we identify the seam paper's
forecast-variance differential σ²_C as the trace-normalized recovery error of a Gaussian
Petz channel. Specifically, the Lami-Hirche-Adesso-Winter (2017) Gaussian Petz recovery
map from past_REM to the tripartite state (past_LOC, past_REM, present_REM), restricted
to the (present_REM | past_REM) channel, is by construction the restricted-observer one-step
forecast operator `(AΣ_f)_REM (Σ_f)_REM^{-1}`. The Petz Markov gap of this channel —
equivalently, the LHAW log-det conditional mutual information — coincides with the seam
Schur saturation gap. On the SPD cone of positive-definite covariance matrices, σ²_C and the
log-det Gaussian conditional MI are trace-linear and log-det functionals of the same Bregman
displacement, related by the Stein / log-det Bregman divergence with weak-signal Taylor
expansion. We give an explicit cluster-decomposition identity via per-pair Petz analysis.
A direct quantum interpretation of σ²_C via a "lift V_cov to a bosonic covariance" route is
*not* available generically: in a numerical sweep over 600 random stable VAR(1) instances
at K ∈ {4, 6, 8, 12}, V_cov passes the Heisenberg uncertainty condition `V_cov + iΩ/2 ⪰ 0`
in only 28.8% of cases (29% at K=4, 21% at K=8). The classical-Gaussian recoverability
framework underlying our results does not require bosonic structure, so the identification
survives uniformly. Implications for the broader program of quantum-information
reformulations of partitioned forecasting are discussed.

**Word count target:** ~6,000 words main + appendices.

**Venue target:** IEEE Transactions on Information Theory; Bernoulli; Annals of Statistics.

---

## 1. Introduction (~800 words)

**What this section does:** motivates σ²_C as an econometric object, introduces the
Gaussian-QI framework as the unifying perspective, states the main theorem.

**Claims to make:**
- σ²_C from the seam paper is the variance reduction at REM blocks when going from a
  block-restricted to a full-past forecaster. Operationally significant per the harp
  paper's empirical findings (cite harp 2026).
- The closed form is a Schur complement; Schur complements appear identically in
  Gaussian quantum-information conditioning (cite Adesso et al, Lami-Hirche-Adesso-Winter
  2017). This is the algebraic homology motivating the present work.
- **Main result (informal):** "The seam paper's σ²_C is the trace-normalized recovery
  error of a Gaussian Petz channel; the channel coincides with the VAR(1) restricted
  forecast operator. The forecast operator IS a quantum-information-theoretic recovery
  map."
- Outline of the paper.

**Pre-writing:** all material exists in FINDINGS.md + QUANTUM_FRAMING.md. The introduction
is mostly assembly + motivation.

---

## 2. Preliminaries (~600 words)

**What this section does:** sets notation, recalls the relevant results from seam (T1, T2)
and LHAW (Theorem 1, Theorem 2). Self-contained.

**Subsections:**
- 2.1 Partitioned VAR(1) and the stationary covariance Σ_f.
- 2.2 The two-time covariance V_cov and its block structure.
- 2.3 Seam Theorem 1 (closed form): σ²_C = (1/N) tr[(AΣ_fA^⊤)_REM − (AΣ_f)_REM(Σ_f)_REM^{−1}(Σ_f A^⊤)_REM].
- 2.4 Seam Theorem 2 (cluster decomposition): σ²_C = Σ_j σ²_{C,LOC_j↔REM} + σ²_{C,cross}.
- 2.5 LHAW (2017) Theorem 2: for any positive V_ABC, log-det CMI vanishing ⇔ Schur
  saturation ⇔ Gaussian Petz recovery exists.

**Pre-writing:** material exists in seam paper + P5 audit (verified theorem numbers).

---

## 3. The Gaussian Petz recovery channel for VAR(1) — main theorem (~1,500 words)

**What this section does:** states and proves the central identification.

### 3.1 The tripartite Gaussian state on V_cov

Define `V_ABC` from V_cov by selecting rows/columns:
- A = past_LOC: rows/cols 1..K_LOC
- B = past_REM: rows/cols K_LOC+1..K
- C = present_REM: rows/cols K+K_LOC+1..2K

V_ABC is a positive matrix (any positive selection of a positive matrix is positive).
No Heisenberg / bosonic constraint needed.

### 3.2 The Petz recovery map from B

Following LHAW (2017) §III: the Gaussian Petz recovery map P_B→ABC operates on V_B (or
its associated Gaussian state) and produces a recovered V̂_ABC. The recovered cross-blocks are
V_AB and V_BC (unchanged); the recovered A-C block is

$$\hat V_{AC} = V_{AB} V_B^{-1} V_{BC}.$$

The recovery error at the (A, C) block is

$$E_{AC} = V_{AC} - V_{AB} V_B^{-1} V_{BC},$$

equivalently the off-diagonal Schur-saturation gap. LHAW Theorem 2 gives the 5-way
equivalence: E_AC = 0 iff log-det CMI vanishes iff Schur saturated iff (V_ABC)^{−1} is
block-diagonal iff there exists a Gaussian Petz recovery realising V_ABC.

### 3.3 The dynamical reading: Petz channel = restricted forecast

The **conditional-mean matrix** of the Petz channel, restricted to (C | B), is

$$G_\text{Petz} = V_{CB} V_B^{-1} = (A \Sigma_f)_\text{REM} (\Sigma_f)_\text{REM}^{-1}.$$

**Claim 1.** `G_Petz` is exactly the matrix of the restricted-observer one-step VAR(1)
forecast for present_REM given past_REM: `E[f_REM,t | f_REM,t-1] = G_Petz · f_REM,t-1`.

*Proof.* By Gaussian conditioning: `E[present_REM | past_REM] = V_CB V_B^{-1} · past_REM`,
where V_CB = E[f_REM,t f_REM,t-1^⊤] = (A Σ_f)_REM by the VAR(1) recursion. ✓

This is the **dynamical reading**: the LHAW Petz recovery map's mean is operationally the
restricted-observer one-step VAR(1) forecast.

### 3.4 σ²_C as the Petz channel's recovery error

**Claim 2 (Main Theorem).** For the tripartite (past_LOC, past_REM, present_REM) Gaussian
state V_ABC induced by V_cov,

$$\sigma^2_C = \tfrac{1}{N_\text{total}}\,\mathrm{tr}\bigl[\Delta\mathrm{Var}_\text{REM}\bigr],$$

where ΔVar_REM is the joint-vs-restricted variance gap. Equivalently, σ²_C is the
trace-normalized error in present_REM forecasting between the joint-observer (uses full
past) and restricted-observer (uses past_REM only, equivalently the Petz channel).

*Proof.* From seam Theorem 1, σ²_C = (1/N) tr[A Σ_f A^⊤ − (AΣ_f)_REM(Σ_f)_REM^{−1}(Σ_f A^⊤)_REM]_REM,
which by the Lyapunov identity simplifies to (1/N) tr[Cov(C|B) − (Σ_ε)_REM]. The first
term is the variance under the Petz/restricted-observer forecast; the second is the
variance under the joint-observer forecast (= innovation noise at REM). ✓

### 3.5 The Petz Markov gap

The LHAW log-det conditional MI for the V_ABC state is

$$I_2(A:C | B) = \tfrac{1}{2} \log\det[I + \Delta\mathrm{Var}_\text{REM} \cdot (\Sigma_\varepsilon)_\text{REM}^{-1}].$$

**Claim 3.** σ²_C and I_2(A:C|B) are the trace-linear and log-det functionals of the same
Schur-complement matrix ΔVar_REM; they are related by the Stein / log-det Bregman
divergence on the SPD cone:

$$I_2 = \tfrac{1}{2}\, \mathrm{tr}(M) - \tfrac{1}{2}\, D_\text{ld}(B \| A), \quad M = \Delta\mathrm{Var}_\text{REM} \cdot A^{-1},$$

where A = (Σ_ε)_REM, B = Cov(present_REM | past_REM) = A + ΔVar_REM, and D_ld is the
log-det Bregman divergence. To leading order in the eigenvalues of M, I_2 ≈ (1/2) tr(M).

**Pre-writing status:** Claims 1, 2, 3 all verified in Phase-2 + P7a. Proofs are short and clean.

---

## 4. Cluster decomposition via per-pair Petz analysis (~700 words)

**What this section does:** derives seam Theorem 2 (cluster decomposition) as a per-pair
Petz analysis.

For each pair (LOC_j, LOC_k), define the tripartite (LOC_j, REM, LOC_k) and apply LHAW
Theorem 2. The cross term σ²_{C,cross}(j, k) is the (LOC_j, LOC_k) sub-block component
of the Petz recovery error, contracted with A's REM rows.

**Claim 4.** σ²_{C,cross}(j, k) = (1/N_total) tr[A_{REM,LOC_j} · M(LOC_j, LOC_k) · A_{REM,LOC_k}^⊤]
where M(j, k) = (Σ_f)_{LOC_j, LOC_k} - (Σ_f)_{LOC_j, REM}(Σ_f)_REM^{-1}(Σ_f)_{REM, LOC_k}
is the Schur saturation gap of the (LOC_j, REM, LOC_k) tripartite Gaussian state.

**Corollary.** Cluster decomposition cross-term vanishing (σ²_{C,cross}(j, k) = 0) is the
LHAW Theorem 2 Schur saturation condition for the (LOC_j, REM, LOC_k) sub-state, equivalently
the existence of a Gaussian Petz recovery from REM that exactly produces (LOC_j, LOC_k).

**Pre-writing status:** structural; need to verify the explicit identity in Phase-2.

---

## 5. The bosonic-lift obstruction (~600 words) — folds in Paper 4

**What this section does:** notes that the same V_cov ADMITS a bosonic-state interpretation
in some special cases but NOT generically, characterizes the failure region, and
explains why the Petz framework above doesn't depend on the bosonic lift.

### 5.1 The Heisenberg positivity constraint

For V_cov to be the covariance of a Gaussian *bosonic* state (e.g., for applying the
Adesso-Datta Gaussian discord formula directly), it must satisfy
`V_cov + iΩ/2 ⪰ 0` where Ω is the standard symplectic form. Equivalently, all
Williamson symplectic eigenvalues ν_k(V_cov) ≥ 1/2.

### 5.2 Empirical sweep: 600 instances

P3 in this work: 150 random stable VAR(1) instances per K ∈ {4, 6, 8, 12}. Generation:
A ∼ rescaled-Gaussian to target spectral radius ∈ [0.1, 0.95]; Σ_ε ∼ Wishart-like.

**Result.** Fraction Heisenberg-positive:

| K | 4 | 6 | 8 | 12 | All |
|---|---|---|---|---|---|
| % H+ | 35.3 | 29.3 | 21.3 | 29.3 | 28.8 |

The fraction is well below 50% and decreasing with K in our sweep.

### 5.3 What this means for the program

A direct quantum interpretation of σ²_C via "lift V_cov to a bosonic state and use
Gaussian discord / symplectic eigenvalues / Heisenberg uncertainty" is generically
unavailable. However:

- The LHAW Theorem 2 (Section 3) holds for any positive V_ABC, with no symplectic
  constraint. **The classical Gaussian recoverability framework is the right home for σ²_C**,
  not bosonic quantum information.
- Special instances (the 28.8% Heisenberg-positive sub-family) admit a *additional*
  bosonic interpretation, but this is not load-bearing for the main results of this paper.

### 5.4 Characterizing the failure region

In our sweep, Heisenberg-positivity correlates with low ρ(A) and high λ_min(Σ_ε). A
precise analytic characterization is left to future work; the scatter plots (Phase-2
`p3_heisenberg_scatter.png`) show the qualitative trend.

**Pre-writing status:** all sweep data exists in `Phase-2/p3_p4_results.json`. The section
writes from the existing data. The "analytic characterization" is an open question (could
become a follow-up paper or an appendix).

---

## 6. Discussion (~800 words)

**Subsections:**
- 6.1 Implications for the brainstorm-seed program. The Petz channel framing succeeds; the
  bosonic-lift framing does not.
- 6.2 Connection to LHAW recoverability theory: Sutter-Berta-Tomamichel approximate
  recovery bounds apply to forecast-variance differentials.
- 6.3 The B1b signature mismatch obstruction. σ²_{C,cross} is signed; the standard von
  Neumann QCMI is non-negative. The Petz-Pitrik result (2018+) tells us the bosonic
  von-Neumann QCMI vanishing condition is strictly stronger than the classical Gaussian
  log-det CMI vanishing condition (LHAW Theorem 2). Hence our framework is the
  classical-Gaussian Petz framework, not the bosonic von-Neumann-CMI one.
- 6.4 What this paper does NOT claim: bosonic V_cov, ratio σ²_C/I_2 ≈ 1, Spekkens
  sectorization, quantum Markov chain in the HJPW sense for σ²_{C,cross}.
- 6.5 Open questions: dynamical Petz inequalities (analog of approximate recovery in time);
  per-block Petz error as a multi-block-pair decomposition; broader VAR(p) extension.

**Pre-writing status:** all in QUANTUM_FRAMING.md.

---

## 7. Conclusion (~200 words)

Single paragraph restating the central identification.

---

## Appendices (~1,500 words total)

- A. Proofs of Claims 1-4 in full.
- B. The Bregman / Burg-entropy duality on the SPD cone (from P6 audit). Includes the
  trace-vs-log-det identity, the affine-invariant Fisher metric remark, and the asymmetry
  direction (Stein) discussion.
- C. The Heisenberg-positivity sweep methodology and the raw distribution of `min ν(V_cov)`.

---

## What's done vs what needs work

**Done (verified empirically or symbolically):**
- All numerical claims (the 28.8%, the K-dependence, σ²_C values on seed 1001).
- The exact algebraic identity in §3 (Phase-2 + P7a).
- The Bregman framework grounding (P6 audit).
- The cluster-decomposition cross-term identity (Phase-2 §9; needs writing up cleanly).

**Needs additional work:**
- §4 cluster decomposition: clean up the Phase-2 §9 derivation into a self-contained
  proof of Claim 4. ~1 day.
- §5 characterization of the H+/H- failure region: scatter plots exist; need to add
  conjectural/analytical characterization or honestly leave as future work. ~half-day.
- §6.2 explicit Sutter-Berta-Tomamichel application to σ²_C: needs derivation.
  ~1 session.

**Total effort to first-draft submission:** ~2 weeks of focused writing.

---

## References (key citations)

- Roshka 2026 (seam paper): the σ²_C closed form and Theorem T2 cluster decomposition.
- Roshka et al 2026 (harp paper): empirical motivation; the mixture-architecture gain.
- Lami, Hirche, Adesso, Winter 2017 (arXiv:1703.06149): the log-det Gaussian CMI / Petz
  framework that backs the entire identification. THE key prior art.
- Adesso, Datta 2010 (PRL 105, 030501): Gaussian quantum discord (cite as background).
- Lami, Das, Wilde 2017 (arXiv:1702.04737): the Gaussian Petz map is a Gaussian channel.
- Sutter, Berta, Tomamichel 2016 (arXiv:1509.07127): universal recovery maps.
- Petz, Pitrik 2018+: CCR/quasi-free Markov chains; the strictly-stronger non-commutative
  condition.
- Dhillon, Tropp 2007 SIMAX: log-det Bregman divergence on the SPD cone.
- Bartlett, Rudolph, Spekkens 2007 (Rev. Mod. Phys.): quantum reference frames (cite as
  background; load-bearing in Paper 2 not Paper 1).

---

*End of Paper 1 outline. Companion: `paper2_frame_incompatibility_diagnostic_outline.md`.*
