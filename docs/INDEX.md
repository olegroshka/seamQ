# seamQ research workspace — index

**Project:** quantum-information reformulation of the seam paper's σ²_C forecast-variance
differential. Repo: `seamQ`. Companion repo (seam paper, harness, σ²_C closed form):
`../seam-reproduction` (one level up). Harp source (data + pipelines): `../harp`.

**Owner:** Oleg Roshka (`oleg.roshka.pp@gmail.com`).
**Last index update:** 2026-05-16 (after P7 quantum-framing validation; QUANTUM_FRAMING.md drafted).

This file is the **session warm-up doc.** Read this first when opening a new session.
It tells you what's where, what's done, what's next.

---

## TL;DR for a cold start

We are testing whether the seam paper's classical forecast-variance differential σ²_C
admits a quantum-information identification (Branch B1 of the brainstorm seed).

**Where we are right now (2026-05-16, post-prep-iteration):**

- **Phase 1 (literature):** DONE for B1, B1b, B5, B2 sub-branches. See `Phase-1/`.
- **Phase 2 (symbolic verification at K=4 seed 1001):** DONE. See
  `Phase-2/2_B1_symbolic_verification_seed1001.md`. **Key result (post-prep correction):**
  Path β identifies σ²_C as the trace-linear *dual* of a log-det Gaussian conditional MI
  — the conditional Rényi-2 MI `I_2(past_LOC : present_REM | past_REM)` — via the
  *same* Schur-complement matrix ΔVar_REM. The exact relation is
  `I_2 = ½ tr(M) − ½ D_ld(B‖A)` (Bregman gap on the SPD cone). The seed-1001 ratio 0.943
  was a 1σ outlier (P4: mean 1.75 across 600 instances). V_cov Heisenberg-positivity on
  seed 1001 is also non-generic (P3: only 29% of random instances pass) — see §16 of the
  Phase-2 report for the correction.
- **Phase 3 (empirical density-matrix diagnostic = brainstorm "Phase 0"):** **DONE +
  REPLICATED.** See `Phase-3/3_frame_incompatibility_diagnostic.md` (+ §10 post-prep
  validation summary). C5 conjecture SUPPORTED on primary panel (Pearson r = +0.91) AND
  on UK/EU held-out panel (r = +0.93, Spearman ρ = +1.00). Robust to metric choice (P2:
  Bures, trace distance, KL all give r ≥ 0.6).
- **Phase 4 (adversarial reviews of B1, B5, Phase-0):** DONE. See `Phase-4/`. Phase-4/4a
  O1 ("V_cov not generically bosonic") was empirically CONFIRMED by P3.
- **Prep iteration (P1-P6):** DONE. See `PREP_ITERATION.md`. Converted three uncertainty
  axes from S2 (v1) into evidence-grade inputs for S2 (v2) and onwards.
- **Phase 5 (effort calibration):** TODO. See `Phase-5/README.md`.
- **Phase 6 (final 90-day plan synthesis):** TODO (Oleg-only). See `Phase-6/README.md`.

**Post-prep + P7 framing shift.** The seed v2 "bosonic-state interpretation of V_cov" is
dropped (P3 killed it generically). The B1 paper headline becomes:
**"Partitioned-VAR forecast-variance differentials σ²_C are channel-information-theoretic
invariants of a Gaussian Petz recovery channel — the LHAW (2017) Markov gap. The diagnostic
I_b is a Bartlett-Rudolph-Spekkens quantum reference frame invariant with orthogonal-
reparametrization covariance verified."**

