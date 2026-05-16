# Brainstorm seed v2 — errata and clarifications discovered during implementation

**Companion to** `seam_harp_quantum_brainstorm_seed_v2.md` (v2, 2026-05-16).

**Status:** working errata sheet. Items below were uncovered during Phase-2 (symbolic
verification at K=4 seed 1001), Phase-3 (empirical density-matrix diagnostic on harp's
residuals), and the **prep-iteration probes P1-P6** (see `PREP_ITERATION.md`).
Input for any future v3 of the brainstorm seed.

Each item is graded:

- **🛑 BLOCKER** — the seed as written is mathematically incorrect or incoherent; v3 MUST
  fix this.
- **⚠ CLARIFY** — the seed is ambiguous; v3 SHOULD pin down the intent.
- **ℹ NOTE** — the seed is fine but a finding from implementation deserves recording.

---

## §4 (Phase 0 / density-matrix diagnostic)

### 🛑 BLOCKER: the formula `I_b(t) = 1 − F(ρ_b, N[P_b ρ_g P_b])` is identically zero if read literally

Algebraic identity (verified in `Phase-3/phase3_diagnostic.py` and explained in the
Phase-3 report §1):

Let `M_g = Σ_τ λ^(t-τ) r_τ r_τ^⊤`, `T_g = tr(M_g)`, so `ρ_g = M_g / T_g`.
The block submatrix `P_b M_g P_b = Σ_τ λ^(t-τ) r_{b,τ} r_{b,τ}^⊤ = M_b`. Renormalizing:

$$\mathcal{N}[P_b\,\rho_g\,P_b] \;=\; \frac{M_b/T_g}{\mathrm{tr}(M_b)/T_g} \;=\; \frac{M_b}{T_b} \;=\; \rho_b$$

⇒ `F(ρ_b, N[P_b ρ_g P_b]) = F(ρ_b, ρ_b) = 1` ⇒ `I_b ≡ 0` for every (b, t, λ).

**Fix.** Per seed §3 ("Stage 1 estimates a hidden state shared across all actors … Stage
2 estimates hidden states block-specific"), the two density operators must be built from
**different residual streams**:

- `ρ_g` ← EWMA outer product of **global-frame** residuals (pooled-AR(1)).
- `ρ_b` ← EWMA outer product of **block-frame** residuals (block-specific AR(1)),
  restricted to block b.

Then the diagnostic measures how much the global frame's residual covariance — restricted
to block b — disagrees with the block frame's residual covariance on the same block.

**With this fix**, the diagnostic *correctly identifies* the block with the largest harp
gain (Pearson r = +0.91; Spearman ρ = +1.00; see Phase-3 report). The intuition the seed
articulates in §4 is correct; only the formula is wrong.

**Recommended v3 text (§4 first paragraph):**

> For block $b$, define:
> - the **global-frame** state: $\rho_g^{(\lambda)}_t = M_g/T_g$ where $M_g$ is the EWMA
>   outer product of *pooled-AR(1)* residuals over **all** actors;
> - the **block-frame** state: $\rho_b^{(\lambda)}_t = M_b/T_b$ where $M_b$ is the EWMA
>   outer product of *block-specific-AR(1)* residuals over actors in block $b$.

> Then $I_b(t) = 1 - F(\rho_b, \mathcal{N}[P_b \rho_g P_b])$.

### ℹ NOTE: which mixture-vs-baseline ablation is `ΔR²_b`?

§4 says "per-block harp gain $\Delta R^2_b$" but does not specify the baseline. In harp's
notation:

- M2 = mixture (local PCA+ridge per block + global for REMAINDER)
- G1 = global always-on augmentation
- G0 = pooled AR baseline (no augmentation)

The Phase-3 implementation reports both `M2 − G1` and `M2 − G0`. Both give r ≥ 0.84 at
all λ; the M2 − G0 comparison gives a perfect Spearman rank correlation. Either is
defensible. The seed should specify.

---

## §B1 (Branch B1 / σ²_C as Gaussian-QI quantity)

### ⚠ CLARIFY: which bipartition is "canonical"?

The seed §B1 says σ²_C ↔ Gaussian-QI invariant "at the (REM-past, REM-present)
bipartition of V_cov". Phase-2 found this fails as a literal identity (the trace-vs-log-det
functional dichotomy is irreducible). Path β tested the **joint-vs-restricted conditional**
bipartition: A = past LOC, B = past REM, C = present REM, and the conditional Rényi-2 MI
`I_2(A:C|B)` IS the dual functional of σ²_C through the same Schur-complement matrix.

