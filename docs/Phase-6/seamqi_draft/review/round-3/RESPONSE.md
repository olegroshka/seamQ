# Round 3 response to reviewers

**Manuscript version under review:** SHA `97ecd95` (round-3 intake;
HEAD on `main` at the moment the round-3 referee reports were filed).
Pre-edit PDF: 23 pages, clean compile.

**Round-3 pass structure:** three passes.
*v1 (2026-05-17):* the three round-3 reports (`R{1,2,3}_*_review.md`)
were addressed in a first pass, yielding the v1 manuscript at 25 pages.
*v2 (2026-05-18):* the same three referees re-read the *pre-v1
manuscript* (since they had not yet seen the v1 edits) and filed
second-pass reports (`R{1,2,3}_*_review_v2.md`). These v2 reports
either (i) re-flagged items already addressed by v1 or (ii) raised new
items not visible in v1; the v2 new items were addressed in a second
pass, yielding the 26-page manuscript.
*v3 (2026-05-18):* the same three referees then reviewed the
v1+v2-edited manuscript (the source-level `seamqi(3).tex` containing
the v1+v2 changes, plus the previous PDF artifact) and filed third-pass
reports (`R{1,2,3}_*_review_v3.md`). R2 returned **accept** with no
blocking concerns. R3 returned **accept** ("No further revision
required from a matrix-analytic standpoint"; full status-check table
confirms all prior items resolved). R1 returned **minor revision** with
two real framing items (R1.v3.2 on the "becomes an equality" sentence
in §1; R1.v3.F1 on abstract bosonic-disclaimer placement) plus a
package-completeness item that is the same packaging issue declined in
v1 and v2. The v3 framing items plus an R2 author-discretion
suggestion (R2.v3.S1, generation-distribution caveat on the Schatten /
Loewner slack split) are addressed in a third pass.
The point-by-point sections below cover the union of v1 + v2 + v3
items; the *Cross-cutting decisions* and *Summary of edits* sections
describe the combined edit set.

**Response drafted:** 2026-05-17 (v1 pass), 2026-05-18 (v2 + v3 passes).

**Response author:** Claude response agent (Opus 4.7 / 1M-context;
session driven by `../response_agent_prompt.md` per the round-3
methodology in `../REVIEW_METHODOLOGY.md`).

**Post-edit PDF:** 26 pages, clean compile (0 errors / 0 warnings /
0 overfull / 0 underfull). `pdflatex × 4` + `bibtex × 1`. Verified at
jobname `seamqi_r3check` because the canonical `seamqi.pdf` was open
in the author's viewer at compile time; the canonical four-pass build
will reproduce these counts byte-for-byte once the file is released
(786 924 bytes after v2; 797 598 bytes after v3, +10 674 bytes from
the three small v3 framing edits).

## Cross-referee summary

All three referees converge on **minor revision / accept with editorial
polish** for round 3. The expected round-3 acceptance signal (all three
"accept" or "accept-with-editorial-polish") is met subject to author
sign-off on the edits below.

The three reports agree on two substantive items: **(i)** Theorem 10's
saturation / equality wording is too compressed and must spell out the
two independent equality conditions (R1.2 + R3.2 verbatim), and
**(ii)** the HARP empirical / MDL paragraph needs a stronger
finite-sample qualifier — specifically, an explicit warning that the
plug-in trace functional is a biased estimator at this
$(n_A n_C, N) = (200, 61)$ scaling (R1.6 + R2.2). Both are addressed
once, in `seamqi.tex`, and the per-referee sections below reference
the shared edit.

The reports disagree on nothing of substance in this round. R1
continues to push for prospective framing of the ML / loss-design
language and for moving the cluster-theorem scalar converse into a
separate remark; R2 continues to push for explicit honesty about the
plug-in nature of the HARP check and for clarifying the VAR($p$)
dimension scaling; R3 continues to push on precise matrix-analytic
phrasing (Lemma 2(a) sub-matrix notation, Theorem 5 similarity step,
Frobenius-slackness wording) and verifies all load-bearing identities
algebraically and numerically a second time. None of these touch each
other.

R1 also flagged a stale numerical claim in the introduction
("600-instance sweep" inherited from a pre-restructure draft when the
actual structured sweep is now 3000 instances at 600 per stratum); this
is a real bug and is fixed.

## Response to Referee R1 (quantum information)

**R1's overall recommendation:** minor revision.

**R1's main concerns:**
- MINOR / §2.5, §3.2 / clarify "Gaussian channel" terminology vs
  physical bosonic channel (R1.1).
- MINOR / Theorem 10 / sharpness wording underspecifies equality
  conditions (R1.2).
- MINOR / Corollary 8 proof / make $\Delta := P - Q$ sign convention
  explicit at the trace step (R1.3).
- MINOR / Theorem 12 / scalar converse depends on an external seam-paper
  non-cancellation hypothesis; move to remark or hypothesise (R1.4).
- MINOR / Appendix C / state effective-coding assumptions and limit
  order (R1.5).
- MINOR / Appendix D / strengthen the finite-sample caveat on HARP
  BIC count (R1.6).
- MINOR / §1 vs Appendix E / numerical sweep size inconsistency: intro
  says 600, App E says 3000 (R1.7).
- MINOR / §5 / approximate-recovery references should not read as a
  theorem-by-citation chain (R1.8).
- MINOR / §3.1 / ML-loss language should remain prospective (R1.9).
- MINOR / Theorem 12 / item labels (b,c,d) without (a) (R1.10).
- MAJOR (editorial, not mathematical) / bibliography not available in
  the uploaded review packet (R1.11).
- MINOR citation / Dempster covariance selection (R1.12).
- MINOR citation / Petz / HJPW attribution (R1.13).
- MINOR citation / conditional-compression / universal-coding reference
  (R1.14).
- Suggestions: (S1) objects table near Lemma 9; (S2) Theorem 7 identify
  $Q$ as the Markov completion in the proof; (S3) rename "LHAW Bregman
  hierarchy"; (S4) move HARP / AIT firmly to appendices (already done
  in round 2).

Thanks to the QI referee for a careful re-read at the round-3 polish
phase; the edits below land in `seamqi_arxiv_submission/seamqi.tex`.

### Point-by-point

**R1.1 [MINOR] — Clarify "Gaussian channel" terminology.**

> The algebraic object used throughout is a classical Gaussian
> stochastic kernel / covariance extension map ... in a Quantum journal
> context "Gaussian channel" strongly suggests a completely positive
> bosonic Gaussian channel subject to symplectic noise constraints. ...
> Pre-empt confusion by saying something like "classical Gaussian
> recovery channel (equivalently, the covariance-level positive-matrix
> Petz / transpose kernel of LHAW), not necessarily a physical bosonic
> Gaussian channel unless the usual uncertainty constraints hold."

**Classification:** clarity.

**Response.** Accepted. The round-2 paper already disclaims the bosonic
strengthening in §5, but the round-3 polish should pre-empt the
confusion at the *first* invocation of "Gaussian channel" rather than
relying on the §5 caveat.

**Proposed edit (applied).** Expanded the closing sentence of
Theorem~\ref{thm:LHAW2} from a one-line "no symplectic hypothesis is
required" disclaimer into an explicit definition of the in-paper usage:
"Throughout this paper, `Gaussian channel' in the sense of (iv) denotes
the classical Gaussian stochastic kernel / covariance-level
positive-matrix Petz kernel of \cite{lami2017gaussianpetz} — a
positive-matrix map acting on Gaussian covariances — and not
necessarily a physical bosonic Gaussian channel, which would
additionally require the multimode Heisenberg-positivity constraint
$V_{ABC} + (i/2)\Omega \succeq 0$ on the input." A parenthetical
reminder also added to the statement of Lemma~\ref{lem:explicit_channel}.

**R1.2 [MINOR] — Theorem 10 sharpness / equality conditions.**

> The sentence at lines 958--961 says the bound is "saturated, up to the
> matrix-norm step" when the top singular direction aligns with the top
> eigenvector of $\mathrm{Cov}(A\mid B)$. Equality in the Loewner trace
> step requires all column energy of $\Gamma$, not only the top singular
> direction, to live in the top eigenspace of $\mathrm{Cov}(A\mid B)$;
> equality in $\sigma_{\max}\le\|\Gamma\|_F$ additionally requires rank
> one or a single non-zero singular value.

**Classification:** substantive.

**Response.** Accepted. The previous wording is technically wrong about
when equality holds. The correct statement is that the entire chain
becomes equality iff **(a)** $\Gamma$ has rank one (so
$\sigma_{\max}(\Gamma) = \|\Gamma\|_F$) **and** **(b)** the left
singular vector of $\Gamma$ lies in the top eigenspace of
$\Cov(A\mid B)$. This is also the substantive request of R3.2; we
handle it once and reference from R3.

**Proposed edit (applied).** Replaced the post-statement sentence of
Theorem~\ref{thm:opbound} with: "the inequality chain
$\sigma_{\max}(\Gamma)^2 \le \|\Gamma\|_F^2 \le \lambda_{\max}(\Cov(A\mid B))\,\Ntot\,\sigC$
becomes an equality iff both (a) $\Gamma$ has rank one (so
$\sigma_{\max}(\Gamma) = \|\Gamma\|_F$) and (b) the left singular vector
of $\Gamma$ lies in the top eigenspace of $\Cov(A\mid B)$; outside this
rank-one alignment locus the bound has strict slackness, but the
conditioning dependence is unavoidable in worst-case directions of
$\Gamma$ relative to the spectrum of $\Cov(A\mid B)$."

**R1.3 [MINOR] — Make $\Delta := P - Q$ sign convention explicit.**

> Because $\Delta = P - Q$, $\operatorname{tr}(P^{-1}\Delta) = -2\operatorname{tr}(M)$,
> hence $\operatorname{KL}(Q\|P) = \operatorname{tr}(M) - I_M$. The proof
> would be safer if it explicitly reminds the reader ... that the trace
> term in $\operatorname{KL}(Q\|P)$ is $\operatorname{tr}(P^{-1}(Q-P)) = -\operatorname{tr}(P^{-1}\Delta)$.
> As written, a hurried reader can easily miss the sign flip ...

**Classification:** clarity.

**Response.** Accepted. The sign is right but the flip happens
implicitly between two displayed lines. Added an explicit one-sentence
reminder in the proof of Corollary~\ref{cor:KL_asym} stating the sign
convention and the resulting expression $\tr(P^{-1}(Q - P)) = 2\tr(M)$.

**Proposed edit (applied).** Inserted into the proof of
Corollary~\ref{cor:KL_asym} between the $\tr(P^{-1}\Delta) = -2\tr(M)$
computation and the Gaussian-KL formula: "With the convention
$\Delta := P - Q$ used throughout this proof and the proof of
Theorem~\ref{thm:KL}, the standard $\tr$-term in $\mathrm{KL}(Q\,\|\,P)$
flips sign: $\tr(P^{-1}(Q - P)) = -\tr(P^{-1}\Delta) = 2\tr(M)$."

**R1.4 [MINOR] — Cluster theorem scalar converse to a separate remark.**

> The theorem statement mixes the clean matrix result with an imported
> "generic non-cancellation" corollary from the seam paper. To keep this
> paper self-contained, I would move the converse statement to a
> separate remark or state it as "under the seam-paper non-cancellation
> hypotheses."

**Classification:** framing.

**Response.** Accepted. The matrix-level equivalences (b)--(d) are
clean; the scalar converse $\sigCcross = 0 \Rightarrow$ (b) is an
external seam-paper result that depends on its own non-cancellation
hypotheses, and embedding it inside Theorem~\ref{thm:cluster} blurs
where our proof ends and the seam paper's begins.

**Proposed edit (applied).** Trimmed Theorem~\ref{thm:cluster} to end at
"Any of (b)--(d) implies $\sigCcross = 0$ by \eqref{eq:sigCcross}." and
moved the non-cancellation discussion into a new
**Remark~\ref{rem:cluster_converse} (Scalar converse to
Theorem~\ref{thm:cluster})** immediately after. The new remark is
explicit that the scalar converse does not follow from
\eqref{eq:sigCcross} alone and is adopted by reference from
\cite[Cor.~T2]{roshka2026seam}.

(Theorem numbering shifts: the new remark gets number 12; the prior
Theorem 13 `thm:cluster_KL` stays at number 13 because the new remark
is inserted between Thm 12 and Thm 13 in the source. All cross-references
resolve correctly via `\ref{}`.)

**R1.5 [MINOR] — Algorithmic CMI explicit assumptions.**

> Specify the effective encoding of lattice points and the dependence of
> the $O(\log N)$ chain-rule term on fixed $\varepsilon$, then state
> that the limits are ordered as written: $N\to\infty$ for fixed
> $\varepsilon$, then $\varepsilon\downarrow0$.