Two quantum-information frameworks survive empirical validation (P7): the Petz-channel
framing (#2) and the BRS-QRF framing (#1). The Spekkens-sector framing (#5) is not
supported by simple statistics — open question. See `QUANTUM_FRAMING.md` for the full
framing discussion + contribution map.

**Next step.** Re-enter S2 with prep-iteration evidence (already in FINDINGS.md v2),
proceed to S3 (decision tree → kept conjectures), S4 (adversarial responses), S5
(executable plan). Both gates pass; the program is GREEN.

---

## Naming conventions

| Folder | Maps to | Status | What lives here |
|---|---|---|---|
| `Phase-1/` | Protocol step 1 / Prompts 1a-1d | DONE | Literature deep dives (one per sub-branch) |
| `Phase-2/` | Protocol step 2 / Prompt 2 | DONE + P3, P4 sweep | Symbolic verification at K=4 seed 1001 + generic-K + ratio scaling |
| `Phase-3/` | Protocol step 3 / Prompt 3 | **DONE + REPLICATED + ROBUST** | Empirical diagnostic on harp residuals + P1 UK/EU validation + P2 metric sensitivity + P5 + P6 audits |
| `Phase-4/` | Protocol step 4 / Prompts 4a-4c | DONE | Adversarial reviews of B1, B5, Phase-0 (4a-O1 empirically confirmed by P3) |
| `Phase-5/` | Protocol step 5 | TODO | Time/effort calibration |
| `Phase-6/` | Protocol step 6 | TODO (S3-S5 protocol synthesis pending) | Final 90-day plan synthesis (Oleg-only) |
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
| `FINDINGS.md` | **One-page cross-phase rollup, v2 (post-prep-iteration).** Verdict table, headline findings, negative findings, B1 paper contribution map. | Every session, immediately after INDEX.md. |
| `QUANTUM_FRAMING.md` | **Working draft of the quantum framing for the B1 paper.** Three frameworks evaluated against P7 evidence: #2 Petz channel (load-bearing), #1 BRS QRF (load-bearing), #5 Spekkens sector (not supported, open). | Read this when working on the B1 paper or thinking about quantum content. |
| `SEED_ERRATA.md` | Mathematical corrections and clarifications to the brainstorm seed v2 found during Phase-2/3/P1-P6. **Two BLOCKERs** (literal §4 formula = 0; V_cov NOT generically Heisenberg-positive). | When implementing the seed; before writing v3. |
| `PREP_ITERATION.md` | Consolidated P1-P6 sub-experiment summary spanning Phase-2/ and Phase-3/ folders. | When picking up after the prep iteration. |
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

### Phase-2 — symbolic verification at K=4 seed 1001 (DONE; + prep probes P3, P4)

| File | Role |
|---|---|
| `Phase-2/2_B1_symbolic_verification_seed1001.md` | Main report. Read §0 (TL;DR) + §10 (Path β) + §14 (verdict) + **§16 (post-prep corrections)**. |
| `Phase-2/phase2_seed1001.py` | Reproducible script. Runs in 0.02 s. `python docs/Phase-2/phase2_seed1001.py` from repo root. |
| `Phase-2/phase2_seed1001_results.json` | All numerical outputs (exact rationals + floats + per-component breakdowns). |
| `Phase-2/phase2_seed1001_log.txt` | Verbatim run log. |
| `Phase-2/p3_p4_generic_K_sweep.py` | **P3+P4 sweep** — 600 random instances at K ∈ {4,6,8,12}; tests Heisenberg-positivity and ratio scaling. Runs in 0.94 s. |
| `Phase-2/p3_p4_results.json` | All per-instance numerical data. |
| `Phase-2/p3_heisenberg_scatter.png` | P3 scatter — min ν vs ρ(A), cond(Σ_ε). |
| `Phase-2/p4_ratio_scaling_scatter.png` | P4 scatter — σ²_C/I_2 ratio vs λ_max(M). |

**Headline finding from Phase-2 (Path β), corrected with P4:**

$$\sigma^2_C = \tfrac{1}{N}\,\mathrm{tr}\bigl[\Delta\mathrm{Var}_\text{REM}\bigr], \qquad I_2(\text{past LOC}:\text{present REM}\mid\text{past REM}) = \tfrac{1}{2}\,\log\det\!\bigl[I + \Delta\mathrm{Var}_\text{REM}\cdot(\Sigma_\varepsilon)_\text{REM}^{-1}\bigr]$$

— two functionals (trace, log-det) of the **same** Schur-complement matrix. Exact Schur
identity verified in every instance. **The ratio σ²_C / I_2 is NOT a constant**
(P4: mean 1.75 ± 1.20 across 600 instances; seed 1001's 0.943 was a 1σ outlier). The
exact relation is the Bregman gap: `I_2 = ½ tr(M) − ½ D_ld(B‖A)`.

**Phase-2 P3 finding (negative, important):** V_cov is Heisenberg-positive in only
**28.8%** of random VAR(1) instances. Seed 1001 was non-generic. This kills the
"bosonic state interpretation" of V_cov but leaves the structural identification
(via LHAW 2017 Theorem 2, which doesn't need bosonic structure) intact.

### Phase-3 — empirical diagnostic (DONE + REPLICATED + ROBUST + P7 quantum-framing validated)

| File | Role |
|---|---|
| `Phase-3/3_frame_incompatibility_diagnostic.md` | Main report (primary panel). Read §1, §4, §5, §10 (post-prep summary). |
| `Phase-3/phase3_diagnostic.py` | Primary-panel script. 0.6 s. |
| `Phase-3/phase3_diagnostic_results.json`, `_log.txt`, `_scatter.png` | Primary outputs. |
| `Phase-3/p1_uk_eu_validation.py` | **P1 — UK/EU held-out validation.** 0.7 s. |
| `Phase-3/p1_uk_eu_results.json`, `_log.txt`, `_scatter.png` | P1 outputs. |
| `Phase-3/p2_distance_measure_sensitivity.py` | **P2 — Bures vs trace vs KL across both panels.** 0.3 s. |
| `Phase-3/p2_distance_sensitivity_results.json`, `_log.txt` | P2 outputs. |
| `Phase-3/p5_lami_haw_prior_art_audit.md` | **P5 — agent audit** of Lami-HAW 2017 prior art (arXiv:1703.06149 Theorem 2). |
| `Phase-3/p6_bregman_info_geometry_audit.md` | **P6 — agent audit** of Bregman / Burg-entropy SPD framework. |
| `Phase-3/p7_quantum_framing_validation.py` | **P7 — three-pronged quantum-framing validation** (#2 Petz=forecast, #1 BRS QRF, #5 Spekkens sector). 0.2 s. |
| `Phase-3/p7_quantum_framing_results.json`, `_log.txt` | P7 outputs. |
| `Phase-3/README.md` | Original spec; superseded by the main report. |

**Headline (after prep):** I_b correlates with per-block harp gain ΔR²_b at
**Pearson r = +0.91 / Spearman ρ = +1.00** on primary panel and at **+0.93 / +1.00** on
UK/EU held-out panel. **6/6 (panel × distance-measure) combinations pass** (Bures, trace
distance, quantum relative entropy all give r ≥ 0.6 on both panels). Mechanism-invariance
verified: the largest-mismatch block changes across panels but the diagnostic tracks the
change correctly.

**Critical implementation note (from Phase-3 §1):** the literal brainstorm seed §4 formula
evaluates to identically zero; the working version uses two distinct residual streams
(global-frame pooled-AR for ρ_g; block-frame block-AR for ρ_b). See `SEED_ERRATA.md` §4.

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

Recommended cold-start reading order, 60-90 minutes:

1. **This file** (`INDEX.md`) — 5 min. Tells you what's where.
2. **`FINDINGS.md`** (v2, post-prep) — 10 min. One-page rollup of where we are.
3. **`QUANTUM_FRAMING.md`** — 15 min. Working draft of the B1 paper's quantum framing
   (#1 BRS QRF + #2 Petz channel load-bearing; #5 Spekkens open). Read this if you're
   thinking about the B1 paper or wondering "what's quantum here after P3 killed
   bosonic V_cov".
4. **`PREP_ITERATION.md`** — 10 min. The P1-P6 sub-experiments that converted S2 v1
   uncertainties into evidence-grade inputs. **Plus P7** quantum-framing validation.
5. **`SEED_ERRATA.md`** (v2, post-prep) — 10 min. Three BLOCKER-level items + several
   CLARIFY items. Required reading before treating the brainstorm seed as ground truth.
6. **Brainstorm seed §1, §2, §3, §9** (`seam_harp_quantum_brainstorm_seed_v2.md`) — 15
   min. The research framing as originally proposed (with corrections in SEED_ERRATA).
7. **Protocol §0–§3** (`seam_harp_quantum_executable_protocol.md`) — 5 min. The workflow;
   §3 is the S1-S5 synthesis sequence we're now entering.
8. **Phase-2 §0 + §10 + §14 + §16 (post-prep correction)**
   (`Phase-2/2_B1_symbolic_verification_seed1001.md`) — 10 min. B1 status.
9. **Phase-3 §1 + §4 + §5 + §10 (post-prep validation summary)**
   (`Phase-3/3_frame_incompatibility_diagnostic.md`) — 10 min. C5 status.
10. **Phase-N/README.md for your current step** — 5 min.
11. **Skim adversarial review for your current branch** (`Phase-4/4*.md`) — 5 min.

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
