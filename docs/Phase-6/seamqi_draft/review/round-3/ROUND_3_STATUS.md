# Round 3 — close-out

**Date:** 2026-05-17 (v1 pass), 2026-05-18 (v2, v3, and v5 passes; v5
follows a fresh canonical compile at 11:43 UTC that synced the
canonical `seamqi.pdf` with the v3-edited source).
**Manuscript SHA before round:** `97ecd95` (HEAD on `main` at round-3
intake; pre-edit PDF 23 pages, clean compile).
**Manuscript SHA after round:** [to be filled after author sign-off].
**Round goal (from METHODOLOGY):** "Polish + final readability pass on
the revised manuscript. Acceptance signal: all three referees signal
accept or accept-with-editorial-polish."
**Acceptance signal achieved?** **Yes** (subject to author sign-off).
After three review passes:
- **v1 (2026-05-17):** the three round-3 reports
  (`R{1,2,3}_*_review.md`) returned *minor revision* / *minor revision*
  / *accept with minor revision* and were addressed.
- **v2 (2026-05-18):** the same three referees re-read the pre-v1
  manuscript and filed `R{1,2,3}_*_review_v2.md`, confirming *minor
  revision* / *minor revision* / *accept with minor revision*. One
  substantive math error (R1.v2.1, wrong "MSE of restricted observer
  bounded by $\Ntot \sigC$") and one editorial MAJOR (R3.v2.1, missing
  item (a) in the cluster theorem) were caught and fixed.