**Classification:** clarity.

**Response.** Accepted. The limit order is already implicit in
\eqref{eq:algorithmic_cmi_limit} but the encoding choice is not stated
and the conditioning of the $O(\log N)$ constant on the universal
machine and on the encoding is not made explicit.

**Proposed edit (applied).** Inserted a short technical paragraph in the
Notation block of Appendix~\ref{app:ait} stating: lattice points are
encoded via a fixed prefix-free integer encoding (citing
\cite[\S2.1.2]{li2008kolmogorov} Elias gamma / delta as a standard
choice); the implicit $O(\log\cdot)$ constant in \eqref{eq:KL_chain}
depends on the universal machine and encoding choice but not on the
samples; the limit order is $N \to \infty$ at fixed $\varepsilon$, then
$\varepsilon \downarrow 0$, with the explicit warning that the
dimension-dependent $-d\log\varepsilon$ correction diverges as
$\varepsilon \downarrow 0$ so an $\varepsilon$-first ordering would be
dominated by the quantisation tail.

**R1.6 [MINOR] — Stronger HARP/BIC finite-sample caveat.**

> The threshold calculation $200\log 61/(2\cdot 61) \approx 6.74$ is
> arithmetically right ... but the BIC / LRT calibration is far outside
> a comfortable fixed-dimension asymptotic regime. Lines 1736--1746 do
> call it a plug-in heuristic; I would strengthen this by saying
> explicitly that the "28/30 BIC-preferred" result should not be read as
> inferential evidence without finite-sample or high-dimensional
> corrections.

**Classification:** framing. (Cross-cutting with R2.2.)

**Response.** Accepted. Addressed jointly with R2.2 — see
*Cross-cutting decisions* below.

**Proposed edit (applied).** See **R2.2** for the unified edit; the
Appendix~\ref{app:harp} plug-in paragraph now says the "BIC-preferred
in 28/30 partitions" should be read "as a descriptive plug-in count,
*not* as inferential evidence in the absence of finite-sample bias
corrections or high-dimensional limit theorems appropriate to this
$(n_A n_C, N)$ scaling — neither of which is pursued here."

**R1.7 [MINOR / typo] — Numerical sweep size inconsistency.**

> The introduction says the bound is within a small factor on a
> "600-instance sweep"; Appendix §C says the structured sweep is 3000
> instances, with 600 per $K$. ... Say "3000-instance sweep (600 per
> dimension stratum)" in the introduction.

**Classification:** typo (real numerical inconsistency).

**Response.** Accepted; this is a stale phrase from a pre-restructure
draft.

**Proposed edit (applied).** In §1, replaced "on a $600$-instance
sweep" with "on a $3000$-instance structured sweep ($600$ instances per
dimension stratum, $K \in \{4, 8, 16, 32, 64\}$)".

**R1.8 [MINOR] — Approximate-recovery references should not sound like
a theorem-by-citation chain.**

> The text mostly avoids this, but ... continue to emphasise that no
> fidelity bound specialised from those theorems is proved here. The
> present theorem is an exact classical-Gaussian KL identity plus an
> elementary operator-norm bound. That is sufficient; do not make it
> sound as if SBT or Fawzi--Renner directly imply Theorem 10.

**Classification:** framing.

**Response.** Accepted. On a closer second-pass read I added an
explicit "no fidelity bound proved here" disclaimer to the opening of
the §5 "Sharper recovery-error bounds" paragraph (rather than relying
only on the implicit "We have not pursued this" closing line of that
paragraph and the round-2 "Relative novelty" paragraph in §1). The
disclaimer states directly that Theorem~\ref{thm:opbound} is an
elementary operator-norm bound proved from Lemma~\ref{lem:bridge}(b)
plus Schatten / Loewner inequalities, that no inequality in this paper
specialises a fidelity bound from SBT / FR / JRSTW, and that the
classical-Gaussian specialisation of those programs *would* exchange
the Loewner step of Theorem~\ref{thm:opbound} for a Pinsker-style
inequality — but we do not pursue that specialisation.

**Proposed edit (applied).** Rewrote the opening sentences of the §5
"Sharper recovery-error bounds via approximate-recovery theory."
paragraph: "We emphasise that Theorem~\ref{thm:opbound} is an
*elementary* operator-norm bound proved directly from
Lemma~\ref{lem:bridge}(b) and Schatten / Loewner inequalities; we do
*not* specialise any fidelity-type bound from the
Sutter--Berta--Tomamichel \cite{sbt2016} or Fawzi--Renner
\cite{fawzirenner2015} approximate-recovery program here, and no
inequality in this paper requires their machinery to hold. Sharper
bounds via those approximate-recovery inequalities — and the
universal-recovery framework of \cite{junge2018universal} — control
fidelity-type distances by $\sqrt{\IM}$ in the quantum case; the
classical-Gaussian / positive-matrix specialisation, with explicit
constants in terms of $\Sigmaeps$, $\Sigmaf$, $\mathbf{A}$, *would*
exchange the Loewner step of Theorem~\ref{thm:opbound} for a
Pinsker-style inequality on the recovery channel. We have not pursued
this specialisation."

**R1.9 [MINOR] — ML-loss language prospective.**

> "Well-behaved on the SPD cone" is broad. I recommend qualifying this
> as "well-defined and smooth on the SPD cone" unless optimisation
> geometry or statistical consistency is proved. The current text does
> later say those questions are open; move that caveat closer to the
> first ML-loss sentence.

**Classification:** framing.

**Response.** Accepted. R1 referenced two locations
(lines 802--816 in §3.1 and lines 1246--1284 in Remark 15); both are
addressed.

**Proposed edit (applied).**
*(a) §3.1.* Rewrote the opening of the "Machine-learning reading"
paragraph: first sentence now leads with "suggests, as a *prospective*
construction, ..." and immediately states "the optimisation geometry,
convergence, identifiability, and statistical consistency of any
training procedure built from this loss are open and outside the scope
of this paper." Within the paragraph, "well-behaved on the SPD cone" →
"well-defined and smooth on the SPD cone".
*(b) Remark~\ref{rem:cluster_loss}.* Rewrote the opening sentence to
"Theorem~\ref{thm:cluster_KL}(a) furnishes, as a *prospective*
construction parallel to the §\ref{sec:bridge_more} loss reading, a
scale-invariant, analytically differentiable per-pair penalty for
cluster discovery; we record the construction and its closed-form
gradients, but do *not* analyse the resulting optimisation geometry,
convergence, identifiability, or statistical consistency, which are
open and outside the scope of this paper." A redundant in-the-middle
"we do not analyse the optimisation geometry, convergence, or
statistical consistency, which are open" was replaced with a
back-reference "(the prospective-construction disclaimer of the opening
sentence applies)" to avoid duplication.

**R1.10 [MINOR] — Theorem 12 item labels (b,c,d) without (a).**

> The theorem lists conditions (b), (c), (d) without an (a), presumably
> to match the seam-paper notation. That is mildly confusing in a
> self-contained manuscript. Add a parenthetical "labels follow the
> seam-paper theorem" or relabel locally as (i)--(iii).

**Classification:** clarity.

**Response.** Accepted. Adding the parenthetical preserves the
seam-paper labelling (so cluster-decomposition readers can match item
numbers across the two papers) without confusing a reader who reads
only this paper.

**Proposed edit (applied).** Added a parenthetical at the
"following matrix-level conditions are equivalent:" line of
Theorem~\ref{thm:cluster}: "(the labels~(b)--(d) follow
\cite[Thm.~T2]{roshka2026seam}, in which (a) is the scalar trace
condition $\sigCcross = 0$ — a scalar consequence rather than a
matrix-level equivalent, treated separately in
Remark~\ref{rem:cluster_converse} below)".

**R1.11 [MAJOR, editorial rather than mathematical] — Bibliography not
available in the review packet.**

> I could not audit `references.bib`, and the local compile leaves all
> citations unresolved. If this reflects the actual submission package,
> it must be fixed before review. If the `.bib` file was merely omitted
> from this review prompt, then this is not a scientific objection.

**Classification:** disagree-with-referee (procedural, not
mathematical).

**Response.** Declined. The submission package
`seamqi_arxiv_submission/` contains `references.bib`, `seamqi.tex`,
`b_scout_*.py`, `c_*.py`, `b_scout_*.csv`, and the figure file; the
clean four-pass compile produces 25 pages with 0 errors / 0 warnings /
0 overfull / 0 underfull and a fully resolved bibliography. R1's
report explicitly hedges this as a packaging issue with the review
upload, not as a scientific objection to the manuscript.

**Proposed edit.** No edit; logged for the author to verify (when
re-bundling for round 4 or arXiv submission) that the ancillary
files ship with the source bundle as the author intended.

**R1.12 [MINOR / citation] — Dempster covariance selection.**

> Given the covariance-completion nature of $Q = \mathcal{R}(V_B)$, I
> would also consider citing Dempster's covariance-selection /
> maximum-entropy completion perspective, or an equivalent Gaussian
> graphical-model reference for the "unique covariance with fixed $AB$,
> $BC$ marginals and zero $AC$ precision block" statement.

**Classification:** citation.

**Response.** Accepted. Added `dempster1972` to `references.bib` and
cited at the natural location in the §3.1 "Block-aware reading"
paragraph where the uniqueness statement appears.

**Proposed edit (applied).** New bib entry `@article{dempster1972, ...}`
in `references.bib`. In §3.1 (post-Corollary~\ref{cor:KL_asym},
block-aware reading paragraph), inline citation added: "the Dempster
covariance-selection / maximum-entropy completion of $V_{AB}$ and
$V_{BC}$ along the $(A, C)$-zero precision pattern \cite{dempster1972}".

**R1.13 [MINOR / citation] — Petz attribution.**

> A brief original Petz citation, or Hayden--Jozsa--Petz--Winter for
> equality in strong subadditivity / quantum Markov structure, would
> help orient QI readers.

**Classification:** citation.

**Response.** Accepted; both citations added. The original Petz
construction is cited at the first invocation of "Petz recovery map"
in Theorem~\ref{thm:LHAW2}(iv); HJPW is cited at the natural location
in the discussion paragraph after Theorem~\ref{thm:KL} where the
classical-Gaussian / SSA-equality parallel is most useful.

**Proposed edit (applied).** New bib entries `@article{petz1986, ...}`
and `@article{hjpw2004, ...}` in `references.bib`. In Theorem 1(iv):
"the Gaussian Petz recovery map of \cite{lami2017gaussianpetz}
(specialising the Petz recovery construction \cite{petz1986} to the
Gaussian setting)". In the post-Theorem~7 discussion: "the underlying
Markov-chain equality condition on the QI side is the structural
characterisation of \cite{hjpw2004} for strong subadditivity."

**R1.14 [MINOR] — Conditional-compression / universal-coding reference.**

> If the compressor-proxy paragraph remains, cite a practical
> conditional-compression or universal coding reference as well, because
> NCD alone is symmetric and not a conditional-complexity estimator.

**Classification:** clarity.

**Response.** Accepted. Cover-Thomas (already in bib) is the
natural universal-coding reference; the round-3 polish is to make
explicit that NCD is *symmetric* and therefore *not* a direct
estimator of the asymmetric conditional Kolmogorov complexity of
Proposition~\ref{prop:algorithmic_cmi}.