**Recommended v3 amendment:**

The "canonical bipartition" for B1 should be **the joint-vs-restricted conditional
bipartition** (`past_LOC : present_REM | past_REM`), NOT the (`REM-past, REM-present`)
bipartition. The latter throws away the LOC subsystem — the very thing whose information
advantage σ²_C measures.

### ℹ NOTE: B1 succeeds in a *structural* sense, not a literal-equality sense

The strong form of B1a ("σ²_C = some Gaussian-QI invariant up to a known function") is
**false** at K=4 seed 1001. The weaker structural form holds **exactly**:

> σ²_C and `I_2(past_LOC : present_REM | past_REM)` are dual scalar functionals (trace,
> log-det) of the *same* Schur-complement matrix ΔVar_REM. Verified by an exact algebraic
> identity (Phase-2 report §10).

v3 should rephrase B1a to target this structural form rather than literal equality.

### ⚠ CLARIFY: V_cov's lower-right block

§B1's V_cov is `[[Σ_f, Σ_f A^⊤], [A Σ_f, Σ_f]]` — the stationary two-time covariance. The
seam paper's own Schur-complement matrix has `A Σ_f A^⊤` in the lower-right (the
*forecast-variance* matrix, not the stationary one). The Phase-4 adversarial review (4a)
flagged this as a "B1 conflates three different objects". Phase-2 Path β resolves the
confusion: the relevant object is `ΔVar_REM = Cov(present_REM | past_REM) − (Σ_ε)_REM`,
which sits inside V_cov via the Schur identity, but is NOT the lower-right block. The seed
v3 should make this distinction explicit.

---

## §B1b (Petz recovery / quantum Markov chain on cluster cross-term)

### 🛑 BLOCKER (signature mismatch): σ²_{C,cross} is signed; QCMI is non-negative

Phase-2 §9 found at K=4 seed 1001:

- σ²_{C,cross} = **−0.01699** (negative — LOC blocks anti-correlate through REM)
- I_2(L_1 : L_2 | REM) = +0.0867 (non-negative by Cauchy-Schwarz)
- I_vN(L_1 : L_2 | REM) = +0.0813 (non-negative by strong subadditivity)

Two functionals with *opposite* signature properties cannot be proportional under any
single scalar. B1b's strong form ("σ²_{C,cross} ↔ QCMI") fails.

**Possible recovery (open Q-B1b):** σ²_{C,cross} might be expressible as a *difference*
of conditional MIs (e.g., `I_2(LOC_j : present_REM | past_REM) − I_2(LOC_j : present_REM | LOC_k, past_REM)`)
which CAN be signed. v3 should reframe B1b around this difference structure rather than
direct equality.

---

## §6 (falsifiable conjectures table)

### ℹ NOTE: C1's "tractable in 1 week" timeline calibrated

Phase-2 took the same single session (~3 hours wall clock) to: build V_cov, test
Heisenberg positivity, compute Williamson eigenvalues, Rényi-2 MI, Adesso-Datta discord
(both block and mode orderings), QCMI at the tripartite split, AND find/verify the Path β
structural identification. Total compute: 0.02 s.

⇒ The "1 week (B1 MVP)" estimate was very conservative. The bottleneck is *thinking
through which bipartition*, not running the symbolic computations.

### ℹ NOTE: C5's "2–3 days" timeline calibrated

Phase-3 was implemented in ~2 hours including locating harp's residual format,
implementing the diagnostic, discovering the literal-formula-is-zero issue,
reformulating with two residual streams, and writing the report. Total compute: 0.64 s.

⇒ "2–3 days" is also conservative if harp's outputs are accessible. The Q-iv to Q-vii
robustness checks (distance-measure sensitivity, UK/EU validation, time-resolved I_b,
negative-control ablation) add another half-day each.

