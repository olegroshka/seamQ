# Phase-6 — Final synthesis: the executable plan (Step 6 of protocol)

**Status:** TODO. Not yet started.

**Maps to:** `seam_harp_quantum_executable_protocol.md` § 3 "Synthesis protocol (your job,
not an AI's)" — explicitly NON-delegable. Oleg-only.

This is the **deliverable** of the executable protocol: the actual 90-day plan, derived
from reading all Phase-1..5 outputs and applying research judgment.

## What to produce here

A single document, ≤ 8 pages, with these sections (per protocol §3 Step S5):

1. **Statement of the central claim** (1 paragraph).
2. **The 3 conjectures Oleg actually believes** after reading all inputs (B1, B5, and one
   of B2/B3/Phase-0, most likely).
3. **The MVE for each conjecture** (1 page each — purpose, method, acceptance criterion,
   kill criterion, deliverable).
4. **The kill criteria** (when to stop).
5. **The 90-day Gantt chart** (which conjecture starts when, what gates which).
6. **The list of things only Oleg can do** vs the AI subtasks.

## Inputs (must read all before writing)

- `../seam_harp_quantum_brainstorm_seed_v2.md` — the original 90-day proposal
- `../seam_harp_quantum_executable_protocol.md` — the protocol that produced the Phase-1..5
  outputs
- `../Phase-1/1a_gaussian_QI_literature.md`
- `../Phase-1/1b_quantum_markov_chains_literature.md`
- `../Phase-1/1c_TTN_timeseries_literature.md`
- `../Phase-1/1d_QI_classical_algorithms_literature.md`
- `../Phase-2/2_B1_symbolic_verification_seed1001.md` — **important**: the B1 result is
  more nuanced than the brainstorm seed anticipated (Path β identification holds; Path α
  doesn't). The synthesis must update B1's framing accordingly.
- `../Phase-3/[empirical diagnostic report]` — whichever filename ends up there
- `../Phase-4/4a_adversarial_review_B1.md`
- `../Phase-4/4b_adversarial_review_B5.md`
- `../Phase-4/4c_adversarial_review_phase0_diagnostic.md`
- `../Phase-5/[calibration report]`

## Synthesis process (per protocol §3)

- **S1.** Read all 9 outputs once, no notes. ~2-3 hours.
- **S2.** On a single piece of paper, write: 3 strongest pieces of evidence the program is
  worth running; 3 strongest objections; 1 fact you didn't know before; 1 fact you
  expected to find but didn't.
- **S3.** Apply the decision tree from protocol §3 (Phase-0 ≥ 0.6 → full plan; < 0.4 →
  stop; 0.4–0.6 → re-run with held-out validation).
- **S4.** For each branch you decide to keep, write *one paragraph* responding to that
  branch's adversarial review. If you can't write a credible response, drop the branch.
- **S5.** Produce this document.

Steps S1-S4 outputs stay in Oleg's notes; only S5 lands in this folder.

## Critical decisions that only a human makes

- Whether to pursue B4 (highest-risk, longest-horizon process-matrix branch).
- Whether the B1 obstruction (Path α fails; Path β gives a structural identification, not
  a literal equality) is publishable as positive or as obstruction-with-positive-content.
- How much to displace seam v4 / Ledoit-Wolf / cognitive-cartography to make room for
  this branch.
- When to stop.