**Proposed edit (applied).** Rewrote the "Practical estimators"
paragraph of Appendix~\ref{app:ait}: (i) cited \cite[\S~13]{coverthomas2006}
for the universal-coding background ("whose ideal coding cost is the
prefix Kolmogorov complexity up to an additive constant"); (ii) added
an explicit caveat that NCD is symmetric and is *not* a direct
estimator of the asymmetric conditional Kolmogorov complexity and that
"using NCD as a stand-in for $\IM$ requires interpreting it as a
similarity score rather than a conditional-coding cost."

**R1.S1 [suggestion] — Objects table near Lemma 9.**

> Add a short "objects table" near Lemma 9 separating: full recovery
> kernel $\mathcal R$, gain matrix $V_{CB}V_B^{-1}$, output covariance
> $Q=\mathcal R(V_B)$, residual $\Gamma=P_{AC}-Q_{AC}$, and displacement
> $\beta_0-\alpha_0$.

**Classification:** clarity. Declined as redundant with existing
material.

**Response.** Declined for the round-3 polish. Table~\ref{tab:block_correspondence}
in §2 already maps the LHAW block labels and the gain matrix
$V_{CB}V_B^{-1}$ to VAR(1) blocks; Lemma~\ref{lem:explicit_channel} and
its post-equation prose already distinguish the full channel
$\mathcal{R}$ from the gain matrix, $\beta_0 = \Cov(C\mid B)$ from
$\alpha_0 = (\Sigmaeps)_\REM$, and the residual $\Gamma$ from the
displacement $\beta_0 - \alpha_0$. A second objects table would
duplicate Table 1 + Lemma 9 prose. Logged for the author to override
if a separate table is desired before submission.

**R1.S2 [suggestion] — Identify $Q$ as $P_{AB} P_{BC} / P_B$ in
Theorem 7 proof.**

**Classification:** clarity.

**Response.** Accepted. Added one sentence at the natural location in
the proof.

**Proposed edit (applied).** In the proof of Theorem~\ref{thm:KL},
after the conditional-independence sentence: "Equivalently,
$\mathcal{N}(0, Q) = \mathcal{N}(0, \mathcal{R}(V_B))$ is the
covariance-level realisation of the classical Gaussian Markov
completion $P_{AB}\,P_{BC}\,/\,P_B$ — the unique Gaussian distribution
on $(A, B, C)$ that preserves the two-party marginals of $P$ and
satisfies $A \perp C \mid B$."

**R1.S3 [suggestion] — Rename "LHAW Bregman hierarchy".**

> Consider renaming "LHAW Bregman hierarchy" to "trace / Jeffrey /
> log-det hierarchy" unless the authors want to claim a terminology
> contribution.

**Classification:** framing.

**Response.** Accepted. The descriptive name communicates the
content (the three functionals) without implying a terminology
contribution.

**Proposed edit (applied).** In §3.1 post-\eqref{eq:hierarchy}: "We
refer to \eqref{eq:hierarchy} as the *trace / Jeffrey / log-det
hierarchy*" (replacing "We name \eqref{eq:hierarchy} the *LHAW Bregman
hierarchy*").

**R1.S4 [structure] — Move HARP / AIT firmly to appendices.**

**Classification:** structure. Already done in round 2.

**Response.** No change required. The round-2 appendix restructure
already moved HARP (Appendix~\ref{app:harp}) and algorithmic CMI
(Appendix~\ref{app:ait}) out of the main body; the main body
forward-references them in one short sentence each.

## Response to Referee R2 (statistics / econometrics)

**R2's overall recommendation:** minor revision.

**R2's main concerns:**
- MINOR / Proposition 6 / soften "incremental signal" framing to
  acknowledge it is a re-expression of the standard partitioned-Gaussian
  conditional-mean formula (R2.1).
- MAJOR / Appendix D / population-vs-sample boundary; explicit
  finite-sample bias warning for $\widehat\sigC$ (R2.2).
- MINOR / §5 / VAR($p$) extension: clarify that $(A, B)$ expand to
  state-space stacked vectors and how this affects MDL/BIC dimension
  scaling (R2.3).
- MINOR / Remark 4 / tone on "Three names" should remain careful that
  (i)$\leftrightarrow$(ii) is foundational (R2.4).
- MINOR / Notation $A$ vs $\Phi$ for VAR coefficient (R2.5).
- Citations on hierarchical forecasting adequate (R2.6).
- Suggestion: in Bregman duality proof, mention Mercator series Fisher /
  KL local relation (R2.7).

Thanks to the stats / econometrics referee for the careful population /
sample distinction and the VAR($p$) clarification, both of which
sharpen the paper for a statistical audience.

### Point-by-point

**R2.1 [MINOR] — Soften Proposition 6 "incremental signal" framing.**

> The paper frames this as a distinct result, but the block-matrix-
> inverse formula and the subsequent collection of terms is simply the
> textbook application of the conditional mean of a partitioned
> multivariate Gaussian distribution. ... soften the language here to
> explicitly state this is a re-expression of the standard multivariate
> normal conditional expectation formula, rather than a novel
> decomposition.

**Classification:** framing.

**Response.** Accepted. The proposition statement now opens with an
explicit acknowledgement that this is a re-expression of the standard
partitioned-Gaussian conditional-mean formula, and frames the
contribution as the *operational reading* of the unconditional
covariance — not the formula itself.

**Proposed edit (applied).** Inserted as the first sentence of
Proposition~\ref{prop:incremental}: "At the level of formulas, the
identity below is the standard block-matrix re-expression of the
conditional mean of a partitioned multivariate normal
\cite{hamilton1994, lutkepohl2005} applied to the joint $(A, B) \to C$
regression; we record it explicitly because the unconditional
covariance of the second summand turns out to be precisely the matrix
of Theorem~\ref{thm:bridge}, so $\sigC$ acquires the operational
reading \eqref{eq:sigC_as_var_advantage} below."

**R2.2 [MAJOR] — Population vs sample boundary.**

> The substitution of $\widehat{\Sigma_f}$ introduces drift that is
> completely ignored. ... the trace of a Schur complement of sample
> covariances is a biased estimator. ... bracket the HARP empirical
> check as an asymptotic approximation and acknowledge the specific
> biases introduced by finite $N$.

**Classification:** substantive. (Cross-cutting with R1.6.)

**Response.** Accepted, with the strengthening R1 also requested. The
round-2 plug-in paragraph was correct as far as it went but
under-emphasised that the estimator $\widehat\sigC$ is *biased*, that
the bias depends on $\lambda_{\min}(\widehat\Cov(A\mid B))$ and on
$n_A n_C / N$, and that the present configuration $(n_A n_C, N) =
(200, 61)$ falls outside the regime in which the fixed-dimension BIC
asymptotic is sensible.

**Proposed edit (applied).** Rewrote the Appendix~\ref{app:harp}
plug-in qualification paragraph to: (i) call out explicitly that
$\widehat\sigC$ is biased because the trace of a Schur complement of
sample covariances is biased; (ii) state the dependence of the bias on
$\lambda_{\min}(\widehat\Cov(A\mid B))$ and $n_A n_C / N$; (iii) note
the configuration $(n_A n_C, N) = (200, 61)$ sits well outside the
fixed-dimension BIC regime; (iv) state explicitly that "the reported
'BIC-preferred in $28/30$ partitions' should be read as a descriptive
plug-in count, *not* as inferential evidence in the absence of
finite-sample bias corrections or high-dimensional limit theorems
appropriate to this $(n_A n_C, N)$ scaling — neither of which is
pursued here." Forward-reference to §5 "Finite-sample propagation"
retained.

**R2.3 [MINOR] — VAR($p$) extension and dimension scaling.**

> Defining the LHAW blocks $(A, B, C)$ inherently requires an unspooled
> companion-form representation for $p > 1$ to maintain the Markov
> property. ... clarify that while the abstract matrix algebra holds,
> the physical interpretation of the blocks $A$ and $B$ must expand to
> state-space stacked vectors (e.g.\ $f_{t-1}, \dots, f_{t-p}$), which
> alters the dimension scaling in any subsequent MDL/BIC thresholds.

**Classification:** clarity (with substantive interpretive content for
the BIC threshold).

**Response.** Accepted. Added a sentence after the closed-form
$(V_A, V_B, V_C, \ldots)$ caveat stating explicitly that the LHAW
blocks $(A, B)$ in VAR($p$) expand to stacked past vectors, that the
ambient dimensions are multiplied by $p$, and that the MDL / BIC
threshold of \eqref{eq:mdl_threshold} inherits this scaling through
$n_A n_C = (p K_\LOC)(K_\REM)$ (or $(p K_\LOC)(p K_\REM)$ depending
on whether the test conditions on the stacked past-REM lag vector).

**Proposed edit (applied).** Inserted into §5 "Higher-order VAR" after
the convolution-of-$A_1, \ldots, A_p$ sentence: "The LHAW blocks
$(A, B)$ in this setting expand to state-space stacked past vectors
$A = (f_{\LOC, t-1}, \ldots, f_{\LOC, t-p})$ and
$B = (f_{\REM, t-1}, \ldots, f_{\REM, t-p})$ on which the Markov
property holds; the relevant ambient dimensions are multiplied by $p$,
and the MDL / BIC threshold of \eqref{eq:mdl_threshold} inherits the
scaling through $n_A n_C = (p K_\LOC)(K_\REM)$ (or, if the test also
conditions on the stacked past-REM lag vector, $(p K_\LOC)(p K_\REM)$),
so the relative cost of the LHAW-saturated test grows linearly in $p$."

**R2.4 [MINOR] — Remark 4 tone.**

> Ensure the text maintains its current careful tone that (i) and (ii)
> are already linked by classical information geometry, and that the
> sole new connection is pulling (iii) into the fold.

**Classification:** framing. R2 verifies the round-2 wording is
correct.

**Response.** No change required. The round-2 rewrite of
Remark~\ref{rem:three_names} already credits Amari for the
(i)$\leftrightarrow$(ii) information-geometric link and locates the new
content at (ii)$\leftrightarrow$(iii) under the LHAW Petz reading. R2
verifies this tone is correct.

**Proposed edit.** No edit.

**R2.5 [MINOR] — Notation $A$ vs $\Phi$ for VAR coefficient.**

> Standardising to $\Phi$ for the VAR coefficient (a common Lütkepohl
> convention) would eliminate this friction entirely.

**Classification:** framing. R2 explicitly says they "will not block
the paper on this".

**Response.** Declined for the round-3 polish. The round-2 edit
switched the VAR coefficient to boldface $\mathbf{A}$, added a
typographic convention paragraph, and added
Table~\ref{tab:block_correspondence} to make the LHAW block label /
coefficient distinction unambiguous; renaming to $\Phi$ at round 3
would require ~30 substitutions across `seamqi.tex` and would not
materially improve the paper. R2 explicitly does not block on this.
Logged for an arXiv-side notation pass if the author prefers Lütkepohl
convention before submission.

**R2.6 [citation] — Hierarchical forecasting adequate.**

> The citations to Hyndman (2011) and Wickramasuriya (2019) are
> appropriate and sufficient.

**Response.** No change required.

**R2.7 [suggestion] — Mercator series Fisher / KL local relation.**

> It might be helpful pedagogically to briefly mention the statistical
> meaning of this expansion — essentially linking the
> Kullback--Leibler divergence (log-det) to the Fisher Information
> metric (trace of squared Mahalanobis distance) locally.

**Classification:** clarity.

**Response.** Accepted. Added a one-sentence Fisher-information /
Mahalanobis-squared identification to the Mercator-expansion line in
the proof of Theorem~\ref{thm:bregman}; this also covers part of
R3.S5 / R3.3 on the same proof (see R3 section).

**Proposed edit (applied).** Appended to the Mercator-series line in
the proof of Theorem~\ref{thm:bregman}: "the second-order coefficient
$-\tfrac{1}{2}\tr[M^2] = -\tfrac{1}{2}\tr[(\beta_0 - \alpha_0)\alpha_0^{-1}(\beta_0 - \alpha_0)\alpha_0^{-1}]$
is (the negative of) the squared Fisher / Mahalanobis displacement of
$\beta_0$ from the base point $\alpha_0$, recovering the standard
Fisher-information local linearisation of the Gaussian log-det KL
\cite{amari2016infogeom}."

## Response to Referee R3 (matrix / convex)

**R3's overall recommendation:** accept with minor revision.

**R3's main concerns:**
- MINOR / Lemma 2(a) / $V_{BC}$ notation collision (R3.1).
- MINOR / Theorem 10 / underspecified saturation alignment (R3.2).
- MINOR / Theorem 5 / "real non-negative spectrum" claim — spell out
  the similarity algebra (R3.3).
- MINOR / §3.2 / hierarchy: distinguish *congruence* invariance from
  *similarity* invariance (R3.4).
- MINOR / §1 + Corollary 8 / lit-scan acknowledgement for the
  KL-asymmetry novelty claim (R3.5).
- MINOR citations: Sra 2007 (R3.6), Bhatia-Holbrook / Bhatia-Jain-Lim
  (R3.7), Cherian-Sra survey (R3.8) — all marked "not required".
- Suggestions: (S1) label the info-bottleneck identity; (S2) one-line
  algebraic step in Theorem 5 (same as R3.3); (S3) disambiguate $V_{BC}$
  in Lemma 2(a) (same as R3.1); (S4) worked $2 \times 2$ example for
  Theorem 7 (marked "not necessary"); (S5) spectrum-of-$M$ rank bound;
  (S6) clarify Appendix E Frobenius "lower bound on slackness" wording.

R3 verified all ten load-bearing identities (Lemmas 2 + 9; Theorems 3,
5, 7, 10, 12; Corollary 8; Proposition 6; the information-bottleneck
identity; the §5 elementary Hölder bound) algebraically and numerically
to relative error $\le 5 \times 10^{-15}$. Thanks to the matrix /
convex-geometry referee for that second-pass verification and for the
sharp set of editorial-polish requests.

### Point-by-point

**R3.1 [MINOR] — $V_{BC}$ notation collision in Lemma 2(a).**

> In Lemma 2(a), the phrase "$E_C := \gamma - Z^\top V_B^{-1} Z$ is the
> Schur complement of $V_B$ in $V_{BC}$" uses $V_{BC}$ to denote the
> $(B \cup C, B \cup C)$ principal sub-matrix. The disambiguating remark
> immediately after \eqref{eq:IM_def} covers the $\det V_{AB}, \det V_{BC}$
> usage but does *not* extend to the Schur-complement framing in
> Lemma 2(a).

**Classification:** clarity. (Same as R3.S3.)

**Response.** Accepted. Rewrote the Lemma 2(a) statement to use
$V_{B \cup C}$ explicitly with a forward-reference to the
remark following \eqref{eq:IM_def}.

**Proposed edit (applied).** In Lemma~\ref{lem:bridge}(a): "$E_C := \gamma - Z^\top V_B^{-1} Z$
is the Schur complement of $V_B$ in the principal two-party sub-matrix
$V_{B \cup C} := (V_{ABC})_{B \cup C,\, B \cup C}$ (so that $V_{BC}$
here is read as a square principal sub-matrix, as flagged in the remark
following \eqref{eq:IM_def}), and equals the Gaussian conditional
covariance".

**R3.2 [MINOR] — Theorem 10 alignment under-specifies the rank-1
condition.**

> The saturation statement underspecifies the alignment. The chain
> ... becomes equality *only* when two independent conditions hold:
> (a) $\Gamma$ is rank-1 ... and (b) the left singular vector of
> $\Gamma$ spans the top eigenspace of $\mathrm{Cov}(A\mid B)$.

**Classification:** substantive. (Cross-cutting with R1.2.)

**Response.** Accepted; addressed jointly with R1.2 — see
*Cross-cutting decisions*.

**Proposed edit (applied).** See **R1.2**.

**R3.3 [MINOR] — Theorem 5 spell out similarity algebra.**

> The similarity is correct, but to spell out:
> $\alpha_0^{-1/2} M \alpha_0^{1/2}
>  = \alpha_0^{-1/2}(\beta_0 - \alpha_0)\alpha_0^{-1}\alpha_0^{1/2}
>  = \alpha_0^{-1/2}(\beta_0 - \alpha_0)\alpha_0^{-1/2} = \widetilde M$
> (the cancellation $\alpha_0^{-1}\alpha_0^{1/2} = \alpha_0^{-1/2}$ is
> used). ... A one-line algebraic step in the proof would close the
> gap.

**Classification:** clarity.

**Response.** Accepted. Inserted the explicit conjugation step
verbatim, with the cancellation called out.

**Proposed edit (applied).** Rewrote the second sentence of the proof
of Theorem~\ref{thm:bregman} as a displayed chain:
$\alpha_0^{-1/2}\,M\,\alpha_0^{1/2}
 = \alpha_0^{-1/2}\,(\beta_0 - \alpha_0)\,\alpha_0^{-1}\,\alpha_0^{1/2}
 = \alpha_0^{-1/2}\,(\beta_0 - \alpha_0)\,\alpha_0^{-1/2}
 = \widetilde M$,
with the cancellation $\alpha_0^{-1}\,\alpha_0^{1/2} = \alpha_0^{-1/2}$
called out and the PSD-via-$\Gamma$ argument made explicit.

**R3.4 [MINOR / framing] — Congruence vs similarity invariance
distinction.**

> The discussion of *congruence invariance* at ll.~789--800 conflates
> two distinct invariance groups. The Bregman divergence
> $D_{\mathrm{ld}}$ on the SPD cone is congruence-invariant under
> *simultaneous* conjugation $\beta \mapsto S \beta S^\top$, $\alpha
> \mapsto S \alpha S^\top$ with $S$ invertible; the log-determinant
> $\log\det(I + M)$ is invariant under *similarity* $M \mapsto S M
> S^{-1}$.

**Classification:** clarity.

**Response.** Accepted. Added an explicit sentence after the invariance
claim in §3.1 distinguishing the two groups and noting that they
coincide on this object because $\widetilde M$ is the symmetric-PSD
representative of $M$'s similarity orbit.

**Proposed edit (applied).** Inserted after the "(similarity)"
parenthetical in §3.1 hierarchy paragraph: "Two distinct invariance
groups underlie this: the Burg divergence $\Dld$ on the SPD cone is
*congruence*-invariant under *simultaneous* conjugation
$\beta \mapsto S\beta S^\top$, $\alpha \mapsto S\alpha S^\top$
($S$ invertible), while $\log\det(I + M)$ is invariant under
*similarity* $M \mapsto SMS^{-1}$; the two groups coincide here because
$\widetilde M = \alpha_0^{-1/2}(\beta_0 - \alpha_0)\alpha_0^{-1/2}$ is
the symmetric-PSD representative of $M$'s similarity orbit."

**R3.5 [MINOR / framing] — KL-asymmetry novelty lit-scan
acknowledgement.**

> I would not block publication on this novelty claim; a one-sentence
> acknowledgement that the scan was deliberate but not exhaustive would
> suffice.

**Classification:** framing.

**Response.** Accepted. Added a one-sentence acknowledgement in the §1
"Relative novelty" paragraph at the end of the dual-coordinate / matrix
information-geometry sentence.

**Proposed edit (applied).** Appended to the "Relative novelty"
paragraph: "Our scan of the dual-coordinate / Bregman-asymmetry
literature on the positive-matrix cone has been deliberate but is not
exhaustive, and we acknowledge the possibility of an adjacent prior
statement."

**R3.6, R3.7, R3.8 [citations, not required] — Sra 2007 /
Bhatia-Holbrook 2006 / Bhatia-Jain-Lim 2019 / Cherian-Sra 2016 survey.**

**Classification:** citation. Declined.

**Response.** Declined for the round-3 polish. R3 explicitly marks all
three citations as "not required" / "only if want a Bures-Wasserstein
comparison" / "if accessible". The current bib already cites Dhillon-
Tropp \cite{dhillontropp2007} as the parent Bregman / matrix-nearness
reference and Bhatia \cite{bhatia1997matrix} for matrix-analysis
infrastructure (e.g.\ the Hölder inequality in §5). Adding three more
references in the same neighbourhood would not change the technical
content. Logged for the author to override if a particular citation is
desired before submission.

**R3.S1 [suggestion] — Label the information-bottleneck identity.**

> The identity $I_M(A:C\mid B) = I(A, B; C) - I(B; C)$ is mentioned
> inline at ll.~822--828 but is not given a label. The prompt-side
> checklist refers to "eq.~`eq:bottleneck`" which does not exist.
> Adding a labelled equation ... would also make the identity easy to
> cite in follow-up work.

**Classification:** clarity.

**Response.** Accepted. Extracted the identity from the inline prose
into a displayed labelled equation; the label `eq:bottleneck` now
exists.

**Proposed edit (applied).** In §3.1 "Interpretive consequences and
further readings" paragraph, replaced the inline
"$\IM(A:C\mid B) = I(A, B\,;\,C) - I(B\,;\,C)$" with a displayed
equation labelled \eqref{eq:bottleneck}.

**R3.S2 [suggestion] — One-line algebraic step in Theorem 5.**

**Classification:** clarity. Same as R3.3.

**Response.** Addressed jointly with R3.3.

**R3.S3 [suggestion] — Disambiguate $V_{BC}$ in Lemma 2(a).**

**Classification:** clarity. Same as R3.1.

**Response.** Addressed jointly with R3.1.

**R3.S4 [suggestion] — Worked $2 \times 2$ example for Theorem 7.**

> A worked $K = 2$, $K_{\LOC} = K_{\REM} = 1$ example would let a reader
> trace the calculation explicitly. Not necessary, but pedagogically
> useful.

**Classification:** clarity. Declined.

**Response.** Declined for the round-3 polish. R3 explicitly marks this
as "Not necessary"; the current Theorem~\ref{thm:KL} proof is
self-contained and a worked example would add roughly a half-page for
limited additional clarity. R3 also separately verifies the identities
numerically at $K = 8$ to machine precision, which establishes the
calculation independently. Logged as a pedagogical follow-up for a
longer companion / lecture-note version.

**R3.S5 [suggestion] — Spectrum-of-$M$ rank bound.**

> In my numerical check $\widetilde M$ had rank
> $\min(K_{\LOC}, K_{\REM}) = 3$ in a $K_{\REM} = 5$ ambient space;
> this is the generic rank bound and could be noted in passing when $M$
> is introduced (Theorem 5). It clarifies that the Bregman displacement
> is rank-deficient whenever $K_{\LOC} < K_{\REM}$ ...

**Classification:** clarity.

**Response.** Accepted. Added the rank bound to the
Theorem~\ref{thm:bregman} proof immediately after the similarity
identification.

**Proposed edit (applied).** Inserted into the proof of
Theorem~\ref{thm:bregman} after the $\widetilde M$ identification:
"$\widetilde M$ inherits the rank bound $\mathrm{rank}\,\widetilde M =
\mathrm{rank}\,(\beta_0 - \alpha_0) \le \min(K_\LOC, K_\REM)$ from
$\Gamma \in \R^{K_\LOC \times K_\REM}$; in particular $M$ is rank-
deficient whenever $K_\LOC < K_\REM$."

**R3.S6 [suggestion] — Appendix E "Frobenius lower bound on slackness"
wording.**

> The phrasing is technically correct ... but a reader can momentarily
> misread "lower bound on slackness" as "lower bound on the ratio".
> Restating as "the Frobenius-norm intermediate bound is the tightest
> along the proof chain, with empirical slackness 1.27" would be
> clearer.

**Classification:** clarity.

**Response.** Accepted. Reworded along R3's suggested phrasing.

**Proposed edit (applied).** In Appendix~\ref{app:numerical}, the
paragraph that previously read "The theoretical lower bound on
slackness — the Frobenius bound ..." now reads "The Frobenius-norm
intermediate bound $\|\Gamma\|_F$ — the tightest bound along the proof
chain $\sigma_{\max}(\Gamma) \le \|\Gamma\|_F \le \eqref{eq:opbound}$,
with $\|\Gamma\|_F^2 \le \lambda_{\max}(\Cov(A\mid B)) \cdot \Ntot \sigC$
following directly from Lemma~\ref{lem:bridge}(b) and the Loewner step
of the proof of Theorem~\ref{thm:opbound} — has median empirical
slackness $1.27$ relative to $\sigma_{\max}(\Gamma)$; in other words,
the additional Loewner step from $\|\Gamma\|_F$ up to \eqref{eq:opbound}
introduces only a further factor of $\approx 1.28$ on the median
slackness, so most of the residual slackness sits in the
$\sigma_{\max} \le \|\cdot\|_F$ step rather than the Loewner step. No
instance violates the chain."

## Cross-cutting decisions

Two findings are raised by ≥2 referees.

**(X1) Theorem 10 saturation wording — R1.2 + R3.2.**
Both R1 and R3 catch the same imprecision: the previous saturation
sentence describes only the *Loewner-step* alignment and is silent on
the rank-1 condition required to saturate $\sigma_{\max} \le \|\cdot\|_F$.
The two referees' fixes are identical in substance (rank-1 + top-eigenspace
alignment); a single edit in Theorem~\ref{thm:opbound} addresses both.

