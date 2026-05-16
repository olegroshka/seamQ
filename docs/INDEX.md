# seamQ research workspace — index

**Project:** quantum-information reformulation of the seam paper's σ²_C forecast-variance
differential. Repo: `seamQ`. Companion repo (seam paper, harness, σ²_C closed form):
`../seam-reproduction` (one level up). Harp source (data + pipelines): `../harp`.

**Owner:** Oleg Roshka (`oleg.roshka.pp@gmail.com`).
**Last index update:** 2026-05-16 (after Phase-3 — C5 supported on primary panel).

This file is the **session warm-up doc.** Read this first when opening a new session.
It tells you what's where, what's done, what's next.

---

## TL;DR for a cold start

We are testing whether the seam paper's classical forecast-variance differential σ²_C
admits a quantum-information identification (Branch B1 of the brainstorm seed).

**Where we are right now (2026-05-16):**

- **Phase 1 (literature):** DONE for B1, B1b, B5, B2 sub-branches. See `Phase-1/`.
- **Phase 2 (symbolic verification at K=4 seed 1001):** DONE. See
  `Phase-2/2_B1_symbolic_verification_seed1001.md`. **Key result:** Path β identifies
  σ²_C as the trace counterpart of a log-det Gaussian-QI invariant — the conditional
  Rényi-2 MI `I_2(past_LOC : present_REM | past_REM)` on V_cov — via the *same*
  Schur-complement matrix ΔVar_REM. Ratio σ²_C / I_2 = 0.943 on this seed. Heisenberg
  positivity of V_cov holds without any ad-hoc lift.
- **Phase 3 (empirical density-matrix diagnostic = brainstorm "Phase 0"):** **DONE.**
  See `Phase-3/3_frame_incompatibility_diagnostic.md`. **Key result: C5 conjecture
  SUPPORTED.** Pearson r = +0.91 (vs G1) and +0.93 (vs G0) between I_b and per-block
  ΔR²_b on harp's primary panel; Spearman ρ = +1.00 vs G0 (perfect rank correlation).
  Required reformulating the literal seed §4 definition (which is mathematically zero) —
  ρ_g uses global-frame residuals, ρ_b uses block-frame residuals.
- **Phase 4 (adversarial reviews of B1, B5, Phase-0):** DONE. See `Phase-4/`.
- **Phase 5 (effort calibration):** TODO. See `Phase-5/README.md`.
- **Phase 6 (final 90-day plan synthesis):** TODO (Oleg-only). See `Phase-6/README.md`.

**Next step (recommended):** With Phase-2 (B1 structural identification) AND Phase-3
(C5 empirically supported) both delivering positive results, the natural next moves are:
1. **Q-v-Phase3** — held-out UK/EU validation of the I_b diagnostic (half-day).
2. **Q-i / Q-ii from Phase-2 §13** — generic-instance sweep for V_cov Heisenberg
   positivity and σ²_C/I_2 ratio scaling (half-day).
3. **B5 (TTN forecaster)** — given both upstream gates pass, the TTN branch is now
   well-motivated. 3–4 week MVE.

Per the brainstorm seed §10 decision tree: both C5 (Phase-3) and B1-feasibility +
B1a-structural (Phase-2) are GREEN. Proceed with the full 90-day plan (Phase-6
synthesis).

---

## Naming conventions

| Folder | Maps to | Status | What lives here |
|---|---|---|---|
| `Phase-1/` | Protocol step 1 / Prompts 1a-1d | DONE | Literature deep dives (one per sub-branch) |
| `Phase-2/` | Protocol step 2 / Prompt 2 | DONE | Symbolic verification at K=4 seed 1001 + code |
| `Phase-3/` | Protocol step 3 / Prompt 3 | **DONE — C5 supported** | Empirical diagnostic on harp residuals (= brainstorm "Phase 0") |
| `Phase-4/` | Protocol step 4 / Prompts 4a-4c | DONE | Adversarial reviews of B1, B5, Phase-0 |
| `Phase-5/` | Protocol step 5 | TODO | Time/effort calibration |
| `Phase-6/` | Protocol step 6 | TODO | Final 90-day plan synthesis (Oleg-only) |
| `harp/` | Source paper | reference | Companion paper PDF + TeX (the empirical anchor) |
| `seam/` | Source paper | reference | Original seam paper PDF + TeX (the theoretical anchor) |

