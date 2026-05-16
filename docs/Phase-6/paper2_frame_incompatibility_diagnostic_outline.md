# Paper 2 outline — "A frame-incompatibility diagnostic for partitioned-panel forecasting"

**Subtitle option:** *A pre-fit Bures-fidelity score that predicts where local augmentation helps*

**Status:** outline draft. **Date:** 2026-05-16. **Owner:** Oleg.

**Reading order if writing this:** `../FINDINGS.md` (v2) → `../QUANTUM_FRAMING.md` (Section #1) →
`../Phase-3/3_frame_incompatibility_diagnostic.md` → `../Phase-3/p1_uk_eu_results.json` →
`../Phase-3/p2_distance_sensitivity_results.json` → this outline.

---

## Abstract (draft)

Heterogeneous panel forecasting often benefits from a two-stage architecture combining a
pooled (global) base model with block-specific local refinements — but the gain from
local augmentation varies substantially across blocks. We propose a *pre-fit* diagnostic
that, using only Stage-1 (pooled-AR(1)) and Stage-1-alternative (block-AR(1)) residuals
without any fitted mixture model, predicts which blocks will benefit most from local
augmentation. The diagnostic, motivated by Bartlett-Rudolph-Spekkens quantum reference
frame theory, measures the Bures fidelity between two density operators built from the
two residual streams — interpretable as the incompatibility between a "global frame" and
a "block frame" on the same residual covariance. On the harp panel (93 US-actor
quarterly intensities, 10 rolling test years, 4 economic blocks), the diagnostic correlates
with per-block harp gain ΔR²_b at Pearson r = +0.91 and Spearman ρ = +0.80. On a
held-out UK/EU panel (109 actors, 3 active blocks), r = +0.93 and ρ = +1.00 (p = 0.0).
The block with the largest mismatch *changes* across panels (MERGED_tech_health → LAYER_macro_inst)
but the diagnostic correctly tracks the change — establishing mechanism-invariance rather
than simple co-occurrence. The result is robust across three distance measures (Bures
fidelity, trace distance, quantum relative entropy: 6/6 panel × metric combinations pass
r ≥ 0.6). The diagnostic provides an operationally useful pre-screening tool for panel-
forecasting model selection and gives empirical grounding to a quantum-information-theoretic
view of econometric model heterogeneity.

**Word count target:** ~5,000 words main + appendices.

**Venue target:** Journal of Econometrics; International Journal of Forecasting;
Journal of Time Series Analysis; possibly Information Sciences.

---

## 1. Introduction (~700 words)

**What this section does:** sets up the operational problem (which blocks gain from local
augmentation?), introduces the diagnostic, previews the cross-panel result.

**Claims to make:**
- Heterogeneous panel forecasting often uses mixture architectures (Stage-1 pooled +
  Stage-2 per-block local). Empirical evidence (harp 2026): ΔR² ≈ +0.047 on 10/10 windows,
  but the gain *concentrates* on specific blocks.
- An economist wanting to decide whether to commit fitting time to a block's local model
  faces a per-block question: will it help? Existing answers require fitting and comparing.
- We propose a *pre-fit* diagnostic that uses only the residuals from the global frame
  (pooled AR(1)) and from a block-specific frame (block-AR(1)), no Stage-2 model needed.
- **Main empirical claim:** the diagnostic correctly identifies which blocks gain from
  local augmentation on TWO independent panels (US 93-actor + UK/EU 109-actor), at
  Pearson r ≈ +0.9, Spearman ρ = +1.0 on UK/EU.
- The diagnostic has a clean theoretical interpretation as a quantum reference frame
  incompatibility measure (BRS 2007). Bures fidelity arises naturally; we verify it is
  invariant under within-block orthogonal actor reparametrizations (the BRS-covariance
  test).

---

## 2. Setup: two reference frames on residuals (~700 words)

**What this section does:** defines the diagnostic precisely.

### 2.1 Partitioned panel and the two AR(1) frames

Panel of N actors, time T, partition into blocks {b}. Each actor's intensity is
demeaned and detrended.

Two residual-generating models on the same panel:

- **Global frame (pooled-AR(1)).** Single ρ across all actors:
  `r^g_{i,t} = y_{i,t} − μ_i − ρ_g (y_{i,t-1} − μ_i)`.
- **Block frame (block-AR(1)).** Per-block ρ_b for actors i ∈ block b:
  `r^b_{i,t} = y_{i,t} − μ^b_i − ρ_b (y_{i,t-1} − μ^b_i)`.

Both follow harp's actual Stage-1 procedure (cite harp's `table5_architectures.py`).

