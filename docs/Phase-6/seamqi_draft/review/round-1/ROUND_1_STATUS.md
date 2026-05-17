# Round 1 — close-out

**Date:** 2026-05-17.
**Manuscript SHA before round:** `025fa87` (pre-round-1 HEAD on `main`).
**Manuscript SHA after round:** [to be filled after author sign-off].
**Round goal (from METHODOLOGY):** "Catch substantive errors. Cool-off +
cold-read by three eyes from three traditions. Acceptance signal: no
referee marks the paper 'reject' or 'major revision—rewrite'. At most
one 'major revision' with addressable feedback."
**Acceptance signal achieved?** Not yet — all three referees recommend
"major revision" but the feedback is addressable, no referee marks the
paper as "reject" or "major revision—rewrite", and the proposed edits in
RESPONSE.md fully resolve every BLOCKING item. Round~2 is the
appropriate next step (re-review of the revised manuscript).

## Referee recommendations

| Referee | Round-1 recommendation | Round-0 (Week-5 self-review) |
|---|---|---|
| R1 (QI) | major revision | — (no prior round) |
| R2 (stats) | major revision | — |
| R3 (matrix) | major revision | — |

The pre-round-1 Week-5 self-review (one AI agent against an earlier
draft) is preserved at `../REVIEW_AGENT_REPORT.md` and is treated, per
the methodology, as a single weak prior, not as a referee. Its findings
S1, S2 (Lemma~3.1 ≃ R1.2 / R3.1) were independently confirmed by R1 and
R3 in round~1; its framing recommendations F1, F2 (title and abstract)
were partially adopted in round~1; its F3 (demote §5) was rejected
because R3 explicitly approves the current §5 placement.

## What changed in this round

Edits grouped by section of the paper (all in
`seamqi_arxiv_submission/seamqi.tex` unless noted):

**Title / abstract.**
- Title: "Forecast-variance differentials as Gaussian Petz recovery
  errors" → "Forecast-variance differentials and Gaussian Petz
  recoverability" (R1.11, R3.6).
- Abstract: rewritten end-to-end (three-names lead;
  conditional-mean / gain operator language; $\Gamma$-quadratic-form
  expression for $\sigma^2_C$; population-level scope; SBT bridge
  qualified; 28.8% qualified as coordinate-scale-dependent). Covers
  R1.2, R1.3, R1.4, R1.7, R1.8, R1.10, R1.11, R2.2, R3.6.

**§1.1 Motivation.**
- New "Scope" paragraph: population-vs-sample sentence + forecast
  reconciliation positioning (cites `hyndman2011optimal`,
  `wickramasuriya2019`). R2.2, R2.3.
- Closing italics → trace-functional sibling language. R1.10, R1.11.

**§1.3 Algebraic parallel.**
- Item (v) Williamson bullet split / qualified to record that Williamson
  normal form is generic for SPD; Heisenberg constraint is the bosonic
  specialisation. R3.7.

**§1.4 Main theorem informal.**
- $\Gamma$ defined explicitly; items (i)–(iii) rewritten to use
  channel-mean / gain operator language, $\Gamma$-quadratic-form
  expression for $\sigma^2_C$, and unweighted-trace vs log-det wording.
  R1.4, R1.10, R3.6.

**§2.3 Forecast-variance differential.**
- New opening paragraph mapping LHAW block notation to seam-paper
  subscripts (resolves R1.9 Eq.~(9) overload) + formal
  sigma-field definition of restricted / joint observer (R1.13).

**§2.5 LHAW.**
- "Factor of two with Shannon CMI" wording corrected: equation IS the
  Shannon CMI in nats; Rényi-2 bosonic version agrees up to vacuum
  constants. Wires in `lami2016logdet`, `lieb1973convex`,
  `carlenlieb2002`, `ruskai2002`. R3.5.
- LHAW Theorem~2(iv) rewritten with channel parameterization by
  $V_{AB}, V_{BC}$, marginal preservation, and explicit $(A,C)$
  recovery-error description. R1.1, R1.14.