**File names:** `snake_case_lowercase.md` (e.g., `1a_gaussian_QI_literature.md`,
`2_B1_symbolic_verification_seed1001.md`, `4a_adversarial_review_B1.md`).

**Numbering inside Phase-N:** prefix `Na_`, `Nb_`, ... when the protocol has sub-prompts
(Phase-1, Phase-4); single `N_` prefix when there's one document (Phase-2).

**The "Phase 0" terminology collision.** The brainstorm seed §4 calls the
density-matrix diagnostic "Phase 0". The protocol's *Step 3* implements that diagnostic
and so lives in `Phase-3/`. **`Phase-3/` ↔ brainstorm-seed "Phase 0".** Annoying but
intentional — the protocol's six steps drive the folder numbering, and the brainstorm's
"Phase 0" is one of those steps.

---

## Files at a glance

### Foundation specs (read these first)

| File | Role | When to read |
|---|---|---|
| `seam_harp_quantum_brainstorm_seed_v2.md` | The 28KB research brainstorm v2 — defines branches B1–B5, Phase 0, the 90-day plan. **The source of truth for the research framing.** Note: §4 contains a mathematical error documented in `SEED_ERRATA.md` — the literal formula evaluates to zero; the fix uses two residual streams. | Every session, at least skim §1, §2, §9. Also skim SEED_ERRATA.md. |
| `seam_harp_quantum_executable_protocol.md` | The 26KB protocol that converts the brainstorm into 6 executable steps via Claude/GPT/Gemini differentiation. **The source of truth for the workflow.** | At the start of a new step; when in doubt about scope. |
| `FINDINGS.md` | **One-page cross-phase rollup of headline findings (Phase-2 Path β + Phase-3 C5).** Read this for the current research state. | Every session, immediately after INDEX.md. |
| `SEED_ERRATA.md` | Mathematical corrections and clarifications to the brainstorm seed v2 found during Phase-2/3 implementation. Required reading before editing the seed or starting Phase-6 synthesis. | When implementing the seed; before writing v3. |
| `INDEX.md` (this file) | Where things are. | First. |

### Source papers (the empirical / theoretical anchors)

| File | Role |
|---|---|
| `seam/seam_paper.tex`, `seam/seam_paper.pdf` | Roshka (2026) "seam" paper. Defines σ²_C, Theorem T1 (closed form), Theorem T2 (cluster decomposition). |
| `harp/harp.tex`, `harp/harp.pdf` | Roshka et al. "harp" empirical paper. Documents the mixture-architecture gain ΔR² ≈ +0.047 on 10/10 windows. |

### Phase-1 — literature deep dives (DONE)

| File | Topic | Generator |
|---|---|---|
| `Phase-1/1a_gaussian_QI_literature.md` | Gaussian quantum discord, Gaussian Rényi-2 MI for partitioned states; VAR(1) two-time covariance literature | Gemini 3 Pro DR |
| `Phase-1/1b_quantum_markov_chains_literature.md` | Quantum Markov chains, Petz recovery in continuous-variable systems | GPT-5.5 DR |
| `Phase-1/1c_TTN_timeseries_literature.md` | Tree Tensor Networks, MPS, MERA for multi-step time-series forecasting | Claude Opus 4.7 + web |
| `Phase-1/1d_QI_classical_algorithms_literature.md` | Tang/Gilyén-Su-Low-Wiebe quantum-inspired classical algos for trace estimation / Schur complement | Gemini 3 Pro DR |