### 2.2 EWMA density operators

For each frame f ∈ {g, b}, define the exponentially-weighted residual covariance:

$$\rho_{f,t}^{(\lambda)} = \frac{\sum_{\tau \le t}\,\lambda^{t-\tau}\,r^f_\tau (r^f_\tau)^\top}{\mathrm{tr}\bigl[\sum_{\tau \le t}\,\lambda^{t-\tau}\,r^f_\tau (r^f_\tau)^\top\bigr]}$$

This is a positive trace-1 matrix — a density operator on the actor space. For block b,
the block frame uses only block-b actors; the global frame is N-dim, restricted to block
b via projection.

### 2.3 The diagnostic

$$\boxed{\;I_b(t) = 1 - F\Bigl(\rho_b^{(\lambda)}_t,\, \mathcal{N}\bigl[P_b\, \rho_g^{(\lambda)}_t\, P_b\bigr]\Bigr)\;}$$

where F is **Bures fidelity** `F(ρ, σ) = (tr √(√ρ σ √ρ))²`, `P_b` is the orthogonal
projector onto block-b actor space, and N renormalizes to trace 1.

### 2.4 Critical implementation note

(Brief box) If one *naively* uses the same residual stream for both ρ_b and ρ_g, the
diagnostic evaluates to identically zero (algebraic identity:
`N[P_b ρ_g P_b] = ρ_b` exactly when both are built from the same residuals). The
construction *requires* the two-different-streams interpretation: global-frame pooled-AR
residuals for ρ_g; block-frame block-AR residuals for ρ_b. See SEED_ERRATA.md §4 for the
algebraic proof; this is also why a "naively classical" reading of the diagnostic doesn't
exist — the construction needs the two-frame separation.

---

## 3. Theoretical interpretation: BRS quantum reference frames (~600 words)

**What this section does:** gives the framework that makes the Bures-fidelity choice
natural, and proves an invariance result.

### 3.1 BRS quantum reference frames (recall)

(Brief recap of BRS 2007 framework. Reference frames as group orbits; relative descriptions
of states; frame mismatch measured by the natural geometric distance on density operators.)

### 3.2 The global and block frames as BRS reference frames

The pooled-AR(1) model defines one global "frame" on the actor space; the block-AR(1)
model defines a frame per block. Each generates a density-operator description of the
residual covariance. The natural quantum-information measure of frame mismatch — for
density operators with unitary/orthogonal symmetry group — is the Bures fidelity.

### 3.3 Orthogonal-invariance theorem

**Theorem.** For any orthogonal transformation T ∈ O(N_b) acting on block-b actor
coordinates, the diagnostic I_b is invariant: I_b(T) = I_b.

*Proof sketch.* Bures fidelity is unitary/orthogonal invariant. Under T: ρ_b → T ρ_b T^⊤;
the block-projected ρ_g transforms identically; the Bures fidelity is unchanged by joint
congruence with orthogonal T.

**Verified numerically** (P7b in this work): 5 random orthogonal T transformations on
seed 1001, max |ΔF| = 4.4 × 10^{−16} (machine precision). General invertible T (not
orthogonal) breaks invariance, as expected from the Bures fidelity's symmetry group.

### 3.4 Why this matters

The orthogonal-invariance theorem grounds Bures as the *right* choice of distance for
this construction (within the BRS QRF framework). A reader who accepts BRS QRF gets a
principled reason for the diagnostic's specific form. A reader who doesn't can still
read the diagnostic operationally (as a covariance-distance with strong empirical
performance — see Section 5 on metric robustness).

---

## 4. Empirical validation: primary US panel (~600 words)

**What this section does:** the Phase-3 result on harp's primary panel.

### 4.1 Data: harp's experiment_a1

93 actors × 84 quarters, 10 rolling 5-year training windows ending 2015–2024. Block
partition (4 blocks):

| Block | Definition | Size |
|---|---|---|
| SEC_diversified | sector = "diversified" | 23 |
| LAYER_macro_inst | layer ∈ {0,1} | 11 |
| MERGED_tech_health | sector ∈ {technology, healthcare} | 25 |
| REMAINDER | else | 34 |

### 4.2 Per-block harp gain `ΔR²_b`

From harp's Stage-2-comparison table (iter6_4b.parquet, 10-year average):
- M2 (mixture) vs G1 (global-only): `ΔR²_b` ∈ {0.057, 0.040, 0.127, 0.000} for the
  four blocks respectively.
- M2 vs G0 (pooled baseline): `ΔR²_b` ∈ {0.034, 0.089, 0.254, 0.024}.

