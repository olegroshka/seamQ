# Round 2 — close-out

**Date:** 2026-05-17.
**Manuscript SHA before round:** `025fa87` (HEAD on `main` at round-2
intake).
**Manuscript SHA after round:** [to be filled after author sign-off].
**Round goal (from METHODOLOGY):** "Catch what round 1 missed; verify
round-1 fixes didn't break anything. Acceptance signal: all three
referees converge on 'minor revision' or better."
**Acceptance signal achieved?** Yes (subject to author sign-off on the
re-review fixes). After the round-2 referee reports were addressed and
the block-aware KL framing was lifted to a load-bearing section
(out-of-band strengthening), the three referees re-read the manuscript
and returned second-pass reports (`R1_quantum_info_review_r2.md`,
`R2_stats_econometrics_review_2.md`, `R3_matrix_convex_review_2.md`).
The methodology's round-2 acceptance signal — "all three referees
converge on 'minor revision' or better" — is now met. R3's re-read
caught three real math bugs in the out-of-band block-aware KL
strengthening text (not in the algebra; in three sentences I wrote
around `eq:hierarchy`); these have been fixed.

## Referee recommendations

| Referee | Round-1 | Round-2 (first read) | Round-2 (re-read) |
|---|---|---|---|
| R1 (QI) | major | minor | **accept with minor corrections** |
| R2 (stats) | major | minor | minor |
| R3 (matrix) | major | major (single Lemma 9 bug) | **minor** |

R1 moves to the "accept" track; R3 moves up from major to minor; R2
holds at minor.

## What changed in this round

Edits grouped by section (all in
`seamqi_arxiv_submission/seamqi.tex` unless noted):

**Title / abstract.**
- Title unchanged.
- Abstract: "three names in three disconnected literatures" → "three
  names in three traditions previously unconnected by this
  identification" (R1.6).

**§1 Introduction.**
- §1 first quoted statement softened: "three names that have not
  previously been collected behind a single Schur-complement
  identification at the level of the Petz-recovery channel" (R1.6).
- New "Relative novelty" paragraph at end of §1 partitioning credit on
  Theorems 5, 7, and Corollary 8 against Dhillon–Tropp, LHAW / LDW,
  FR / SBT / Wilde / JRSTW, and Amari / Carlen (R1.1, R1.9, R1.10).

**§2 Setup.**
- VAR(1) recursion / Lyapunov / $\Vcov$ / block identifications now use
  boldface $\mathbf{A}$ for the autoregressive coefficient matrix, with
  italic $A$ reserved for the LHAW block label (R2.3).
- New paragraph stating the italic / boldface typographic convention.
- **New Table `tab:block_correspondence`** mapping LHAW block labels to
  VAR(1) blocks side-by-side (R1 Suggestion 1, R2.3, R3 Suggestion 1).

**§2.5 LHAW.**
- New sentence after \eqref{eq:IM_def} clarifying that
  $\det V_{AB}, \det V_{BC}$ are determinants of principal two-party
  sub-matrices, not of the rectangular cross blocks (R3.4).

**§3 Bridge.**
- Lemma 2 (`lem:bridge`) statement: distinguishes principal sub-matrices
  from rectangular cross blocks explicitly (R3.3).
- Remark 4 (`rem:three_names`): traditions studied in parallel rather
  than disconnected; Amari / information geometry acknowledged as
  precursor for (i)↔(ii); locates new content at (ii)↔(iii) under LHAW
  Petz reading (R1.6, R1.10).
- Post-Theorem 5 paragraph anchors "Bregman displacement" terminology
  with Burg / log-det potential and base point (R3.7).
- Corollary 8 proof: expanded $(P^{-1})_{CA}$ derivation to two
  intermediate Schur steps; new cite `hornjohnson2012` (R1.2, R3.9).

