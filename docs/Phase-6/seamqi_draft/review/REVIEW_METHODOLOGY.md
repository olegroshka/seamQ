# seamqi — external review methodology

**Owner:** Oleg Roshka. **Created:** 2026-05-17.
**Scope:** External review process for the seamqi paper before
arXiv + Quantum journal submission.

This document defines the review process. The three referee prompts
(`referee_R1_quantum_info.md`, `referee_R2_stats_econometrics.md`,
`referee_R3_matrix_convex.md`) and the response-agent prompt
(`response_agent_prompt.md`) operationalise it. The same prompt files are
reused across every round; only the version of the paper under review and
the round folder change.

---

## Why three referees from three traditions

seamqi bridges three communities — Gaussian quantum information, time-series
statistics / econometrics, and matrix analysis / convex geometry. Each
community has its own sense of what is "obvious", what is "novel", and what
proof standard is required. A single referee from one tradition will both
under-credit and over-trust parts of the paper that are routine in their own
field. Three independent referees, one per tradition, expose the paper to
the union of all three standards.

The three referees do not coordinate; each writes independently. The
response agent (a Claude session driven by `response_agent_prompt.md`)
reads all three reviews together, classifies findings, and proposes a
unified set of edits.

| Role | Tradition | Recommended model(s) for diversity |
|---|---|---|
| **R1** | Senior Gaussian / continuous-variable quantum information researcher | Claude Opus 4.7 (1M ctx) — strong on novel-formulation reasoning |
| **R2** | Senior mathematical statistician / time-series econometrician | GPT-5 or o4 (OpenAI) — different lineage, strong on classical stats tradition |
| **R3** | Senior matrix analyst / convex-geometer / optimisation theorist | Gemini 2.5 Pro or DeepSeek R2 — third lineage, strong on operator/Bregman tradition |

The model recommendations are a default; substitute any peer-tier model if
something is unavailable. The diversity that matters is *across* roles, not
*within* one model family.

---

## Round structure

Each round consists of three phases:

**Phase A — Independent review (parallel).** All three referee sessions
run in parallel, each fed its own prompt and the current PDF. Each emits a
structured review report and saves it to the round folder.

**Phase B — Response synthesis.** A Claude session is started with
`response_agent_prompt.md`. It reads all three reports, classifies every
point as `substantive` / `framing` / `clarity` / `citation` / `typo` /
`disagree`, and produces:
- `RESPONSE.md` — point-by-point reply (one section per referee),
- a tracked-changes diff against the previous `.tex`,
- a `ROUND_N_STATUS.md` summary.

**Phase C — Author sign-off.** The author (you) reads the response doc,
accepts / modifies / overrides each proposed edit, then commits the round.

A round closes only when the author signs off; the response agent does not
self-merge.

### Round goals

| Round | Goal | Acceptance signal |
|---|---|---|
| **1** | Catch substantive errors. Cool-off + cold-read by three eyes from three traditions. | No referee marks the paper "reject" or "major revision—rewrite". At most one "major revision" with addressable feedback. |
| **2** | Catch what round 1 missed; verify round-1 fixes didn't break anything. | All three referees converge on "minor revision" or better. |
| **3** | Polish + final readability pass on the revised manuscript. | All three "accept as-is" or "accept with editorial polish". |

If a round fails its acceptance signal, the round is repeated (Phase A and
B redone against the new version). Do not move forward until acceptance is
reached.

### Sanity check before round 1

The original Week-5 self-review by a research agent (preserved at
`../REVIEW_AGENT_REPORT.md`) is not a substitute for round 1 — it is a
*pre-round-1 sanity pass* by a single AI agent against an earlier draft.
Round 1 is the first time the paper is read cold by three independent
senior reviewers.

---

## File organisation

