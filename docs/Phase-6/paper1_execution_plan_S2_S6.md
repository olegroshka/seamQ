# Paper 1 — execution plan (S2 through S6)

**Subject:** "The Gaussian Petz recovery channel is the partitioned VAR(1) restricted forecast"
**Companion to:** `paper1_petz_forecasting_outline.md` (the section-by-section outline).
**Date:** 2026-05-16. **Owner:** Oleg.

This doc walks the synthesis protocol's S2 → S6 specifically for Paper 1. The outline
(`paper1_petz_forecasting_outline.md`) is the structural blueprint; this doc is the
*execution* blueprint — what to do, when, with what kill criteria.

---

## S2 — Paper 1 single-page synthesis

The protocol's S2 asks for: 3 strongest pieces of evidence the work is worth running, 3
strongest objections, 1 fact not known before, 1 fact expected but not found. Specialized
to Paper 1's specific claims.

### Three strongest pieces of evidence Paper 1 is worth writing

1. **The Petz-channel = restricted-forecast identity is algebraically certain.** P7a
   verified that the LHAW Gaussian Petz conditional-mean matrix `G_Petz = V_CB V_B^{-1} =
   (AΣ_f)_REM (Σ_f)_REM^{-1}` is by construction the Gaussian conditional expectation —
   equivalently, the BLP regression matrix for the restricted observer. No conjecture,
   no probabilistic claim, no numerical approximation. The identity is established by
   Gaussian conditioning theorem. **This is the core paper-worthy contribution and it's
   100% solid.**

2. **The structural backbone (LHAW 2017 Theorem 2) is published, peer-reviewed, and
   well-cited.** P5 audit verified arXiv:1703.06149 contains the five-way equivalence
   (log-det CMI = 0 ⇔ Schur saturation ⇔ block-diagonal precision ⇔ off-diagonal
   `X = Y C^{-1} Z^T` ⇔ Gaussian Petz recovery exists). We aren't proving the
   recoverability theorem — we're applying it. The risk of "is this even right?" is zero;
   the only risk is "is this application novel and useful?".

3. **The Bregman / Burg-entropy framing (P6) provides clean information-geometric
   grounding** without requiring exotic vocabulary or unfamiliar machinery. σ²_C as the
   trace-linear functional and I_2 as the log-det functional of a Bregman displacement on
   the SPD cone — both standard objects in matrix analysis. Reviewers who don't read
   quantum-information will still recognize the Bregman framework.

### Three strongest objections

1. **"This is just rewriting σ²_C in quantum-information vocabulary."** A reviewer can
   note that the Schur complement at the heart of the Petz channel is the same Schur
   complement at the heart of seam's Theorem 1, and that Gaussian conditioning gives the
   same matrix as BLP regression. From this view: nothing new. **Response (load-bearing
   for the paper):** the value is in the *identification* and what it brings. (a) Access
   to LHAW recoverability theorems (Sutter-Berta-Tomamichel, etc) — bounds on
   σ²_C-type quantities that classical forecasting literature doesn't have. (b) The
   dynamical reading (Petz channel = forecast operator) ports the LHAW framework into
   time-series at zero technical cost. (c) The cluster-decomposition Theorem T2 becomes
   a per-pair Petz-recovery question, with a measure of how close to vanishing each cross
   term is.

2. **The bosonic-V_cov claim is dead (P3).** A reviewer who skimmed the brainstorm seed
   might expect the paper to claim "V_cov is a bosonic state and σ²_C is a Gaussian
   quantum information quantity". P3 makes that false generically. **Response:** turn it
   into a feature. The paper's framework is *classical Gaussian* recoverability theory,
   which doesn't need bosonic structure. The no-go in §5 is included precisely to
   foreclose this reading. The paper does NOT claim bosonic V_cov. Reviewers who confuse
   "Gaussian QI" with "bosonic QI" can be redirected.

3. **The ratio σ²_C / I_2 is not constant (P4).** Phase-2 mid-cycle framed the seed-1001
   ratio 0.943 as suggestive of approximate identity. P4 across 600 instances shows mean
   1.75 ± 1.20. A reviewer reading just Phase-2 might think the paper is built on a
   sample-of-one. **Response:** the paper does NOT claim "ratio ≈ 1". It claims the
   trace-linear / log-det Bregman duality, which is EXACT (no ratio). The "near-1"
   observation on seed 1001 is a curiosity, not a claim. Phase-2 §16 already corrects
   this.