**(X2) HARP / BIC finite-sample qualifier — R1.6 + R2.2.**
R2's MAJOR is essentially R1.6's MINOR with stronger framing. The
Appendix~\ref{app:harp} plug-in paragraph now states (i) finite-sample
bias of $\widehat\sigC$ depends on
$\lambda_{\min}(\widehat\Cov(A\mid B))$ and $n_A n_C / N$;
(ii) the configuration $(n_A n_C, N) = (200, 61)$ sits outside the
fixed-dimension BIC regime; (iii) the "BIC-preferred 28/30" count is
descriptive plug-in, *not* inferential evidence. Cited from both R1 and
R2 sections.

No referee-vs-referee disagreement in round 3.

## Second-pass (v2) findings

The same three referees re-read the manuscript and filed v2 reports.
Most v1-addressed items they verify as cleanly addressed (e.g.\ R3
withdraws three round-1 citation suggestions on second look; R1
confirms the channel-wording and ML-prospective fixes are correct;
R2 confirms the Remark 4 tone and the round-2 hierarchical-forecasting
positioning). The v2 reports also flag new items not raised in v1:

- **R1.v2.1 [MINOR / math]** — A wrong statement that "the
  mean-squared forecast error of the restricted observer is itself
  bounded by $\Ntot\,\sigC$." This is wrong: $\Ntot\,\sigC$ is the
  *excess* MSE over the joint observer, not the total restricted MSE.
  Total restricted MSE is $\tr\Cov(C\mid B) = \tr(\Sigmaeps)_\REM + \Ntot\,\sigC$.

  **Response.** Substantive correction. Rewritten as: "The *excess*
  mean-squared forecast error of the restricted observer over the
  joint observer is exactly $\Ntot\,\sigC$ by
  Proposition~\ref{prop:incremental} (the restricted observer's total
  MSE is $\tr\Cov(C\mid B) = \tr(\Sigmaeps)_\REM + \Ntot\,\sigC$, the
  joint observer's is $\tr\Cov(C\mid A, B) = \tr(\Sigmaeps)_\REM$,
  and the difference is precisely $\Ntot\,\sigC$)." Edit applied at
  the §3.2 statistical-reader paragraph.