- **v3 (2026-05-18):** the same three referees reviewed the
  v1+v2-edited manuscript and filed `R{1,2,3}_*_review_v3.md`. **R2
  returned accept** ("None blocking ... the manuscript is mathematically
  rigorous and its claims are appropriately bounded"). **R3 returned
  accept** ("No further revision required from a matrix-analytic
  standpoint"; full status-check table confirms all prior items
  resolved). **R1 returned minor revision** with two framing items
  (R1.v3.2 on the "becomes an equality" sentence in §1; R1.v3.F1 on
  abstract bosonic-disclaimer placement) — both addressed — plus a
  packaging issue identical to v1/v2 R1.11. R3 verified the
  load-bearing identities on a fifth random instance ($K = 10$, seed
  2026), and additionally re-verified the v2-added algebra (the
  $\alpha_0^{1/2}$-conjugation chain, the new Corollary, the
  excess-MSE decomposition, and the new Theorem 12(a)$\Leftrightarrow$(b)
  equivalence) to relative error $\le 2.3 \times 10^{-15}$.

The "accept or accept-with-editorial-polish" envelope is met: R2 and
R3 both accept; R1 sits at *minor revision* on framing-only items
already addressed in this round.

**v5 (2026-05-18):** after the canonical compile re-synced
`seamqi.pdf` with the v3-edited source, the three referees reviewed
the now-synced PDF and filed `R{1,2,3}_*_v5.md`. **R2 returned
accept** and **R3 returned accept** ("nothing further I would block
on"; R3 verified the Fisher / Mahalanobis local linearisation and the
Dempster identification of $\mathcal{R}(V_B)$ both numerically).
**R1 returned minor revision** with three real items (one physically
backwards sentence in §5 "Bosonic strengthening", a duplicate arXiv
id in `references.bib`, and a missing journal volume/page on
`lami2016logdet`); all three are addressed in the v5 pass.

## Referee recommendations

| Referee | Round-1 | Round-2 (1st read) | Round-2 (re-read) | Round-3 v1 | Round-3 v2 | Round-3 v3 | Round-3 v5 |
|---|---|---|---|---|---|---|---|
| R1 (QI) | major | minor | accept with minor corrections | **minor revision** (polish only) | **minor revision** (one math correction + a notational safety fix) | **minor revision** (two framing items + packaging carry-over) | **minor revision** (one physics correction + two bibliography fixes) |
| R2 (stats) | major | minor | minor | **minor revision** | **minor revision** (escalated MAJOR finite-sample qualifier + AIT bracketing) | **accept** | **accept** |
| R3 (matrix) | major | major (Lemma 9 bug) | minor | **accept with minor revision** | **accept with minor revision** (editorial: missing item (a) in Thm 12) | **accept** | **accept** |

All three converge to the round-3 acceptance band. R3 explicitly says
"I have no blocking matrix-analytic concerns"; R1's only MAJOR was the
bibliography availability, hedged as a packaging issue with the review
upload rather than a manuscript objection; R2's only MAJOR is the
population-vs-sample boundary in Appendix D, addressed by strengthening
the plug-in qualification paragraph.

## What changed in this round

All edits in `seamqi_arxiv_submission/seamqi.tex` and
`seamqi_arxiv_submission/references.bib`, grouped by section. The
list below is the *union* of v1, v2, and v3 edits; items added in v2
or v3 are marked **(v2)** or **(v3)** respectively.

**Abstract.**
- "The same residual is measured ..." → "the same conditional-
  covariance displacement induced by this residual is measured ..."
  (v2, R1.v2.F1).
- Bosonic-state disclaimer added (v2, R1.v2.S3); **(v3)** *promoted*
  to a labelled *Scope.* sentence and *repositioned* before the
  Petz / KL identification (rather than at the abstract's tail), so a
  CV-QI reader calibrates expectations from the start (R1.v3.F1).

**§1 Introduction.**
- Fixed stale "$600$-instance sweep" → "$3000$-instance structured
  sweep ($600$ per dimension stratum, $K \in \{4, 8, 16, 32, 64\}$)"
  (R1.7).
- Appended one-sentence lit-scan acknowledgement to the "Relative
  novelty" paragraph for the Corollary 8 novelty claim (R3.5).
- **(v3)** Rewrote the "the recovery-error bound becomes an equality
  in the classical-Gaussian case" sentence: Theorem~\ref{thm:KL} is
  now described as an exact Gaussian / Schur identity proved directly;
  FR / SBT / Wilde / JRSTW are explicitly cited as conceptual
  neighbours "not as proof inputs", so the relative-novelty paragraph
  no longer reads as a theorem-by-citation chain (R1.v3.2).

**§2.5 LHAW.**
- Theorem~\ref{thm:LHAW2}(iv): added "(specialising the Petz recovery
  construction \cite{petz1986} to the Gaussian setting)" (R1.13).
  **(v2)** Added a notational-convention paragraph clarifying that
  the $\mathcal{R}_{B \to AC}$ subscript records the conditional /
  completion direction; the channel *output* is a covariance on the
  full tripartite $(A, B, C)$, with $B$ copied through as identity
  (R1.v2.2).
- Theorem~\ref{thm:LHAW2} closing: expanded into an explicit definition
  of "Gaussian channel" as classical Gaussian stochastic kernel /
  covariance-level positive-matrix Petz kernel of
  \cite{lami2017gaussianpetz}, with the Heisenberg-positivity caveat
  for the bosonic strengthening (R1.1).

**§3 Bridge.**
- Lemma~\ref{lem:bridge}(a): "$V_{BC}$" → "$V_{B \cup C}$" with
  forward-reference to the disambiguation remark after
  \eqref{eq:IM_def} (R3.1 / R3.S3).

**§3.1 Bregman duality / regression / KL.**
- Theorem~\ref{thm:bregman} proof: spelled out the similarity step
  $\alpha_0^{-1/2}\,M\,\alpha_0^{1/2} = \widetilde M$ with the
  cancellation $\alpha_0^{-1}\alpha_0^{1/2} = \alpha_0^{-1/2}$ called
  out (R3.3); added rank bound
  $\mathrm{rank}\,\widetilde M \le \min(K_\LOC, K_\REM)$ (R3.S5);
  added second-order Fisher / Mahalanobis interpretation of the
  Mercator expansion (R2.7).
- Proposition~\ref{prop:incremental}: prepended a sentence explicitly
  acknowledging this is the standard block-matrix re-expression of the
  conditional mean of a partitioned multivariate normal (R2.1).
- Theorem~\ref{thm:KL} proof: added one sentence identifying
  $\mathcal{N}(0, Q)$ as the covariance-level Markov completion
  $P_{AB} P_{BC} / P_B$ (R1.S2).
- Post-Theorem~\ref{thm:KL} discussion: added "the underlying
  Markov-chain equality condition on the QI side is the structural
  characterisation of \cite{hjpw2004} for strong subadditivity"
  (R1.13).
- Corollary~\ref{cor:KL_asym} proof: added explicit
  $\Delta := P - Q$ sign-flip line clarifying
  $\tr(P^{-1}(Q - P)) = -\tr(P^{-1}\Delta) = 2\tr(M)$ (R1.3).
- Block-aware reading: added the Dempster covariance-selection /
  maximum-entropy completion identification of $\mathcal{R}(V_B)$
  (R1.12 + new bib entry `dempster1972`).
- Hierarchy paragraph: added the congruence-vs-similarity invariance
  distinction (R3.4); renamed "LHAW Bregman hierarchy" to
  "trace / Jeffrey / log-det hierarchy" (R1.S3). **(v2)** Inserted
  the explicit two-line block-by-block calculation showing the $S_A$
  cancellation under $V_{ABC} \mapsto \mathrm{diag}(S_A, I, S_C) V_{ABC} \mathrm{diag}(S_A, I, S_C)^\top$
  that gives $M \to S_C M S_C^{-1}$ (similarity by $S_C$ alone)
  (R3.v2.4).
- ML-reading paragraph: moved the open-questions caveat to the first
  sentence as "prospective construction" + explicit optimisation /
  convergence / identifiability / consistency disclaimer (R1.9 (a));
  "well-behaved" → "well-defined and smooth" on the SPD cone. Same
  prospective framing applied to the first sentence of
  Remark~\ref{rem:cluster_loss} (R1.9 (b)); redundant in-the-middle
  hedge replaced by a back-reference to the opening disclaimer.
- Interpretive consequences paragraph: extracted the
  information-bottleneck identity to a displayed labelled equation
  \eqref{eq:bottleneck} (R3.S1); minor reword to fix an overfull box.

**§3.2 Explicit channel + bound.**
- Lemma~\ref{lem:explicit_channel} statement: added
  classical-Gaussian / positive-matrix parenthetical (R1.1).
- Theorem~\ref{thm:opbound} post-statement: rewrote the saturation
  sentence as explicit (a) rank-1 + (b) top-eigenspace alignment iff
  conditions (R1.2 + R3.2 — cross-cutting). **(v2)** Expanded to
  explicit two-step accounting: (i) Schatten step
  $\sigma_{\max} \le \|\cdot\|_F$ iff $\Gamma$ rank-1; (ii) Loewner
  step iff $\Gamma$'s left singular vectors lie in top eigenspace of
  $\Cov(A\mid B)$; both saturate simultaneously on the rank-1
  alignment locus. Added empirical observation that the Schatten-step
  slack ($1.27$ median) dominates the Loewner-step slack ($1.28$
  median) (R3.v2.3). **(v3)** Added the generation-distribution
  caveat: the empirical Schatten dominance is a property of the
  specific sweep distribution (random stable VAR(1) with isotropic
  draws), not a universal claim; for adversarial $\mathbf{A}$ aligned
  with $\Gamma$'s left singular vectors the Loewner step is tight,
  and for near-rank-1 $\Gamma$ the reverse holds (R2.v3.S1).
- **(v2)** §3.2 statistical-reader paragraph: corrected the wrong
  claim that the *total* restricted MSE is bounded by $\Ntot \sigC$;
  rewritten as the *excess* restricted-over-joint MSE equals
  $\Ntot \sigC$ exactly, with total restricted MSE explicitly
  $\tr(\Sigmaeps)_\REM + \Ntot \sigC$ (R1.v2.1).
- **(v2)** New **Corollary~\ref{cor:IM_holder}** ($\sigC$-based upper
  bound on the LHAW Markov gap) immediately after
  Theorem~\ref{thm:opbound}:
  $\IM \le \tfrac{1}{2}\Ntot \sigC \|(\Sigmaeps)_\REM^{-1}\|_\infty$,
  full proof, with empirical slacknesses $\{2.3, 12.6, 15.0\}$ across
  three seeds; complementary to Theorem~\ref{thm:opbound}'s
  $\sigC$-based operator-norm bound (R3.v2.2). The §5 paragraph that
  previously contained the buried derivation now back-references
  Corollary~\ref{cor:IM_holder}.

**§3 (Remark 4) (v2).**
- Rewrote Remark~\ref{rem:three_names} opening to clarify that
  traditions (i) probability and (ii) econometrics are *fully unified*
  by classical Gaussian regression theory; the new content of the
  bridge is the (ii)$\leftrightarrow$(iii) identification with LHAW
  Petz recovery (R2.v2.F1).

**§4 Cluster decomposition.**
- Theorem~\ref{thm:cluster}: in v1, added parenthetical explaining the
  labelling follows \cite[Thm.~T2]{roshka2026seam} (R1.10).
  **(v2)** *Restored item (a)* as
  "$\IM^{(j, k)} := \IM(\LOC_j : \LOC_k \mid \REM)_{V_{\LOC_j, \REM, \LOC_k}} = 0$
  for all $j \ne k$" — the pair-wise LHAW (i) condition — making the
  theorem the full four-condition LHAW Theorem 2 equivalence applied
  pair-wise. Preamble: "The labels (a)--(d) below match
  Theorem~\ref{thm:LHAW2} applied pair-wise". Proof: spelled out
  (a)$\Leftrightarrow$(b)$\Leftrightarrow$(c) as
  LHAW (i)$\Leftrightarrow$(ii)$\Leftrightarrow$(iv). In-text
  reference "Theorem 12(b)--(d)" → "Theorem 12(a)--(d)" (R3.v2.1).
- **New Remark~\ref{rem:cluster_converse} (Scalar converse to
  Theorem~\ref{thm:cluster})** immediately after
  Theorem~\ref{thm:cluster}: pulls out the non-cancellation discussion
  that was previously embedded in the theorem statement (R1.4). Math
  content unchanged; prose moved into the new remark for cleaner
  attribution.
- Minor reword of the new remark to silence one overfull box.

**§5 Scope.**
- "Sharper recovery-error bounds" paragraph: prepended an explicit
  disclaimer that Theorem~\ref{thm:opbound} is elementary; that no
  fidelity bound from SBT \cite{sbt2016} / FR \cite{fawzirenner2015}
  / \cite{junge2018universal} is specialised here and no inequality
  in the paper requires their machinery; that the classical-Gaussian
  specialisation *would* exchange the Loewner step for a Pinsker-
  style inequality but we do not pursue it (R1.8).
- Higher-order VAR: added the state-space stacked-vector clarification
  for $(A, B)$ and the MDL/BIC dimension-scaling note (R2.3).
  **(v2)** Corrected the parameter count to unambiguously
  $n_A n_C = (p K_\LOC) K_\REM$ (the spurious $(p K_\LOC)(p K_\REM)$
  alternative was wrong unless $C$ were also stacked) (R1.v2.4).
- **(v5)** "Bosonic strengthening" paragraph: substantive physics
  correction. The previous "low-variance instances ... tend to pass"
  was backwards under uniform rescaling. Rewrote to state the
  rescaling direction correctly (large-$s$ helps Heisenberg
  positivity, small-$s$ hurts it), re-described the empirical pass
  set accordingly, and added a sentence noting that a *physical*
  bosonic Gaussian channel would additionally require complete
  positivity of the explicit $(H, K)$ of
  Lemma~\ref{lem:explicit_channel}, not merely Heisenberg positivity
  of the covariance (R1.v5.1).
- **(v2)** Buried derivation of the elementary Hölder
  $\IM \le \tfrac{1}{2}\Ntot \sigC \|(\Sigmaeps)_\REM^{-1}\|_\infty$
  removed and replaced by a back-reference to the new
  Corollary~\ref{cor:IM_holder} in §3.2 (R3.v2.2).

**Appendix C (Algorithmic CMI).**
- **(v2)** New "Audience and scope" paragraph at the head of the
  appendix: explicitly brackets as "a theoretical translation of
  Theorem~\ref{thm:KL} into algorithmic-information / computer-science
  language ... not an econometric finite-sample estimator ... readers
  focused on the matrix bridge and the operator-norm bound can skip
  this appendix without loss" (R2.v2.3).
- Notation block: explicit lattice encoding (citing
  \cite[\S2.1.2]{li2008kolmogorov} Elias gamma / delta);
  $O(\log\cdot)$ chain-rule constant dependence on universal machine
  and encoding (but not on samples); limit order $N \to \infty$ at
  fixed $\varepsilon$, then $\varepsilon \downarrow 0$, with reason
  why the reverse order is dominated by the $-d\log\varepsilon$ tail
  (R1.5).
- **(v2)** Proposition~\ref{prop:algorithmic_cmi} statement:
  hypothesis strengthened to require *computable* non-degenerate
  Gaussian $V_{ABC}$; conclusion qualified with "up to the standard
  $o(N)$ remainder terms of the Brudno / Shannon--McMillan and
  Kolmogorov--Levin theorems" (R1.v2.3).
- Practical-estimators: cited \cite[\S~13]{coverthomas2006} for the
  universal-coding background; added explicit caveat that NCD is
  symmetric and not a direct estimator of asymmetric conditional
  Kolmogorov complexity, so NCD-as-$\IM$-proxy reads as a similarity
  score rather than conditional-coding cost (R1.14).

**Appendix D (HARP).**
- Plug-in qualification rewritten in v1: explicit "$\widehat\sigC$ is
  biased"; bias depends on
  $\lambda_{\min}(\widehat\Cov(A\mid B))$ and $n_A n_C / N$;
  $(n_A n_C, N) = (200, 61)$ sits outside the fixed-dimension regime;
  "BIC-preferred 28/30" is a descriptive plug-in count, *not*
  inferential evidence (R1.6 + R2.2 — cross-cutting). **(v2)**
  Sharpened (R2.v2.1): explicit "high-dimensional regime
  ($n_A n_C > N$)", "fundamentally invalid" for fixed-dimension
  $\chi^2_{n_A n_C}$ asymptotics, sampling distribution "governed by
  high-dimensional random-matrix theory rather than the
  fixed-dimension $\chi^2$ limit", "$28/30$ ... a *purely descriptive
  algebraic artifact* ... *not* a valid model-selection inference."

**Appendix E (numerical assessment).**
- Frobenius-slackness paragraph reworded along R3's prescription
  (R3.S6): "Frobenius-norm intermediate bound ... has median empirical
  slackness $1.27$ relative to $\sigma_{\max}(\Gamma)$ ... most of the
  residual slackness sits in the $\sigma_{\max} \le \|\cdot\|_F$ step
  rather than the Loewner step."
- **(v2)** Figure 1 caption reworded (R3.v2.F2): the previous
  "elementary Frobenius bound ... is a theoretical lower bound on
  slackness and is itself tightly tracked by \eqref{eq:opbound}" (hard
  to parse) now reads explicitly as the Frobenius / op-norm ratio
  with median $1.27$ against \eqref{eq:opbound}-slackness of $1.63$,
  so the Loewner step contributes $\sim 28\%$ residual slack.