### One fact I didn't know before

**The "quantum" in Gaussian quantum information is largely vocabulary, not structure.**
LHAW 2017 prove their Theorem 2 for any positive-definite V_ABC; no bosonic / symplectic
structure needed. The Gaussian Petz map (Lami-Das-Wilde 2017) is similarly classical
when restricted to commuting-quadrature states (which is most of what we care about for
forecasting). The "quantum information" framework's mathematical content is largely
classical Gaussian linear algebra; the quantum origin is historical motivation. This is
*why* Paper 1 survives despite P3 killing the bosonic interpretation — the structural
math doesn't depend on bosonic lift.

### One fact I expected to find but didn't

**I expected the "Petz channel = forecast" identity to require some non-trivial
derivation.** It doesn't. By construction:
- Gaussian conditioning matrix = `V_CB V_B^{-1}` (statistics 101)
- BLP regression matrix = `V_CB V_B^{-1}` (econometrics 101)
- LHAW Gaussian Petz conditional-mean = `V_CB V_B^{-1}` (quantum information 101)

All three are the same matrix. The "novelty" of Paper 1 is the *observation that the
three labels apply to the same object*. This is a Tarski-style "the morning star is the
evening star" observation: useful, paper-worthy, but in a sense trivial once stated. The
paper's value is in *applying the framework that flows from the identification*, not in
the identification itself.

---

## S3 — Decision tree: what makes it into Paper 1

Given S2's evidence/objections, which claims commit, which scrub, which get follow-up.

### IN (commit — core paper content)

| Claim | Source | Status |
|---|---|---|
| Petz channel = VAR(1) restricted forecast | P7a; outline §3.3 | Algebraically verified |
| σ²_C = trace error of Petz recovery channel | Phase-2 + outline §3.4 | Algebraically verified |
| σ²_C and I_2 are dual functionals on a Bregman displacement | P6 audit + outline §3.5 | Stein/log-det divergence is exact |
| Cluster decomposition cross-terms = per-pair Petz Schur saturation gaps | Phase-2 §9; outline §4 | Verified symbolically at K=4 |
| V_cov is generically not Heisenberg-positive | P3; outline §5 | Empirically established (n=600) |
| Bregman / Burg-entropy SPD framework grounding | P6 audit; outline §3.5 | Mature reference theory |

### OUT (scrub — too weak or wrong)

| Claim | Reason | Where it went |
|---|---|---|
| σ²_C / I_2 ratio ≈ 1 | Non-generic (P4: mean 1.75 across 600 instances) | Replaced by Bregman-duality framing |
| V_cov is generically bosonic | False (P3: 28.8% only) | Section 5 no-go; framework doesn't need it |
| Spekkens H+/H- sectorization | Not supported (P7c: KS p = 0.45) | Discussion §6.5 as open question, not load-bearing |
| B1b strong form (Petz quantum Markov chain) | Signature mismatch (Phase-2 §9) + Petz-Pitrik (1b) shows bosonic QCMI is strictly stronger | §6.3 discussion item only; not a claim |
| Symplectic eigenvalues as load-bearing | The 2-pair-degenerate spectrum on seed 1001 was a bug artifact; non-load-bearing | Mentioned in §5 as part of the no-go |

### FOLLOW-UP (defer to a separate paper or appendix)

| Item | Why deferred | Where |
|---|---|---|
| Sutter-Berta-Tomamichel approximate recovery applied to σ²_C | Needs additional derivation; could be a whole follow-up paper | Mentioned in §6.2; might draft a 4-page note as a companion |
| Spekkens contextuality witness on H+ sector | P7c showed naive witness doesn't work; needs refined witness construction | Open question in §6.5; potential follow-up |
| VAR(p) extension for p > 1 | Easy in principle; doesn't add to Paper 1's main point | Follow-up paper |
| Approximate Petz recovery error bounds with sample noise | Phase-2 is on exact Σ_f; real-world uses estimated Σ̂_f. Relevant for harp scope. | Follow-up paper (Paper 3?) |

---

## S4 — Adversarial reviewer responses (per retained claim)

For each IN claim from S3, the strongest objection a real reviewer might raise + our prepared response. This is the "response-to-reviewer drill" run *before* submission.

### Claim 1 — Petz channel = VAR(1) restricted forecast

