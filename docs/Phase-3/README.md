# Phase-3 — Empirical density-matrix diagnostic (Prompt 3 / "Phase 0" implementation)

**Status:** TODO. Not yet started.

**Maps to:** `seam_harp_quantum_executable_protocol.md` § "Prompt 3 — Claude Opus 4.7 (this session, code execution): Phase 0 implementation".

The "Phase 0" in the brainstorm seed (`seam_harp_quantum_brainstorm_seed_v2.md` §4) is the
single-equation data-driven diagnostic that decides whether the entire quantum lens is
doing real work on harp's data. This folder is where the implementation lives once it
runs. The terminology is unfortunate (the brainstorm's "Phase 0" lives in our folder
"Phase-3" — protocol Step 3 is to *implement* brainstorm Phase 0).

## What to produce here

A Python script that:

1. Loads harp's residual panel (Stage-1 pooled-AR(1) residuals per actor per time,
   grouped by economic block: macro / institutional / tech-health / diversified / remainder).
2. Computes exponentially-weighted block-local and global residual density operators:
   $\rho_{b,t}^{(\lambda)} = \frac{\sum_{\tau \le t} \lambda^{t-\tau} r_{b,\tau} r_{b,\tau}^\top}{\mathrm{tr}[\dots]}$
3. Computes the frame-incompatibility score per block per window:
   $I_b(t) = 1 - F(\rho_{b,t}^{(\lambda)},\ \mathcal{N}[P_b\,\rho_{g,t}^{(\lambda)}\,P_b])$
   where $F$ is Bures fidelity and $\mathcal{N}[\cdot]$ renormalizes to trace-1.
4. Sweeps $\lambda \in \{0.85, 0.90, 0.95, 0.99\}$.
5. Correlates $I_b$ (averaged across 10 rolling windows) against per-block $\Delta R^2_b$
   from harp's mixture-vs-block-only ablation.
6. Reports Pearson r and Spearman ρ; a scatter plot; per-block table.

## Acceptance criterion (Conjecture C5)

If $r \ge 0.6$ in at least one $\lambda$ setting (and survives held-out validation on UK/EU),
**Phase 0 passes** → green-light the rest of the program (B1, B5, …).

If $r < 0.4$ → **stop the program**; write a 2-page note on why the quantum-info vocabulary
doesn't pick up harp's mechanism (still publishable as a negative result).

If $r \in [0.4, 0.6)$ → re-run with held-out validation; decide based on whether the
correlation recovers.

## Prerequisite data

The implementation needs harp's residual format and ablation results, which are NOT in
this repo. They are in the `seam-reproduction` repo one level up (or the harp paper's
companion repo if it exists). Before starting Phase-3, locate:

- `step_B17_*_results.json` or similar (fitted A, Σ_f, residuals per actor per time)
- Block partition (actor → block mapping for the 4–5 economic blocks)
- Per-block Stage-1-vs-Stage-2 ablation $\Delta R^2_b$ numbers (from harp paper Table 3 or
  the underlying JSON)

## Adversarial concerns (resolved before running)

See `../Phase-4/4c_adversarial_review_phase0_diagnostic.md` for the strongest a priori
objections to this diagnostic. The implementation should address:

- **O1 (category error):** density-operators-from-residuals as a syntactic vs structural map.
- **O2 (distance-measure sensitivity):** also report trace distance and quantum relative
  entropy alongside Bures fidelity; if the conclusion depends on the choice, that's a red
  flag.
- **O3 (small-sample noise):** 4-5 blocks × 10 windows = 40-50 obs. Use Spearman in
  addition to Pearson; bootstrap CI.
- **O4 (multiple testing on λ):** held-out validation on the UK/EU panel before claiming
  a positive result.

## Expected effort

3–4 hours of focused work given harp's residuals are accessible. If the residual format
needs adapter code, allow 1 day total.