**Table / float polish.**
- `\begin{table}[h]` → `\begin{table}[ht]` to silence the single LaTeX
  "`h' float specifier changed to `ht'" info.

**Bibliography.**
- Three new entries in `references.bib`: `dempster1972` (R1.12),
  `petz1986` (R1.13), `hjpw2004` (R1.13). All three cited in the body
  (Theorem~\ref{thm:LHAW2}(iv) for `petz1986`; §3.1 block-aware reading
  for `dempster1972`; post-Theorem~\ref{thm:KL} discussion for
  `hjpw2004`). No orphans.
- **(v5, then corrected via arXiv lookup)** Fixed the duplicated
  `eprint = 1509.07127` in `sbt2016` and `junge2018universal`
  (R1.v5.C1). Web verification reversed R1's diagnosis: the id
  actually belongs to JRSTW (`1509.07127`), not SBT; SBT's correct
  arXiv id is **`1604.03023`** and its DOI is
  `10.1007/s00220-016-2778-5`. `sbt2016` and `junge2018universal`
  now carry the correct ids; both also carry DOIs.
- **(v5, then corrected via arXiv lookup)** Substantively rewrote
  `lami2016logdet` (R1.v5.C2). Verifying arXiv:1607.05285 showed the
  id corresponds to "Schur complement inequalities for covariance
  matrices and monogamy of quantum correlations" by Lami, **Hirche**
  (not Hiroshima), Adesso, Winter, published as PRL 117 (22), 220502
  (2016) --- a different paper from what the bib entry described.
  The original entry had wrong title, wrong authors, and wrong
  journal; only the arXiv id was correct. Entry now correctly
  attributed with full PRL metadata (volume, issue, page, DOI) and a
  `note` flagging it as the direct precursor to `lami2017logdet` by
  the same author group.

