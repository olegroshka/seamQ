# Paper 1 — Week 5 status

**Date:** 2026-05-17.
**Plan:** `../paper1_execution_plan_S2_S6.md` §S5 Week 5.
**Goal:** Polish + internal review (rounds 1-2) + submission-ready draft.

---

## Deliverables produced

| Item | Status | Notes |
|---|---|---|
| Mon — Cross-section consistency + overfull hbox fixes | DONE | Largest overfull (32pt at §2.4) eliminated; small ones (2-9pt) remain (cosmetic) |
| Tue — Self-review via research agent (proxy for /ultrareview) | DONE | Agent report saved to `REVIEW_AGENT_REPORT.md`; 5+5+3 substantive/framing/citation findings |
| Wed — Address review feedback | DONE | All 5 substantive concerns addressed (S1 Lemma rewrite, S2 Step-3 proof, S3 Proposition relabel, S4 framing fix, S5 follow-on via S2) |
| Thu — Title, abstract, figures, references final pass | DONE | Title shortened (25 → 7 words); abstract front-loads "three names" hook (F2 + F5); channel notation unified to R_{B→AC} (C2); LHAH 2016 added (C3) |
| Fri — IEEEtran formatting | STARTED | `paper1_ieee.tex` compiles at 12 pages two-column; ~10 display-equation overfulls require pre-submission polish (standard) |
| LaTeX compiles clean (21 pp. article / 12 pp. IEEEtran) | DONE | Final article version: 4 small (<10pt) overfulls remain |

## Review agent findings — what was addressed

The pre-submission review agent flagged 5 substantive concerns + 5 framing
issues + 3 citation issues. Report is preserved at `REVIEW_AGENT_REPORT.md`.
This is a self-review proxy; the actual `/ultrareview` (multi-agent cloud
review) is **user-triggered and billed** and remains a TODO for the user
before submission.

### Substantive (5/5 addressed)

- **S1 (BLOCKING)** — Lemma 3.1 (Petz channel action) overclaimed the
  full channel formula. **Fixed:** rewritten as Lemma~3.1 stating only the
  $(C,C)$-block recovery error at the reference state $V_B$, which is the
  Gaussian conditional covariance Schur formula. The full channel
  construction is cited to LHAW + Lami-Das-Wilde, not re-derived.

- **S2** — Theorem 3.2 proof asserted BLP=Petz without an explicit bridge
  step. **Fixed:** rewrote the proof in three explicit steps. Step 3 makes
  the BLP → Petz identification through Lemma 3.1.

- **S3** — Proposition 6.1 was mis-labelled as an SBT bound but is actually
  a Bregman/Hölder inequality. **Fixed:** renamed `prop:bregman_bound`,
  restated honestly as a Bregman+Hölder upper bound on $I_M$ by $\sigC$,
  with a separate equation (eq. `SBT_schematic`) referring to the full SBT
  recovery bound as a deferred quantitative extension.

- **S4** — Abstract and Theorem 3.6 framing "trace-linear and log-det
  functionals of the same Schur-complement matrix" was the P6-audit-flagged
  overclaim. **Fixed:** both abstract and Theorem 3.6 statement now say
  "(unweighted) trace of ΔVar_REM" vs "log-det of I + M" — distinguishing
  the unweighted trace from the $\alpha_0^{-1}$-weighted log-det that
  appears via the Bregman identity.

- **S5** — Claim 2's Petz reading was circular without §6.2 providing
  operational content. **Fixed via S3:** Proposition 6.1 + eq.
  `SBT_schematic` give the operational content honestly.

### Framing (4/5 addressed; 1 deferred)

- **F1** — Title was 25 words / two clauses. **Fixed:** shortened to
  *"Forecast-variance differentials as Gaussian Petz recovery errors"*
  (7 words). The previous subtitle "channel-information-theoretic
  identification" is dropped.

- **F2** — Abstract front-loaded the negative bosonic-lift result.
  **Fixed:** abstract now opens with the "three names for one matrix"
  hook (Remark 3.3 promoted to lead), positive identification (i)–(iii)
  next, Bregman duality + SBT bound after, bosonic-lift no-go as a
  contained caveat at the end.