**§3.3 Explicit channel + bound.**
- **Lemma 9 / `eq:channel_VAR1`: $C$-block of $K_{\rm VAR(1)}$ corrected
  from $(\Sigmaeps)_\REM$ to $\Cov(C\mid B)$.** Post-equation prose
  rewritten to clarify the channel-noise vs $\alpha_0$ role split
  (R3.1). **This is the single substantive correction of this round.**
- Lemma 9 proof opening: rewritten to state the channel reproduces
  *conditional marginals* and *imposes* conditional independence; the
  full conditional law is not reproduced off saturation (R3.2).
- **New \eqref{eq:CC_block_check} in Lemma 9 proof**: explicit one-line
  $(C, C)$-block verification $[\mathcal{R}(V_B)]_{CC}
  = V_{CB} V_B^{-1} V_{BC} + \Cov(C\mid B) = V_C$ (R3 Suggestion 2).
- $B \to C$ block emphasised in post-equation prose as the BLP
  regression matrix on the restricted information set (R1 Suggestion 3).
- Theorem 10 proof: Jordan–Wielandt now explicit; cite `hornjohnson2012`
  (R1.4, R3.9).
- Numerical-assessment paragraph: opening sentence states
  $\Ntot = K_\REM$ explicitly per `tab:block_correspondence` convention
  (R1.3).
- **New post-Theorem 10 commentary paragraph** on operational utility
  for statistical readers (uniform vs MSE control) (R2.2).
- Reproducibility sentence expanded: lists all scripts and Python /
  NumPy / SciPy versions; notes arXiv source bundling (R3.5).
- Remark 11 (`rem:diag_A`): bold $\mathbf{A}$ throughout; intermediate
  algebraic line added (self-review P1.6 + R2.3).

**§3.5 Coding / MDL / IB / AIT.**
- **HARP empirical paragraph: closing qualification paragraph added** —
  plug-in heuristic, BIC asymptotic in $N$, finite-sample bias
  corrections not pursued; references §5 (R1.5, R2.1).
- MDL/BIC threshold sentence: now cites Lütkepohl Ch.~5 for the
  nested-Gaussian / structural-VAR likelihood-ratio reading (R2.4).
- IB paragraph: chain-rule identity now cites
  \cite[Thm.~2.5.2]{coverthomas2006} directly (R1 Suggestion 4).

**§4 Cluster decomposition.**
- Theorem 12 converse-direction caveat: non-cancellation conditions
  spelled out (R1 Suggestion 2; R2.3).
- `eq:sigCcross` uses $\mathbf{A}_{\REM, \LOC_j}$, $\mathbf{A}_{\REM,
  \LOC_k}^\top$ (R2.3).

**§5 Scope and limitations.**
- "Sharper recovery-error bounds" paragraph: spells out
  $\log(1+\lambda) \le \lambda$ + Hölder chain as a two-step derivation
  (R3.8); JRSTW citation added (R1.9).
- "Bosonic strengthening" paragraph: new sentence on
  $(\mathbf{A}, \Sigmaeps)$ sub-classes and scale-rescaling sensitivity
  (R1.8).

**Appendix A.**
- Lemma 13 proof: bold $\mathbf{A}$ in the VAR(1) recursion (R2.3).

**Figures.**
- Figure caption: $\rho(\mathbf{A})$ boldface (R2.3). No new figures.

**Bibliography (`references.bib`).**
- New entries: `junge2018universal` (R1.9), `carlen2010trace` (R1.9),
  `amari2016infogeom` (R1.10), `hornjohnson2012` (R3.9).
- All new entries cited in body. No orphans.

## What was declined

(Full justifications in `RESPONSE.md` "Items declined".)

- **R1.7** (suggestion to remove the algorithmic-CMI paragraph). The
  paragraph is hedged correctly and R1 explicitly notes that removal is
  the author's call. Kept as-is; logged for author override.
- **R2.5** (re-order so Prop 6 precedes Bregman identities).
  Partially declined. Re-ordering would re-open positioning questions
  that round-1 closed; abstract already names Prop 6 prominently. Logged
  for round 3 if R2 insists.