### 4.3 Diagnostic I_b averaged across the 10 windows

For λ = 0.99 (the strongest correlation; all λ ∈ {0.85, 0.90, 0.95, 0.99} give r ≥ 0.84):

| Block | I_b | ΔR² (M2-G1) |
|---|---|---|
| SEC_diversified | 0.0137 | +0.057 |
| LAYER_macro_inst | 0.0268 | +0.040 |
| MERGED_tech_health | 0.0438 | +0.127 |
| REMAINDER | 0.0011 | +0.000 |

### 4.4 Correlation

Pearson r vs M2−G1 = **+0.906**, vs M2−G0 = **+0.933**. Spearman ρ vs G0 = +1.0 (perfect
rank match).

### 4.5 Operational interpretation

- MERGED_tech_health: largest I_b AND largest gain. Block-AR ρ_b ≈ 0.1 (nearly white);
  pooled ρ_g ≈ 0.5. Global frame *overestimates* persistence; block-specific model
  rescues.
- REMAINDER: smallest of both. Block ρ_b ≈ pooled ρ. No frame mismatch, no gain.

---

## 5. Empirical validation: UK/EU held-out (~500 words)

**What this section does:** the P1 cross-panel result.

### 5.1 Data: harp's experiment_b1 (UK/EU)

109 actors × 60 quarters (2011Q2–2025Q4), 8 rolling test years 2017–2024. Block
partition: 3 active blocks (SEC_diversified is empty on UK/EU — no actors with
sector "diversified" in the European universe). Per-block sizes: macro_inst 9,
tech_health 32, REMAINDER 68.

### 5.2 Per-block harp gain on UK/EU

| Block | ΔR² (M2−G1) | ΔR² (M2−G0) |
|---|---|---|
| LAYER_macro_inst | +0.042 | **+0.234** |
| MERGED_tech_health | +0.022 | +0.005 |
| REMAINDER | +0.000 | +0.010 |

### 5.3 Diagnostic I_b on UK/EU (λ = 0.99)

| Block | I_b |
|---|---|
| LAYER_macro_inst | 0.081 |
| MERGED_tech_health | 0.018 |
| REMAINDER | 0.003 |

### 5.4 Correlation

Pearson r vs M2−G1 = **+0.929**. Pearson r vs M2−G0 = **+0.984**. **Spearman ρ vs M2−G1 = +1.000** (p = 0.0).

### 5.5 Mechanism invariance — the key cross-panel finding

The *block with the largest mismatch CHANGES* across panels:
- Primary (US): MERGED_tech_health (I_b = 0.044)
- UK/EU: LAYER_macro_inst (I_b = 0.081)

But the diagnostic *correctly tracks the change* on both panels. The phenomenon
(frame-mismatch predicts local-augmentation gain) is panel-invariant; the specific
instance is not. **This is stronger evidence than getting identical numerics on both
panels would be.** A reviewer asking "could this be a US-specific artefact?" gets a
clean answer.

---

## 6. Empirical validation: metric robustness (~400 words)

**What this section does:** the P2 result on alternative distance measures.

### 6.1 Three distances tested

- **Bures incompatibility:** 1 − F(ρ, σ). The default (Section 2.3).
- **Trace distance:** ½ tr|ρ − σ|. Classical-information-theoretic; an arbitrary
  alternative.
- **Quantum relative entropy:** S(ρ‖σ) = tr(ρ log ρ) − tr(ρ log σ). Asymmetric KL.

### 6.2 Result

Pearson r across all (panel × metric) combinations:

| Panel | Bures (vs G1 / G0) | Trace dist. (vs G1 / G0) | Rel. entropy (vs G1 / G0) |
|---|---|---|---|
| US primary | +0.91 / +0.93 | +0.82 / +0.75 | +0.93 / +0.96 |
| UK/EU | +0.93 / +0.98 | +0.98 / +0.92 | +0.93 / +0.99 |

**6/6 (panel × metric) combinations pass r ≥ 0.6.** Spearman ρ ∈ [+0.80, +1.00] across all.

### 6.3 What this means

The correlation is robust to the specific distance-measure choice. The diagnostic's
predictive content is in the *two-frame separation*, not in the specific quantum-information
distance. (Bures is principled per Section 3; the result holds for alternatives too.)

---

## 7. Discussion (~700 words)

**Subsections:**

### 7.1 What the diagnostic actually measures

The diagnostic answers: "How much does the global-frame residual covariance, restricted
to block b, disagree with the block-frame residual covariance for the same block?"

A block where the two frames disagree more is a block where the pooled model is
mis-specified — the local model corrects what the global one gets wrong.