---

## §7 (negative space)

### ℹ NOTE: a non-obvious thing that *does* hold

§7 says "NOT 'entanglement = correlation, therefore quantum gives a better forecast'".
True for the *prediction* direction. But Phase-3 found that a *quantum-information primitive
(Bures fidelity on EWMA density operators)* DOES diagnose harp's per-block local-augmentation
gain with high accuracy. That's a different claim: it's not that quantum gives a *better
forecast*, but that quantum-information vocabulary *correctly identifies which classical
forecasting architectures will help on which blocks*. Worth surfacing in v3 as a
clarification: the seed program's *operational* value is in this diagnostic / identification
role, not in displacing classical forecasters.

---

## §10 (90-day sequence) — calibration updates

| Original estimate | Calibrated from implementation |
|---|---|
| Days 1–3: Phase 0 | ~3 hours (Phase-3); could expand to 1–2 days if Q-iv to Q-vii robustness checks are run |
| Days 4–10: B1 MVP | ~3 hours (Phase-2 at K=4); add 1 day for Q-i/Q-ii generic-K sweep |
| Days 11–17: B1b cluster test | partially done in Phase-2 §9; the strong form is dead, the difference-of-CMIs reframing is open |

The decision tree in §10 ("If C5 true and C1 true → continue all branches") fires
positively given Phase-2 + Phase-3 results. The "C1 true" branch is true *in the Path β
structural form*, not the literal form.

---

## Process observations (for the seed's authors)

### ℹ NOTE: writing a research-spec doc + an executable-protocol doc was the right move

The two-doc structure (`seam_harp_quantum_brainstorm_seed_v2.md` = spec;
`seam_harp_quantum_executable_protocol.md` = workflow) worked well. The spec gives
direction; the protocol gives sub-tasks. Phase-2 and Phase-3 are tight executions of
specific protocol prompts (Prompt 2 and Prompt 3 respectively). v3 of the spec should
preserve this separation.

### ℹ NOTE: errata-while-implementing is itself research output

The two BLOCKERs above (literal §4 formula = 0; B1b signature mismatch) are
*publishable* findings. They sharpen the brainstorm seed into precise mathematical
claims. A future v3 (or, more naturally, a "implementation report" companion paper)
should preserve them as discoveries, not bury them.

---

# Additions from the prep-iteration probes (P1-P6) — 2026-05-16

See `PREP_ITERATION.md` for full context. The following items materially change
how the seed v2 should be read.

## §B1 (V_cov as bosonic covariance matrix)

### 🛑 BLOCKER: V_cov is NOT generically a valid bosonic covariance matrix

**Empirical evidence (P3 sweep):** 600 random stable VAR(1) instances at K ∈ {4, 6, 8, 12}.

| K | Heisenberg-positive |
|---|---|
| 4 | 35.3% |
| 6 | 29.3% |
| 8 | 21.3% |
| 12 | 29.3% |
| **All** | **28.8%** |

The seed v2 §B1 says: "Construct V_cov ... promoted to a valid bosonic covariance matrix
via Heisenberg-positive symmetrization, e.g. adding iΩ/2 where Ω is the symplectic form,
or applying a specific symplectic dilation".

This wording is doubly problematic:

1. **The Heisenberg condition `V_cov + iΩ/2 ⪰ 0` is a constraint to check, not an
   operation to apply.** Phase-4/4a O1 pointed this out as a logic error in the seed;
   P3 makes it empirical: most random VAR(1) instances fail the constraint.

2. **No "additive symmetrization" generically fixes a failing V_cov.** Adding cI (vacuum
   noise) can in principle make V_cov + cI + iΩ/2 ⪰ 0, but the modified V_cov no longer
   matches σ²_C (the Schur complement changes; the added noise floor dominates as c grows).
   This is the obstruction theorem 4a O1 spelled out.

**Recommended v3 amendment:**

