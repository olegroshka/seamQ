# Phase-5 — Time / effort calibration (Step 5 of protocol)

**Status:** TODO. Not yet started.

**Maps to:** `seam_harp_quantum_executable_protocol.md` § 1 row "Time/effort calibration".

This step is **owner = Oleg + Claude** (not delegable to other models). It calibrates
expected effort per branch against the user's actual historical baseline on comparable
research projects.

## What to produce here

A single short document (1–2 pages) with:

1. **Per-branch effort estimate vs the brainstorm seed's claims.** For each of B1, B2, B3,
   B4, B5 (and Phase-0 diagnostic), list:
   - Brainstorm-seed estimate (e.g., B1 MVP = 5–7 days)
   - Calibrated estimate from comparable past work (e.g., similar Sympy verification
     projects took N days)
   - Confidence interval (best / nominal / worst case)
2. **Bottleneck calls.** Which branches have unknown-unknowns that could 5x the estimate?
3. **Resource calendar.** Given the user's other commitments (seam v4 finalization, σ²_C
   bias-correction queue, cognitive cartography paper), what's the realistic monthly
   capacity for the quantum branch?

## Inputs

- Phase-1 outputs (literature) — gives sense of what's known / unknown per branch
- Phase-2 outputs (this session's symbolic verification) — calibrates B1 effort empirically
  (took 0.02 s of compute, ~2 hours of careful Claude time)
- Phase-3 outputs (when complete) — calibrates the empirical-diagnostic effort
- Phase-4 outputs (adversarial reviews) — flags which branches need rework before
  serious effort

## Why this step matters

The brainstorm seed proposes a 90-day sequence (§10). Without calibration, the seed's
numbers are aspirational. Calibration converts the aspirational sequence into a
*scheduled* sequence with explicit kill criteria.