**Headline finding from Phase-1:** all four sub-branches have *gaps* — the
specific σ²_C / VAR(1) / harp combination is novel; the closest adjacent work exists for
each branch but does not cover this synthesis.

### Phase-2 — symbolic verification at K=4 seed 1001 (DONE, this session)

| File | Role |
|---|---|
| `Phase-2/2_B1_symbolic_verification_seed1001.md` | The main report. Read §0 (TL;DR) + §10 (Path β) + §14 (verdict). |
| `Phase-2/phase2_seed1001.py` | Reproducible script. Runs in 0.02 s. `python docs/Phase-2/phase2_seed1001.py` from repo root. |
| `Phase-2/phase2_seed1001_results.json` | All numerical outputs (exact rationals + floats + per-component breakdowns). |
| `Phase-2/phase2_seed1001_log.txt` | Verbatim run log. |

**Headline finding from Phase-2 (Path β):**

$$\sigma^2_C = \tfrac{1}{N}\,\mathrm{tr}\bigl[\Delta\mathrm{Var}_\text{REM}\bigr], \qquad I_2(\text{past LOC}:\text{present REM}\mid\text{past REM}) = \tfrac{1}{2}\,\log\det\!\bigl[I + \Delta\mathrm{Var}_\text{REM}\cdot(\Sigma_\varepsilon)_\text{REM}^{-1}\bigr]$$

— two scalar functionals (trace, log-det) of the **same** Schur-complement matrix. Exact
Schur identity verified to 0 residual. Ratio σ²_C / I_2 = 0.943 on seed 1001.

### Phase-3 — empirical diagnostic (DONE — C5 supported)

| File | Role |
|---|---|
| `Phase-3/3_frame_incompatibility_diagnostic.md` | Main report. Read §1 (critical correction to seed §4), §4 (results), §5 (verdict). |
| `Phase-3/phase3_diagnostic.py` | Reproducible script. ~400 lines; runs in 0.6 s. |
| `Phase-3/phase3_diagnostic_results.json` | All numerical outputs. |
| `Phase-3/phase3_diagnostic_log.txt` | Verbatim run log. |
| `Phase-3/phase3_scatter.png` | I_b vs ΔR²_b scatter (4 panels, one per λ). |
| `Phase-3/README.md` | Original spec; superseded by the report above. |

**Headline finding:** I_b correlates with per-block harp gain ΔR²_b at **Pearson r ≈ +0.91**
(vs G1 global-only) / **+0.93** (vs G0 pooled) at λ = 0.99; Spearman ρ = +1.00 vs G0.
**C5 conjecture supported.** **Implementation note:** the literal brainstorm seed §4
formula evaluates to identically zero (algebraic identity); the report documents the
required reformulation using two distinct residual streams (global-frame pooled-AR(1) for
ρ_g; block-frame block-AR(1) for ρ_b).

### Phase-4 — adversarial reviews (DONE)

| File | Topic | Generator |
|---|---|---|
| `Phase-4/4a_adversarial_review_B1.md` | Strongest a priori objection to Branch B1 (the σ²_C ↔ Gaussian-QI bridge) | GPT-5.5 |
| `Phase-4/4b_adversarial_review_B5.md` | Strongest a priori objection to Branch B5 (TTN forecaster matches harp R²) | Gemini 3 Pro |
| `Phase-4/4c_adversarial_review_phase0_diagnostic.md` | Strongest a priori objection to the Phase-0 diagnostic | GPT-5.5 |

**Note for synthesizers:** `4a` (the B1 review) raised the specific objection that the
seed's V_cov definition has changed `AΣ_fA^⊤` to `Σ_f` in the lower-right block — the
Phase-2 Path β analysis directly addresses this objection (it's not a bug; the change
*is* what makes V_cov stationary, and ΔVar_REM = Cov(C|B) − (Σ_ε)_REM reintroduces the
innovation noise term explicitly).