```
docs/Phase-6/seamqi_draft/review/
├── REVIEW_METHODOLOGY.md              (this file)
├── referee_R1_quantum_info.md         (reusable; QI referee prompt)
├── referee_R2_stats_econometrics.md   (reusable; stats referee prompt)
├── referee_R3_matrix_convex.md        (reusable; matrix referee prompt)
├── response_agent_prompt.md           (reusable; Claude response agent)
├── round-1/
│   ├── R1_quantum_info_review.md      (referee R1's report)
│   ├── R2_stats_econometrics_review.md
│   ├── R3_matrix_convex_review.md
│   ├── RESPONSE.md                    (Claude agent's unified response)
│   ├── ROUND_1_STATUS.md              (round closeout: what changed)
│   └── seamqi_round1_diff.patch       (optional: tracked-changes diff)
├── round-2/   (same shape)
└── round-3/   (same shape)
```

The reusable prompts at the `review/` root NEVER change between rounds
unless the author explicitly revises methodology. Round folders contain
only round outputs.

*Note on prompt refreshes.* The reviewer identity, anti-patterns,
output format, and hard-rules sections of each referee prompt are stable
across rounds and are part of the methodology. The "The paper" and
version-specific "What to read for" / "Verified identities" subsections
are paper-orientation; they are refreshed whenever the manuscript
structure changes substantially between rounds, so that the referee's
orientation matches the current PDF. A refresh of these subsections is
treated as keeping the input accurate, not as a methodology revision.
The decision to refresh is the author's, and is logged at the top of
each prompt as "Refreshed for current manuscript version".

---

## What goes to each referee

Each referee receives:
1. Their role-specific prompt (`referee_RN_*.md`).
2. The current PDF: `../seamqi_arxiv_submission/seamqi.pdf` (the version
   that will be submitted to arXiv — same content as `quantum-journal/`).
3. The LaTeX source if requested: `../seamqi_arxiv_submission/seamqi.tex`.
4. The bibliography: `../seamqi_arxiv_submission/references.bib`.

Referees do NOT receive prior-round reports. Each round is an independent
read. (This is intentional — referee priors should come from their own
expertise, not from each other.)

---

## What goes to the response agent

The Claude response agent (one session per round) receives:
1. Its prompt: `response_agent_prompt.md`.
2. The three referee reports from the current round.
3. The current `.tex` source.
4. Optionally, prior-round `RESPONSE.md` / `ROUND_N_STATUS.md` for context
   on what was already addressed.

The response agent does receive prior-round outputs (unlike the referees);
its job is precisely to maintain continuity.

---

## Tone and standards

Referees are asked to write as senior reviewers at a top-tier venue
(Quantum journal / Communications in Mathematical Physics tier for R1;
Annals of Statistics / JASA tier for R2; SIAM Journal on Matrix Analysis
and Applications tier for R3). The expectation is:
- Reviews are critical but constructive.
- Every concern names a specific location in the paper (section / equation
  / page).
- Findings are graded: **blocking** (cannot accept without fix), **major**
  (should fix before acceptance), **minor** (would improve; not required),
  **suggestion** (author's call).
- Recommendations follow the standard taxonomy: accept / minor revision /
  major revision / reject. Reject requires a written justification, not
  just an aesthetic disagreement.

The response agent treats all three referees as senior peers regardless
of which model produced the report. It does not weight one referee's
opinion more heavily by virtue of model.

---

## When to stop

The review process stops, and the paper is submitted, when:
- Round 3 closes with all three referees signalling accept or accept-with-
  editorial-polish, AND
- The author has read the final manuscript end-to-end without changes
  beyond typos, AND
- The author signs the final commit (`tag: seamqi-submission-v1`).

If round 3 still surfaces substantive concerns, the process repeats at
round 4 with the same prompts. There is no hard maximum on rounds; the
goal is a paper that survives external peer review without major revision,
not a fixed schedule.

---

*End of methodology. Next step: when ready for round 1, spawn three
agent sessions (one per referee prompt) in parallel, then spawn a Claude
session with the response-agent prompt.*