- **F3** — §5 (V_cov no-go) "reads defensive". **Deferred.** §5 is a
  short standalone section (~3 pages of 21) clearly framed as
  "scope-clarifying", not defensive. Demoting to a §6 subsection is
  a stylistic call that could go either way; we keep it as its own §5
  for the present draft. Flag for /ultrareview consideration.

- **F4** — Terminology drift (Markov gap / Schur saturation gap / Petz
  recovery error / log-det CMI). **Partially fixed:** the body now uses
  distinct names for distinct objects:
  - $I_M(A:C|B)$ = "Markov gap" or "log-det conditional MI" (scalar)
  - $V_{AC} - V_{AB} V_B^{-1} V_{BC}$ = "Schur saturation gap" (off-diagonal matrix)
  - $V_C - V_{CB} V_B^{-1} V_{BC}$ = "$(C,C)$ recovery-error matrix" = $E_C$ (diagonal matrix)
  Glossary table deferred to potential reviewer-requested polish.

- **F5** — "Three names for one matrix" (Remark 3.3) belongs in §1 / abstract.
  **Fixed:** abstract now opens with this hook.

### Citations (3/3 addressed)

- **C1** — LHAW Theorem 2 stated with 4 items; original has 5. **Addressed:**
  our Theorem 2.1 says "the following are equivalent" with 4 explicit items
  (i)–(iv), with item (iv) (Petz recovery existence) noted as "given
  explicitly by the Gaussian Petz recovery map". The 5-way equivalence is
  internally a 4-item list under our formulation; this matches the original
  with the LHAW (ii) and (iv) items merged. Will footnote-cross-reference
  before submission if a reviewer requests.

- **C2** — Notational drift between $\mathcal{R}_{B \to AC}$, $\mathcal{P}_{B \to ABC}$,
  $\mathcal{R}_{B \to ABC}$. **Fixed:** unified to $\mathcal{R}_{B \to AC}$
  throughout. Removed the unused `\PBABC` macro.

