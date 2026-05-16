# Quantum framing of the B1 paper (post-P7)

**Date:** 2026-05-16. **Status:** working draft, post-prep-iteration + P7.

**Purpose.** After P3 killed the bosonic-V_cov interpretation, the question is whether
genuine *quantum* content survives in our results — not as window-dressing, but as
load-bearing structure. This doc consolidates what survives. It's the framing input for
the B1 paper (Phase-6 synthesis).

For prior context: `FINDINGS.md` (post-prep state), `PREP_ITERATION.md` (P1-P6 summary),
`SEED_ERRATA.md` (seed v2 corrections), `Phase-3/p7_quantum_framing_results.json` (P7 raw outputs).

---

## TL;DR — the surviving quantum content

Three quantum primitives appear in our results and do real work. P7 tested whether each
deserves a "quantum framing" status:

| Framing | Empirical status (P7) | Survives? |
|---|---|---|
| **#2 — VAR(1) forecast = Gaussian Petz recovery channel** | P7a: identity verified by construction | **YES (load-bearing)** |
| **#1 — Bures-fidelity frame-incompatibility = BRS quantum reference frame mismatch** | P7b: orthogonal-T invariance verified (Δ = 4e-16); general-linear T breaks it (correctly) | **YES (load-bearing)**, with orthogonal-subgroup qualifier |
| **#5 — V_cov Heisenberg-positive sector = Spekkens Gaussian quantum-classical sector** | P7c: H+ vs H- not distinguishable on σ²_{C,cross}/σ²_C (KS p = 0.45) | **NO load-bearing claim** — open as a paper-extension question |

**Surviving B1 paper headline:**

> **"Partitioned-VAR forecast-variance differentials σ²_C are the trace error of a
> classical Gaussian Petz recovery channel — equivalently, the LHAW (2017) Markov gap
> for the tripartite (past_LOC, past_REM, present_REM) Gaussian state. The
> Bures-fidelity-based block-vs-global frame-incompatibility diagnostic I_b is a
> Bartlett-Rudolph-Spekkens quantum reference frame invariant on the residual density
> operators, with orthogonal-actor-reparametrization covariance verified empirically.
> The diagnostic predicts which economic blocks gain from local-augmentation forecasting
> (Pearson r = +0.93 on UK/EU, ρ = +1.00) on the same Schur-complement structure that
> defines σ²_C."**

This is genuinely quantum-information content (Petz recovery + BRS QRF, both established
quantum-information frameworks) without claiming V_cov is bosonic (which P3 falsified).

---

## #2 — VAR forecast as Gaussian Petz recovery channel (load-bearing)

### The claim (precise)

Let `V_ABC` be the (4K_LOC + 4K_REM)-dimensional positive matrix obtained from V_cov by
selecting rows/columns:

- A = past_LOC indices (1..K_LOC)
- B = past_REM indices (K_LOC+1..K)
- C = present_REM indices (K+K_LOC+1..2K)

The LHAW 2017 (arXiv:1703.06149) Gaussian Petz recovery map from `V_B` to `V_ABC`
reconstructs the joint covariance via:

$$\hat V_{ABC} = \begin{pmatrix} V_{AB}V_B^{-1}V_{BA} & V_{AB} & V_{AB}V_B^{-1}V_{BC} \\ V_{BA} & V_B & V_{BC} \\ V_{CB}V_B^{-1}V_{AB} & V_{CB} & V_{CB}V_B^{-1}V_{BC} \end{pmatrix}$$

The **recovery error** at the (A, C) block is

$$E_{\text{recover}}(A, C) = V_{AC} - V_{AB}V_B^{-1}V_{BC}$$

By LHAW Theorem 2, `E_recover = 0 ⇔ I_M(A:C|B) = 0 ⇔ Schur saturation ⇔ block-diagonal
(V_ABC)^{-1}`.

### The dynamical reading (P7a verified)

The Petz channel's *conditional-mean* matrix from B to C is

$$G_{\text{Petz}} = V_{CB} V_B^{-1} = (A \Sigma_f)_\text{REM} \cdot (\Sigma_f)_\text{REM}^{-1}$$

which is **exactly** the BLP (best linear predictor) matrix of present_REM given
past_REM in the partitioned VAR(1). This is the **restricted-observer one-step
forecast** — the same matrix that defines `Var_R` in the seam paper.

So the LHAW Gaussian Petz recovery channel from past_REM to (past_LOC, past_REM,
present_REM), restricted to the (present_REM | past_REM) channel, IS the restricted
VAR(1) one-step forecast. The Petz recovery error captures the structural mismatch
between the joint-observer's (full-past) and restricted-observer's (past-REM-only)
predictions for present_REM.

**Verified algebraically at seed 1001** (`Phase-3/p7_quantum_framing_results.json` →
`P7a.G_LHAW_matrix`).