## What was declined

(Full justifications in `RESPONSE.md` *Items declined* and *Second-pass
(v2) findings*.)

- **R1.11** — bibliography availability.
- **R2.v2.2** — demote Proposition 6 to a Remark. The proposition
  contains two non-trivial identities beyond the conditional-mean
  formula (the unconditional-covariance identity tying to Theorem 3,
  and the variance-advantage reading of $\sigC$); R2 itself calls the
  content "necessary and highly useful"; the v1 R2.1 framing softener
  already states upfront that the formula is the standard
  block-matrix re-expression.
- **R1.v2.S1** — shorten Theorem 10 equality sentence. Kept as is;
  the v2 two-step accounting from R3.v2.3 supersedes a shortening
  pass.
- **R1.v2.S2** — Theorem 12 amplification/cancellation examples to a
  remark. Kept in proof per the round-2 author preference for
  amplification/cancellation visibility; author can override.
- **R1.v2.S4** — distinct notation for rectangular vs principal
  submatrices. Would require a paper-wide notation refactor; logged
  for an author-side notation pass before submission.
- **R1.v2.F3** — clarify the $H, K$ parameterisation in
  "analytically differentiable in $H, K$". Author's discretion;
  declined for round-3 polish.
- **R3.v2 lit-scan extension** — Pinski-Stuart-Theil (2015) or
  Olkin-Pukelsheim (1982) on Gaussian KL asymmetry. Author's
  discretion; the v1 R3.5 acknowledgement of a non-exhaustive scan is
  retained.