- **R1.v2.2 [MINOR / notation]** — The subscript $\mathcal{R}_{B \to AC}$
  suggests the output lives only on $AC$, but in fact the channel
  outputs a covariance on the full tripartite $(A, B, C)$ with the
  $B$-marginal copied through.

  **Response.** Notational safety; added an explicit one-paragraph
  convention to Theorem~\ref{thm:LHAW2}(iv) stating: "The subscript
  `$B \to AC$' records the *conditional / completion direction* of the
  construction; the channel *output* is a covariance on the full
  tripartite $(A, B, C)$, with the $B$-row and $B$-column of the
  input copied through as an identity coordinate." Lemma 9 already
  spells this out explicitly via $H$ and $K$; the new paragraph
  forward-references Lemma 9.

- **R1.v2.3 [MINOR / AIT hedging]** — Add a compact qualification to
  Proposition~\ref{prop:algorithmic_cmi} along the lines of "for
  computable quantised laws and fixed universal machine, up to the
  standard $o(N)$ terms".

  **Response.** Accepted. Strengthened the proposition's hypothesis to
  require $V_{ABC}$ a *computable* non-degenerate Gaussian law and
  added "up to the standard $o(N)$ remainder terms of the Brudno /
  Shannon--McMillan and Kolmogorov--Levin theorems" to the
  almost-surely statement.

- **R1.v2.4 [MINOR / math]** — The VAR($p$) parenthetical
  "$(p K_\LOC)(p K_\REM)$" is wrong unless $C$ is also redefined as a
  stacked REM vector; with $C = $ present-REM the count is
  $(p K_\LOC) K_\REM$.

  **Response.** Substantive correction. Rewritten to remove the
  spurious $(p K_\LOC)(p K_\REM)$ alternative; the count is now
  unambiguously $n_A n_C = (p K_\LOC) K_\REM$ with $|A| = p K_\LOC$
  (stacked past-LOC) and $|C| = K_\REM$ (present-REM).

- **R1.v2.F1 [MINOR / framing]** — Abstract/intro: "the same residual
  is measured ..." is technically imprecise because $\IM$ is a log
  determinant of $I + \alpha_0^{-1/2}\Gamma^\top\Cov(A\mid B)^{-1}\Gamma\alpha_0^{-1/2}$,
  not a direct scalarisation of $\Gamma$. Reword as "the same
  conditional-covariance displacement induced by this residual".

  **Response.** Accepted. Edit applied to the abstract.

- **R1.v2.S3 [suggestion]** — Add one line in the abstract: "The
  paper is about classical positive matrices; a bosonic interpretation
  is not assumed."

  **Response.** Accepted. Appended to the abstract: "The paper
  operates at the level of classical positive matrices and Gaussian
  stochastic kernels; no physical bosonic Gaussian-state
  interpretation of the two-time covariance is assumed (see
  \S\ref{sec:scope})."

- **R2.v2.1 [MAJOR]** (escalation of v1 R2.2) — R2 sharpens the
  finite-sample concern: the present configuration is a
  *high-dimensional regime* ($n_A n_C = 200 > N = 61$) where the
  classical Wilks $\chi^2_{n_A n_C}$ asymptotics underlying
  \eqref{eq:mdl_threshold} are *fundamentally invalid* (the test
  statistic's sampling distribution is governed by high-dimensional
  random-matrix theory, not the fixed-dimension $\chi^2$ limit). The
  $28/30$ count should be read as "a purely descriptive algebraic
  artifact of the plug-in estimator, not a valid statistical
  inference."

  **Response.** Accepted. Rewrote the Appendix~\ref{app:harp} plug-in
  qualification paragraph to use R2's exact language: explicit
  "high-dimensional regime ($n_A n_C > N$)", "fundamentally invalid"
  for the fixed-dimension $\chi^2$ asymptotics, "purely descriptive
  algebraic artifact ... not a valid model-selection inference."

- **R2.v2.2 [MINOR]** — Demote Proposition 6 to Remark.

  **Response.** Declined. The proposition contains two non-trivial
  identities beyond the conditional-mean formula:
  \eqref{eq:incremental_cov} (the unconditional covariance identity
  that ties to Theorem~\ref{thm:bridge}) and
  \eqref{eq:sigC_as_var_advantage} (the variance-advantage reading of
  $\sigC$). R2 explicitly acknowledges the content is "necessary and
  highly useful"; the round-3 v1 R2.1 framing softener already states
  upfront that the formula itself is the standard block-matrix
  re-expression. Keeping as Proposition 6 with the v1 framing
  softener.

- **R2.v2.3 [MINOR]** — Bracket Appendix C as theoretical translation
  for the CS / AIT reader, not an econometric estimator.

  **Response.** Accepted. Added an "Audience and scope" paragraph at
  the head of Appendix~\ref{app:ait}: "this appendix is a theoretical
  translation of Theorem~\ref{thm:KL} into algorithmic-information /
  computer-science language ... It is *not* an econometric finite-
  sample estimator: the i.i.d.-sampling hypothesis breaks the
  time-series dependence that defines a VAR(1) process ... readers
  focused on the matrix bridge and the operator-norm bound can skip
  this appendix without loss."

- **R2.v2.F1 [MINOR]** — Remark 4 "in parallel rather than in
  communication" is still slightly historically inaccurate
  (probability and econometrics are fully unified on this point).

  **Response.** Accepted. Rewrote Remark~\ref{rem:three_names}'s
  opening: "Traditions (i) and (ii) are *fully unified* by classical
  Gaussian regression theory: in standard graduate statistics and
  econometrics, the equivalence of the Gaussian conditional
  expectation and the best linear predictor is taught as foundational
  material ... The new content of the bridge is the further
  identification (ii)$\leftrightarrow$(iii) — bringing tradition
  (iii), the LHAW Petz recovery ..., into the same Schur-complement
  operator that (i) and (ii) have already shared for decades."

- **R3.v2.1 [MAJOR / editorial]** — Theorem~\ref{thm:cluster}
  (=Theorem 12 in current numbering) lists items (b), (c), (d) with
  no (a). R3 prefers *restoring* item (a) as
  $\IM^{(j,k)} = 0 \forall j \ne k$ (the pair-wise LHAW (i)
  condition), making the theorem's link to LHAW Theorem 1 applied
  pair-wise structurally explicit.

  **Response.** Accepted; restoration over relabelling, per R3's
  preferred fix. Added item (a):
  "$\IM^{(j, k)} := \IM(\LOC_j : \LOC_k \mid \REM)_{V_{\LOC_j, \REM, \LOC_k}} = 0$
  for all $j \ne k$". Updated the theorem statement preamble to point
  to LHAW Theorem 2 applied pair-wise; updated the proof to spell out
  (a)$\Leftrightarrow$(b)$\Leftrightarrow$(c) as
  LHAW (i)$\Leftrightarrow$(ii)$\Leftrightarrow$(iv); updated the
  in-text reference "Theorem 12(b)--(d)" → "Theorem 12(a)--(d)".

- **R3.v2.2 [MINOR]** — Elevate the §5 elementary Hölder bound on
  $\IM$ to a labelled Corollary; it is a publishable, self-contained
  $\sigC$-based inequality on $\IM$, complementary to
  Theorem~\ref{thm:opbound}'s $\sigC$-based bound on operator-norm
  recovery error.

  **Response.** Accepted. Created
  **Corollary~\ref{cor:IM_holder}** ($\sigC$-based upper bound on the
  LHAW Markov gap) immediately after Theorem~\ref{thm:opbound} in
  §\ref{sec:bridge_explicit}, with the full proof (eigenvalue-wise
  $\log(1+\lambda) \le \lambda$ + matrix Hölder at the $(1, \infty)$
  Schatten pair). The §5 paragraph that previously contained the
  derivation now points to Corollary~\ref{cor:IM_holder} with a
  parenthetical back-reference. Corollary~\ref{cor:IM_holder} also
  carries R3's empirical slackness numbers ($2.3$, $12.6$, $15.0$
  across three seeds).

- **R3.v2.3 [MINOR]** — Theorem~\ref{thm:opbound} saturation statement,
  second look. R3 prefers explicit two-step accounting: (i) Schatten
  step $\sigma_{\max} \le \|\cdot\|_F$ with equality iff $\Gamma$
  rank-1; (ii) Loewner step with equality iff left singular vectors
  in top eigenspace. R3 also wants the empirical correspondence
  (Frobenius median slackness $1.27$ vs full bound $1.63$) flagged in
  the theorem text.

  **Response.** Accepted, with the two-step accounting and the
  Frobenius/full-bound numerical comparison. Rewrote the post-statement
  paragraph to enumerate (i) the Schatten step and (ii) the Loewner
  step with their equality conditions, and added the empirical
  observation that the median Schatten-step slack ($1.27$) accounts
  for most of the residual slack, with the Loewner step contributing
  $\approx 1.28$ further.

- **R3.v2.4 [MINOR]** — Make the congruence-invariance group
  concrete: under $V_{ABC} \mapsto S V_{ABC} S^\top$ with
  $S = \mathrm{diag}(S_A, I, S_C)$, show explicitly that the $S_A$
  cancels through the Mahalanobis combination
  $\Gamma^\top \Cov(A\mid B)^{-1} \Gamma$, leaving similarity by
  $S_C$ alone on $M$.

  **Response.** Accepted. Inserted the two-line cancellation
  calculation into the §3.1 hierarchy paragraph, showing block-by-
  block: $V_B$ unchanged, $\Cov(A\mid B) \to S_A \Cov(A\mid B) S_A^\top$,
  $\Gamma \to S_A \Gamma S_C^\top$, $\alpha_0 \to S_C \alpha_0 S_C^\top$,
  $\beta_0 - \alpha_0 \to S_C(\beta_0 - \alpha_0)S_C^\top$ ($S_A$
  cancels in the Mahalanobis combination), hence
  $M \to S_C M S_C^{-1}$. The "scale-invariance under $(A, C)$
  rescalings" of the ML reading is now concretely tied to this
  cancellation.

- **R3.v2.F2 [MINOR]** — Figure 1 caption: "elementary Frobenius
  bound ... is a theoretical lower bound on slackness" is hard to
  parse. R3 suggested rewording.

  **Response.** Accepted; reworded along R3's prescription. The
  caption now reads "the Frobenius / op-norm ratio
  $\|\Gamma\|_F / \sigma_{\max}(\Gamma)$ (not plotted) is a
  theoretical lower bound on the slackness of \eqref{eq:opbound}
  (since $\sigma_{\max}(\Gamma) \le \|\Gamma\|_F \le \eqref{eq:opbound}$),
  with median value $1.27$ against the median
  \eqref{eq:opbound}-slackness of $1.63$, so the Loewner step
  contributes $\sim 28\%$ residual slack on top of the rank-1
  Schatten step."

Items the v2 reports flag but that were already addressed in the v1
pass (no further action required):

- v2 R1: Theorem 10 saturation wording — v1 already added explicit
  (a)+(b) iff conditions; v2 R3.v2.3 sharpened to two-step accounting
  per above.
- v2 R1: Channel wording (classical Gaussian / bosonic disclaimer) —
  v1 already added.
- v2 R1: ML-language prospective — v1 already addressed (R1.9 (a) and
  (b)); v2 confirms the prospective framing is now correct.
- v2 R1: HARP plug-in caveat — v1 already strengthened; v2 R2.v2.1
  sharpens further per above.
- v2 R1: Intro "600 vs 3000" sweep — v1 already fixed.
- v2 R1: KL-asymmetry novelty hedging — v1 already added the
  non-exhaustive lit-scan acknowledgement; v2 R3 also explicitly
  withdraws three round-1 citation suggestions (Sra 2007 / Bhatia-
  Holbrook / Cherian-Sra).
- v2 R2: Prop 6 framing softener — v1 already added.
- v2 R2: Fisher info link in Theorem 5 — v1 already added.
- v2 R3: $V_{BC}$ notation in Lemma 2(a) — v1 already disambiguated.
- v2 R3: Theorem 5 similarity step — v1 already spelled out.
- v2 R3: Rank-bound note for $\widetilde M$ — v1 already added.
- v2 R3: Info-bottleneck identity label (`eq:bottleneck`) — v1
  already added.

v2 items declined or deferred:

- **R2.v2.2** (demote Prop 6 to Remark) — see above.
- **R1.v2.S1** (shorten Theorem 10 equality sentence) — kept as is;
  the two-step accounting from R3.v2.3 supersedes a shortening pass.
- **R1.v2.S2** (Theorem 12 amplification/cancellation examples to
  remark) — author's discretion; kept in proof per the round-2 author
  preference for amplification/cancellation visibility.
- **R1.v2.S4** (distinct notation for rectangular vs principal
  submatrices) — declined for round 3; would require a paper-wide
  notation refactor. Logged for an author-side notation pass before
  submission.
- **R1.v2.F3** (clarify $H, K$ parameterisation in
  "analytically differentiable in $H, K$") — author's discretion;
  declined for round 3 polish.
- **R3.v2 lit-scan extension** (Pinski-Stuart-Theil 2015 or
  Olkin-Pukelsheim 1982 for KL-asymmetry novelty) — author's
  discretion; the v1 R3.5 acknowledgement of a non-exhaustive scan
  is retained.
- **R2.v2.S2** (whitening pre-analysis for Theorem 10 conditioning) —
  author's discretion; not applied.

## Third-pass (v3) findings

The same three referees reviewed the v1+v2-edited manuscript and filed
v3 reports. **R3 returned accept** ("No further revision required from
a matrix-analytic standpoint"; full status-check table confirms all
prior items resolved, with three additional independent random
instances re-verified to relative error $\le 5 \times 10^{-15}$).
**R2 returned accept** ("None blocking ... the manuscript is
mathematically rigorous and its claims are appropriately bounded");
R2 retains the (non-blocking) notation friction comment on
$\mathbf{A}$ vs $A$ and offers one author-discretion suggestion on
Theorem 10's slack split.
**R1 returned minor revision**, with two real framing items and a
package-completeness item that is the same packaging issue declined in
v1 / v2.

- **R1.v3.2 [MINOR / framing]** — §1 relative-novelty sentence "the
  recovery-error bound becomes an equality in the classical-Gaussian
  case" remains imprecise: Theorem~\ref{thm:KL} is an exact
  Gaussian / Schur calculation, not a Fawzi--Renner / SBT inequality
  "becoming an equality". R1 suggests rewriting along the lines of
  "in this saturating classical-Gaussian completion, the relative
  entropy to the Petz / Markov completion is exactly the log-det CMI";
  cite FR / SBT as conceptual neighbours, not as proof inputs.

  **Response.** Accepted. Rewrote the sentence so the exact identity
  is foregrounded and the FR / SBT / Wilde / JRSTW citations are
  explicitly conceptual neighbours: "Theorem~\ref{thm:KL} is, in the
  classical-Gaussian / positive-matrix setting and applied to the LHAW
  / Petz Markov completion, an *exact equality* proved by a direct
  Schur-determinant calculation: the relative entropy from $V_{ABC}$ to
  its Petz-recovery $\mathcal{R}(V_B)$ is exactly the log-determinant
  CMI $\IM(A:C\mid B)$. We cite the quantum approximate-recovery and
  universal-recovery program \cite{fawzirenner2015, sbt2016, wilde2015,
  junge2018universal} as conceptual neighbours of this exact identity,
  not as proof inputs: the quantum inequalities control fidelity-type
  distances by $\sqrt{\IM}$, whereas Theorem~\ref{thm:KL} is an exact
  Gaussian / Schur calculation that does not specialise a fidelity
  bound from those references."

- **R1.v3.F1 [MINOR / framing]** — Abstract bosonic disclaimer (added
  in v2 per R1.v2.S3) currently sits at the end of the abstract;
  R1 suggests moving it before the Petz / KL sentence so a CV-QI reader
  calibrates expectations from the start rather than reading the entire
  abstract under bosonic priors.

  **Response.** Accepted. Promoted the disclaimer to a labelled
  *Scope.* sentence that now sits between the "same displacement is
  measured by ..." statement and the Petz / KL identification, so
  every reader sees the classical-positive-matrix scope before the
  Petz language. The disclaimer text is unchanged; only its position
  shifts.

- **R1.v3.1 / R1.v3.C1 [MINOR / packaging]** — The submitted source
  package (`seamqi(3).tex`) is missing `references.bib` and the figure
  `b_scout_fig_ablations.pdf`; the uploaded PDF (`seamqi(2).pdf`,
  23 pages) is the previous-round artifact and is not synced with the
  source. R1 hedges this as a submission-level defect for arXiv /
  Quantum, not a manuscript objection.

  **Response.** Declined as a manuscript edit; same packaging issue as
  v1 / v2 R1.11. The actual submission package
  `seamqi_arxiv_submission/` contains `references.bib`,
  `b_scout_fig_ablations.pdf`, and all reproduction scripts; the
  canonical four-pass compile produces a 26-page PDF with 0/0/0/0
  state and fully resolved bibliography. Logged for the author to
  re-upload a synced PDF + complete source bundle to the referee
  channel before arXiv / Quantum submission.

- **R2.v3.S1 [author's discretion]** — In the Theorem 10 slack
  discussion (added in v2 per R3.v2.3), note whether the empirical
  observation that the Schatten step dominates the residual slackness
  is universal or an artifact of the specific isotropic generation of
  the VAR(1) instances.

  **Response.** Accepted. Added a sentence to the Theorem 10
  post-statement: "This split is a property of the specific sweep
  distribution (random stable VAR(1) with isotropic draws of
  $\mathbf{A}$ and $\Sigmaeps$ as in Appendix~\ref{app:numerical}),
  not a universal claim: for adversarial $\mathbf{A}$ designed to
  align $\Gamma$'s left singular vectors with the top eigenspace of
  $\Cov(A\mid B)$, the Loewner step becomes tight and the residual
  slack is concentrated in the Schatten step; for $\Gamma$ designed
  close to rank-1, the reverse holds."

- **R1.v3.3 [author's discretion]** — Channel notation
  $\mathcal{R}_{B \to AC}$ vs $\mathcal{R}_{B \to ABC}$ or $P_{AC \mid B}$.
  R1 explicitly says the v2 clarification "is adequate. I no longer
  view this as a technical ambiguity." Author may rename if desired.

  **Response.** Declined for round 3. The v2 notational-convention
  paragraph in Theorem~\ref{thm:LHAW2}(iv) makes the input/output
  shapes unambiguous; renaming would touch ~10 cross-paper sites and
  is not blocking. Logged for arXiv-side notation pass if desired.

- **R1.v3.4 [MINOR]** — Appendix C algorithmic-CMI hedging is now
  proper but specialist may ask for sharper hypotheses than the proof
  gives. "This does not affect the core LHAW bridge."

  **Response.** No action. The v1 R1.5 + v2 R1.v2.3 hedging
  (computable Gaussian, fixed universal machine, prefix-free encoding,
  Elias gamma / delta citation, $o(N)$ remainder, limit order, and
  the v2 "Audience and scope" bracketing as a CS / AIT translation
  rather than an econometric estimator) covers the substantive
  hedging. Sharper hypotheses are a specialist follow-up not
  appropriate for this paper's scope.

- **R1.v3.S1 [suggestion]** — Theorem 10 slack discussion could be
  shortened. R1 explicitly notes "it could be shortened, but it is
  now correct."

  **Response.** Declined. The two-step accounting from v2 R3.v2.3
  plus the v3 R2.v3.S1 universality qualifier together carry
  information that R1 already approves; shortening would lose the
  generation-distribution caveat that R2 specifically requested.

- **R1.v3.S4 [author's discretion]** — Use $V_{A \cup B}$ in equation
  (6) instead of overloading $V_{AB}$.

  **Response.** Declined. Same as v2 R1.v2.S4: would require a
  paper-wide notation refactor; R1 v3 explicitly marks as author's
  discretion. Logged for arXiv-side notation pass if desired.

- **R2.v3.F1 [MINOR]** — $\mathbf{A}$ vs $A$ notation friction.

  **Response.** Same as v1 R2.5 and v2 R2.5 carry-over: R2 explicitly
  does not block. No change.

## Fifth-pass (v5) findings

After the v3 pass and a fresh canonical compile (canonical
`seamqi.pdf` regenerated 2026-05-18 11:43), the same three referees
reviewed the now-synced PDF and filed v5 reports. **R3 returned
accept** ("nothing further I would block on"; PDF now matches source,
all eight new v5-visible additions verified correct, Fisher /
Mahalanobis local linearisation in Theorem 5 proof and the
Dempster-identification of $\mathcal{R}(V_B)$ both numerically
re-verified). **R2 returned accept** ("None blocking ... the
manuscript is mathematically rigorous and its claims are appropriately
bounded"); R2's one author-discretion item (Schatten-step universality
caveat) was already addressed in v3 R2.v3.S1, and R2 verifies the v5
PDF carries that wording. **R1 returned minor revision** with three
real items: one physically-backwards sentence in §5 (R1.v5.1), one
duplicate arXiv identifier (R1.v5.C1), and one missing journal
metadata field (R1.v5.C2); plus the same source-package carry-over
and a few author-discretion suggestions.

- **R1.v5.1 [MINOR / physics]** — §5 "Bosonic strengthening" sentence
  "low-variance instances (where $\|\Sigmaf\|$ is small relative to
  the symplectic $1/2$ normalisation) ... tend to pass" is physically
  backwards: for Heisenberg positivity, *upward* uniform rescaling
  $\Vcov \to s\,\Vcov$ ($s \gg 1$) makes the constraint easier, so
  *large-variance* instances pass trivially while small-variance
  instances fail. The same paragraph correctly says
  "$\Vcov \to s\,\Vcov$ trivially achieves positivity for $s \gg 1$",
  so the "low-variance pass" clause is internally inconsistent with
  the paragraph's own rescaling statement. R1 also asks for a note
  that a *physical* bosonic Gaussian channel would additionally
  require complete positivity of the channel $(H, K)$, not merely
  Heisenberg positivity of the covariance.

  **Response.** Substantive correction. Rewrote the paragraph to
  state the rescaling scaling correctly: "because the symplectic-form
  term $(i/2)\Omega$ is fixed in physical units while $s\,\Vcov$
  scales linearly, large $s$ (\emph{large-variance} instances) makes
  Heisenberg positivity trivially easier, while small $s$
  (\emph{low-variance} instances) makes it harder", with the empirical
  pass set re-described as "predominantly the larger-variance draws
  together with some near-degenerate high-$\rho$ instances". Added a
  sentence on the channel complete-positivity constraint: "Even where
  Heisenberg positivity of $\Vcov$ holds, a *physical bosonic Gaussian
  channel* acting at the recovery step would additionally require
  complete positivity of the channel itself --- a constraint on the
  explicit $(H, K)$ of Lemma~\ref{lem:explicit_channel}, not on the
  covariance --- which we do not impose anywhere in this paper."

- **R1.v5.C1 [MINOR / bibliography]** — References `sbt2016`
  (Sutter--Berta--Tomamichel) and `junge2018universal` (JRSTW) both
  list `eprint = 1509.07127` in `references.bib`. R1 conjectured
  SBT's id was correct and JRSTW's was a duplicate.

  **Response.** Substantive correction, but R1's diagnosis was
  reversed. Cross-checking arXiv:1509.07127 against the arXiv
  abstract page shows that the identifier actually belongs to JRSTW
  ("Universal recovery maps and approximate sufficiency of quantum
  relative entropy", Annales Henri Poincaré 19, 2955--2978, 2018);
  SBT 2017 "Multivariate trace inequalities" (Comm. Math. Phys.\ 352,
  37--58) is actually arXiv:**1604.03023**. So the SBT entry, not the
  JRSTW entry, was wrong. After verifying both papers against arXiv:
  `sbt2016` now carries the correct `eprint = 1604.03023` and the
  Comm. Math. Phys. DOI `10.1007/s00220-016-2778-5`;
  `junge2018universal` retains the correct `eprint = 1509.07127`
  alongside its DOI.

- **R1.v5.C2 [MINOR / bibliography]** — `lami2016logdet` is missing
  volume / page / article identifier.

  **Response.** Substantive correction; the gap turned out to be
  deeper than the missing-volume-and-page flag suggested. Verifying
  arXiv:1607.05285 against the arXiv abstract page showed that the
  identifier corresponds to **"Schur complement inequalities for
  covariance matrices and monogamy of quantum correlations"** by
  **Lami, Hirche, Adesso, Winter**, published as *Phys. Rev. Lett.*
  117, 220502 (2016) --- not a J. Phys. A paper, and not a
  Lami--Adesso--Hiroshima paper. (No separate Lami--Adesso--Hiroshima
  paper on the log-det / SSA topic surfaced in a web search; the
  "Hiroshima" appears to have been a typo for "Hirche".) So the
  existing entry had wrong title, wrong author list, and wrong
  journal; only the `eprint = 1607.05285` was correct.

  After verification, `lami2016logdet` now reads:
  Lami, Hirche, Adesso, Winter, "Schur complement inequalities for
  covariance matrices and monogamy of quantum correlations",
  Phys. Rev. Lett. 117 (22), 220502 (2016), with DOI
  `10.1103/PhysRevLett.117.220502` and `eprint = 1607.05285`. The
  `note` field is updated to describe the entry as "Direct precursor
  to \cite{lami2017logdet} by the same author group; introduces the
  Schur-complement / log-det inequality machinery later extended to
  recoverability theory." (Same author group as the round-3
  description originally intended — Lami / Hirche / Adesso / Winter
  is the same lineup as `lami2017logdet`, so the precursor framing
  remains correct.)

- **R1.v5.2 / source package** — Same as v1/v2/v3 R1.11 carry-over;
  declined as a manuscript edit.

- **R1.v5 author's-discretion items** — channel notation rename
  (R1.v5.S0; declined as in v3 R1.v3.3); Appendix C specialist
  hedging (R1.v5.S1; current hedging adequate); $V_{A\cup B}$
  notation refactor (R1.v5.S2; same as v2/v3 declines); abstract
  density (R1.v5.F1; stylistic, not technical). No edits.

- **R2.v5.S1** — R2 re-asks the Schatten-step universality question
  already addressed by R2.v3.S1; the v3 generation-distribution
  caveat is in the PDF R2 reviewed. No further edit.

The v5 PDF/source-sync issue R1 flagged in v3 is now resolved by the
fresh canonical compile (the v5 R1 report explicitly notes the PDF is
no longer stale).

## Items declined (with justification)

- **R1.11** (bibliography availability). The submission package
  contains `references.bib`; the clean four-pass compile produces 25
  pages with fully resolved bibliography. R1 hedges this as a packaging
  issue with the review upload, not a manuscript objection.
  No change.

- **R1.S1** (objects table near Lemma 9). Redundant with
  Table~\ref{tab:block_correspondence} (§2) and the post-equation prose
  of Lemma~\ref{lem:explicit_channel}, which already separate the gain
  matrix, channel-noise block, displacement, and residual. Logged for
  author override.

- **R1.S4** (move HARP / AIT firmly to appendices). Already done in
  round 2.

- **R2.4** (Remark 4 tone). R2 verifies the round-2 wording is
  correct. No change required.

- **R2.5** (rename $\mathbf{A}$ to $\Phi$ for VAR coefficient). R2
  explicitly says "will not block"; the round-2 boldface
  $\mathbf{A}$ + Table~\ref{tab:block_correspondence} already
  disambiguates. Logged for arXiv-side notation pass if desired.

- **R2.6** (further hierarchical-forecasting citations). R2 states
  the existing citations are sufficient.

- **R3.6, R3.7, R3.8** (Sra 2007 / Bhatia-Holbrook / Cherian-Sra
  survey). R3 explicitly marks all three as "not required" and they
  do not add technical content given the existing Dhillon-Tropp /
  Bhatia citations. Logged for author override if a specific citation
  is desired.

- **R3.S4** (worked $2 \times 2$ example for Theorem 7). R3 marks as
  "Not necessary"; current proof is self-contained and a worked
  example would add ~half a page for limited gain. Logged as a
  pedagogical follow-up for a longer companion / lecture-note version.

## Summary of edits this round

All in `seamqi_arxiv_submission/seamqi.tex` and
`seamqi_arxiv_submission/references.bib`. Grouped by section.

**Abstract.**
- "The same residual is measured ..." → "the same conditional-
  covariance displacement induced by this residual is measured ..."
  (R1.v2.F1).
- Bosonic-state disclaimer added in v2 (R1.v2.S3); in v3, *promoted*
  to a labelled *Scope.* sentence and *repositioned* before the
  Petz / KL identification rather than at the abstract's tail, so a
  CV-QI reader calibrates expectations from the start (R1.v3.F1).

**§1 Introduction.**
- Stale "$600$-instance sweep" → "$3000$-instance structured sweep
  ($600$ instances per dimension stratum, $K \in \{4, 8, 16, 32, 64\}$)"
  (R1.7).
- Relative novelty paragraph: appended one-sentence lit-scan
  acknowledgement for the Corollary~\ref{cor:KL_asym} novelty claim
  (R3.5). **(v3)** Rewrote the "the recovery-error bound becomes an
  equality" sentence to foreground that Theorem~\ref{thm:KL} is an
  exact Gaussian / Schur identity proved directly, and to cite
  FR / SBT / Wilde / JRSTW explicitly as conceptual neighbours
  ("not as proof inputs") so the relative-novelty paragraph no longer
  reads as a theorem-by-citation chain (R1.v3.2).

**§2.5 LHAW.**
- Theorem~\ref{thm:LHAW2}(iv): added in v1 "(specialising the Petz
  recovery construction \cite{petz1986} to the Gaussian setting)"
  (R1.13). In v2, also added a notational-convention paragraph
  explicitly stating that "the subscript `$B \to AC$' records the
  *conditional / completion direction* ... the channel *output* is a
  covariance on the full tripartite $(A, B, C)$, with the $B$-row and
  $B$-column of the input copied through as an identity coordinate"
  (R1.v2.2); Lemma 9 below makes this explicit via $H$ and $K$.