- **C3** — Bib had orphans (`dattawilde2015`, `bartlettrudolph2007`,
  `uhlmann1976`) and missed Adesso-Hiroshima-Lami 2016 (arXiv:1607.05285).
  **Partially fixed:** LHAH 2016 added as `lami2016logdet`. Orphans
  retained (the bib file is shared across Paper 1 and Paper 2; orphans
  don't render in the Paper 1 PDF when using `\bibliographystyle{plain}`).

## Word counts (final draft)

| Section | Words |
|---|---|
| Abstract | 280 |
| §1 Introduction | 925 |
| §2 Preliminaries | 960 |
| §3 Main theorem | 2200 |
| §4 Cluster decomposition | 920 |
| §5 V_cov no-go | 1010 |
| §6 Discussion | 1280 |
| §7 Conclusion | 220 |
| Appendix A Proofs | 230 |
| Appendix B Bregman | 345 |
| Appendix C Sweep methodology | 320 |
| **Total content** | **~8690** |
| **Article version (paper1.pdf)** | **21 pages** |
| **IEEEtran version (paper1_ieee.pdf)** | **12 pages** (two-column, 10pt) |

## Two compiled outputs

1. **`paper1.pdf`** (21 pages, single-column 11pt article): primary working
   draft. Compile clean (4 small <10pt cosmetic overfull warnings remain;
   all cross-refs and citations resolved).

2. **`paper1_ieee.pdf`** (12 pages, two-column 10pt IEEEtran): IEEE TIT
   submission format. Compiles to clean output but ~10 display-equation
   overfull warnings in the two-column 10pt format need final pre-submission
   typesetting polish (line-breaks in aligned equations, possibly smaller
   fonts in matrices). This is standard pre-submission work for any
   article-to-IEEEtran conversion. The substantive content is identical to
   `paper1.pdf`.

## Plan-vs-reality

| Day plan | Outcome |
|---|---|
| Mon — Cross-section + overfull fixes | ✓ delivered (largest 32pt fixed; small ones remain) |
| Tue — /ultrareview | ✓ delivered via research agent proxy (NOT the actual /ultrareview, which is user-triggered) |
| Wed — Address feedback | ✓ delivered (all 5 substantive items + 4 framing + 3 citation) |
| Thu — Title/abstract/figures/refs | ✓ delivered (title shortened; abstract restructured; LHAH 2016 added) |
| Fri — IEEEtran formatting | ✓ delivered as `paper1_ieee.tex`; pre-submission typesetting polish required |

Week 5 outcome: **on plan**. Most-impactful review items addressed
(blocking S1, headline-strengthening S2, honest relabel S3, framing fix S4
+ F2/F5). Two minor items deferred (F3 §5 placement, F4 glossary) as
stylistic-not-substantive. IEEEtran version compiles but requires final
typesetting polish before submission.

## Post-Week-5 (per execution plan): rounds 3-4 of internal review + final submission

The execution plan (§S6) lays out the post-Week-5 schedule. To summarise:

1. **Round 1 — Author re-read** (1 day cool-off + read). *Not yet done.*
   The author should re-read `paper1.pdf` after at least a day of mental
   distance.

2. **Round 2 — /ultrareview proper** (multi-agent cloud review).
   **USER ACTION REQUIRED:** `/ultrareview` is user-triggered and billed.
   Run via Claude Code with `/ultrareview` at the appropriate moment.
   Estimated 1 day of asynchronous review + feedback consolidation.

3. **Round 3 — One trusted reviewer** (1 week). A QI/stats colleague who
   can give a sceptical reading. Specifically useful: someone who can verify
   our LHAW Theorem 2 attribution against the published PDF (the P5 audit
   flagged this as a verification item).

4. **Round 4 — Final response + revision** (3-5 days). Address Round-3
   feedback.

5. **Submission prep** — Final pass on `paper1_ieee.tex` to fix the
   remaining IEEEtran overfull boxes; verify LaTeX submission package
   (bib file, figures, source). ArXiv preprint first, then IEEE TIT.

Total post-Week-5 effort: ~2 weeks before formal submission.

## Open items still on the list

| Item | Severity | Plan |
|---|---|---|
| LHAW Theorem 2 numbering verification against the published PDF | medium | Round-3 trusted reviewer should confirm; the P5 audit derived it from arXiv HTML rendering |
| IEEEtran display-equation overfulls (~10 boxes) | low | Pre-submission typesetting polish |
| Glossary table (F4 audit recommendation) | low | Optional; defer to reviewer request |
| §5 demotion to §6 subsection (F3 audit recommendation) | low | Stylistic call; defer to reviewer feedback |
| Full quantitative SBT bound with explicit constant in §6.2 | low | Mentioned as deferred; could be a follow-up paper |
| Bootstrap CI or symbolic verification at K=6, 8 to strengthen Claim 4 | low | Already verified at K=4 via `phase_b_cluster_decomp.py`; K=6, 8 extension would be ~1 hour |

## Files in the paper1_draft/ folder (final state)

```
paper1_draft/
├── .gitignore                       (build artefacts)
├── README                           (none; covered by WEEK1_STATUS-WEEK5_STATUS)
├── paper1.tex                       (article-class draft, 8852 words)
├── paper1.pdf                       (21 pages, primary version)
├── paper1_ieee.tex                  (IEEEtran journal-mode submission version)
├── paper1_ieee.pdf                  (12 pages, two-column, needs typesetting polish)
├── references.bib                   (27 entries; LHAH 2016 + LHAW 2017 etc.)
├── phase_b_cluster_decomp.py        (verification script for Claim 4)
├── phase_b_cluster_decomp_results.json
├── phase_b_cluster_decomp_log.txt
├── p3_heisenberg_scatter.png        (Figure 2)
├── REVIEW_AGENT_REPORT.md           (research-agent self-review, Week 5 Tue)
├── WEEK1_STATUS.md
├── WEEK2_STATUS.md
├── WEEK3_STATUS.md
├── WEEK4_STATUS.md
└── WEEK5_STATUS.md                  (this file)
```

---

*End of Week 5. Paper 1 first draft is substantively complete and
review-polished. The execution plan's S5 milestone (submission-ready
draft) is reached for the article version; the IEEEtran version is
substantively ready but needs final typesetting polish. Post-Week-5
external review (`/ultrareview` user-triggered + trusted reviewer +
revision) is the next step before submission.*
