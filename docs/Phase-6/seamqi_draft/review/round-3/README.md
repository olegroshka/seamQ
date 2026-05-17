# Round 3 — placeholder

**Manuscript state at round-3 intake:** SHA `b11cfd2` (HEAD on `main`
after round-2 close-out), 23 pages (main body 16, appendices A–E 7),
clean four-pass compile (0 errors / 0 warnings / 0 overfull / 0
underfull).

## Round-3 goal (from `../REVIEW_METHODOLOGY.md`)

> **Round 3** — Polish + final readability pass on the revised
> manuscript. Acceptance signal: all three referees signal accept or
> accept-with-editorial-polish.

If round 3 still surfaces substantive concerns, the round is repeated
(no hard maximum on rounds). Round-2 closed with R1 at
*accept-with-minor-corrections*, R2 at *minor revision*, R3 at *minor
revision* — so the round-3 expectation is convergence to all-accept,
modulo small editorial polish.

## What goes here

Following the same pattern as `../round-1/` and `../round-2/`:

- `R1_quantum_info_review.md` — R1 (QI) round-3 report
- `R2_stats_econometrics_review.md` — R2 (stats) round-3 report
- `R3_matrix_convex_review.md` — R3 (matrix) round-3 report
- `RESPONSE.md` — response-agent's unified reply
- `ROUND_3_STATUS.md` — round-3 close-out

Three reusable referee prompts at `../referee_R{1,2,3}_*.md` are
unchanged across rounds. The response-agent prompt is at
`../response_agent_prompt.md`.

## Likely round-3 focus

Based on round-2 re-review reports, the following items are the
expected round-3 surface area:

1. **R1 carry-overs.** Whether R1 still wants the §3.5 algorithmic-CMI
   paragraph removed — note that since round-2 close, this paragraph
   was upgraded from "heuristic; not proved here" to a fully proved
   **Proposition 16** in Appendix C (Algorithmic CMI for stable
   partitioned VAR(1), via Brudno's theorem and the Kolmogorov–Levin
   chain rule), so R1's "consider trimming" suggestion may now be
   moot or may shift to whether the proof is appropriate in the
   appendix.

2. **R2 carry-overs.** R2's round-1 BLOCKING on forecast reconciliation
   positioning was addressed in round 1 §1.1; R2's round-2 minor on
   per-pair Jeffrey-KL loss role (structural-regulariser vs
   variance-reduction targeting) was addressed by restructuring
   Remark 15. R2 should now be at minor revision or better.

3. **R3 carry-overs.** R3's round-2 MAJOR (Lemma 9 channel C-block
   bug) was fixed; R3's re-review MAJORs (Markov factorisation formula
   typo, first-order agreement claim, Jeffrey-KL uniqueness
   overclaim) were corrected. R3 should now be at minor revision or
   better.

## Editorial polish candidates

If round 3 surfaces only editorial polish items, the following are
plausible items to expect:
- Final close-read of every theorem statement for prose flow.
- Minor renumbering / cross-reference consistency.
- Final bibliography pass (one orphan check: `uhlmann1976` was
  flagged in round-1 close-out as the last outstanding orphan — has
  since been removed or wired in; verify).
- Any final typographic / formatting concerns from the
  Quantum-journal class.

## Pre-round-3 outstanding TODOs

From `../round-2/ROUND_2_STATUS.md`:
- The author may wish to confirm that the round-2 edits in
  `seamqi.tex` read fluently in the compiled PDF; the response agent
  verified algebra and compile cleanness but did not perform a full
  close-read pass for prose flow on every edited paragraph.
- `quantum-journal/seamqi.tex` has not been touched in any round;
  mechanical merge into the Quantum-journal-class version is deferred
  until review settles.
- If the author elects to remove the §3.5 algorithmic-CMI paragraph,
  this is now a one-paragraph deletion in Appendix C (Proposition 16
  + proof + practical-estimators paragraph would be removed; the §3.1
  Interpretive consequences forward-reference to Appendix C would
  also be trimmed).

## Author sign-off

Round 2 is closed by the response-agent pass but not yet signed off by
the author. The author should:
1. Read the round-2 `RESPONSE.md` and `ROUND_2_STATUS.md`.
2. Read the current `seamqi.pdf` end-to-end.
3. Decide on the §3.5 algorithmic-CMI paragraph (keep / trim / leave
   to round 3).
4. Tag the round-2 manuscript SHA in this README if useful.
5. Spawn round-3 referee sessions when ready.