- **R3 Suggestion 3** (further architecturally separate population from
  empirical). Declined for round 2 beyond the HARP plug-in
  qualification. R3 approves the present matrix-bridge core;
  restructuring further would re-open positioning questions.

## Anything for next round

- **Verify R3 satisfaction with the Lemma 9 fix.** The single MAJOR R3
  concern of round-2 is now resolved (`eq:channel_VAR1` $C$-block now
  $\Cov(C\mid B)$; explicit $(C, C)$ verification \eqref{eq:CC_block_check};
  proof wording corrected). Round-3 re-review should confirm.
- Round-2 R1.7 — if the author elects to remove the §3.5 algorithmic
  CMI paragraph.
- Round-2 R2.5 — if R3 insists on re-ordering Prop 6 ahead of the
  Bregman / KL identities, this is a self-contained structural edit.
- Round-1 carry-overs not addressed in round-2:
  - R1.14 sub-item (LHAW eq.~(32) line-by-line transcription) — still
    deferred; no round-2 referee asked for it.
  - R1.16 (full Petz–Pitrik strictness theorem statement) — not
    triggered in round 2; the paper's relevant invocation now appears
    only in the (untouched) round-1 prose. Logged for round 3 if asked.
  - R3-round-1 Suggestions 3, 4, 5 (App. B SPD-metric comparison table,
    §5.4 Heisenberg-positive subfamily conjecture, full multi-$K$
    verification table for Theorem 7) — none triggered in round 2.
- The §3.5 algorithmic-CMI paragraph remains an open author-style
  question; R1's preferred resolution is removal, the author's prior
  preference was retention.

## Out-of-band strengthening: block-aware KL framing

After the round-2 referee reports were filed and the round-2 response
agent had completed its pass, the author engaged in additional dialogue
with referees that surfaced a strong consensus: the KL / block-aware
reading of Theorem 7 + Corollary 8 + the cluster decomposition was being
*underweighted* in the manuscript, and could plausibly be the strongest
deliverable of the paper if presented as a load-bearing thread rather
than a third-rank reading. Three referee notes (paraphrased and
synthesised) converged on the same prescription: (i) make explicit the
*block-aware* nature of the LHAW Petz comparison (R(V_B) preserves the
two-party (A,B) and (B,C) marginals exactly; the KL is an isolated
coding cost for the residual seam coupling Γ, not a generic
covariance-mismatch score); (ii) present the three functionals
(unweighted trace σ²_C, Mahalanobis-weighted Jeffrey-KL, log-det I_M)
as an explicit hierarchy on a common SPD Bregman displacement; (iii)
add per-pair KL identities for the cluster decomposition and the
observation that the cluster cross-term σ²_C,cross is a *bilinear*
contraction of per-pair Schur gaps through the autoregressive coupling
A_REM,LOC, hence non-additive in the per-pair gaps. The same
synthesis flags that (iv) the per-pair Jeffrey-KL gives a
scale-invariant, closed-form-differentiable block-aware loss for
cluster-structure discovery, and (v) one must explicitly *not* claim
additive per-block I_M decomposition because log-det is non-linear on
the SPD cone.

These are not direct responses to the three round-2 referee reports
(R1, R2, R3) — those responses are documented in `RESPONSE.md` and the
earlier sections of this status file — but they materially strengthen
the same section of the paper that those reviewers commented on. They
are recorded here for audit-trail completeness.

**What changed for this strengthening pass:**

- **Abstract** — Information-theoretic reading rewritten to lead with
  the *block-aware* framing and introduce the three-functional
  hierarchy; cluster cross-term flagged as bilinear and non-additive in
  per-pair gaps.
- **§1 Introduction** — Restructured the "matrix-analytic core"
  paragraph from twofold (Structural / Operational) to threefold (+
  Information-theoretic), with the new IT bullet introducing the
  block-aware framing and the three-functional hierarchy. The
  "Relative novelty" paragraph (added in round 2 per R1.1) is extended
  with item (iii) crediting Theorem 13 — per-pair KL identities and
  bilinear cluster coupling — as new content not covered by LHAW / LDW.