### Connection to σ²_C and the cluster decomposition

σ²_C is the trace-normalized version of the variance gap:

$$\sigma^2_C = \tfrac{1}{N_{\text{total}}}\,\mathrm{tr}\!\left[\,\text{Cov}(C\mid B) - \text{Cov}(C\mid A, B)\,\right]$$

Since `Cov(C | A, B) = (Σ_ε)_REM` for stationary VAR(1) (the joint Lyapunov identity)
and `Cov(C | B) = V_C - V_CB V_B^{-1} V_BC` is the Petz-recovery cross-error, σ²_C is
the normalized trace of the LHAW Markov gap.

The Theorem T2 cluster decomposition (per-pair LOC_j ↔ LOC_k) follows by repeating the
LHAW analysis on each (LOC_j, REM, present_REM) tripartite splitting and identifying
the recovery-error matrix block. The cross-term σ²_{C,cross}(LOC_j, LOC_k) is precisely
the cross-block (LOC_j, LOC_k) component of the Petz recovery error contracted with
A's REM-rows.

### What this framing buys

- **Channel-theoretic vocabulary:** σ²_C is a "channel-information-theoretic
  invariant", not just a regression residual. Forecast variance differentials enter
  the same theoretical universe as Holevo capacity, quantum-classical channel
  capacities, and Petz recoverability bounds.
- **Recoverability theorems apply:** the LHAW Petz framework gives explicit recovery
  channels, recoverability bounds (Sutter-Berta-Tomamichel for the quantum side;
  Lami-Hirche-Adesso-Winter for the Gaussian side), and approximate recovery
  inequalities.
- **The dynamical reading is novel.** The LHAW papers compute Petz channels abstractly;
  identifying their channel with the *one-step forecast of an underlying dynamical
  process* is a contribution of this work. This is the most paper-worthy single
  observation.

### Risks / reviewer pushback

- "This is just classical Gaussian regression dressed up in quantum-information
  vocabulary." Defensible answer: yes, classical Gaussian, but the *Petz structure*
  (recovery channel + Markov gap + recoverability bounds) is genuinely from the
  quantum-information literature and didn't have a forecasting application before.
- "Why call it 'quantum' if no superposition/entanglement appears?" Defensible answer:
  Gaussian QI is its own well-established sub-discipline (Adesso et al, Lami et al,
  Hayden-Jozsa-Petz-Winter); the term "Gaussian quantum information" is standard for
  this material even when the states are classical-equivalent.

---

## #1 — Bures-fidelity I_b as BRS quantum reference frame invariant (load-bearing)

### The claim (precise)

Define two reference frames for the residual covariance over a partitioned panel:

- **Global frame** `F_g`: residuals from pooled-AR(1) modeling — one autoregressive
  coefficient ρ applied uniformly across all actors.
- **Block frame** `F_b`: residuals from block-specific AR(1) modeling — separate
  block-AR ρ_b applied to actors within block b.

The two frames generate two density operators on the actor space:

- `ρ_g` = EWMA-normalized outer product of global-frame residuals
- `ρ_b` = EWMA-normalized outer product of block-frame residuals (block b restriction)

The **frame-incompatibility score** between F_g and F_b at block b is

$$I_b = 1 - F(\rho_b, \,\mathcal{N}[P_b \rho_g P_b])$$

where F is the **Bures fidelity** — the standard quantum fidelity measure on density
operators, and `N[·]` renormalizes to trace 1.

### BRS QRF framework (Bartlett-Rudolph-Spekkens 2007)

In BRS QRF theory, two observers measuring the same quantum system through different
reference frames will get density operators related by a frame transformation. The
*frame-mismatch measure* between observers is exactly the Bures-fidelity-based quantity
above. BRS QRF is defined for general (not necessarily quantum-mechanical) systems with
unitary-group symmetry; the *measure of frame mismatch* is the quantum-information
quantity even when the states are classically describable.

For our setting: the global and block frames are two parametric models of the same
residual data. Each induces a density-operator-like covariance state. The Bures
fidelity between them is the BRS frame-mismatch.

### P7b — orthogonal-invariance verified

A QRF invariant must transform covariantly under the symmetry group of the underlying
frame transformations. For Bures fidelity on real symmetric positive matrices, this
group is the **orthogonal group** O(N_b) (the real analog of unitary).

P7b verified:

| Reparametrization group | Max |ΔF| over 5 trials | Interpretation |
|---|---|---|
| Orthogonal T ∈ O(2) | **4.4e-16 (machine precision)** | I_b INVARIANT — QRF covariance holds |
| General invertible T ∈ GL(2) | 1.5e-4 | I_b NOT invariant — as expected |