**§3.1 Tripartite Gaussian covariance.**
- Subsection title "state" → "covariance". R1.12.
- New "Notation note" paragraph documenting the $A$-overloading. R2.4.

**§3.2 Schur-complement residual variance and LHAW saturation gap.**
- Subsection rewritten end-to-end. The old "Lemma~4 ($(C,C)$
  recovery-error)" replaced with new Lemma~4 (a) Schur-complement
  residual variance and (b) Markov-saturation identity
  $\Cov(C|B) - \Cov(C|A,B) = \Gamma^\top \Cov(A|B)^{-1} \Gamma$ with
  explicit Schur-of-Schur derivation. New
  Remark~\ref{rem:petz_mean_channel} on marginal preservation and
  $(A,C)$-block recovery error. Positivity preconditions stated
  explicitly. "CPTP" wording removed.
  R1.1, R1.2, R1.3, R1.4, R1.12, R3.1, R3.4.

**Figure~1.**
- Caption rewritten to reflect the new framing (red box = residual
  covariance, blue box = $\Gamma$ = the $(A,C)$-block LHAW recovery
  error; full quadratic-form formula for $\sigma^2_C$ recorded). R1.2.

**§3.3 Claim 1.**
- Subsection title and prose clarified: channel mean / gain operator,
  not the channel itself. Step~3 of proof rewritten via marginal
  preservation. Remark~6 ("three names") tightened. R1.3.

**§3.4 Claim 2.**
- Subsection rewritten end-to-end. Theorem~\ref{cl:sigC_petz} restated
  as $\sigma^2_C = (1/N_\text{total}) \tr[\Cov(C|B) - \Cov(C|A,B)] = (1/N_\text{total}) \tr[\Gamma^\top \Cov(A|B)^{-1} \Gamma]$
  with both forms derived from Lemma~4(b). Vanishing corollary chained
  through $\Gamma = 0 \Leftrightarrow I_M = 0 \Leftrightarrow$ existence
  of $\mathcal{R}$. R1.4.

**§3.5 Claim 3.**
- $M$-similarity wording fixed: $M$ similar to symmetric PSD
  $\alpha_0^{-1/2} \Delta\text{Var}_\REM \alpha_0^{-1/2}$ via
  $\alpha_0^{1/2}$. Spectrum real non-negative.
  R1.5, R3.2.

**§4 Cluster decomposition.**
- §4 intro paragraph rewritten: matrix-level vs scalar distinction
  flagged; seam-corollary inheritance stated. R1.6.
- §4.1 subsection title and prose: "state" → "covariance". R1.12.
- §4.2 Theorem~\ref{cl:cluster_petz}(iii) restructured to the
  matrix-level equivalence (b)⇔(c)⇔(d); new item (iv) records the
  asymmetric relation to scalar $\sigma^2_{C,\text{cross}}$ and the
  seam-corollary inheritance. Theorem title updated. R1.6.
- §4.3 operational-meaning subsection rewritten to use matrix-level
  framing and to qualify the SBT bridge. R1.6, R1.7.

**§5 Bosonic-lift obstruction.**
- New "Coordinate-scale dependence of the Heisenberg test" paragraph in
  §5.1 (R1.8).

**§6.1 Implications.**
- Rewritten to use trace-functional sibling / channel-mean-operator
  language; population-level scope statement added. R1.10, R1.11, R2.2.

**§6.2 SBT bridge.**
- Opening paragraph qualifies operational benefit as anticipated, not
  established. Proposition~\ref{prop:bregman_bound} title changed to
  "Elementary Bregman / Hölder upper bound on $I_M$"; proof names the
  $(p,q) = (1, \infty)$ Hölder pair and tightness condition (cites
  `bhatia1997matrix`, `horn2012matrix`). Closing paragraph honest about
  the classical-Gaussian Gaussian-specialisation requirement.
  R1.7, R1.15, R3.3.

**§6.5 Open questions.**
- "Quantitative recovery-error bounds" paragraph rewritten with honest
  qualification of original SBT / Fawzi--Renner inequalities and the
  open Gaussian specialisation. R1.7, R1.15.