- **§3 Bridge (post-Corollary 8)** — Three new `\paragraph{}` blocks:
  *Block-aware reading.* (the discrepancy P - Q lives on the (A,C)
  block; the KL isolates the seam coupling; this is stronger than the
  generic CMI = KL identity);
  *Hierarchy of three functionals on the same Bregman displacement.*
  with new `eq:hierarchy` displaying the three quantities side by side
  and discussion of first-order agreement, global divergence,
  Mahalanobis scale-invariance;
  *Machine-learning reading.* (extended) with closed-form gradients via
  Lemma 9, scale-invariance as a training-objective advantage over
  σ²_C, and forward-pointer to the cluster extension.
- **§4 Cluster decomposition (post-Theorem 12)** — New
  **Theorem 13 (`thm:cluster_KL`): Per-pair KL identities and bilinear
  cluster coupling**, with parts (a) per-pair KL and Jeffrey-KL
  identities (`eq:KL_per_pair`, `eq:JKL_per_pair`) and (b) the bilinear
  cluster cross-term formula (`eq:cluster_bilinear`) plus a constructive
  proof of independence (amplification-by-alignment and
  cancellation-by-orthogonality phenomena). New
  **Remark 14 (`rem:nonadditivity`)**: non-additivity of I_M under
  cluster sub-partition versus the additive cross-term in trace
  functionals; explicit warning that
  log det(I + Σ M_jk) ≠ Σ log det(I + M_jk). New
  **Remark 15 (`rem:cluster_loss`)**: scale-invariant per-pair
  Jeffrey-KL gives a d-separation surrogate with closed-form gradients;
  per-pair sum alone does not minimise σ²_C because of the cross-term
  bilinear floor.
- **§5 Scope** — New "Block-aware loss design for representation
  learning" follow-up paragraph stating that training experiments and
  benchmarks are out of scope here but the loss construction and
  closed-form gradients via Lemma 9 are recorded as the natural ML
  follow-up.

**Theorem numbering after strengthening:**
1. thm:LHAW2 (Thm 1)
2. lem:bridge (Lem 2)
3. thm:bridge (Thm 3)
4. rem:three_names (Rem 4)
5. thm:bregman (Thm 5)
6. prop:incremental (Prop 6)
7. thm:KL (Thm 7)
8. cor:KL_asym (Cor 8)
9. lem:explicit_channel (Lem 9)
10. thm:opbound (Thm 10)
11. rem:diag_A (Rem 11)
12. thm:cluster (Thm 12)
13. **thm:cluster_KL (Thm 13)** — new this pass
14. **rem:nonadditivity (Rem 14)** — new this pass
15. **rem:cluster_loss (Rem 15)** — new this pass
16. lem:joint_cond_lyapunov (Lem 16) — renumbered from Lem 13

## Re-review pass (second-pass referee reports)

After the round-2 referee fixes and out-of-band block-aware KL
strengthening were applied, the same three referees re-read the
manuscript. The re-review reports surfaced a smaller, more local set of
items, three of which are real mathematical bugs in the
block-aware-KL strengthening text itself — not in the algebra of the
new theorems (which all three referees verify), but in three sentences
in the framing / hierarchy paragraphs. All three are now corrected,
along with the other re-review minor items.

**Re-review findings and fixes:**

- **R3.r2.1 [MAJOR/math]** Wrong Markov factorisation `P_{A|B} P_B
  P_{B|C}` → `P_{A|B} P_B P_{C|B}` (equivalently `P_{AB} P_{BC}/P_B`).
  Fixed in both §1 paragraph 4 and §3 block-aware-reading paragraph.
