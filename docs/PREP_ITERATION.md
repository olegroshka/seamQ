# Prep-iteration sub-experiments (P1-P6) — consolidated summary

**Date:** 2026-05-16. **Status:** complete.

**Purpose.** Between completing Phase-1..Phase-4 and entering the Synthesis protocol
(S1-S5) for the executable 90-day plan, we ran six focused sub-experiments to convert
S2's "maybe-plan" uncertainties into evidence-grade inputs. This doc consolidates
P1-P6, since the artefacts span `Phase-2/` and `Phase-3/` folders.

For the overall research state, see `FINDINGS.md` (post-prep v2). For corrections to
the brainstorm seed, see `SEED_ERRATA.md` (post-prep v2). For navigation, see `INDEX.md`.

---

## Why this iteration

The first S2 synthesis (in conversation, not committed) flagged three uncertainty axes:

- **R1.** Phase-3 C5 was supported on the primary panel with n=4 blocks (Pearson p ≈ 0.09).
  Could it survive held-out validation and metric-choice changes?
- **R2.** Phase-2 found σ²_C ↔ I_2 structural identity on seed 1001 with ratio 0.943
  (close to 1). Was that generic, and was V_cov Heisenberg-positivity generic?
- **R3.** Was the Phase-2 finding prior art? Lami-Hirche-Adesso-Winter 2017 looked
  like the closest candidate framework — needed verification.

Plus one user-requested extra: a theoretical framework audit beyond the prior-art check
(Bregman / information geometry).

Total budget: ~1 day. Actual: ~3 hours of foreground work + ~9 minutes of agent wall time
for the two literature audits (P5, P6).

---

## P1 — UK/EU held-out validation of C5

**Script:** `Phase-3/p1_uk_eu_validation.py` · **Outputs:** `Phase-3/p1_uk_eu_results.json`, `Phase-3/p1_uk_eu_log.txt`, `Phase-3/p1_uk_eu_scatter.png` · **Runtime:** 0.66 s.

**Method.** Re-run the Phase-3 frame-incompatibility diagnostic on harp's
`experiment_b1` panel (UK/EU, 109 actors, 8 test years 2017–2024, 3 active blocks —
`SEC_diversified` is empty on the EU panel).

**Result — REPLICATED.**

| Quantity | Primary panel | UK/EU panel |
|---|---|---|
| Pearson r vs G1 (mixture − global-only) | +0.906 | **+0.929** |
| Pearson r vs G0 (mixture − pooled) | +0.933 | **+0.984** |
| Spearman ρ vs G1 | +0.800 | **+1.000** (p = 0.0) |
| Best λ | 0.99 | 0.99 / 0.85 |

**Crucial mechanism-invariance signal.** The block identified as having the *largest*
mismatch CHANGES across panels (primary: `MERGED_tech_health`; UK/EU: `LAYER_macro_inst`),
but the diagnostic correctly identifies it on both panels. The phenomenon is panel-invariant
even though the specific instance varies. This is *stronger* evidence than getting identical
numerics on both panels would be.

**Verdict.** C5 graduates from "suggestive on single small-N panel" to "replicated on
two independent panels with consistent qualitative ranking". Phase-4/4c's small-N
concern is partly addressed (combined n=7 effective blocks vs n=4 single-panel).

---

## P2 — Distance-measure sensitivity

**Script:** `Phase-3/p2_distance_measure_sensitivity.py` · **Outputs:**
`Phase-3/p2_distance_sensitivity_results.json`, `Phase-3/p2_distance_sensitivity_log.txt`
· **Runtime:** 0.28 s.

**Method.** Re-run the diagnostic on both panels with three distance measures in place
of Bures fidelity:
- D1 = 1 − F_Bures (the original Phase-3 definition)
- D2 = ½ tr|ρ_b − σ| (trace distance)
- D3 = S(ρ_b ‖ σ) (quantum relative entropy)
where σ = N[P_b ρ_g P_b].

**Result — ROBUST.** All 6/6 (panel × metric) combinations give Pearson r ≥ 0.6:

| Panel × Metric | Bures (vs G1 / G0) | Trace dist. (vs G1 / G0) | Rel. entropy (vs G1 / G0) |
|---|---|---|---|
| Primary US | +0.91 / +0.93 | +0.82 / +0.75 | +0.93 / +0.96 |
| UK/EU | +0.93 / +0.98 | +0.98 / +0.92 | +0.93 / **+0.99** |