Drop the "bosonic covariance" interpretation of V_cov as a *structural* claim. Replace
with: "the stationary two-time covariance V_cov is a positive-definite real matrix; for
the subset of (A, Σ_f) where V_cov is also Heisenberg-positive, it admits a bosonic
Gaussian state interpretation — but this is *not* the load-bearing structure. The
Phase-2 Path β identification of σ²_C with the Gaussian log-det conditional MI
`I_2(past_LOC : present_REM | past_REM)` is valid for any positive V_ABC; see Lami-HAW
2017 Theorem 2 (arXiv:1703.06149). No bosonic structure needed."

**Implication for B1 paper framing.** The headline becomes "Forecast-variance differentials
as the trace-linear dual of Gaussian Rényi-2 conditional mutual information on the
Burg-entropy SPD manifold" — fully classical Gaussian information geometry, with the
quantum-information vocabulary as motivation/cross-reference, not load-bearing structure.

### ⚠ CLARIFY: the σ²_C / I_2 ratio is NOT a fixed constant

**Empirical evidence (P4 sweep, same 600 instances):** mean ratio 1.75 ± 1.20,
range [0.17, 12.5]. Seed 1001's 0.943 was a 1σ outlier on the low side.

The Phase-2 report §10 framed the seed-1001 ratio 0.943 as suggesting "σ²_C ≈ I_2" (or
that they were "structurally close"). P4 shows this framing was a one-instance artifact.

**What IS exact across all 600 instances:**

- The closed-form Schur identity `I_2 = ½ log[det Cov(C|B) / det (Σ_ε)_REM]` (verified
  in every instance to machine precision).
- The weak-signal Taylor `I_2 ≈ ½ tr[M]` works at < 1% relative error when
  `λ_max(M) < 0.01`, degrading to ~83% at `λ_max ≥ 1`.

**Recommended Phase-2 report correction.** Phase-2 §10's "ratio 0.943" framing should
be replaced by the exact Bregman-gap formula
`I_2 = ½ tr(M) − ½ D_ld(B‖A)` with `D_ld` the log-det Bregman divergence (see
`Phase-3/p6_bregman_info_geometry_audit.md`). σ²_C and I_2 are NOT "approximately equal";
they are "trace-linear and log-det functionals of the same Bregman displacement".

## §B1 (prior art)

### ℹ NOTE: Lami-Hirche-Adesso-Winter 2017 (arXiv:1703.06149) is the closest prior art

The seed §B1 conjectures a Gaussian-QI identification for σ²_C but cites only Adesso-Datta
2010 and Giorda-Paris 2010 (bosonic Gaussian discord). **The structural theorem we actually
need is LHAW 2017 Theorem 2** (P5 audit; `Phase-3/p5_lami_haw_prior_art_audit.md`):

For any tripartite positive matrix V_ABC = [[A, X, Y; X^T, B, Z; Y^T, Z^T, C]], the
log-det conditional MI satisfies

`I_ld(A:C | B) = 0  ⇔  X = Y C⁻¹ Z^T  ⇔  Schur saturation  ⇔  block-diagonal (V_ABC)^{-1}  ⇔  classical Gaussian Petz recovery from B exists`

Under the mapping (A, B, C) → (past_LOC, past_REM, present_REM), this is exactly our
Path β.

**What Phase-2 adds beyond LHAW:** (a) the trace-dual `σ²_C = (1/N) tr[ΔVar_REM]`,
(b) explicit weak-signal eigenvalue Taylor expansion, (c) recognition that **the LHAW
classical Gaussian Petz map IS the VAR(1) one-step forecast restricted to REM** —
a dynamical reading of an algebraic equivalence, and arguably the most paper-worthy
single contribution, and (d) the σ²_{C,cross} signature mismatch with QCMI as a sharp
obstruction to B1b's strong form.

**Recommended v3 amendment.** §B1 should cite LHAW 2017 explicitly as the structural
backbone, and §B1b should reflect that the bosonic von-Neumann QCMI is strictly stronger
than the classical Gaussian log-det CMI (Petz-Pitrik); only the classical-Gaussian Petz
recovery is operationally available here.

## §B1 (Bregman / information-geometry framing)

### ⚠ CLARIFY: σ²_C and I_2 are "trace-linear and log-det functionals of one Bregman displacement", NOT "Legendre-dual coordinates"