- **R3.r2.2 [MAJOR/math]** Hierarchy "all three agree to first order"
  is false — only Jeffrey-KL and `2I_M` agree; `σ²_C` does not unless
  `α_0 ∝ I`. Fixed: post-`eq:hierarchy` paragraph rewritten with
  R3's whitening interpretation.
- **R3.r2.3 / R1.r2.1 [MAJOR/math, MINOR]** Jeffrey-KL "uniqueness" of
  congruence-invariance claim is incorrect — both `KL_sym` and `I_M`
  are invariant; only `σ²_C` is not. Fixed: Jeffrey-KL distinguished
  from `I_M` by trace-linearity, not invariance.
- **R3.r2.4 [MINOR]** "Best block-aware surrogate" replaced by explicit
  uniqueness characterisation.
- **R3.r2.6 [MINOR]** "Stronger than abstract graphical-model identity"
  reframed as "identification of Markov completion with R(V_B) and with
  the VAR forecast-variance displacement" (R3's prescription).
- **R3.r2.7 [MINOR]** Ordered vs unordered pair convention in Remark
  15 clarified: `Σ_{j<k}` to avoid double-counting.
- **R3.r2.8 [MINOR]** "Closed-form gradients" softened to "analytically
  differentiable … optimisation geometry, convergence, and statistical
  consistency are open".
- **R1.r2.2 [MINOR]** Theorem 10 proof reorganised to lead with
  Jordan-Wielandt embedding.
- **R1.r2 NEUTRAL/suggestions** Hierarchy named "the LHAW Bregman
  hierarchy"; SGD conditioning sentence added to Remark 15; Remark 14
  Jeffrey-KL Mahalanobis cluster decomposition made fully explicit
  (`eq:JKL_cluster_decomp`).
- **R2.r2.2 [MINOR]** Remark 15 restructured into (i) structural
  regularisation (d-separation discovery) and (ii) variance-reduction
  targeting (needs hybrid loss with explicit `σ²_C,cross` term);
  explicit role separation per R2.
- **R2.r2.3 [MINOR]** Proposition 6 notation: lowercase `a, b` for
  realised vectors, italic `A, B, C` for block labels.

**Re-review compile chain:** `pdflatex × 4 + bibtex × 1`, run cleanly
from a cleared aux state.

## Post-re-review restructure (appendix migration for page budget)

After the re-review fixes landed at 21 pages, four substantial
application / numerical / interpretive sections were migrated to
appendices to bring the main-body page count back into the 14–16 page
range — without dropping any content. The restructure follows the
referee-conversation proposal verbatim: a Quantum-journal reader can
finish the QI / matrix-analytic content of the main body without ever
opening the appendices.

**Main body (now 15–16 pages, pp. 1–16):**
- §1 Introduction (with Relative-novelty paragraph)
- §2 Setup (with block-correspondence Table 1)
- §3 The bridge (Lemma 2, Theorem 3, Remark 4)
- §3.1 Bregman duality, regression, and KL identification
  (renamed from "Two more readings: regression and relative entropy";
  contains Theorem 5, Proposition 6, Theorem 7, Corollary 8, block-aware
  reading, hierarchy display `eq:hierarchy`, ML reading, and a short
  Interpretive consequences paragraph forward-referencing Appendices
  B–D)
- §3.2 Explicit recovery channel and an operational bound
  (Lemma 9, Theorem 10, operational discussion; numerical assessment
  is summarised in one sentence with forward-reference to Appendix E)
- §4 Cluster decomposition (Theorem 12, Theorem 13, Remarks 14 and 15)
- §5 Scope and limitations

**Appendices (now 5 pages, pp. 17–21):**
- A. Joint-past conditional covariance (existing Lyapunov lemma)
- B. Coding-cost reading and an MDL/BIC threshold (eq:mdl_threshold +
  80-configuration verification, moved from the former §3.5)
- C. Algorithmic conditional mutual information (heuristic) (Brudno
  analogy, moved verbatim with the same hedging)
