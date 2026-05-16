# seamQ — current research findings (rollup)

**Last updated:** 2026-05-16 (after Phase-2 Path β + Phase-3 C5).

This doc is a one-page rollup of the headline findings across all completed phases. It
exists so a new session can read a single page and know *what we've established* without
reading the four full phase reports. For the broader workspace map, see `INDEX.md`.

---

## Verdict so far

**Both upstream gates pass. The brainstorm-seed program is GREEN.**

| Gate | Phase | Status |
|---|---|---|
| C5 (empirical density-matrix diagnostic on harp) | Phase-3 | **PASS** (Pearson r ≈ +0.91 / Spearman ρ = +1.00) |
| B1 feasibility (V_cov is Heisenberg-positive without ad-hoc lift) | Phase-2 | **PASS** at K=4 seed 1001 (generic-K open) |
| B1a (σ²_C as a Gaussian-QI invariant, structural form) | Phase-2 | **PASS** (Path β: σ²_C and `I_2(past_LOC:present_REM\|past_REM)` are dual functionals of the same Schur matrix) |
| B1a literal form (σ²_C = some Gaussian-QI quantity) | Phase-2 | FAIL (trace-vs-log-det mismatch is irreducible) |
| B1b (σ²_{C,cross} ↔ QCMI) | Phase-2 | FAIL in strong form (signature mismatch; σ²_{C,cross} signed, QCMI ≥ 0) |

---

## Headline finding 1 — Phase-2 Path β (B1 structural identification)

On the canonical K=4 partition (2,2) seed-1001 instance from `verify/thm1.py`:

$$\boxed{\;\sigma^2_C = \tfrac{1}{N_{\text{total}}}\,\mathrm{tr}\bigl[\Delta\mathrm{Var}_\text{REM}\bigr], \qquad I_2(\text{past LOC}:\text{present REM}\mid\text{past REM}) = \tfrac{1}{2}\,\log\det\!\bigl[I + \Delta\mathrm{Var}_\text{REM}\cdot(\Sigma_\varepsilon)_\text{REM}^{-1}\bigr]\;}$$

— two scalar functionals (trace, log-det) of **the same** Schur-complement matrix
`ΔVar_REM = Cov(present_REM | past_REM) − (Σ_ε)_REM`.

- Exact Schur identity `I_2(A:C|B) = ½ log[det Cov(C|B) / det (Σ_ε)_REM]` verified to 0 residual.
- Numerical ratio σ²_C / I_2 = 0.943 on seed 1001 (much closer to 1 than any Path α
  bipartition).
- Weak-signal equivalence: `σ²_C^(W) := (1/N) tr[ΔVar · (Σ_ε)_REM⁻¹]` equals
  `(2/N) · I_2 + O(λ²)` where λ = eigenvalues of `M := ΔVar (Σ_ε)_REM⁻¹`.
- V_cov is Heisenberg-positive on this seed: `min eig(V_cov + iΩ/2) = +0.474`; Williamson
  symplectic eigenvalues `{0.981, 1.851, 2.812, 5.794}`, all > 1/2.

**This is the structural form of B1a that survives at K=4.** The brainstorm seed's literal
form ("σ²_C equals a Gaussian-QI invariant at the (REM-past, REM-present) bipartition")
fails by a trace-vs-log-det functional dichotomy; the dual-functional structural form
holds *exactly* via a different (joint-vs-restricted conditional) bipartition.

Source: `Phase-2/2_B1_symbolic_verification_seed1001.md` (read §0 TL;DR + §10 Path β + §14 verdict).

---

## Headline finding 2 — Phase-3 C5 (frame-incompatibility on harp)

On harp's primary panel (`experiment_a1`, 93 actors × 84 quarters, 10 rolling windows):

`I_b = 1 − F(ρ_b, N[P_b ρ_g P_b])` with Bures fidelity, where
- `ρ_g` = EWMA outer product of **global-frame** pooled-AR(1) residuals
- `ρ_b` = EWMA outer product of **block-frame** block-AR(1) residuals (block-restricted)

correlates with per-block harp gain `ΔR²_b` across the 4 economic blocks at:

- **Pearson r = +0.91** vs M2−G1 (mixture minus global-only), at λ = 0.99
- **Pearson r = +0.93** vs M2−G0 (mixture minus pooled baseline), at λ = 0.99
- **Spearman ρ = +1.00** vs M2−G0 (perfect rank correlation)

