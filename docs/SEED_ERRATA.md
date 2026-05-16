# Brainstorm seed v2 — errata and clarifications discovered during implementation

**Companion to** `seam_harp_quantum_brainstorm_seed_v2.md` (v2, 2026-05-16).

**Status:** working errata sheet. Items below were uncovered during Phase-2 (symbolic
verification at K=4 seed 1001) and Phase-3 (empirical density-matrix diagnostic on harp's
residuals). Input for any future v3 of the brainstorm seed.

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

*End of errata. Append new items below as they emerge during Phase-3 follow-on,
Phase-5/Phase-6, or any future seed v3 work.*