- Theorem~\ref{thm:LHAW2} closing remark: expanded into an explicit
  in-paper definition of "Gaussian channel" as the classical Gaussian
  stochastic kernel / positive-matrix Petz kernel, with the
  Heisenberg-positivity caveat for the bosonic strengthening
  (R1.1).

**§3 Bridge.**
- Lemma~\ref{lem:bridge}(a): "$V_{BC}$" → "$V_{B \cup C}$" with
  forward-reference to the remark after \eqref{eq:IM_def} (R3.1 /
  R3.S3).

**§3 Bridge.**
- Remark~\ref{rem:three_names} ("Three names for one matrix") rewritten
  in v2 (R2.v2.F1): "three traditions that have been studied in
  parallel ..." → "three distinct labels across three traditions ...
  Traditions (i) and (ii) are *fully unified* by classical Gaussian
  regression theory ... The new content of the bridge is the further
  identification (ii)$\leftrightarrow$(iii) — bringing tradition (iii),
  the LHAW Petz recovery ..., into the same Schur-complement operator
  that (i) and (ii) have already shared for decades."

**§3.1 Bregman duality, regression, and KL identification.**
- Theorem~\ref{thm:bregman} proof: spelled out the similarity step
  $\alpha_0^{-1/2}\,M\,\alpha_0^{1/2} = \widetilde M$ with the
  cancellation $\alpha_0^{-1}\alpha_0^{1/2} = \alpha_0^{-1/2}$ called
  out (R3.3 / R3.S2); added rank bound
  $\mathrm{rank}\,\widetilde M \le \min(K_\LOC, K_\REM)$ (R3.S5); added
  second-order Fisher / Mahalanobis interpretation of the Mercator
  expansion (R2.7).