- D. Empirical check on the HARP panel (30-partition results,
  directional-partition headline, plug-in qualification paragraph)
- E. Numerical assessment of the operator-norm bound (3000-instance
  sweep, push-test to K = 256, diagonal-A saturation Remark 11, and
  Figure 1)

**Inlined into §3.1 (not promoted to a separate appendix):** the
information-bottleneck identity `I_M = I(A,B;C) - I(B;C)` (one sentence
in the Interpretive consequences paragraph) per the proposal's option
to fold IB rather than make a separate appendix.

**Prose tightening to recover headroom:** the post-`eq:hierarchy`
first-order / invariance / scale-rescaling discussion was condensed
to one paragraph (was two), and the ML-reading paragraph was condensed
similarly — preserving the corrected mathematical statements
(Jeffrey-KL and `I_M` both invariant; `σ²_C` not; Jeffrey-KL
trace-linear) but in tighter prose.

**Post-restructure compile chain:** `pdflatex × 4 + bibtex × 1`, run
cleanly from a cleared aux state.

## Compile status after round

- Errors: 0
- Warnings: 0
- Overfull boxes: 0
- Underfull boxes: 0
- PDF pages: 21 (was 14 on round-2 intake; +3 from round-2 referee
  fixes → 17; +3 from out-of-band block-aware strengthening → 20;
  +1 from re-review fixes → 21; the appendix restructure preserves
  the page total but moves ~5 pages of application / numerical
  content out of the main body, so the **main body is now 15–16 pages**
  with appendices A–E occupying the remaining 5)
- Build chain: `pdflatex × 4` + `bibtex × 2`, run cleanly from a
  cleared aux state.
- PDF file size: 751 934 bytes.

## Theorem numbering after appendix restructure

The main-body theorem numbering is unchanged from the previous pass:
Thm 1 (LHAW), Lem 2 (bridge), Thm 3 (bridge), Rem 4 (three names),
Thm 5 (bregman), Prop 6 (incremental), Thm 7 (KL), Cor 8 (KL_asym),
Lem 9 (explicit channel), Thm 10 (opbound), Thm 12 (cluster), Thm 13
(cluster_KL), Rem 14 (nonadditivity), Rem 15 (cluster_loss). Rem 11
(diag_A) and Figure 1 (bound_scout) now live in Appendix E, but their
labels are unchanged so cross-references resolve correctly. Lem 16
(joint_cond_lyapunov) is in Appendix A. The IB identity `eq:bottleneck`
is now inlined as one sentence in the Interpretive consequences
paragraph of §3.1; the equation label is no longer present (no
references to it remained).

`eq:mdl_threshold` is now in Appendix B; `eq:bridge` and `eq:opbound`
in §3.

## Outstanding TODOs

- The author may wish to confirm that the round-2 edits in `seamqi.tex`
  read fluently in the compiled PDF; the response agent verified
  algebra and compile cleanness but did not perform a full close-read
  pass for prose flow on every edited paragraph.
- `quantum-journal/seamqi.tex` has **not** been touched in round 2,
  per the methodology's "Never silently merge changes into
  `quantum-journal/`" rule. Mechanical merge into the
  Quantum-journal-class version is deferred until review settles, as
  instructed.
- The R3 reproduction concern (R3.5) noted that the script and CSV
  files were not visible in R3's review upload. The files are present
  in `seamqi_arxiv_submission/` and the §3.3 reproducibility sentence
  now lists them explicitly with versions; if the author re-uploads for
  round 3, please ensure the ancillary `b_scout_*.py`,
  `b_scout_*.csv`, `c_harp_empirical.py`, and `c_ait_explore.py` files
  ship with the arXiv source bundle.
- Self-review pre-round-2 (see `../SELF_REVIEW_PRE_ROUND2.md`) flagged
  one open author-style question (P2.1: whether the current title now
  undersells the substantive content given the KL / Bregman /
  relative-entropy structure). Title was retained in round 2; this is
  an author decision and is not blocking.