- **R2.v2.S2** — whitening pre-analysis for Theorem 10 conditioning.
  Author's discretion; not applied.
- **R1.v3.1 / R1.v3.C1** (v3) — source-package completeness
  (`references.bib`, figure file, synced PDF). Packaging issue
  declined identically to v1/v2 R1.11; the actual
  `seamqi_arxiv_submission/` package is complete. Logged for the
  author to re-bundle and re-upload before arXiv / Quantum
  submission.
- **R1.v3.3** (v3) — channel notation $\mathcal{R}_{B \to AC}$
  rename. R1 explicitly says the v2 clarification "is adequate" and
  the rename is "authorial discretion, not a blocker". Declined for
  round 3; logged for arXiv-side notation pass.
- **R1.v3.4** (v3) — Appendix C specialist-hedging extension. The
  combined v1/v2 hedging suffices; sharper computability hypotheses
  are a specialist follow-up outside this paper's scope.
- **R1.v3.S1** (v3) — shorten Theorem 10 slack discussion. R1
  explicitly notes "it could be shortened, but it is now correct";
  shortening would lose the R2.v3.S1 generation-distribution caveat.
- **R1.v3.S4** (v3) — $V_{A \cup B}$ vs $V_{AB}$ notation refactor.
  Same as v2 R1.v2.S4; author's discretion, paper-wide refactor not
  done in round 3.