- "Higher-order VAR" paragraph rewritten without "straightforwardly":
  caveats about VAR(p) companion-form Lyapunov complexity. R2.1.
- "Finite-sample analysis" paragraph rewritten to cite
  `tropp2015concentration`. R2.2.
- New "Hierarchical forecast reconciliation" paragraph. R2.3.
- "Spekkens contextuality witness" paragraph wires in
  `bartlettrudolph2007` (formerly orphan).

**§7 Conclusion.**
- Rewritten end-to-end to mirror the new abstract and §6.1 framing.
  R1.7, R1.8, R1.10, R1.11.

**Bibliography (`references.bib`).**
- New entries: `hyndman2011optimal`, `bhatia1997matrix`,
  `lieb1973convex`, `carlenlieb2002`, `ruskai2002`,
  `tropp2015concentration`. Two pre-existing orphans now wired in
  body: `lami2016logdet` (§2.5), `dattawilde2015` (§4.3, §6.2, §6.5),
  `bartlettrudolph2007` (§6.5), `horn2012matrix` (§6.2). `uhlmann1976`
  remains orphan and is logged for App.~B wiring in round~2.

## What was declined

(Detailed justifications in RESPONSE.md "Items declined".)

- R3 suggestion (1): cluster-decomposition TikZ figure. Logged for
  round 2.
- R3 suggestion (3): App.~B comparison table for SPD-cone metrics.
  Logged for round 2.
- R3 suggestion (4): §5.4 conjecture on Heisenberg-positive subfamily
  characterisation. Logged for round 2/3.
- R3 suggestion (5): verification table for new identities (partial:
  $K=4$ verification of the cluster identity already in supplementary
  code; full-table multi-$K$ verification of the Theorem~7 form deferred
  to round 2).
- R1.16: full Petz–Pitrik theorem statement (paragraph
  invokes strictness correctly; full statement deferred to round 2 if
  asked).
- R1.14 sub-item: LHAW eq.~(32) line-by-line verification (Theorem
  \ref{thm:LHAW2}(iv) rewritten to make the parameterisation explicit;
  full LHAW eq.~(32) transcription deferred to round 2 if asked).
- R2 spectral-density-at-zero-frequency suggestion for §5.4: logged for
  round 2.

## Anything for next round

- R1.16: full Petz--Pitrik strictness theorem statement in §6.3.
- R1.14: LHAW eq.~(32) ($V \mapsto HVH^\top + K$) line-by-line
  transcription if a referee insists.
- R3 suggestions (1), (3), (4), (5): cluster figure, App.~B metric
  comparison table, §5.4 conjecture, verification table for Theorem~7
  identities.
- R2 spectral-density-at-zero-frequency framing for §5.4.
- `uhlmann1976` either wired into App.~B Bures-Wasserstein remark or
  removed.
- If round~2 referees want the seam-paper non-cancellation conditions
  for the Theorem~11 cross-term (a)⇒(b) direction made explicit in
  this paper rather than inherited by reference, a short addition to
  §4.2 would suffice.

## Compile status after round

- Errors: 0
- Warnings: 0
- Overfull boxes: 0
- Underfull boxes: 0
- PDF pages: 26 (was 21 on intake)
- Build chain: `pdflatex × 4` + `bibtex × 1`, run cleanly from a
  cleared aux state.

## Outstanding TODOs

- The author may wish to confirm that the round-1 edits in `seamqi.tex`
  read fluently in the compiled PDF; the response agent verified
  algebra and compile cleanness but did not perform a full close-read
  pass for prose flow.
- `quantum-journal/seamqi.tex` has \textbf{not} been touched in round
  1, per the methodology's "Never silently merge changes into
  `quantum-journal/`" rule. Mechanical merge into the
  Quantum-journal-class version is deferred until review settles, as
  instructed.
- Three pre-existing orphan bibliography entries
  (`bartlettrudolph2007`, `dattawilde2015`, `horn2012matrix`) and one
  added orphan via the round-1 edits' citation cleanup
  (`lami2016logdet`) are now wired in. `uhlmann1976` remains orphan
  and is the only outstanding bib-orphan.