### Phase-5 — calibration (TODO)

| File | Status |
|---|---|
| `Phase-5/README.md` | Specifies the calibration step. Owner: Oleg + Claude. |

### Phase-6 — synthesis (TODO, Oleg-only)

| File | Status |
|---|---|
| `Phase-6/README.md` | Specifies the synthesis deliverable. **Non-delegable** to AIs. |

---

## Cross-references

- `Phase-2/` directly addresses the brainstorm seed §9 "Q1" question (and the protocol's
  Prompt 2). Headline finding upgrades B1 from "literal equality" to "structural
  functional duality" — see TL;DR above.
- `Phase-3/` directly addresses brainstorm seed §9 "Q0" and protocol Prompt 3.
- `Phase-4/4a_adversarial_review_B1.md` objections need to be answered before B1 goes to
  a paper draft — addressed partially in Phase-2 Path β; remainder is for Phase-6
  synthesis.
- `Phase-6/` consumes all of Phase-1..5 plus the foundation docs.

---

## How to "warm up" a new session

Recommended cold-start reading order, 30-60 minutes:

1. **This file** (`INDEX.md`) — 5 min. Tells you what's where.
2. **`FINDINGS.md`** — 5 min. One-page rollup of where we are; both gates passed.
3. **`SEED_ERRATA.md`** — 5 min. Two BLOCKER-level corrections to the brainstorm seed
   you must know about before reading the seed itself.
4. **Brainstorm seed §1, §2, §3, §9** (`seam_harp_quantum_brainstorm_seed_v2.md`) — 15
   min. The research framing.
5. **Protocol §0–§2 and the prompt that maps to your current task**
   (`seam_harp_quantum_executable_protocol.md`) — 5 min. The workflow.
6. **Phase-2 §0 (TL;DR) + §10 (Path β) + §14 (verdict)**
   (`Phase-2/2_B1_symbolic_verification_seed1001.md`) — 10 min. B1 status.
7. **Phase-3 §1 (critical correction) + §4 (results) + §5 (verdict)**
   (`Phase-3/3_frame_incompatibility_diagnostic.md`) — 10 min. C5 status.
8. **The Phase-N/README.md for your current step** — 5 min.
9. **Skim the adversarial review for your current branch** (`Phase-4/4*.md`) — 5 min.

After this you have enough context to do useful work on any sub-branch.

---

## Recurring patterns / conventions in our work

- **Seed 1001 = canonical K=4 instance.** Every symbolic computation on the smallest
  non-trivial case uses this seed (matches `verify/thm1.py` in `seam-reproduction`).
- **Path α vs Path β** (Phase-2 vocabulary): Path α = the brainstorm-prescribed
  (REM-past, REM-present) bipartition of V_cov. Path β = the structurally-natural
  joint-vs-restricted conditional MI `I_2(past_LOC : present_REM | past_REM)` on the
  full V_cov. Phase-2 found Path β to be the right object.
- **ΔVar_REM = Cov(present_REM | past_REM) − (Σ_ε)_REM.** The "seam Schur complement
  matrix." σ²_C is its trace; I_2(A:C|B) is the log-det of (I + M) where
  M = ΔVar_REM · (Σ_ε)_REM⁻¹.
- **The two repos.** `seamQ` (this one) = quantum extension research. `seam-reproduction`
  (one level up) = the original seam paper code (`verify/thm1.py` etc.) and harp
  artefacts. Phase-3 will need files from `seam-reproduction/sim/results/` or similar.

---

## Reach-out / external

- **harp data** for Phase-3 may live in a separate (not-yet-located) harp companion repo.
- **`ultrareview`** for paper drafts is available as `/ultrareview` (multi-agent cloud
  review). Don't ask Claude to launch it — user-triggered only.

---

*End of index. Update this file when you finish a phase, change the folder layout, or
change the headline finding.*