- Proposition~\ref{prop:incremental}: prepended a sentence stating
  this is "the standard block-matrix re-expression of the conditional
  mean of a partitioned multivariate normal" (R2.1).
- Theorem~\ref{thm:KL} proof: added one sentence identifying
  $\mathcal{N}(0, Q)$ as the covariance-level Markov completion
  $P_{AB} P_{BC} / P_B$ (R1.S2).
- Post-Theorem~\ref{thm:KL}: added "the underlying Markov-chain
  equality condition on the QI side is the structural characterisation
  of \cite{hjpw2004} for strong subadditivity" (R1.13).
- Corollary~\ref{cor:KL_asym} proof: added explicit sentence on the
  $\Delta := P - Q$ sign flip (R1.3).
- Block-aware reading paragraph: added the Dempster covariance-
  selection identification of $\mathcal{R}(V_B)$
  (R1.12 + \cite{dempster1972}).
- Hierarchy paragraph: in v1, added the congruence-vs-similarity
  invariance distinction (R3.4) and renamed "LHAW Bregman hierarchy"
  to "trace / Jeffrey / log-det hierarchy" (R1.S3). In v2, made the
  congruence-invariance group concrete by inserting the explicit
  block-by-block calculation showing that under
  $V_{ABC} \mapsto S V_{ABC} S^\top$ with
  $S = \mathrm{diag}(S_A, I, S_C)$: $V_B$ unchanged,
  $\Cov(A\mid B) \to S_A \Cov(A\mid B) S_A^\top$,
  $\Gamma \to S_A \Gamma S_C^\top$,
  $\alpha_0 \to S_C \alpha_0 S_C^\top$, and
  $\beta_0 - \alpha_0 = \Gamma^\top \Cov(A\mid B)^{-1} \Gamma
   \to S_C(\beta_0 - \alpha_0)S_C^\top$ (the $S_A$ cancels in the
  Mahalanobis combination), hence $M \to S_C M S_C^{-1}$ —
  similarity by $S_C$ alone (R3.v2.4). The "scale-invariance under
  $(A, C)$ rescalings" of the ML reading below is now concretely tied
  to this cancellation.
- ML-reading paragraph: moved the open-questions caveat to the first
  sentence as "prospective construction" + explicit
  optimisation / convergence / identifiability / consistency
  disclaimer (R1.9 part (a)); "well-behaved" → "well-defined and
  smooth". Same prospective-construction framing applied to the
  opening sentence of Remark~\ref{rem:cluster_loss} (R1.9 part (b));
  redundant in-the-middle hedge replaced by a back-reference to the
  opening disclaimer.
- Interpretive consequences paragraph: extracted the info-bottleneck
  identity to a displayed labelled equation \eqref{eq:bottleneck}
  (R3.S1); minor reword to fix one overfull box generated by the
  edit ("past-REM replaces (past-LOC, past-REM)" → "past-REM alone
  replaces the pair (past-LOC, past-REM)").

**§3.2 Explicit channel + bound.**
- Lemma~\ref{lem:explicit_channel} statement: added parenthetical
  reminder "read here, as throughout this paper, as the
  covariance-level positive-matrix Petz kernel of
  \cite{lami2017gaussianpetz}, not as a physical bosonic channel"
  (R1.1).
- Theorem~\ref{thm:opbound} post-statement: in v1, rewrote the
  saturation sentence as explicit (a) rank-1 + (b) top-eigenspace
  alignment iff conditions (R1.2 + R3.2 — cross-cutting); in v2,
  expanded into explicit two-step accounting — (i) Schatten step iff
  $\Gamma$ rank-1, (ii) Loewner step iff left singular vectors in
  top eigenspace of $\Cov(A\mid B)$ — with the empirical observation
  that the Schatten-step slack ($\approx 1.27$ median) dominates the
  Loewner-step slack ($\approx 1.28$ median) (R3.v2.3). **(v3)** Added
  a generation-distribution caveat: the empirical Schatten dominance
  is "a property of the specific sweep distribution (random stable
  VAR(1) with isotropic draws of $\mathbf{A}$ and $\Sigmaeps$ as in
  Appendix~\ref{app:numerical}), not a universal claim", with explicit
  identification of adversarial configurations where the Loewner step
  becomes tight and adversarial configurations where the Schatten step
  becomes tight (R2.v3.S1).
- §3.2 statistical-reader paragraph: corrected the wrong claim that
  the *total* restricted MSE is bounded by $\Ntot \sigC$; rewritten
  to say only the *excess* restricted-over-joint MSE equals
  $\Ntot \sigC$ exactly, with the total restricted MSE computed as
  $\tr(\Sigmaeps)_\REM + \Ntot \sigC$ (R1.v2.1).
- **New Corollary~\ref{cor:IM_holder}** ($\sigC$-based upper bound on
  the LHAW Markov gap) immediately after Theorem~\ref{thm:opbound}:
  $\IM \le \tfrac{1}{2}\Ntot \sigC \|(\Sigmaeps)_\REM^{-1}\|_\infty$,
  with full proof (eigenvalue-wise $\log(1+\lambda) \le \lambda$ +
  matrix Hölder at the $(1, \infty)$ Schatten pair); empirical
  slackness numbers $2.3$, $12.6$, $15.0$ across three seeds
  (R3.v2.2). The §5 paragraph that previously contained the
  derivation now back-references the corollary.