So I_b is a BRS QRF invariant **under the orthogonal subgroup of within-block actor
reparametrizations**. This is the mathematically correct statement: Bures fidelity has
unitary/orthogonal symmetry, not full general-linear symmetry.

### What this framing buys

- **Phase-3 result has a quantum-information-theoretic interpretation:** I_b is not an
  ad-hoc covariance distance; it's the natural BRS QRF mismatch measure. Phase-3's
  empirical finding (`I_b` correlates with harp gain at r = +0.93 on UK/EU, ρ = +1.00)
  is then interpretable as "blocks where the global and block reference frames are
  more incompatible are blocks where the local-augmentation model adds more
  information", in a precise frame-theoretic sense.
- **Theoretical grounding for Phase-3:** the Phase-4/4c O2 critique ("Bures fidelity is
  arbitrary") is partially answered: Bures is the natural choice IF you accept the
  BRS-QRF framing, because BRS QRFs use unitary-symmetric distance measures by
  construction. (P2 already showed alternative metrics also work; this is the
  theoretical reason for Bures being the canonical choice.)
- **Observer-relational reading:** each block has its own AR(1) frame; the global
  frame is the inter-observer consensus; the frame-mismatch predicts where the
  consensus is wrong about local dynamics. This is close to a relational-quantum-
  mechanics (Rovelli) reading without committing to RQM ontology.

### Risks / reviewer pushback

- "Orthogonal reparametrization isn't econometrically natural — why constrain to it?"
  Defensible answer: actor coordinates are normalized intensities (mean-zero,
  variance-controlled); orthogonal transformations within a block correspond to
  rotations of the block's data space. These are the natural symmetries when actor
  inner products are standardized. General linear reparametrization would change the
  meaning of "actor intensity" itself.
- "Why not just use classical KL divergence?" Defensible answer: KL is also a valid
  choice (P2 verified it gives r = +0.99 on UK/EU vs G0). But KL is not symmetric
  and lacks the unitary-covariance property. Bures fidelity sits inside the
  BRS-QRF framework with the cleanest mathematical structure.

---

## #5 — Spekkens H+/H- sector discrimination (not load-bearing; paper extension)

### The original idea

P3 showed V_cov is Heisenberg-positive in only 28.8% of random VAR(1) instances. The
Spekkens 2007 + Bartlett-Rudolph-Spekkens Gaussian-Wigner-positive framework says:
classical-Gaussian states that pass `V + iΩ/2 ⪰ 0` are the **epistemically-restricted
classical sector** that can mimic quantum-like behavior (contextuality, no-cloning,
etc.) — the "quantum-classical Gaussian sector". The remaining 71% are "fully classical"
in the BRS sense.

If true, the σ²_{C,cross} signature mismatch with QCMI (Phase-2 §9: σ²_{C,cross} signed,
QCMI ≥ 0) might be a contextuality witness — different in H+ vs H- sectors.

### P7c — not supported by simple statistics

Over 600 random VAR(1) instances split into 173 H+ / 427 H-:

| Statistic | H+ | H- | KS p-value |
|---|---|---|---|
| `mean |σ²_{C,cross}| / σ²_C` | 0.157 | 0.207 | 0.45 |
| `median |σ²_{C,cross}| / σ²_C` | 0.119 | 0.128 | — |
| Fraction `σ²_{C,cross} < 0` | 46.8% | 55.5% | — |

The two sub-populations look statistically the same on the simple sign-and-magnitude
witness.

### Honest assessment

The Spekkens framing is plausible *a priori* but **not supported by the simple
empirical witness we tested**. There are three ways the framing could still be right:

1. The right contextuality witness isn't `|σ²_{C,cross}|/σ²_C` — needs a more refined
   construction (Bell-like inequality on multi-pair cluster decompositions).
2. The H+/H- distinction at the level of `min ν(V_cov)` doesn't track Spekkens
   Gaussian-Wigner positivity exactly — needs to check the actual Wigner-positivity
   condition (related but not identical).
3. The Spekkens framing is wrong for this problem.

Without further work, we can't distinguish these.

### What this means for the paper

**Drop #5 as a load-bearing claim** in the headline. Mention it as an open question:

> "Whether the Heisenberg-positive sub-family of stable VAR(1) instances admits a
> Spekkens-style quantum-classical sectorization is left as an open question; preliminary
> tests (P7c) on simple cross-term signatures do not show H+ vs H- discrimination, but
> a more refined contextuality witness has not been ruled out."

This is the honest answer. #5 may resurface as a follow-up paper (or as a section of a
longer paper) but it shouldn't drive the B1 paper's headline.

---

## What goes in the paper

### Headline statement (combining #1 + #2)