All four λ values in {0.85, 0.90, 0.95, 0.99} give r ≥ 0.84; r is monotonically
increasing in λ. The block with the largest mismatch (MERGED_tech_health, I_b ≈ 0.044)
is the block with the largest empirical gain (ΔR² ≈ +0.127); REMAINDER has the smallest
of both.

**C5 supported.** Per brainstorm seed §10 decision tree: green-light the rest of the
program.

**Caveat:** only 4 blocks → Pearson p = 0.094 (not formally significant at α = 0.05).
Spearman ρ = +1.00 is the strongest possible monotonic alignment given n=4. Held-out
validation on UK/EU panel is recommended (open question Q-v-Phase3).

**Critical implementation correction:** the literal brainstorm seed §4 formula evaluates
to identically zero — block submatrix of unnormalized global = unnormalized block, so
`N[P_b ρ_g P_b] = ρ_b` exactly. The non-trivial version requires **two different
residual streams** (global frame = pooled AR; block frame = block AR), per seed §3's
"global/local frame" distinction. Documented in `Phase-3/3_frame_incompatibility_diagnostic.md` §1.

Source: `Phase-3/3_frame_incompatibility_diagnostic.md` (read §1 critical correction + §4 results + §5 verdict).

---

## Open questions (consolidated from Phase-2 §13 and Phase-3 §8)

| ID | Question | Phase to follow up | Effort |
|---|---|---|---|
| Q-i | Is V_cov *generically* Heisenberg-positive for stable VAR(1)? Or special to seed 1001? | Phase-2 follow-on | half-day |
| Q-ii | How does the σ²_C / I_2 ratio scale with signal strength `λ_max(M)`? | Phase-2 follow-on | 1 day |
| Q-iii | Is there a Bregman-divergence interpretation tying trace σ²_C and log-det I_2 directly? | Phase-2 follow-on | half-day pen-and-paper |
| Q-iv-Phase3 | Does C5 survive trace distance / quantum relative entropy in place of Bures fidelity? | Phase-3 follow-on | half-day |
| Q-v-Phase3 | Held-out validation: does C5 hold on UK/EU panel (`experiment_b1`)? | Phase-3 follow-on | half-day |
| Q-vi-Phase3 | Does the time-resolved `I_b(t)` correlate with within-window harp gain? | Phase-3 follow-on | 1 day |
| Q-vii-Phase3 | Negative-control ablation: replace block residuals with iid Gaussian — does r drop to 0? | Phase-3 follow-on | half-day |
| Q-B1b | Can σ²_{C,cross}'s sign mismatch with QCMI be repaired via a *difference* of conditional MIs? | B1b extension | 1 session |

**Estimated total effort to close all robustness questions:** ~5 days, parallelizable.

---

## What this means for the 90-day plan

The brainstorm seed v2 §10 90-day sequence assumed Phase-0 (Phase-3 in our naming) and
B1 (Phase-2) as the two gating tests. Both have passed in their *current* form:

- Phase-3 passed with caveat (small N; held-out validation needed)
- Phase-2 passed in a *modified* form (Path β rather than Path α; the canonical
  bipartition for B1 was wrong in the seed)

Adjusted next moves:

1. **Robustness sweep** (Q-iv–Q-vii + Q-i, Q-ii): ~3 days. Validates both gates more
   robustly before committing to the full 90-day plan.
2. **Phase-6 synthesis** (Oleg-only): produce the executable plan from the current
   inputs. If robustness sweep is positive, the plan can commit to B5 (TTN forecaster)
   as the headline branch.
3. **B1 short paper draft** (~3 weeks): the Phase-2 Path β finding is a publishable
   result on its own (Feasibility + Structural-Identification theorem pair per
   `Phase-2/.../§14`).

Per the protocol's decision tree, this is "Path: full 90-day plan, B1 reframed around
Path β, Phase-3 result drives both motivation and Phase-6 prioritization."

---

## Files referenced

- `Phase-2/2_B1_symbolic_verification_seed1001.md` — full B1 / Path β report
- `Phase-2/phase2_seed1001.py` — Sympy + NumPy script (0.02 s)
- `Phase-3/3_frame_incompatibility_diagnostic.md` — full C5 / frame-incompatibility report
- `Phase-3/phase3_diagnostic.py` — diagnostic script (0.64 s on harp's panel)
- `Phase-3/phase3_scatter.png` — I_b vs ΔR²_b scatter (4 panels × λ)
- `SEED_ERRATA.md` — corrections to the brainstorm seed v2 discovered during implementation
- `INDEX.md` — the workspace map

---

*End of findings rollup. Update this file when a new positive/negative result lands or a
gate's status changes.*