Spearman ρ between +0.80 and +1.00 for all combinations.

**Verdict.** C5 is robust to the choice of distance measure. Phase-4/4c's O2 objection
("Bures fidelity is arbitrary") is empirically addressed.

---

## P3 — Generic-K V_cov Heisenberg-positivity sweep

**Script:** `Phase-2/p3_p4_generic_K_sweep.py` (shared with P4) · **Outputs:**
`Phase-2/p3_p4_results.json`, `Phase-2/p3_p4_log.txt`, `Phase-2/p3_heisenberg_scatter.png`
· **Runtime:** 0.94 s · **Instances:** 600 (150 per K ∈ {4, 6, 8, 12}).

**Method.** Generate stable VAR(1) instances numerically: A_raw ∼ Gaussian, rescaled
to target ρ ∈ [0.1, 0.95]; Σ_ε = WW^⊤ + 0.1 I with W ∼ Gaussian; Σ_f from
`scipy.linalg.solve_discrete_lyapunov`. Build V_cov, compute min eigenvalue of
V_cov + iΩ/2 and the smallest Williamson symplectic eigenvalue. Pass: min ν ≥ 1/2.

**Result — KILLS the bosonic-V_cov framing.**

| K | Heisenberg-positive |
|---|---|
| 4 | 53 / 150 = **35.3%** |
| 6 | 44 / 150 = 29.3% |
| 8 | 32 / 150 = **21.3%** (worst) |
| 12 | 44 / 150 = 29.3% |
| **All** | **173 / 600 = 28.8%** |

Range of `min ν(V_cov)`: [0.108, 1.915]. Heisenberg bound is 0.5.

**Verdict.** Phase-4/4a O1 ("V_cov is generally not a valid bosonic covariance") is
**empirically confirmed**. Seed 1001's Heisenberg-positivity (`min ν = 0.981`) was
non-generic — 71% of random stable VAR(1) instances FAIL. The brainstorm seed v2 §B1
explicitly anticipated this risk; the prep iteration converts the anticipation into
a measurement.

**Implication for the program.** The "V_cov as bosonic state" interpretation is dead
as a structural finding. But (and this is critical) **the Phase-2 Path β identification
σ²_C ↔ Gaussian log-det CMI does NOT require V_cov to be a bosonic state.** The LHAW
2017 Theorem 2 (see P5) holds for any positive V_ABC — no symplectic structure needed.
**The right framework for σ²_C is classical Gaussian recoverability theory, not bosonic
quantum information.**

---

## P4 — σ²_C / I_2 ratio scaling

**Script:** same as P3 · **Outputs:** `Phase-2/p3_p4_results.json`, `Phase-2/p4_ratio_scaling_scatter.png`.

**Method.** For each of the 600 instances, compute:
- σ²_C = (1/N_total) tr[ΔVar_REM]
- I_2 = ½ log det[I + ΔVar_REM · (Σ_ε)_REM⁻¹]
- M = ΔVar_REM · (Σ_ε)_REM⁻¹
- ratio σ²_C / I_2
- λ_max(M) (signal strength proxy)
- Linear approximation accuracy: |I_2 − ½ tr(M)| / |I_2|

**Result — Phase-2's "ratio ≈ 1" was seed-specific.**

| λ_max(M) bin | n | mean ratio | std ratio | linear-approx median rel.err |
|---|---|---|---|---|
| [0, 0.01) | 18 | 1.77 | 1.00 | 0.003 |
| [0.01, 0.05) | 81 | 1.55 | 0.91 | 0.013 |
| [0.05, 0.10) | 53 | 1.40 | 0.66 | 0.032 |
| [0.10, 0.30) | 92 | 1.28 | 0.70 | 0.069 |
| [0.30, 0.60) | 82 | 1.37 | 0.86 | 0.172 |
| [0.60, 1.00) | 50 | 1.61 | 0.81 | 0.269 |
| ≥ 1.00 | 224 | 2.28 | 1.50 | 0.827 |
| **All** | **600** | **1.75** | **1.20** | — |

Overall ratio range: [0.17, 12.5].

**Verdict — refines Phase-2.** The σ²_C / I_2 ratio is NOT a fixed constant. Seed 1001's
ratio 0.943 was a 1-σ outlier toward 1 (the population is centred at ~1.75). What IS
exact:

- The Phase-2 closed-form Schur identity `I_2 = ½ log[det Cov(C|B) / det (Σ_ε)_REM]`
  holds in every instance (verified to machine precision; not re-reported).