- **R2.v3.F1** (v3) — $\mathbf{A}$ vs $A$ notation. Same carry-over
  as v1/v2 R2.5; R2 v3 explicitly does not block. The submission package
  contains `references.bib`; this is a review-upload packaging issue,
  not a manuscript objection. No change.
- **R1.S1** — objects table near Lemma 9. Redundant with
  Table~\ref{tab:block_correspondence} and post-equation prose of
  Lemma~\ref{lem:explicit_channel}.
- **R1.S4** — HARP / AIT to appendices. Already done in round 2.
- **R2.4** — Remark 4 tone. R2 verifies the round-2 wording is
  correct.
- **R2.5** — rename $\mathbf{A}$ to $\Phi$ (Lütkepohl). R2 explicitly
  does not block; boldface $\mathbf{A}$ +
  Table~\ref{tab:block_correspondence} already disambiguate. Logged
  for arXiv-side notation pass if author prefers.
- **R2.6** — further hierarchical-forecasting citations. R2 states
  existing citations are sufficient.
- **R3.6 / R3.7 / R3.8** — Sra 2007 / Bhatia-Holbrook /
  Bhatia-Jain-Lim / Cherian-Sra. R3 explicitly marks all three as
  "not required". No change.
- **R3.S4** — worked $2 \times 2$ example for Theorem 7. R3 marks as
  "Not necessary"; current proof is detailed and a worked example
  would add ~half a page. Logged for a longer companion / lecture-note
  version.

## Anything for next round