**Strongest objection.** "The matrix `V_CB V_B^{-1}` is the standard Gaussian conditional-expectation matrix; it has been known since 1900s probability theory. Calling it 'Petz channel' is a vocabulary game."

**Response.** Accepted as fact and reframed as the central observation. The Gaussian conditional-expectation matrix has THREE names in three different communities (statistician's BLP, econometrician's optimal forecast, quantum-information's Petz mean) and a reader entirely fluent in one of those vocabularies is likely unaware of the other two. The paper's contribution is the *bridge*: by identifying the same matrix across vocabularies, all theorems from any of those bodies apply to the others. In particular, LHAW 2017 + Sutter-Berta-Tomamichel-type approximate-recovery bounds, which are not in the econometric literature, immediately apply to the forecast operator and yield non-trivial bounds on σ²_C-style quantities. The vocabulary game *is* the result; we're explicit about that.

### Claim 2 — σ²_C = trace error of the Petz recovery channel

**Strongest objection.** "σ²_C is computable directly via seam Theorem 1; presenting it as a Petz channel error is gratuitously categorical."

**Response.** The categorical framing buys us three things the direct computation doesn't:
(a) **Recoverability bounds.** Bounds on σ²_C from above by other Gaussian information quantities (LHAW + Wilde-type approximate recovery), which the direct trace doesn't give.
(b) **Generalization.** The framework extends to VAR(p), to switching-regime VARs, and to non-stationary settings where seam's Theorem 1 needs to be re-derived but the Petz framework just applies.
(c) **Empirical interpretation.** The "Petz error" reading suggests new diagnostics (Paper 2's frame-incompatibility diagnostic is exactly this). The trace formulation alone does not suggest empirical diagnostics.

### Claim 3 — Bregman / Burg-entropy duality on the SPD cone

**Strongest objection.** "The Bregman geometry of the SPD cone is mature (Dhillon-Tropp 2007, Cichocki et al, Nielsen). Identifying σ²_C and I_2 as Bregman-related is not novel."

**Response.** The Bregman *machinery* is mature; the *application* to forecasting is novel. We don't claim to invent the log-det Bregman divergence — we claim that partitioned-VAR forecast-variance differentials sit inside it as the natural trace-linear functional, on the same Schur-complement displacement as the log-det Gaussian CMI. The P6 audit recommended this exact framing as "load-bearing for §6 information-geometric grounding"; it's grounding, not novelty claim. The novel observation is item 1 (Petz=forecast); the Bregman framework is the context that makes the observation interpretable.

### Claim 4 — Cluster decomposition cross-terms = per-pair Petz Schur saturation gaps

**Strongest objection.** "Seam's Theorem T2 already proves this; Paper 1's per-pair Petz analysis is redundant."

**Response.** T2 proves the algebraic decomposition; the Petz framing tells us *what each cross-term is in information-theoretic terms*. Specifically:
- σ²_{C,cross}(j, k) = 0 iff there exists a Gaussian Petz recovery from REM to (LOC_j, LOC_k) sub-block, by LHAW Theorem 2 applied to the (LOC_j, REM, LOC_k) tripartite Gaussian state.
- This gives an operational meaning to "the cross-term vanishes": it's the same as saying that knowing past_REM is sufficient to recover (past_LOC_j, past_LOC_k) information-theoretically.
- Crucially, it lets us ask "*how close* to vanishing is σ²_{C,cross}(j, k)?" via Sutter-Berta-Tomamichel approximate-recovery bounds — a question T2 doesn't naturally answer.

### Claim 5 — V_cov is generically not Heisenberg-positive

**Strongest objection.** "Including a negative result in the same paper is unusual; it should be its own note."

**Response.** Three reasons it belongs in Paper 1:
(a) **Scope clarification.** Without §5, a reviewer might think the paper claims to lift V_cov to a bosonic state (because Gaussian QI implies bosonic Gaussian QI to some readers). §5 explicitly forecloses this reading and clarifies what classical-Gaussian framework the paper IS using.
(b) **Preempting confusion.** Phase-4/4a O1 is a real, raised, public objection to the brainstorm-seed program. By addressing it in §5 with the actual sweep data, we preempt the reviewer who would otherwise frame this as an unanswered concern.
(c) **The result is short.** 600 lines of sweep data + a paragraph of characterization. It doesn't deserve its own paper; it deserves a section.

### Claim 6 — Bregman framework grounding

(Covered jointly with Claim 3 above.)

---

## S5 — Detailed writing plan (week-by-week)

5 weeks of focused writing, with explicit dependencies and milestones. Each week's deliverable is a self-contained document; the final assembly is week 5.

### Week 1 — Sections 1 (Intro) + 2 (Preliminaries) + reference compilation

**Goal:** Have a self-contained introduction + preliminaries that a Gaussian-QI reader can pick up cold. Plus a complete BibTeX file with all references resolved.

**Sub-tasks:**

| Day | Task | Output |
|---|---|---|
| Mon | Draft §1.1 motivation + §1.2 the σ²_C closed form recap | ~600 words |
| Tue | Draft §1.3 the Gaussian-QI parallel + §1.4 main theorem statement | ~600 words |
| Wed | Compile references: seam, harp, LHAW, Adesso-Datta, Petz-Pitrik, Sutter-Berta-Tomamichel, BRS, Dhillon-Tropp, Cichocki, Nielsen | BibTeX file |
| Thu | Draft §2.1-§2.3 (VAR(1), σ²_C, V_cov structure) | ~600 words |
| Fri | Draft §2.4-§2.5 (T2 recap + LHAW Theorem 2 statement) | ~600 words |

**Milestone:** End-of-week-1: A complete, self-contained §1 + §2 (~2400 words), plus references.bib, plus a draft figure (the σ²_C Schur complement picture).

**Dependencies:** none (all material exists in FINDINGS / QUANTUM_FRAMING / outline).

**Kill criterion:** if §2.5 can't state LHAW Theorem 2 in 5-6 lines, that's a flag for "the framework is too dense for this paper"; pivot to a shorter informal recap with a citation.

### Week 2 — Section 3 (the main theorem)

**Goal:** A complete, rigorous Section 3 with all three Claims (Petz=forecast, σ²_C=trace error, Bregman duality) stated, motivated, proved.

**Sub-tasks:**

| Day | Task | Output |
|---|---|---|
| Mon | Draft §3.1 (the tripartite Gaussian state on V_cov, no bosonic structure needed) | ~400 words |
| Tue | Draft §3.2 (Petz recovery map; LHAW formula); identify Lemma A1 (matrix form of Petz channel for V_ABC) | ~600 words |
| Wed | Draft §3.3 (dynamical reading) + Claim 1 statement + proof | ~500 words |
| Thu | Draft §3.4 (σ²_C as Petz error) + Claim 2 statement + proof | ~500 words |
| Fri | Draft §3.5 (Bregman duality) + Claim 3 statement + proof | ~500 words |

**Milestone:** End-of-week-2: A complete §3 (~2500 words) with three formal Claims and proofs. Total paper word count so far: ~5000 words.

**Dependencies:** Week 1 outline (so the preliminaries are stable).

**Kill criterion:** if proving Claim 4 (cluster decomposition) hits a wall, the paper can still work without it — §3 alone is paper-worthy. Decision made by end of week 2 on whether to include §4 or defer.

### Week 3 — Sections 4 (cluster decomp) + 5 (no-go)

**Goal:** Sections 4 and 5 drafted. Cluster decomp shown to follow from §3 via per-pair Petz. No-go presented honestly with the sweep data.

**Sub-tasks:**

| Day | Task | Output |
|---|---|---|
| Mon | Draft §4 cluster decomposition. Re-prove Claim 4 (σ²_{C,cross}(j,k) = per-pair Petz Schur gap) symbolically. Use Phase-2 §9 as basis. | ~700 words + symbolic computation in `phase_b_cluster_decomp.py` (new file) |
| Tue | Polish §4 proof; verify numerical match on seed 1001. | Verified |
| Wed | Draft §5.1-§5.2 (Heisenberg positivity constraint + the 600-instance sweep) | ~400 words |
| Thu | Draft §5.3-§5.4 (what this means for the framework + failure region characterization) | ~400 words |
| Fri | Polish §5 + figure showing the sweep result | Final figure + section |

**Milestone:** End-of-week-3: Complete §4 + §5 (~1500 words). Total paper count: ~6500 words.

**Dependencies:** Week 2 main theorem; access to `Phase-2/p3_p4_results.json`.

**Kill criterion:** If §4 (per-pair Petz cluster decomp) can't be proved cleanly, drop it to a discussion item and target ~5000 words total. The paper still works.

### Week 4 — Sections 6 (Discussion) + 7 (Conclusion) + Appendices

**Goal:** Discussion and appendices drafted; full paper assembled.

**Sub-tasks:**

| Day | Task | Output |
|---|---|---|
| Mon | Draft §6.1 implications + §6.2 SBT recoverability | ~500 words |
| Tue | Draft §6.3 B1b signature mismatch + §6.4 what we don't claim | ~400 words |
| Wed | Draft §6.5 open questions + §7 conclusion | ~400 words |
| Thu | Draft Appendix A (full proofs of Claims 1-4) | ~800 words |
| Fri | Draft Appendix B (Bregman / Burg-entropy on SPD) + Appendix C (sweep methodology) | ~700 words |

**Milestone:** End-of-week-4: Complete first draft ~8500 words (incl. appendices). Ready for internal review.

**Dependencies:** Weeks 1-3.

### Week 5 — Polish, internal review, submission preparation

**Goal:** Polished submission-ready draft.

**Sub-tasks:**

| Day | Task | Output |
|---|---|---|
| Mon | Cross-section consistency: ensure terminology matches, citations are complete | Draft v2 |
| Tue | Run `/ultrareview` (multi-agent cloud review) on the draft | Review feedback |
| Wed | Address ultrareview feedback | Draft v3 |
| Thu | Final pass: title, abstract, keywords, figures, references | Submission-ready |
| Fri | Format for target venue (IEEE TIT first) | LaTeX submission package |

**Milestone:** End-of-week-5: submission-ready draft.

**Dependencies:** Weeks 1-4.

---

## S6 — Post-draft review, venue selection, submission strategy

### S6.1 Internal review protocol

Before any external submission:

- **Round 1: Own re-read** (1 day cool-off + read). The author re-reads the full draft after 1 day of break. Goal: catch fluency issues, claim-inconsistency, weak phrasings.
- **Round 2: Claude / `/ultrareview`** (1 day). Multi-agent cloud review; surfaces blind spots.
- **Round 3: One trusted reviewer** (1 week). Someone in either Gaussian-QI or
  time-series stats who's read the brainstorm seed. Most useful if they're skeptical of
  the bridge.
- **Round 4: Final response + revision** (3-5 days). Address all Round-3 feedback.

Total post-draft → submission: ~2 weeks beyond Week 5.

### S6.2 Venue ranking

| Tier | Venue | Why | Fit | Time-to-decision |
|---|---|---|---|---|
| 1 | IEEE Transactions on Information Theory | Standard top venue for info-theoretic stats and Gaussian-QI applications | Excellent | 6-12 months |
| 1 | Annals of Statistics | Top stats venue; sympathetic to mathematical novelty + econometric applications | Excellent | 6-12 months |
| 2 | Bernoulli | Well-regarded; broader scope including time series | Good | 6-9 months |
| 2 | Journal of Multivariate Analysis | Matrix-analysis-friendly; Schur-complement subject area | Good | 4-6 months |
| 3 | Information and Inference (Oxford) | Newer; quality | OK | 3-6 months |
| 3 | Physical Review X Quantum | Quantum venue; might be skeptical of econometric application but possible | Risky | 4-8 months |
| - | arXiv first | Always, regardless of venue choice | n/a | Immediate |

**Recommendation:** Submit to IEEE TIT first. If rejected with constructive review, submit to Annals (typically Annals editors are receptive after a TIT review pass). If both reject, J. Multivariate Analysis is the fallback. **Always arXiv first** to establish precedent (this is also why the LHAW prior-art check matters — we don't want LHAW co-authors to be surprised).

### S6.3 Pre-submission ethics / courtesy

LHAW 2017 is the structural backbone. Common courtesy:
- arXiv preprint first.
- A short heads-up email to one of the LHAW authors (Adesso is likely most reachable) saying "we have a paper that builds on your Theorem 2 with a forecasting application; would you like to see the preprint before public release?"
- This is optional but good practice; LHAW co-authors might suggest framing improvements.

### S6.4 Expected review feedback (and how we plan to respond)

Based on Phase-4/4a (the adversarial pre-review of B1), expect:

1. **"V_cov isn't bosonic"** — handled by §5 (we say so explicitly + sweep data + show our framework doesn't need bosonic). **Should be a deal-closer if §5 is clearly written.**

2. **"σ²_C is just a regression residual; quantum framing is cosmetic"** — handled by the Claim 1 response above (the framework brings new theorems: SBT recoverability, cluster-decomp Petz interpretation, dynamical applications). Plus the Paper 2 empirical companion shows the framing produces a *useful diagnostic*.

3. **"The cluster decomposition could be derived purely classically"** — true; the Petz framing is a re-derivation that gives access to approximate-recovery bounds. The value-add is in the framework, not in the theorem.

4. **"What about VAR(p) for p > 1?"** — natural follow-up question. Briefly addressed in §6.5; full treatment in a companion paper.

5. **"Why no empirical validation?"** — addressed by pointing at Paper 2 as the empirical companion. Paper 1 is the theory anchor; Paper 2 is the empirical contribution. They're complementary.

6. **"The Spekkens sector / Bregman duality / etc — are these load-bearing or window-dressing?"** — load-bearing in the specific senses spelled out in §3.5 and §5; we are explicit about what's claimed and what's discussion.

### S6.5 Kill criteria for the Paper 1 effort

Stop and pivot if:
- **Week 1 kill:** No clean way to write §2.5 LHAW Theorem 2 in 5-6 lines. (Indicates the framework is too dense for this paper. Pivot: simpler informal recap.)
- **Week 2 kill:** Claim 1 (Petz=forecast) proof has a hidden subtlety. (Unlikely — it's algebraic by construction — but if so, pivot to non-Petz exposition.)
- **Week 3 kill:** §4 cluster decomp Petz analysis fails to close. (Drop §4; target ~5000 words.)
- **Week 5 kill:** Ultrareview surfaces a foundational error. (Address before submission; delay 2-4 weeks if needed.)

---

## Time budget summary

| Phase | Activity | Time |
|---|---|---|
| Week 1 | Sections 1, 2 + references | 5 days |
| Week 2 | Section 3 main theorem | 5 days |
| Week 3 | Sections 4 cluster + 5 no-go | 5 days |
| Week 4 | Sections 6 discussion + 7 conclusion + appendices | 5 days |
| Week 5 | Polish + internal review (rounds 1-2) | 5 days |
| Post-draft | Review (rounds 3-4) | 10 days |
| Submission prep | Format for venue | 2 days |
| **Total to submission** | | **32 days (~6.5 weeks)** |

If serial and full-time: ~6.5 weeks. If part-time (50%): ~13 weeks. If with significant
Claude / AI assistance (drafting boilerplate sections, formatting, references): probably
4-5 weeks.

---

## Dependencies on Phase-3 / Phase-2 artefacts (sanity check)

Paper 1 depends on existing artefacts as follows:

| Section | Depends on |
|---|---|
| §1 Intro | seam paper; harp paper; QUANTUM_FRAMING.md |
| §2 Preliminaries | seam paper; LHAW 1703.06149 (already verified via P5) |
| §3 Main theorem | Phase-2 (Path β); P7a results |
| §4 Cluster decomp | Phase-2 §9 (needs clean-up); `phase2_seed1001.py` |
| §5 No-go | P3 sweep results (`p3_p4_results.json`); P3 scatter plot |
| §6 Discussion | QUANTUM_FRAMING.md + SEED_ERRATA.md + Phase-1/1b notes on Petz-Pitrik |
| Appendices | All Phase-2 and Phase-3 outputs |

**All dependencies exist.** No new computation is required for the first draft. Optional: extra symbolic verification at K=6, K=8 (1 day each) to strengthen Claim 4.

---

## What this plan does NOT cover (out of scope for Paper 1)

- Paper 2's writing plan — to be drafted separately after Paper 1's S2-S6 is locked in.
- Sutter-Berta-Tomamichel approximate-recovery bounds applied to σ²_C — flagged as a follow-up paper or extended discussion. Could be added to Paper 1's §6.2 as a worked example if time permits; if not, defer.
- VAR(p) extension for p > 1 — explicitly out of scope.
- Bootstrap CI / finite-sample analysis of σ²_C estimation — out of scope (relevant for Phase-3 / Paper 2).
- Comparison with non-Gaussian recovery (where Petz-Pitrik applies more directly) — out of scope.

---

*End of Paper 1 execution plan (S2-S6). Outline companion: `paper1_petz_forecasting_outline.md`.
After Paper 1 submission, draft `paper2_execution_plan_S2_S6.md` using this as a template.*