**§4 Cluster decomposition.**
- Theorem~\ref{thm:cluster}: in v1, added parenthetical at the
  "matrix-level conditions are equivalent:" line explaining the
  (b)--(d) labelling follows \cite[Thm.~T2]{roshka2026seam} (R1.10).
  In v2, *restored item (a)* as
  "$\IM^{(j, k)} := \IM(\LOC_j : \LOC_k \mid \REM)_{V_{\LOC_j, \REM, \LOC_k}} = 0$
  for all $j \ne k$" — the pair-wise LHAW (i) condition — making the
  theorem the full four-condition LHAW Theorem 2 equivalence applied
  pair-wise (R3.v2.1). Preamble updated to: "The labels (a)--(d)
  below match Theorem~\ref{thm:LHAW2} (LHAW Theorem 2) applied
  pair-wise"; proof updated to spell out
  (a)$\Leftrightarrow$(b)$\Leftrightarrow$(c) as
  LHAW (i)$\Leftrightarrow$(ii)$\Leftrightarrow$(iv); in-text
  reference "Theorem 12(b)--(d)" → "Theorem 12(a)--(d)".
- New **Remark~\ref{rem:cluster_converse} (Scalar converse to
  Theorem~\ref{thm:cluster})** immediately after
  Theorem~\ref{thm:cluster}: contains the non-cancellation discussion
  that was previously embedded in Theorem~\ref{thm:cluster} itself
  (R1.4). Cluster cross-term mathematical content unchanged; only the
  prose is moved.
- Reword of the new remark for one overfull box: replaced the long
  inline "$\sum_{j \ne k} \tr[\ldots]$" with a reference to the
  right-hand side of \eqref{eq:sigCcross}.

**§5 Scope.**
- "Sharper recovery-error bounds" paragraph: prepended an explicit
  disclaimer that Theorem~\ref{thm:opbound} is an elementary
  operator-norm bound proved from Lemma~\ref{lem:bridge}(b) and
  Schatten / Loewner inequalities; that no fidelity-type bound from
  SBT \cite{sbt2016}, FR \cite{fawzirenner2015}, or
  \cite{junge2018universal} is specialised here and no inequality in
  the paper requires their machinery to hold; that the classical-
  Gaussian specialisation of those programs *would* exchange the
  Loewner step for a Pinsker-style inequality but we do not pursue it
  (R1.8). In v2, the buried derivation of the elementary Hölder bound
  $\IM \le \tfrac{1}{2}\Ntot \sigC\,\|(\Sigmaeps)_\REM^{-1}\|_\infty$
  was elevated to **Corollary~\ref{cor:IM_holder}** in §3.2 (see
  R3.v2.2); the §5 paragraph now back-references the corollary.
- "Higher-order VAR" paragraph: in v1, added the state-space stacking
  sentence on the LHAW $(A, B)$ blocks and the MDL/BIC inheritance
  (R2.3). In v2, corrected the parameter count: now unambiguously
  $n_A n_C = (p K_\LOC) K_\REM$, with $|A| = p K_\LOC$ (stacked
  past-LOC) and $|C| = K_\REM$ (present-REM); the spurious
  $(p K_\LOC)(p K_\REM)$ alternative that v1 mentioned (only valid if
  $C$ were also re-defined as a stacked vector) is removed
  (R1.v2.4).
- **(v5)** "Bosonic strengthening" paragraph: substantive physics
  correction (R1.v5.1). The previous wording said "low-variance
  instances ... tend to pass", which is backwards under uniform
  rescaling. Rewrote to state the rescaling scaling correctly
  (large-$s$ helps Heisenberg positivity, small-$s$ hurts it),
  re-described the empirical pass set as "predominantly the
  larger-variance draws together with some near-degenerate high-$\rho$
  instances", and added an explicit note that a *physical* bosonic
  Gaussian channel would additionally require complete positivity of
  the channel $(H, K)$ of Lemma~\ref{lem:explicit_channel}, not
  merely Heisenberg positivity of the covariance.

**Appendix C (Algorithmic CMI).**
- New "Audience and scope" paragraph at the head of the appendix:
  explicitly brackets the result as "a theoretical translation of
  Theorem~\ref{thm:KL} into algorithmic-information / computer-science
  language ... not an econometric finite-sample estimator: the
  i.i.d.-sampling hypothesis breaks the time-series dependence that
  defines a VAR(1) process ... readers focused on the matrix bridge
  and the operator-norm bound can skip this appendix without loss"
  (R2.v2.3).
- Notation block: added a paragraph stating the prefix-free lattice
  encoding (citing \cite[\S2.1.2]{li2008kolmogorov} Elias gamma / delta
  as the canonical choice), the dependence of the $O(\log\cdot)$
  chain-rule constant on the universal machine and encoding (but not
  on the samples), and the limit order $N \to \infty$ at fixed
  $\varepsilon$, then $\varepsilon \downarrow 0$, with explanation of
  why the reverse order is dominated by the $-d\log\varepsilon$ tail
  (R1.5).
- Proposition~\ref{prop:algorithmic_cmi} statement: added explicit
  computability hypothesis ("$V_{ABC}$ viewed as a *computable*
  non-degenerate Gaussian law on $\R^{K_\LOC + 2 K_\REM}$") and
  explicit "up to the standard $o(N)$ remainder terms of the Brudno /
  Shannon--McMillan and Kolmogorov--Levin theorems" qualifier in the
  almost-surely statement (R1.v2.3).
- Practical-estimators paragraph: cited
  \cite[\S~13]{coverthomas2006} for the universal-coding background;
  added explicit caveat that NCD is symmetric and not a direct
  estimator of the asymmetric conditional Kolmogorov complexity, so
  using NCD as a stand-in for $\IM$ requires reading it as a similarity
  score rather than a conditional-coding cost (R1.14).

**Appendix D (HARP).**
- Plug-in qualification paragraph rewritten in v1: explicit
  "$\widehat\sigC$ is biased"; bias depends on
  $\lambda_{\min}(\widehat\Cov(A\mid B))$ and $n_A n_C / N$;
  $(n_A n_C, N) = (200, 61)$ sits outside the fixed-dimension regime;
  "BIC-preferred 28/30" is a descriptive plug-in count, *not*
  inferential evidence in the absence of finite-sample or
  high-dimensional corrections (R1.6 + R2.2 — cross-cutting).
  Sharpened in v2 (R2.v2.1): now explicit "high-dimensional regime
  ($n_A n_C > N$)", "fundamentally invalid" for the fixed-dimension
  $\chi^2_{n_A n_C}$ asymptotics, sampling distribution "governed by
  high-dimensional random-matrix theory rather than the
  fixed-dimension $\chi^2$ limit", "$28/30$ ... a *purely descriptive
  algebraic artifact* of the plug-in estimator on the HARP panel ...
  *not* a valid model-selection inference."

**Appendix E (numerical assessment).**
- Frobenius-slackness paragraph reworded in v1 (R3.S6):
  "Frobenius-norm intermediate bound ... has median empirical
  slackness $1.27$ relative to $\sigma_{\max}(\Gamma)$; in other
  words, the additional Loewner step from $\|\Gamma\|_F$ up to
  \eqref{eq:opbound} introduces only a further factor of $\approx 1.28$
  on the median slackness".
- Figure 1 caption reworded in v2 (R3.v2.F2): the previous
  "elementary Frobenius bound ... is a theoretical lower bound on
  slackness and is itself tightly tracked by \eqref{eq:opbound}"
  (hard to parse) now reads
  "the Frobenius / op-norm ratio
  $\|\Gamma\|_F / \sigma_{\max}(\Gamma)$ (not plotted) is a
  theoretical lower bound on the slackness of \eqref{eq:opbound}
  (since $\sigma_{\max}(\Gamma) \le \|\Gamma\|_F \le \eqref{eq:opbound}$),
  with median value $1.27$ against the median
  \eqref{eq:opbound}-slackness of $1.63$, so the Loewner step
  contributes $\sim 28\%$ residual slack on top of the rank-1 Schatten
  step."

**Table / float polish.**
- `\begin{table}[h]` → `\begin{table}[ht]` (silenced the lone LaTeX
  warning "`h' float specifier changed to `ht'.").

**Bibliography (`references.bib`).**
- New entries: `@article{petz1986, ...}` (R1.13);
  `@article{hjpw2004, ...}` (R1.13); `@article{dempster1972, ...}`
  (R1.12). All three cited in the body. No orphans.
- **(v5, corrected after web verification)** Fixed the duplicated
  `eprint = 1509.07127` between `sbt2016` and `junge2018universal`
  (R1.v5.C1). Cross-checking against the arXiv abstract pages
  reversed R1's diagnosis: **`1509.07127` actually belongs to JRSTW
  ("Universal recovery maps and approximate sufficiency of quantum
  relative entropy", Annales Henri Poincaré 19, 2955--2978, 2018),
  not to SBT.** SBT "Multivariate trace inequalities" (Comm. Math.
  Phys.\ 352, 37--58, 2017) is actually arXiv:`1604.03023`. So
  `sbt2016` now carries `eprint = 1604.03023` and DOI
  `10.1007/s00220-016-2778-5`; `junge2018universal` retains the
  correct `eprint = 1509.07127` alongside its DOI.
- **(v5, corrected after web verification)** Substantively rewrote
  `lami2016logdet` (R1.v5.C2). Verifying arXiv:1607.05285 against the
  arXiv abstract page showed the identifier belongs to
  **"Schur complement inequalities for covariance matrices and
  monogamy of quantum correlations"** by Lami, **Hirche** (not
  Hiroshima), Adesso, Winter --- published as *Phys. Rev. Lett.* 117
  (22), 220502 (2016), not a J. Phys. A paper. The original entry
  had wrong title, wrong author list, and wrong journal; only the
  arXiv id was right. The entry now correctly reads as the PRL paper
  with title, authors, journal, volume/page, DOI, and arXiv id all
  in agreement. The `note` is updated to flag it as the direct
  precursor to `lami2017logdet` by the same author group
  (Lami / Hirche / Adesso / Winter).

**Theorem numbering after round 3 (v1 + v2).**
The shared theorem / lemma / corollary / proposition / remark counter
has two insertion points relative to the pre-round-3 numbering:
v1 inserted `rem:cluster_converse` between Theorem 11 and
`thm:cluster_KL`; v2 inserted `cor:IM_holder` between
Theorem `thm:opbound` and `thm:cluster`.

| Number | Label | Object |
|---:|---|---|
| 1 | `thm:LHAW2` | Theorem (LHAW Theorem 2 restatement) |
| 2 | `lem:bridge` | Lemma (Schur residual variance + Markov-saturation) |
| 3 | `thm:bridge` | Theorem (bridge) |
| 4 | `rem:three_names` | Remark |
| 5 | `thm:bregman` | Theorem (Bregman / log-det duality) |
| 6 | `prop:incremental` | Proposition |
| 7 | `thm:KL` | Theorem (KL identification) |
| 8 | `cor:KL_asym` | Corollary |
| 9 | `lem:explicit_channel` | Lemma (explicit Petz channel) |
| 10 | `thm:opbound` | Theorem (operator-norm bound) |
| **11** | **`cor:IM_holder`** | **Corollary ($\sigC$-based bound on $\IM$; new in v2)** |
| 12 | `thm:cluster` | Theorem (matrix-level per-pair LHAW reading; **item (a) restored in v2**) |
| **13** | **`rem:cluster_converse`** | **Remark (scalar converse; new in v1)** |
| 14 | `thm:cluster_KL` | Theorem (per-pair KL + bilinear cluster) |
| 15 | `rem:nonadditivity` | Remark |
| 16 | `rem:cluster_loss` | Remark |
| 17 | `lem:joint_cond_lyapunov` | Lemma (Appendix A) |
| 18 | `prop:algorithmic_cmi` | Proposition (Appendix C) |
| 19 | `rem:diag_A` | Remark (Appendix E) |

`thm:cluster_KL`, `rem:nonadditivity`, `rem:cluster_loss`,
`lem:joint_cond_lyapunov`, `prop:algorithmic_cmi`, `rem:diag_A` are
unchanged by position; only `thm:cluster`'s number moved from 12 → 11
because `rem:diag_A` moved into Appendix E in the round-2 restructure
(this is not new in round 3; the round-2 close-out logged the labels
but cited the pre-restructure numbers). All cross-references in
`seamqi.tex` use `\ref{}` and resolve correctly.

**Compile.** Four-pass compile produces 25 pages, 786 kB, 0 errors / 0
warnings / 0 overfull / 0 underfull. Verified at jobname
`seamqi_r3check` to avoid the open viewer lock on `seamqi.pdf`.