- The weak-signal Taylor expansion `I_2 ≈ ½ tr(M)` works at <1% relative error when
  `λ_max(M) < 0.01`; degrades to 83% error at `λ_max ≥ 1`.

So the structural identification is *not* "σ²_C and I_2 are numerically close" — it's
"σ²_C and I_2 are the trace-linear and log-det functionals of the same Schur-complement
matrix, exactly related by a log-det Bregman gap" (see P6). The Phase-2 framing of
"ratio close to 1" was an over-reading of a single instance.

---

## P5 — Lami-HAW 2017 prior-art audit (agent)

**Audit document:** `Phase-3/p5_lami_haw_prior_art_audit.md` (15 KB, ~1500 words).
**Runtime:** ~3.5 minutes wall (background agent).

**Method.** Background agent (general-purpose) used WebSearch + WebFetch to locate the
Lami-Hirche-Adesso-Winter 2017 paper, verify the theorem statement, and compare to our
Phase-2 Path β identity.

**Key findings:**

1. **Paper:** Lami, Hirche, Adesso, Winter (2017), *"From log-determinant inequalities
   to Gaussian entanglement via recoverability theory"*, **arXiv:1703.06149**
   (IEEE Trans. Inf. Theory 63(11):7553–7568). (Our brief's guess of 1703.02555 was off.)

2. **Theorem 2 in §III** gives the five-way equivalence:

   log-det CMI vanishing ⇔ Schur saturation ⇔ block-diagonal precision ⇔ off-diagonal
   `X = Y C^{-1} Z^T` ⇔ existence of a classical Gaussian Petz recovery map.

   Holds for any `V_ABC > 0` — no symplectic constraint needed.

3. **Mapping is direct** under `(A, B, C) → (past_LOC, past_REM, present_REM)`. Our
   Phase-2 identity is essentially their Theorem 1(1) (Schur reduction) + Theorem 2.

4. **What Phase-2 adds beyond LHAW:**
   - (a) The trace-dual: σ²_C = (1/N) tr[ΔVar_REM] — LHAW only computes the log-det side.
   - (b) Explicit weak-signal Taylor on eigenvalues of M = ΔVar (Σ_ε)_REM⁻¹.
   - (c) **Dynamical reading**: the LHAW Petz recovery map IS the VAR(1) one-step forecast
     restricted to REM. This is the most paper-worthy contribution.
   - (d) σ²_{C,cross} signature mismatch with QCMI as a sharp obstruction to B1b.

5. **Recommended B1 framing:** Hybrid of (b)+(c) — lead with the trace-dual + dynamical
   Petz=forecast reading. The "first forecasting application of LHAW" angle is real but
   should be a subordinate clause.

**Adjacent literature flagged:** Adesso-Girolami-Datta 2012 (arXiv:1203.5116); Lami-Das-Wilde
2017 (arXiv:1702.04737) for the bosonic Petz map; Sutter-Berta-Tomamichel for universal
recovery maps; Datta-Wilde 2015 for quantum-CMI exact-Markov; Lami-Adesso-Hiroshima 2016
as the direct precursor.

**Open item flagged by agent:** the PDF was password-protected; theorem numbering should
be re-verified locally before paper submission.

---

## P6 — Bregman / info-geometry framework audit (agent)

**Audit document:** `Phase-3/p6_bregman_info_geometry_audit.md` (20 KB, ~1850 words).
**Runtime:** ~5 minutes wall.

**Method.** Background agent audited Bregman-divergence theory on the SPD cone, with
specific focus on whether σ²_C and I_2 fit a clean "Legendre-dual coordinates" framing.

**Key findings:**

1. **Burg / log-det Bregman framework is real and well-cited** (Dhillon-Tropp 2007 SIMAX;
   Cichocki-Cruces-Amari 2015 *Entropy*; Nielsen 2020 *Entropy*). F(X) = −log det X is
   the convex generator on the SPD cone; ∇F(X) = −X⁻¹; D_ld(X‖Y) = tr(XY⁻¹) − log det(XY⁻¹) − n,
   which equals 2·KL(N(0,X)‖N(0,Y)).

2. **Our Phase-2 "Legendre-dual coordinates" framing was overclaim.** σ²_C and I_2 are
   *two functionals of one Bregman displacement* `A → B = A + ΔVar_REM`, not
   `(θ, η = ∇F(θ))` dual coordinates of one point. The defensible exact statement:

   $$I_2 = \tfrac{1}{2} \mathrm{tr}(M) - \tfrac{1}{2} D_\text{ld}(B \| A), \quad M = \Delta\mathrm{Var}_\text{REM}\cdot A^{-1}.$$

   σ²_C is proportional to tr(ΔVar_REM) = tr(M·A), the trace-linear part of the same
   Bregman gap. The weak-signal Taylor is the 1st-order term of the Bregman expansion.

3. **The Gaussian-CMI reading of I_2 is bulletproof** (Geweke 1982/84 entropy decomposition;
   Adesso-Girolami-Serafini 2012 for Rényi-2 caveat — for Gaussians Rényi-2 CMI = Shannon CMI,
   so the "Rényi-2" label is technically correct but not load-bearing).

4. **Bures-Wasserstein is a sibling, not a special case, of log-det Bregman.** BW is
   symmetric W₂ between Gaussians; D_ld is asymmetric (= KL). Bridging them needs
   entropy-relaxed OT (Amari et al. 2018).

5. **Reviewer pushback to expect:**
   - "Legendre-dual coordinates" is the wrong phrase — use "trace-linear and log-det
     functionals of one Bregman displacement, both generated by Burg potential F = −log det".
   - σ²_C is **not** affine-invariant whereas I_2 is, so "joint forecast information
     invariant" is overclaimed.
   - Asymmetry direction matters (Stein direction D_ld(B‖A) vs D_ld(A‖B)).
   - The Schur-complement origin of ΔVar_REM should appear as an explicit lemma.

6. **Recommended headlines** (in increasing ambition):
   - Safe: "Partitioned-VAR forecast-variance differentials and Gaussian CMI are the
     trace-linear and log-det functionals of the same Schur-complement SPD displacement,
     related by the Stein / log-det Bregman divergence on the affine-invariant
     Fisher–Burg manifold."
   - Ambitious (defensible with caveats spelled out): "Forecast-variance differentials
     are dually related to Gaussian Rényi-2 conditional MI on the Burg-entropy SPD manifold."

7. **Best alternative framing** if Bregman gets pushed back: affine-invariant Riemannian
   (= Gaussian Fisher) metric on the SPD cone. σ²_C is Euclidean norm of ΔVar_REM; I_2 ≈
   (1/2)‖M‖²_Fisher to leading order. Same content, no Legendre vocabulary.

---

## Net updates to S2 from the prep iteration

| Original S2 (v1) item | Updated S2 (v2) status |
|---|---|
| R1: C5 underpowered (n=4) | **Resolved positively** — replicated on UK/EU (n=3 + n=4 = 7 effective blocks), metric-robust |
| R2: B1 half-paper risk | **Resolved with reframing** — B1 paper is viable with classical-Gaussian Bregman framing; bosonic V_cov framing dropped |
| R3: Lami-HAW prior art unclear | **Resolved positively** — LHAW 2017 Theorem 2 = our Schur saturation/Petz equivalence; we add the trace dual + dynamical Petz=VAR-forecast reading |
| (new) B1 bosonic claim | **Dead** — V_cov is Heisenberg-positive in only 29% of random instances (P3) |
| (new) Phase-2 ratio ≈ 1 | **Was seed-1001-specific** — population ratio mean 1.75, std 1.20 (P4) |
| (new) Bregman framing | **Refined** — "trace-linear + log-det functionals of one Bregman displacement", not "Legendre-dual coordinates" |

---

## Next steps

Per the executable protocol §3, S2 (v2) is now decisively positive on R1, has reframed R2,
and confirmed R3. We can now proceed to S3 (decision tree → kept conjectures), S4
(adversarial-input responses), and S5 (executable plan).

Before S3, two correction items:

- **Phase-2 report needs editing** to note V_cov Heisenberg-positivity is seed-1001-specific
  and that the ratio σ²_C / I_2 = 0.943 was an outlier, not a structural constant. See
  the §16 "Post-Phase-2 corrections" section appended to that file.
- **Brainstorm seed v2 §B1** needs an erratum capturing that "V_cov is a valid bosonic
  covariance" is not generic; the Gaussian-CMI framework supersedes the bosonic one.
  See `SEED_ERRATA.md` §B1 additions.

---

*End of prep-iteration consolidated summary. All artefacts are committed to the repo.
Total prep iteration runtime: ~3 hours of foreground + ~9 minutes of background-agent
wall time.*