### 7.2 Operational use

A practitioner with a panel and a candidate mixture architecture can compute I_b before
fitting any local model. Blocks with high I_b are the ones to invest local-modeling
effort on; blocks with low I_b are well-modeled by the global stage alone.

### 7.3 Small-N concerns and how the cross-panel result addresses them

The correlation is over 3-4 blocks per panel — formally underpowered (Pearson p ≈ 0.1
for n=4 with r=0.91; n=3 gives p ≈ 0.25 for r=0.93). A hostile reviewer can dismiss
the within-panel result. The cross-panel mechanism-invariance, combined with the
6/6 metric robustness, defends against this:

- 7 effective blocks total (4 + 3 across panels)
- The largest-mismatch block changes → not a single-block-driven correlation
- Spearman ρ = +1.00 on UK/EU; this is the strongest possible monotonic alignment

### 7.4 Limitations

- We average I_b over a 5-year EWMA window; the time-resolved version is not tested
  (open question).
- We test on two panels (US, UK/EU). Other panel structures (e.g., functional brain
  imaging, climate networks) are untested.
- The Spekkens-style "quantum-classical sector" hypothesis (where the diagnostic might
  detect contextuality-like signatures) is NOT supported by simple statistics on our
  data.
- The diagnostic does not predict the MAGNITUDE of harp gain, only the rank ordering
  reliably.

### 7.5 Theoretical companion

Paper 1 (companion) places the diagnostic-relevant Gaussian-information-theoretic
machinery (Petz recovery, log-det CMI on V_cov) in its full theoretical context. The
present paper relies on Paper 1 only for the BRS QRF framing in Section 3; the empirical
results are independent.

### 7.6 Reframing the harp story

harp's mixture-architecture gain is a *block-heterogeneity phenomenon*: some blocks are
poorly served by the pooled model and benefit from local refinement. The frame-incompatibility
diagnostic is a *pre-fit witness* for that heterogeneity. The two papers (Paper 1 + Paper 2)
together place harp's empirical finding in a quantum-information-theoretic framework
without compromising classical Gaussian rigor.

---

## 8. Conclusion (~200 words)

Single paragraph restating the empirical headline.

---

## Appendices (~1,200 words total)

- A. **Algorithm box.** Pseudocode for computing I_b given a panel and block partition.
  Inputs: residuals (or raw panel + frame definition); λ. Outputs: I_b per block per window.
- B. **Replication.** Code in `Phase-3/phase3_diagnostic.py` (primary) and
  `p1_uk_eu_validation.py` (UK/EU). Both run in < 1 second.
- C. **Why the literal seed §4 formula is zero.** The brainstorm-seed v2 §4 wrote the
  formula without specifying that ρ_g and ρ_b must use *different* residual streams; with
  identical streams, the formula is identically zero by an algebraic identity. We document
  the fix.
- D. **Bootstrap confidence intervals.** Per-block ΔR² bootstrap (1000 reps) and the
  corresponding I_b 1000-replicate distribution.

---

## What's done vs what needs work

**Done (in the existing artefacts):**
- All correlations computed (Phase-3, P1, P2).
- The orthogonal-invariance theorem (P7b — machine-precision verification on seed 1001).
- The scatter plots (Phase-3 `phase3_scatter.png`, P1 `p1_uk_eu_scatter.png`).

**Needs additional work:**
- Bootstrap CI on r per panel (~half-day).
- Operational explainer for each block (the "tech-health has block-ρ ≈ 0 while pooled is
  0.5" story) needs cleanup. ~half-day.
- Time-resolved I_b(t) within-window: not done. Should be added or explicitly deferred.
  ~1-2 days if done; ~0 if deferred.
- The "algorithm box" pseudocode: ~half-day.

**Total effort to first-draft submission:** ~1-2 weeks of focused writing.

---

## References (key citations)

- Roshka et al 2026 (harp paper): empirical anchor; the mixture-architecture gain we're
  predicting.
- Roshka 2026 (seam paper): structural theorem behind why blocks could matter
  (Theorem T2 cluster decomposition).
- Bartlett, Rudolph, Spekkens 2007 (Rev. Mod. Phys.): quantum reference frame theory.
  THE load-bearing prior art for Section 3.
- Uhlmann 1976: original Bures fidelity definition.
- Bhatia, Jain, Lim 2019: Bures-Wasserstein metric on the SPD cone.
- Paper 1 (companion): the Petz channel and the Gaussian-CMI grounding.

---

*End of Paper 2 outline. Companion: `paper1_petz_forecasting_outline.md`.*