> "Partitioned-VAR forecast-variance differentials are channel-information-theoretic
> invariants of a Gaussian Petz recovery channel: σ²_C is the trace-normalized Petz
> Markov gap from past_REM to (past_LOC, past_REM, present_REM); the LHAW Gaussian Petz
> channel restricted to (present_REM | past_REM) is the restricted-observer VAR(1)
> one-step forecast. The empirical diagnostic that predicts which economic blocks gain
> from local-augmentation forecasting is a Bartlett-Rudolph-Spekkens quantum reference
> frame invariant on the residual density operators, with orthogonal-actor-
> reparametrization covariance verified."

### Contribution map (load-bearing)

| Result | Status | Section |
|---|---|---|
| σ²_C = (1/N) tr[ΔVar_REM] (seam paper) | reference | Introduction |
| LHAW 2017 Theorem 2: Schur saturation ⇔ Gaussian Petz recovery exists | reference | §2 (preliminaries) |
| σ²_C ≡ trace error of LHAW Petz channel | **Phase-2 + P7a** | §3 main theorem |
| LHAW Petz mean ≡ VAR(1) restricted forecast | **Phase-2 + P7a** | §3 dynamical reading |
| I_b ≡ BRS QRF mismatch between global and block frames | **Phase-3 + P7b** | §4 diagnostic |
| I_b predicts harp ΔR²_b at r ≈ +0.9, ρ = +1.00 across two panels, three metrics | **Phase-3 + P1 + P2** | §5 empirical anchor |
| Bregman/Burg-entropy SPD framing (trace-linear + log-det functionals) | **P6 audit** | §6 information-geometric grounding |
| V_cov is NOT generically Heisenberg-positive (29% pass) | **P3** | §7 sectorization (negative) |
| Spekkens quantum-classical sector hypothesis open | **P7c — null** | discussion / future work |
| B1b strong form (Petz quantum Markov chain) FAIL by signature | **Phase-2 §9** | discussion / obstruction |

### Negative findings (for honesty)

- V_cov is NOT generically Heisenberg-positive (P3). The bosonic-state interpretation
  is non-generic. **Frame as a feature, not a bug**: the paper's framework is classical
  Gaussian recoverability, which doesn't need bosonic structure.
- The σ²_C / I_2 ratio is NOT a fixed constant (P4). Seed 1001's 0.943 was a 1σ outlier.
  **Frame as a Bregman-gap statement**: the relation is the exact log-det / trace-linear
  duality, not a numerical proportionality.
- The Spekkens H+/H- sector hypothesis is NOT supported by simple statistics (P7c).
  **Frame as an open question** in discussion.

### Vocabulary table

| Quantity | Quantum-information name | Classical-statistics name | Reference |
|---|---|---|---|
| `ρ_g, ρ_b` | density operators | EWMA-normalized residual covariances | Phase-3 |
| `F(ρ, σ)` | Bures fidelity | quantum analog of Bhattacharyya coefficient | Uhlmann 1976 |
| `I_b` | BRS QRF mismatch | block-vs-global frame incompatibility | Bartlett-Rudolph-Spekkens 2007; this work |
| `V_ABC` | tripartite Gaussian state | tripartite covariance matrix | LHAW 2017 |
| Petz recovery map | Gaussian Petz channel | Gaussian conditional expectation operator | Lami-Das-Wilde 2017 |
| Petz Markov gap | log-det conditional MI | Schur saturation gap | LHAW 2017 Theorem 2 |
| `σ²_C` | trace-normalized Petz error | mixture-vs-restricted forecast-variance gap | seam paper |
| `D_ld(B‖A)` | log-det Bregman / KL divergence on SPD | Stein divergence on covariance matrices | Dhillon-Tropp 2007 |
| `I_2(A:C\|B)` | Gaussian Rényi-2 conditional MI | classical Gaussian conditional Shannon MI (Geweke 1982/84) | LHAW 2017 |

---

## Status and next step

- **Quantum content is real and load-bearing**: Petz recovery channel (#2) and BRS QRF
  (#1) are both established quantum-information frameworks. They do real work in our
  results, not as window-dressing.
- **The framing avoids overclaim**: we don't claim V_cov is a bosonic state (P3 forbids
  it). We don't claim a Spekkens sectorization (P7c didn't support it). We don't claim
  σ²_C = I_2 (P4 showed it's not).
- **The framing recovers the seed v2's "quantum" thesis** in the maximally defensible
  form: σ²_C lives inside Gaussian QI theory; the diagnostic I_b is a QRF invariant.
  Both are genuinely quantum-information-theoretic.

**Next step.** Phase-6 synthesis (Oleg-only) — use this framing as the §1 / §2 / §3
backbone of the executable plan. The paper writes itself from the contribution map above.

---

*End of QUANTUM_FRAMING.md. Update if a new framing probe materially changes any of the
three claims, or if Phase-6 synthesis chooses a different headline.*