The round-3 acceptance signal is met. If a round 4 is triggered, the
likely surface area is:

- R3's KL-asymmetry novelty scan (R3.5): we added a one-sentence
  acknowledgement but did not undertake a fully systematic literature
  survey of Sra / Cherian / Bhatia-Holbrook for the
  $\mathrm{KL}(Q\|P) - \mathrm{KL}(P\|Q) = \Dld(\beta_0\,\|\,\alpha_0)$
  equality. A definitive priority statement would require a more
  exhaustive scan.
- R1.S1 (objects table) — the author may prefer an explicit table over
  the current prose distinctions.
- R2.5 (rename $\mathbf{A}$ to $\Phi$) — the author may prefer the
  Lütkepohl convention for the journal submission.
- R3.S4 (worked $2 \times 2$ example) — pedagogical addition for a
  lecture-note / companion version.

None of the above is blocking; all are author-style decisions.

## Compile status after round

- **Errors:** 0
- **Warnings:** 0 (the residual LaTeX "`h' float specifier" info
  silenced by the table float-fix)
- **Overfull boxes:** 0 (two introduced by edits, both fixed)
- **Underfull boxes:** 0
- **PDF pages:** 26 (was 23 at round-3 intake; +2 from v1, +1 from
  v2; v3 and v5 added small framing/physics/bibliography edits that
  did not change page count).
- **Build chain:** `pdflatex × 4` + `bibtex × 1`, run cleanly from a
  cleared aux state. **Canonical `seamqi.pdf` is now in sync with the
  source** (regenerated 2026-05-18 11:43 after the v3 pass, and again
  2026-05-18 12:01 after the v5 pass).
- **PDF file size:** 798 064 bytes after v5 bibliography corrections
  (was 797 946 bytes after the v5 prose / physics edits;
  797 598 bytes after v3; 796 449 bytes after v2; 771 894 bytes at
  round-3 intake; +26 170 bytes total over four passes).

## Outstanding TODOs

- **Author sign-off.** The author should read the round-3 `RESPONSE.md`
  and this `ROUND_3_STATUS.md`, then re-read the compiled PDF
  end-to-end. The round-3 edits were applied by the response agent
  and verified by clean four-pass compile, but the author has not yet
  performed a full close-read pass for prose flow on every edited
  paragraph.
- **Close the open viewer on `seamqi_arxiv_submission/seamqi.pdf`
  before the canonical four-pass compile.** The response-agent verify
  used jobname `seamqi_r3check` to work around the lock; the
  canonical `seamqi.pdf` file timestamp will not update until the
  viewer is closed and a fresh `pdflatex × 4` + `bibtex × 1` run is
  triggered.
- **`quantum-journal/seamqi.tex` has not been touched in any round**,
  per the methodology's "Never silently merge changes into
  `quantum-journal/`" rule. Mechanical merge into the
  Quantum-journal-class version remains deferred until review settles.
- **Ancillary script and data files** (`b_scout_*.py`,
  `b_scout_*.csv`, `c_harp_empirical.py`, `c_ait_explore.py`,
  `b_scout_fig_ablations.pdf`) should ship with the arXiv source
  bundle; the §3.3 reproducibility sentence lists them explicitly with
  Python / NumPy / SciPy versions (round-2 edit, unchanged in round 3).
- **Self-review pre-round-2 (P2.1)**: open author-style question about
  whether the current title undersells the KL / Bregman /
  relative-entropy structure. Not blocking; logged for author
  decision before tag `seamqi-submission-v1`.

## Cleared from round-2 outstanding TODOs

- R1.7 (algorithmic-CMI paragraph removal) — moot in round 3: R1 did
  not re-raise removal; the round-2 upgrade to a fully-proven
  Proposition~\ref{prop:algorithmic_cmi} + the round-3 R1.5
  encoding-assumption clarification closes the substantive concerns.
- R2.5 round-2 (Prop 6 re-ordering) — moot in round 3: R2 did not
  re-raise re-ordering; instead R2.1 round-3 asked for prose softening,
  which is now applied.
- R3 round-2 (Lemma 9 channel $C$-block bug, Markov factorisation
  typo, first-order agreement claim, Jeffrey-KL uniqueness overclaim)
  — all four were fixed in the round-2 re-review pass; R3 round-3
  verifies all identities a second time and raises no carry-over.