The Phase-2 report §10 used the phrase "dual coordinates" / "Legendre-dual" to describe
the σ²_C ↔ I_2 relationship. The P6 audit (`Phase-3/p6_bregman_info_geometry_audit.md`)
flags this as overclaim:

- (θ, η = ∇F(θ)) "Legendre-dual coordinates" describe ONE point in two coordinate
  systems on the SPD manifold.
- σ²_C and I_2 describe TWO functionals of ONE Bregman DISPLACEMENT (A → B = A + ΔVar_REM).

The defensible exact statement (Burg potential F = −log det X):

`I_2 = ½ tr(M) − ½ D_ld(B ‖ A),  with  M = ΔVar_REM · A⁻¹,  D_ld = log-det / Stein Bregman divergence`

σ²_C is proportional to `tr(ΔVar_REM) = tr(M · A)`, which is the trace-linear part of
the same Bregman gap.

**Recommended Phase-2 report correction.** Phase-2 §10/§14 references to "Legendre-dual
coordinates" should be replaced by "trace-linear and log-det functionals of the same
Schur-complement displacement on the affine-invariant Fisher–Burg manifold".

**Reviewer pushback flagged by P6:**

- σ²_C is NOT affine-invariant on SPD; I_2 IS. Calling σ²_C a "forecast information
  *invariant*" overclaims.
- Asymmetry direction matters: `D_ld(B‖A) ≠ D_ld(A‖B)`. The Stein direction (KL of B
  relative to A) is the right one given the dynamical Petz=forecast reading.

## §4 (Phase 0 diagnostic — validation update)

### ℹ NOTE: C5 replicated on UK/EU and is metric-robust

The seed §4 conjectures C5: `I_b` correlates with `ΔR²_b` at r ≥ 0.6. After Phase-3 on
the primary panel and P1-P2 on UK/EU + with three distance measures:

| Test | Result | Pearson r |
|---|---|---|
| Phase-3 / primary US / Bures | PASS | +0.91 |
| P1 / UK/EU / Bures | PASS | +0.93 (Spearman ρ = +1.00) |
| P2 / primary / trace dist | PASS | +0.82 |
| P2 / primary / rel. entropy | PASS | +0.96 |
| P2 / UK/EU / trace dist | PASS | +0.98 |
| P2 / UK/EU / rel. entropy | PASS | +0.99 |

**6/6 (panel × metric) combinations pass.** Cross-panel mechanism-invariance is strong
(the largest-mismatch block changes across panels but the diagnostic tracks it). C5 is
not just satisfied — it's **robust**.

## §B1b (the Petz / cluster cross-term claim)

### 🛑 BLOCKER (restated, now reinforced by Petz-Pitrik prior art): the bosonic QCMI is strictly stronger than the classical Gaussian log-det CMI

The seed §B1b conjectures `σ²_{C,cross} = 0  ⇔  HJPW quantum Markov chain condition`.

Three pieces of evidence against the strong form:

1. **Signature mismatch.** σ²_{C,cross} is signed (negative on seed 1001); QCMI is
   non-negative. Proven obstruction at K=4 (Phase-2 §9).

2. **Petz-Pitrik 2018+** (Phase-1/1b) explicitly show the CCR/quasi-free quantum Markov
   condition is strictly stronger than the classical Gaussian one. They also give an
   example where the classical Gaussian Markov condition is *not* sufficient for the
   quantum one.

3. **The LHAW Theorem 2 Petz recovery (P5)** gives only the *classical* Gaussian Petz
   recovery, not the bosonic von-Neumann one. So even the "operational Petz" content
   the seed promised is classical-Gaussian flavor, not quantum-Markov-chain flavor.

**Recommended v3 amendment.** §B1b should be reframed in one of two ways:

- (modest) "σ²_{C,cross} vanishing iff the classical Gaussian Petz recovery from
  past_REM to (past_full, present_REM) is exact", citing LHAW Theorem 2.
- (open question) "σ²_{C,cross} as a *difference* of conditional MIs that can be signed",
  if a clean formulation can be found.

Either form drops the "quantum Markov chain / HJPW / operational recoverability stronger
than classical" headline.

---

*End of errata v2. Next iteration: capture any additional findings from Phase-5
calibration (effort vs reality) and Phase-6 synthesis.*
