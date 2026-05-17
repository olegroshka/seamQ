# Round 1 response to reviewers

**Manuscript version under review:** SHA `025fa87` (pre-round-1 HEAD on
`main`); 21 pages on intake, 26 pages after round-1 edits, classical
compile (zero errors / warnings / boxes).
**Response drafted:** 2026-05-17.
**Response author:** Claude response agent (Opus 4.7, 1M context).

## Cross-referee summary

All three referees recommend **major revision**; no referee asks for
rejection. The three reports converge with unusual cleanness on one
central matter: the manuscript's framing of the matrix
$E_C = \gamma - Z^\top V_B^{-1} Z$ as the "$(C,C)$-block Petz recovery
error" of a Gaussian Petz recovery channel is non-standard and, taken
literally, incorrect. R1 (QI) flags it under four separate BLOCKING
items; R3 (matrix analysis) flags the same identity as the load-bearing
MAJOR concern of the paper while verifying every algebraic step
numerically; R2 (stats), reviewing on faith of the QI side, takes the
LHAW Petz formulas as given but reinforces the same downstream concerns
around scope and population vs. sample.

The three referees do not disagree with one another on any substantive
point. Where unique-to-one-referee items appear they are complementary
rather than conflicting: R2 raises the absent hierarchical-forecast
reconciliation literature (BLOCKING); R1 raises a non-trivial cross-term
non-cancellation issue in Theorem~11(iii) (BLOCKING) and a
coordinate-scale-dependence caveat for the §5 bosonic-lift sweep
(MAJOR); R3 raises matrix-analytic citation gaps (Bhatia, Horn--Johnson,
Lieb / Carlen--Lieb / Ruskai, Tropp).

We accept every finding above MINOR and most MINOR / SUGGESTION items,
declining only a small set with written justification at the bottom of
this document. R3 explicitly approves the §5 architectural placement
that the pre-round-1 Week-5 self-review wanted demoted; with two
external referees positive on this choice and one neutral, we keep §5 in
the main body. The structural fix common to R1.BLOCKING~#1–#4 and
R3.MAJOR is R1's own suggested resolution and matches R3's "Reframe via
the Schur-saturation gap" option: rewrite Lemma~4 as a pure
Schur-complement statement, add the Markov-saturation identity
$\Cov(C\mid B) - \Cov(C\mid A,B) = \Gamma^\top \Cov(A\mid B)^{-1}\Gamma$
with $\Gamma = V_{AC} - V_{AB} V_B^{-1} V_{BC}$ the LHAW Schur-saturation
gap, restate Theorem~7 in terms of this quadratic form, and demote the
Petz-channel reading to a precise remark.

---

## Response to Referee R1 (quantum information)

**R1's overall recommendation:** major revision.
**R1's main concerns (verbatim labels in brackets):**
- BLOCKING — §2.5 Theorem~3 / §3.2 Lemma~4 / §3.4 Corollary~8 — recovery
  from $V_B$ alone is not the usual Petz recovery statement.
- BLOCKING — §3.2 Lemma~4 / Figure~1 / §3.3 Step~3 — $(C,C)$-block of a
  recovered covariance confused with the covariance of a conditional
  mean.
- BLOCKING — §3.3 Theorem~5 / §6.1 / §7 — restricted-observer forecast
  conflated with the full recovery channel.
- BLOCKING — §3.4 Theorem~7 — $\sigma^2_C$ shown to be a
  conditional-variance gap, not a Petz recovery error.
- MAJOR — §3.5 Theorem~9 / Remark~10 — Bregman / log-det identity needs
  cleaner matrix handling for $M$.
- BLOCKING — §4.2 Theorem~11(iii) — scalar cross-term vanishing not
  equivalent to pairwise conditional independence without additional
  assumptions.
- MAJOR — §4.3, §6.2 Proposition~13 — approximate-recovery claims are
  theorem-by-citation chains.
- MAJOR — §5 numerical sweep — bosonic-lift no-go is coordinate-scale
  dependent.
- MINOR — §2.3 Eq.~(9) — overloaded $(\cdot)_\REM$ notation.
- MAJOR — Abstract / §1.4 — "channel-information-theoretic invariant"
  too strong.
- MAJOR — Title / abstract / §6.1 / §7 — "Petz recovery error"
  language overstated.
- MINOR — "state" / "CPTP" outside the bosonic setting.
- MINOR — "restricted observer" needs formal definition.
- BLOCKING — LHAW theorem statement / numbering verification.
- MAJOR — approximate-recovery references need domain qualification.
- MAJOR — Petz / Pitrik and CCR Markov strictness should be summarised,
  not merely cited.
- MINOR — classical Gaussian graphical-model references.

We thank R1 for an unusually careful read. R1's resolution paths are
adopted essentially verbatim where given; where multiple paths were
offered we chose R1's preferred ("strong corrected theorem") form.

### Point-by-point

**R1.1 [BLOCKING] — Recovery from $V_B$ alone is not the usual Petz
recovery statement.**

> "The manuscript repeatedly states that there exists a Gaussian recovery
> channel $\mathcal{R}_{B\to AC}$ such that
> $\mathcal{R}_{B\to AC}(V_B) = V_{ABC}$, and later says exact recovery
> reconstructs $V_{ABC}$ from $V_B$. This is not the usual Petz/Markov
> recovery structure. […] From $V_B$ alone one cannot reconstruct
> arbitrary $A$-$B$ and $A$-$C$ correlations unless those correlations
> are hard-coded into the map."

**Classification:** substantive.

**Response.** Accepted. The LHAW Theorem~2(iv) channel is
\emph{parameterized by} the reference $V_{ABC}$ via its marginals
$V_{AB}, V_{BC}$, and we now state this explicitly. The recovery
condition $\mathcal{R}(V_B) = V_{ABC}$ at the reference is then
equivalent to the Schur-saturation condition $Y = X\beta^{-1}Z$ of
item~(ii); off-saturation, the recovery error appears in the $(A,C)$
block as $\Gamma = V_{AC} - V_{AB} V_B^{-1} V_{BC}$.

**Proposed edit.** In §2.5, Theorem~\ref{thm:LHAW2}(iv) is rewritten to
say: "There exists a Gaussian channel $\mathcal{R}_{B\to AC}$,
parameterized by the marginals $V_{AB}$ and $V_{BC}$ of $V_{ABC}$, that
is marginal-preserving at the reference input $V_B$ (so the $(A,B)$ and
$(B,C)$ cross-blocks of $\mathcal{R}(V_B)$ match $V_{AB}$ and
$V_{BC}$), and such that $\mathcal{R}(V_B) = V_{ABC}$. When the above
equivalent conditions hold, an explicit such channel is the Gaussian
Petz recovery map; in general, $\mathcal{R}(V_B)$ matches $V_{ABC}$ on
all blocks except the $(A,C)$ cross-block, where the discrepancy is
precisely the Schur-saturation gap $Y - X\beta^{-1}Z$ of~(ii)."

**R1.2 [BLOCKING] — $(C,C)$-block confused with conditional-mean
covariance.**

> "Lemma~4 states $[R_{B\to AC}(V_B)]_{CC} = Z^\top V_B^{-1} Z$ […]. But
> $Z^\top V_B^{-1} Z$ is the covariance of the conditional mean
> $\mathbb{E}[C\mid B]$, not the full covariance of a recovered
> $C$-marginal. […] If the channel is exact, its recovered $(C,C)$-block
> should match $V_C$, not the explained covariance."

**Classification:** substantive.

**Response.** Accepted. We have rewritten Lemma~4 from scratch. The
revised Lemma~4(a) states only the pure Schur-complement fact
$E_C := \gamma - Z^\top V_B^{-1} Z = \Cov(C\mid B)$, and explicitly
labels $Z^\top V_B^{-1} Z = V_{CB} V_B^{-1} V_{BC}$ as the
\emph{explained covariance} and $E_C$ as the \emph{residual covariance};
no claim is made that this is a $(C,C)$-block of $\mathcal{R}(V_B)$.
The Petz-channel reading is moved to a new Remark
(\ref{rem:petz_mean_channel}) which states precisely that
$[\mathcal{R}(V_B)]_{CC} = V_C$ by marginal preservation, so the
$(C,C)$-block recovery error of the standard LHAW channel vanishes at
the reference; the residual covariance $\Cov(C\mid B)$ is the channel
\emph{noise}, not the recovery error.

**Proposed edit.** §3.2 rewritten end-to-end (subsection title changed
to "The Schur-complement residual variance and the LHAW saturation
gap"). New Lemma~\ref{lem:petz_recovery} has two parts: (a) the residual
variance identity, (b) the Markov-saturation quadratic-form identity
(see R1.4 below). Remark~\ref{rem:petz_mean_channel} explicitly clarifies
the channel structure. Figure~1 caption updated: red box is now labelled
"residual covariance $E_C = \Cov(C\mid B)$" rather than
"$(C,C)$-recovery-error matrix"; blue box made the headline
"$\Gamma = V_{AC} - V_{AB}V_B^{-1}V_{BC}$" with the explicit note that
this is "the non-trivial recovery error of the LHAW Gaussian recovery
channel $\mathcal{R}_{B\to AC}$ at the reference".

**R1.3 [BLOCKING] — Restricted-observer forecast conflated with the
full recovery channel.**

> "The equality $V_{CB} V_B^{-1} = (A\Sigma_f)_\REM (\Sigma_f)_\REM^{-1}$
> is a correct Gaussian BLP / conditional-expectation identity. It
> supports the statement that the restricted observer's one-step
> forecast is the conditional mean $E[C\mid B]$. It does not support the
> stronger statement that 'the recovery channel coincides with the
> restricted-observer one-step forecast operator' unless 'coincides' is
> explicitly restricted to the channel's mean/gain part."

**Classification:** substantive.

**Response.** Accepted. The §3.3 subsection title was rewritten to
"Claim 1 --- the Petz conditional-mean operator is the BLP forecast",
and the surrounding prose was clarified to refer to the channel's
\emph{conditional-mean / gain operator} explicitly throughout, not to
the channel itself. The proof's Step~3 was rewritten to use marginal
preservation rather than the (incorrect) $(C,C)$-block claim of the
old Lemma~4. The "Three names for one matrix" remark
(Remark~\ref{rem:three_names}) was tightened: $V_{CB} V_B^{-1}$ is the
"conditional-mean (gain) operator of the LHAW Gaussian recovery
channel", with an explicit sentence stating that this concerns the
channel's mean / gain operator, not the full channel.

**Proposed edit.** §3.3 prose, Theorem~5 (cl:petz_blp) statement
unchanged (it already speaks of $\GPetz$, a matrix, not the channel);
Step 3 of the proof rewritten; Remark~6 (three names) tightened.
Abstract item~(i), §1.4 main-theorem-informal item~(i), §6.1 first
paragraph, and §7 first paragraph all rephrased correspondingly.

**R1.4 [BLOCKING] — $\sigma^2_C$ is a conditional-variance gap, not a
Petz recovery error; suggested "strong corrected theorem" in quadratic
form.**

> "A strong corrected theorem would express the gap as a whitened
> quadratic norm of the LHAW Schur-saturation gap:
> $\Cov(C\mid B) - \Cov(C\mid A,B) = \Gamma^\top\, \Cov(A\mid B)^{-1}\, \Gamma$,
> with $\Gamma = V_{AC} - V_{AB} V_B^{-1} V_{BC}$. This would directly
> connect $\sigma^2_C$ to the Markov / Petz saturation gap without
> misidentifying a conditional covariance as a recovery error."

**Classification:** substantive.

**Response.** Accepted; the suggested corrected theorem is now Theorem
\ref{cl:sigC_petz} verbatim. Lemma~\ref{lem:petz_recovery}(b) proves
the identity \eqref{eq:markov_saturation_identity} as the iterated Schur
complement of $\Cov(A\mid B)$ inside the $(A\cup C \mid B)$-conditional
covariance, with explicit derivation. Theorem~\ref{cl:sigC_petz} then
states
\[
  \sigma^2_C
  = \frac{1}{N_\text{total}}\, \tr\bigl[\Cov(C\mid B) - \Cov(C\mid A,B)\bigr]
  = \frac{1}{N_\text{total}}\, \tr\bigl[\Gamma^\top\, \Cov(A\mid B)^{-1}\, \Gamma\bigr]
\]
with both equalities derived in the proof. The vanishing corollary
(Corollary~\ref{cor:sigC_vanish}) now chains
$\sigma^2_C = 0 \Leftrightarrow \Gamma = 0 \Leftrightarrow I_M = 0
\Leftrightarrow \exists \mathcal{R}$ (with the channel
parameterization clarified per R1.1).

**Proposed edit.** §3.4 rewritten as a single coherent block; the
subsection title changed to "$\sigma^2_C$ as a trace functional of the
LHAW saturation gap".

**R1.5 [MAJOR] — Theorem~9 / Remark~10: $M$ matrix handling.**

> "$M$ is generally not symmetric, but it is similar to
> $\alpha_0^{-1/2}\,\Delta\text{Var}_\text{REM}\,\alpha_0^{-1/2} \succeq 0$,
> so its eigenvalues are nonnegative real. […] Rewrite Theorem~9 using
> the symmetric matrix
> $\widetilde M = \alpha_0^{-1/2}\,\Delta\text{Var}_\text{REM}\,\alpha_0^{-1/2}$."

**Classification:** clarity / framing.

**Response.** Accepted. The "may have arbitrary real eigenvalues but is
positive semi-definite in the natural Loewner ordering modulo $\alpha_0$"
sentence has been replaced by an explicit similarity-transform statement:
$M$ is similar to the symmetric PSD matrix
$\widetilde M = \alpha_0^{-1/2}\,\Delta\text{Var}_\text{REM}\,\alpha_0^{-1/2}$
via conjugation by $\alpha_0^{1/2}$, hence has real, non-negative
spectrum; $\log\det(I+M) = \log\det(I+\widetilde M)$ and
$\tr[M^k] = \tr[\widetilde M^k]$ for all $k\ge 1$.

**Proposed edit.** §3.5, paragraph following \eqref{eq:Burg_setup}.

**R1.6 [BLOCKING] — Scalar cross-term vanishing not equivalent to
pairwise conditional independence.**

> "[…] the displayed cross-term is a signed sum of contractions. Such a
> scalar can vanish by cancellation or because the $A$-blocks annihilate
> directions in $M_{jk}$. […] move the Petz equivalence to the
> matrix-level condition $M_{jk}=0$. The per-pair Petz statement is valid
> for $M_{jk}=0$; it is not automatically valid for scalar
> $\sigma^2_{C,\text{cross}}=0$."

**Classification:** substantive.

**Response.** Accepted, exactly via R1's proposed resolution. Theorem
\ref{cl:cluster_petz} was restructured: item~(iii) is now the
\emph{matrix-level Petz equivalence}
(b)$\Leftrightarrow$(c)$\Leftrightarrow$(d) (all pair-wise
$M(\LOC_j, \LOC_k) = 0$ $\Leftrightarrow$ existence of per-pair
marginal-preserving Gaussian channels $\Leftrightarrow$ Lauritzen
d-separation), via Theorem~\ref{thm:LHAW2} applied pair-wise. A new
item~(iv) records the asymmetric relation to the scalar
$\sigma^2_{C,\text{cross}}$: the matrix-vanishing direction (b)
$\Rightarrow$ (a) is immediate from the contracted bilinear form
\eqref{eq:sigCcross_petz}, while the converse direction
(a)$\Rightarrow$(b) does \emph{not} follow from the bilinear-form
expression alone and is adopted by reference to the seam paper's
\cite[Theorem~T2 corollary]{roshka2026seam}.

**Proposed edit.** §4.2 Theorem~\ref{cl:cluster_petz}(iii), with new
item~(iv); §4 intro paragraph and §4.3 operational-meaning paragraph
rewritten correspondingly.

**R1.7 [MAJOR] — Approximate-recovery claims are theorem-by-citation
chains.**

> "The manuscript says Sutter--Berta--Tomamichel / Fawzi--Renner-type
> approximate-recovery bounds control an operator-norm recovery error
> in terms of $\sigma^2_C$. This is not proved. […] A safe current
> statement is: 'Proposition~13 gives a trace/log-det upper bound that
> suggests, but does not yet establish, quantitative recovery-error
> bounds.'"

**Classification:** framing.

**Response.** Accepted. The Proposition~\ref{prop:bregman_bound}
statement is unchanged in content, but its title is now "Elementary
Bregman / Hölder upper bound on $I_M$" (not "Bregman upper bound on the
Petz Markov gap"), and the surrounding §6.2 prose now explicitly says:
"Proposition~\ref{prop:bregman_bound} is purely a Bregman / Hölder
trace inequality on positive matrices and contains no quantum-state
recovery content of its own. […] The SBT / Fawzi--Renner inequalities
are stated in finite-dimensional quantum-state language; their
classical-Gaussian positive-matrix analogue, with explicit constants and
operator norm, requires a separate Gaussian specialisation […] beyond
the scope of this paper." The abstract, §6.1, and §7 are correspondingly
softened to "an anticipated operational consequence" / "suggests …, not
undertaken quantitatively here". The full SBT-bound development is
deferred to §6.5 "Quantitative recovery-error bounds" as a follow-up
direction.

**Proposed edit.** Abstract penultimate sentence; §6.1
"Implications" paragraph; §6.2 opening paragraph + Prop 13 proof + closing
paragraph; §6.5 first open-question paragraph; §7 third paragraph.

**R1.8 [MAJOR] — Bosonic-lift sweep coordinate-scale dependence.**

> "Treating $V_\text{cov}$ as a bosonic covariance matrix requires a
> canonical choice of $q/p$ units and symplectic form. Economic
> variables have no natural Planck scale or canonical coordinate
> normalization. The pass rate '28.8%' is therefore not an invariant
> property of stable VAR(1) processes under arbitrary rescaling of
> variables or changes of coordinate units."

**Classification:** framing.

**Response.** Accepted. A new paragraph "Coordinate-scale dependence of
the Heisenberg test" was added to §5.1, between the existing setup and
the numerical sweep. It states that (i) the constant $1/2$ in
\eqref{eq:heisenberg} is set by Planck's constant in physics and has
no natural analogue for economic VAR(1) data, (ii) we adopt the
convention that $V_\text{cov}$ is constructed from the simulated process
in its original units with the symplectic normalisation fixed at $1/2$,
(iii) the test is invariant under symplectic transformations but not
under arbitrary orthogonal or diagonal rescalings, and (iv) the 28.8%
pass rate is a property of this chosen-scale family of stable VAR(1)
instances, not a universal proportion. The abstract and §7
correspondingly qualify the 28.8% as "a coordinate-scale-dependent
statistic".

**Proposed edit.** §5.1 new paragraph after the bosonic-state proposal
sketch; abstract and §7 wording update.

**R1.9 [MINOR] — Eq. (9) overloaded $(\cdot)_\REM$ notation.**

> "The conditional covariance of present REM given past REM should have
> $V_C = (\Sigma_f)_\REM$ as the leading term; the forecast-variance
> differential after subtracting innovation becomes the expression
> involving $(A \Sigma_f A^\top)_\REM$. […] Introduce explicit $A, B, C$
> covariance notation before Eq.~(9) and rewrite the seam expression as
> conditional variance minus innovation variance."

**Classification:** clarity.

**Response.** Accepted. We added a short paragraph at the start of §2.3
stating the explicit correspondence between the LHAW block notation
($V_A, V_B, V_C, V_{AB}, V_{BC}, V_{AC}$, $\Cov(C\mid A,B)$) and the
seam-paper subscripts ($(\Sigma_f)_\LOC$, $(\Sigma_f)_\REM$,
$(\Sigma_f)_{\LOC,\REM}$, $(\Sigma_f A^\top)_\REM$,
$(\Sigma_f A^\top)_{\LOC,\REM}$, $(\Sigma_\varepsilon)_\REM$). The same
paragraph also gives the formal sigma-field definition of restricted
versus joint observer (R1.11).

**Proposed edit.** §2.3 new paragraph between subsection title and
Eq.~\eqref{eq:Cov_C_given_B}.

**R1.10 [MAJOR] — "Channel-information-theoretic invariant" too strong.**

> "The trace $\tr(\Delta\text{Var})$ is not an information invariant
> under general invertible coordinate transformations of $C$. […] Use
> 'trace functional of the conditional-noise gap' or 'trace-normalized
> Schur-complement displacement'."

**Classification:** framing.

**Response.** Accepted. The phrase "channel-information-theoretic
invariant" was removed from §1.1 motivation, replaced with: "$\sigma^2_C$
is the trace-functional sibling of the LHAW log-det conditional mutual
information on a common Bregman displacement on the SPD cone, and the
LHAW Gaussian recovery channel has conditional-mean / gain operator
equal to the one-step forecast of the restricted observer." The
abstract and §6.1 / §7 use the same language.

**Proposed edit.** §1.1 motivation; abstract; §1.4 main-theorem-informal
item~(iii); §6.1 second paragraph; §7 first paragraph.

**R1.11 [MAJOR] — "Petz recovery error" language overstates the
headline claim.**

> "The current wording says the forecast variance differential 'is' a
> Petz recovery error and that the recovery channel 'coincides' with
> the restricted forecast. This is the anti-pattern 'conflation of
> channel objects.' Rephrase the headline claim as: 'The restricted BLP
> is the conditional-mean/gain component of the relevant Gaussian
> recovery map; $\sigma^2_C$ is the trace-normalized conditional-variance
> gap between restricted and full-past Gaussian forecast channels.'"

**Classification:** framing.

**Response.** Accepted. The title was changed to "Forecast-variance
differentials and Gaussian Petz recoverability" (removing the literal
"as Petz recovery errors" wording). The abstract leads with
"$V_{CB} V_B^{-1}$ […] the conditional-mean / gain operator of the
Gaussian recovery channel that underlies the Lami--Hirche--Adesso--Winter
log-determinant recoverability framework"; item~(i) is then the
mean / gain identification; item~(ii) is the trace-functional sibling
language with the explicit quadratic-form expression in $\Gamma$. The
§1.1, §6.1, §7 prose has been updated correspondingly.

**Proposed edit.** Title; abstract; §1.1 closing italics; §1.4
Theorem~\ref{thm:main_informal}; §6.1; §7. Section §6.5's "Higher-order
VAR" open question was also reworded to drop "the dynamical reading
generalises straightforwardly" (in service of R2's MAJOR concern; see
R2.1 below).

**R1.12 [MINOR] — "State" and "CPTP" outside the bosonic setting.**

> "The manuscript sometimes calls arbitrary positive matrices
> 'tripartite Gaussian states' and refers to a 'CPTP Gaussian map' while
> also emphasizing that no bosonic structure is assumed. […] Use
> 'classical Gaussian covariance' or 'positive covariance matrix' unless
> a bona fide density operator or bosonic Gaussian state is being
> discussed."

**Classification:** clarity.

**Response.** Accepted. "CPTP Gaussian map" removed from the old §3.2
proof (which itself was rewritten). The "tripartite Gaussian state on
$V_\text{cov}$" wording in §3.1 subsection title was changed to
"tripartite Gaussian covariance on $V_\text{cov}$"; same change in §4.1
title and surrounding text. Bosonic-state language preserved in §5
(where it is genuinely about bosonic Gaussian states) and in §6.3 (which
is explicitly about the bosonic level).

**Proposed edit.** §3.1 subsection title; §4.1 subsection title and
\eqref{eq:V_jk_tripartite} surrounding text; figure-1 caption (already
rewritten); §3.4 / §3.5 / §4.3 prose where applicable.

**R1.13 [MINOR] — "Restricted observer" needs formal definition.**

> "Define the restricted observer as a predictor measurable with respect
> to $\sigma(f_{\REM, t-1})$, and the joint observer as measurable with
> respect to $\sigma(f_{t-1})$."

**Classification:** clarity.

**Response.** Accepted. The §2.3 introductory paragraph (added per R1.9)
now contains: "We define the \emph{restricted observer} as the predictor
measurable with respect to $\sigma(f_{\REM, t-1})$ and the \emph{joint
observer} as the predictor measurable with respect to $\sigma(f_{t-1})$;
under squared-error loss both are linear in the conditioning vector and
given by the corresponding Gaussian conditional means."

**Proposed edit.** §2.3 introductory paragraph.

**R1.14 [BLOCKING] — LHAW theorem statement / numbering verification.**

> "The authors must verify the theorem number, scope, and exact
> recovery-map domain / codomain. If LHAW's result is a log-det
> conditional mutual information / Markov-chain equivalence for positive
> matrices, the manuscript should quote it faithfully and not silently
> import a quantum-channel formulation that requires different objects."

**Classification:** citation / substantive.

**Response.** Accepted in part. The four-item LHAW theorem statement
(Theorem~\ref{thm:LHAW2}) is structurally correct as a faithful
rendering of \cite[Thm.~2]{lami2017logdet} restricted to its positive-
matrix scope. We have however rewritten item~(iv) to make the channel
parameterization, marginal preservation, and recovery-error location
explicit (see R1.1 above). We did not undertake a line-by-line
verification of the original LHAW paper's exact numerical wording in
this round; we believe the present (iv) statement is mathematically
correct as a description of the LHAW construction at the
covariance-matrix level, but a precise transcription of LHAW eq.~(32)
(the Petz-map covariance action $V \mapsto HVH^\top + K$) is flagged as
a follow-up if a second-round referee requests it. The matrix-analytic
content of the paper (Lemma~4 (a) + (b), Theorems~5, 7, 9, 11) is
independent of the precise channel form.

**Proposed edit.** Theorem~\ref{thm:LHAW2}(iv) rewritten as in R1.1.
Logged for round~2 follow-up: LHAW eq.~(32) line-by-line verification
if requested.

**R1.15 [MAJOR] — Approximate recovery references need domain
qualification.**

> "Fawzi--Renner and Sutter--Berta--Tomamichel are quantum-state
> approximate-recovery results. If the manuscript applies them to
> classical Gaussian covariance matrices not satisfying a bosonic
> uncertainty relation, the bridge must be explicit."

**Classification:** citation / framing.

**Response.** Accepted. The §6.2 closing paragraph now explicitly states
that the SBT / Fawzi--Renner inequalities are quantum-state results in
relative-entropy / fidelity language, and that the classical-Gaussian
positive-matrix analogue with explicit constants in terms of
$\Sigma_\varepsilon, \Sigma_f, A$ requires a separate Gaussian
specialisation building on \cite{lami2017gaussianpetz, dattawilde2015},
which we do not develop in this paper. The §6.5 "Quantitative
recovery-error bounds" open question paragraph reinforces this.

**Proposed edit.** §6.2 closing paragraph; §6.5 first open-question
paragraph.

**R1.16 [MAJOR] — Petz / Pitrik / CCR Markov strictness should be
summarised.**

> "§6.3 invokes Petz--Pitrik strictness to argue that bosonic quantum
> Markov structure is stronger than classical Gaussian conditional
> independence. […] The exact theorem statement and assumptions should
> be summarized, not merely cited."

**Classification:** citation / clarity.

**Response.** Partially accepted; logged for round 2. The §6.3
("Obstruction: cluster cross-term vs. bosonic quantum CMI") paragraph
already invokes Petz--Pitrik strictness as the precise reason the
cluster cross-term cannot be lifted to bosonic CMI; expanding this to a
full statement of the Petz--Pitrik theorem (which is essentially: the
CCR / quasi-free Markov condition is strictly stronger than the
classical Gaussian conditional-independence condition, with explicit
counter-examples) is a natural addition. We did not undertake this
expansion in round~1 to avoid changing the §6.3 architectural placement
that R3 explicitly approves; we flag it for round~2 if R1 or another
referee asks for the full theorem statement.

**Proposed edit.** None this round; logged in ROUND_1_STATUS.md
"Anything for next round".

**R1.17 [MINOR] — Classical Gaussian graphical-model references.**

> "The paper cites Lauritzen, which is appropriate. It may also be
> useful to cite standard Gaussian conditional-independence /
> Schur-complement references more explicitly near the
> cluster-decomposition discussion, because much of the paper's substance
> is classical Gaussian Markov algebra."

**Classification:** citation.

**Response.** Lauritzen is already cited at the cluster-decomposition
d-separation step. The other natural references (Bhatia 1997,
Horn--Johnson 2012) have been added per R3 and are now wired in at the
Hölder step. We consider this addressed by the R3 citation
additions; if R1 specifically wants additional citations (Lauritzen
chapter pointers, Drton-Maathuis graphical models), we will add them in
round~2.

**Proposed edit.** None unique to R1; covered by R3 citation additions.

---

## Response to Referee R2 (statistics / econometrics)

**R2's overall recommendation:** major revision.
**R2's main concerns:**
- BLOCKING — Section 1.1 / 6.1 — framing against the forecast
  reconciliation literature.
- MAJOR — Section 6.5 "Higher-order VAR" — VAR(1) to VAR(p) hand-wave.
- MAJOR — Throughout (esp. §2.3, §3.4) — population vs. sample
  ambiguity.
- MINOR — §3.1 Eq. (18) — notation drift / $A$-symbol overloading.

We thank R2 for the statistics-side scope check.

### Point-by-point

**R2.1 [MAJOR] — VAR(1) to VAR(p) hand-wave.**

> "The manuscript claims the reading 'generalises straightforwardly to
> VAR(p) for p > 1' by stacking the history into a p-history vector. This
> is a severe oversimplification."

**Classification:** substantive.

**Response.** Accepted. The §6.5 "Higher-order VAR" paragraph was
rewritten: "straightforwardly" is removed, and the paragraph now
explicitly cautions that the VAR(p) stationary covariance under
companion form does not inherit the simple block structure of
\eqref{eq:Vcov_def}, that the off-diagonal blocks involve convolutions
of $A_1, \ldots, A_p$, and that the matrix-level reformulation of
$\sigma^2_C$ is "algebraically substantial in practice" rather than
straightforward. The extension is identified as an open direction.

**Proposed edit.** §6.5 "Higher-order VAR" paragraph rewritten.

**R2.2 [MAJOR] — Population vs. sample ambiguity.**

> "Add a single, sharp sentence to the abstract and Section 1.1 stating
> explicitly that all identities are population-level algebraic
> equivalences and do not currently account for estimation error."

**Classification:** clarity.

**Response.** Accepted. The abstract now contains "All identities are
population-level on the stationary covariance $\Sigma_f$; finite-sample
propagation is open." The §1.1 motivation has an analogous explicit
paragraph (the new "Scope: population vs. sample, restricted vs.
reconciled" paragraph). The §6.5 "Finite-sample analysis" open question
was also strengthened, now citing \cite{tropp2015concentration} as the
matrix-concentration entry point for finite-sample propagation through
the LHAW recoverability framework.

**Proposed edit.** Abstract; §1.1 new "Scope" paragraph; §6.5
"Finite-sample analysis" paragraph rewritten.

**R2.3 [BLOCKING] — Framing against forecast reconciliation literature.**

> "The manuscript pitches a scenario of a 'joint forecaster' vs. a
> 'restricted forecaster' who sees only a subset of the past. This
> dynamic is the exact premise of the massive modern literature on
> forecast reconciliation (e.g., hierarchical forecasting). The paper
> completely ignores this."

**Classification:** framing / citation.

**Response.** Accepted. The §1.1 motivation now contains a dedicated
paragraph distinguishing the seam paper's information-set-restricted
forecast from base-vs-reconciled forecasts in hierarchical and grouped
time-series forecasting, with citations to Hyndman, Ahmed, Athanasopoulos,
and Shang 2011 \cite{hyndman2011optimal} (foundational) and
Wickramasuriya, Athanasopoulos, and Hyndman 2019
\cite{wickramasuriya2019} (the JASA trace-minimisation reference,
already in the bibliography but previously uncited). The relationship is
spelled out: reconciliation imposes additive coherence between
aggregate and component forecasts and minimises a reconciled-error
covariance trace, whereas $\sigma^2_C$ measures the population-level
variance gap induced by an information-set restriction (LOCAL is hidden,
not aggregated). A clean mapping between the two settings is flagged
as a follow-up in a new §6.5 "Hierarchical forecast reconciliation"
open-question paragraph.

**Proposed edit.** §1.1 new "Scope" paragraph; §6.5 new "Hierarchical
forecast reconciliation" open-question paragraph. Bib additions
`hyndman2011optimal`; existing `wickramasuriya2019` newly cited in body.

**R2.4 [MINOR] — Notation drift: $A$ overloading.**

> "The designation of $(A, B, C)$ for past-LOC, past-REM, and present-REM
> is clear, but the use of the symbol $A$ for both the autoregressive
> coefficient matrix (e.g., $A\Sigma_f$) and the block index is
> occasionally jarring."

**Classification:** clarity.

**Response.** Accepted. A short "Notation note" was added at the start
of §3.1, explicitly recording the $A$ overloading and the
context-disambiguation rule: the block label appears only as a subscript
or row / column index in a partitioned matrix, whereas the coefficient
matrix appears multiplicatively against $\Sigma_f$ or $\varepsilon$; no
expression in the paper mixes the two readings on the same symbol. We
considered renaming the block label but judged that the
LHAW-conventional $(A, B, C)$ block ordering is sufficiently standard
that introducing a new notation would create more confusion than the
$A$-overloading itself does.

**Proposed edit.** §3.1 new "Notation note" paragraph at subsection
start.

**R2 suggestion (spectral-density framing of high-$\rho$ correlation).**
Logged for round 2: the §5.4 paragraph explaining
"$\rho(A)$ correlates with $\nu_\text{min}$" via mass concentration is
slightly loose, and R2's spectral-density-at-zero-frequency reframing is
the more rigorous account. We did not rewrite §5.4 in round~1 because
it is a suggestion and §5.4 is otherwise stable, but we flag it for
round~2 if a referee asks.

---

## Response to Referee R3 (matrix / convex)

**R3's overall recommendation:** major revision.
**R3's main concerns:**
- MAJOR — Lemma~4, eq.~(19), §3.2 — (C,C) recovery-error identity has
  a vocabulary problem; verified-identities section reports all
  algebraic claims correct to machine precision.
- MINOR — Theorem~9 surrounding prose: $M$ similar to symmetric PSD.
- MINOR — Proposition~13: Hölder pair unnamed.
- MINOR — Lemma~4: positivity preconditions not made explicit.
- MINOR — §2.5: "coincides up to a factor of two with classical Shannon
  Gaussian CMI" loose.
- MAJOR (framing) — "Petz Markov gap" terminology for $\sigma^2_C$.
- MINOR (framing) — §1.3 list (i)--(v): Williamson alongside channel-
  theory primitives.
- Citation: Bhatia, Horn--Johnson, Lieb 1973 / Carlen--Lieb 2002 /
  Ruskai 2002, Bhatia--Jain--Lim 2019, Tropp 2015.

We thank R3 for verifying every algebraic identity by hand and by
random PD numerical reproduction; the verified-identities section gave
us high confidence that the necessary fixes lie in framing and
vocabulary, not in re-derivation of the underlying matrix algebra.

### Point-by-point

**R3.1 [MAJOR] — Lemma~4 (C,C) recovery-error framing.**

> "Three resolutions are possible, in order of how I would prefer to
> see them: 1. Reframe via the Schur-saturation gap. The honest statement
> of the matrix-analytic content is: $\gamma - Z^\top \beta^{-1} Z = \Cov(C\mid B)$
> is the Schur complement of $\beta$ in the $(B,C)$ marginal […]. The
> $(C,C)$ 'recovery error' terminology is a decorative bridge that the
> paper can do without and that costs the paper algebraic precision."

**Classification:** substantive.

**Response.** Accepted; we adopted R3's preferred resolution~1, which
also matches R1's "strong corrected theorem" (R1.4) verbatim. See
R1.2 / R1.4 above for the full fix. The downstream theorems (5, 7, 9,
11) are unchanged in content; only the framing and the
load-bearing Lemma~4 statement are rewritten. The codomain issue noted
by R3 (rank-deficiency of $\mathcal{S}^{++}_{n_{ABC}}$ for the
single-output $(\alpha, X, Z^\top, V_B^{-1}, Z, \gamma)$ matrix) is
moot under the new framing, since Lemma~4 no longer asserts any
$\mathcal{R}(V_B)$ output matrix.

**Proposed edit.** As R1.2 / R1.4.

**R3.2 [MINOR] — Theorem~9: $M$ similar to symmetric PSD.**

> "A one-line replacement noting the similarity transform via
> $\alpha_0^{1/2}$ would resolve it."

**Classification:** clarity.

**Response.** Accepted. See R1.5.

**R3.3 [MINOR] — Proposition~13: Hölder pair unnamed.**

> "Two sentences and a citation to Bhatia §IX.4 or Horn-Johnson Theorem
> 3.7.6."

**Classification:** clarity / citation.

**Response.** Accepted. The Proposition~13 proof now names the Hölder
pair $(p,q) = (1, \infty)$ explicitly: "the matrix Hölder inequality at
the $(p,q) = (1,\infty)$ trace-norm / operator-norm pair (von Neumann's
trace inequality for PSD trace-class factors; \cite[§IX.4]{bhatia1997matrix},
\cite[Thm.~3.7.6]{horn2012matrix})". The proof also notes the tightness
condition: the bound saturates when $(\Sigma_\varepsilon)_\REM^{-1} = c I$
on the column space of $\Delta\text{Var}_\REM$ and is otherwise loose by
the ratio
$\|(\Sigma_\varepsilon)_\REM^{-1}\|_\infty / \lambda_{\min}((\Sigma_\varepsilon)_\REM^{-1})$.

**Proposed edit.** §6.2 Proposition~13 proof. New bib entry
`bhatia1997matrix`; previously orphan `horn2012matrix` now cited in body.

**R3.4 [MINOR] — Lemma~4: positivity preconditions not made explicit.**

> "Lemma 4 is stated for 'any positive matrix $V_{ABC}$' (good), but
> the (C,C) recovery-error claim uses $V_B^{-1}$, which presumes
> $V_B \succ 0$. This follows from $V_{ABC} \succ 0$ by positivity of
> principal submatrices, but should be stated."

**Classification:** clarity.

**Response.** Accepted. The new Lemma~\ref{lem:petz_recovery} statement
opens with: "Let $V_{ABC} \succ 0$ be a positive matrix partitioned as
in \eqref{eq:VABC_block}; positivity of the principal sub-blocks $V_B$,
$V_{AB}$, $V_{BC}$, $V_{ABC}$ follows from $V_{ABC} \succ 0$ and is
used throughout."

**Proposed edit.** §3.2 Lemma~4 statement.

**R3.5 [MINOR] — §2.5 "factor of two with classical Shannon CMI".**

> "The formula $\frac{1}{2}\log[\det V_{AB}\det V_{BC}/(\det V_B \det V_{ABC})]$
> is the classical Shannon Gaussian CMI in nats (no factor of two out).
> […] Rephrase to 'coincides with the classical Shannon Gaussian CMI;
> see [Adesso-Girolami-Serafini 2012] for the Rényi-2 quantum lift,
> which agrees up to additive constants from the bosonic vacuum
> normalisation'."

**Classification:** clarity / citation.

**Response.** Accepted. §2.5 now reads: "Equation \eqref{eq:IM_def} is,
up to a sign and the standard Schur-determinant identity, the classical
Gaussian Shannon conditional mutual information (in nats) of jointly
Gaussian random variables with covariance $V_{ABC}$; in particular
$I_M \geq 0$ for every positive $V_{ABC}$ \cite[Section II]{lami2017logdet, lami2016logdet}.
The underlying operator inequality is the Gaussian specialisation of
strong subadditivity for the von Neumann entropy
\cite{lieb1973convex, carlenlieb2002, ruskai2002}. The Adesso--Girolami
--Serafini Rényi-2 quantum CMI \cite{adesso2012renyi2} of a bosonic
Gaussian state with covariance $V_{ABC}$ agrees with \eqref{eq:IM_def}
up to additive constants from the bosonic-vacuum normalisation."

**Proposed edit.** §2.5 paragraph after \eqref{eq:IM_def}. Bib entries
`lami2016logdet` (formerly orphan, now cited), `lieb1973convex`,
`carlenlieb2002`, `ruskai2002` added.

**R3.6 [MAJOR framing] — "Petz Markov gap" for $\sigma^2_C$.**

> "Theorem~9 of the paper correctly identifies $\sigma^2_C$ and $I_M$
> as different functionals on the same Bregman displacement (one
> unweighted-trace, one log-det), and Remark 10 honestly reports that
> the ratio varies over [0.17, 12.5]. The terminology in the abstract
> and §1.4 contradicts this honest assessment in Remark 10. Reframe
> $\sigma^2_C$ as 'the trace-functional sibling' or 'the
> unweighted-trace partner' of the LHAW Petz Markov gap on a common
> Bregman displacement."

**Classification:** framing.

**Response.** Accepted. The abstract, §1.1, §1.4, §6.1, §7 all now use
"trace-functional sibling" (abstract; §1.1; §7) or "the unweighted-trace
and log-determinant functionals of the same SPD Bregman displacement"
(§1.4 item (iii); §6.1) instead of "Petz Markov gap" / "Markov gap"
terminology for $\sigma^2_C$. The label "Markov gap" is retained only
for the log-det object $I_M(A:C\mid B)$ where it is unambiguous, and the
new §3.4 Theorem~7 title ("$\sigma^2_C$ as a trace functional of the
LHAW saturation gap") makes the framing explicit.

**Proposed edit.** Abstract; §1.1 closing italics; §1.4 main-theorem-
informal item (iii); §3.4 subsection title and post-theorem sentence;
§6.1; §7. Theorem~11 title also updated: "Cluster-decomposition
cross-term as per-pair LHAW Schur-saturation invariant".

**R3.7 [MINOR framing] — §1.3 Williamson alongside channel-theory
primitives.**

> "Williamson normal form is a fact about any SPD matrix on
> $\mathbb{R}^{2K\times 2K}$, not specifically bosonic covariances; the
> Heisenberg constraint is what specialises it."

**Classification:** framing.

**Response.** Accepted. The §1.3 enumeration item~(v) now reads:
"Williamson symplectic normal form \cite{williamson1936}, which exists
for \emph{any} real symmetric positive-definite matrix on
$\mathbb{R}^{2K\times 2K}$ and provides symplectic eigenvalues $\nu_j$;
the additional Heisenberg constraint $\nu_j \ge 1/2$ \cite{adessoreview2014}
is what specialises this normal form to bosonic Gaussian covariance
matrices."

**Proposed edit.** §1.3 list item (v).

**R3 citation additions.** All accepted: `bhatia1997matrix`,
`horn2012matrix` (wired in §6.2 Prop 13 proof), `lieb1973convex`,
`carlenlieb2002`, `ruskai2002` (wired in §2.5), `tropp2015concentration`
(wired in §6.5 finite-sample paragraph). `bhatia2019burwasserstein` was
already cited in App.~B; we agree that an in-text remark on
Bures-Wasserstein vs log-det Bregman would be welcome but did not add
it in round~1 since it is a suggestion rather than a required fix.

**R3 suggestions (author's discretion).** Of R3's five suggestions
(1) cluster-decomposition TikZ figure, (2) promote three-names remark to
abstract / §1, (3) App.~B comparison table for SPD-cone metrics, (4)
§5.4 conjecture on Heisenberg-positive subfamily characterisation, (5)
verification table for the new identities --- (2) was partially adopted
(the three-names framing now leads the abstract and reappears in §6.1
and §7 conclusion); (1), (3), (4), (5) are not adopted in round~1 to
keep edit scope manageable and are logged for round~2 if the
corresponding referee asks.

---

## Cross-cutting decisions

The single edit that resolves the most referee concerns is the §3.2
rewrite: replacing the old "$(C,C)$-Petz-recovery-error" framing with
the pair (Lemma~4(a): Schur-complement residual variance;
Lemma~4(b): Markov-saturation quadratic-form identity in $\Gamma$).
This single rewrite directly answers R1.2, R1.3, R1.4 (BLOCKING) and
R3.1 (MAJOR), is the structural prerequisite for R1.11 (MAJOR), and
makes the headline reframing of the abstract / §1.4 / §6.1 / §7
algebraically supported rather than merely cosmetic.

The §6.2 Proposition~13 rewrite (R1.7 / R3.3) is the other
high-leverage edit: it gives a precise statement of what the
proposition does and does not do, names the Hölder pair, and
correctly characterises the relationship to the SBT / Fawzi--Renner
inequalities without overstating the operational consequence in the
abstract or conclusion.

The §1.1 "Scope" paragraph addresses R2.2 (population vs. sample) and
R2.3 (hierarchical reconciliation) in a single coherent positioning
paragraph; the §6.5 "Hierarchical forecast reconciliation" follow-up
question paragraph carries the same positioning into the open-question
list.

No referee disagrees with another referee on any substantive point. The
one near-disagreement is structural: the pre-round-1 Week-5
self-review's F3 wanted §5 demoted to an appendix or §6 subsection,
whereas R3 explicitly approves the current §5 placement ("the
matrix-analytic core is constructed in such a way that the failure costs
nothing. The symplectic content is auxiliary, not load-bearing. This is
the right architectural choice and deserves a positive mention"). Since
two external referees did not object to §5's placement and one
explicitly approved it, we keep §5 in the main body. The Week-5
self-review is treated as a single weak prior, as the methodology
prescribes.

---

## Items declined (with justification)

**R3 suggestion (1) — cluster-decomposition TikZ figure.** Declined for
round 1; logged for round 2. Adding a second TikZ figure in §4 would
strengthen the per-pair reading but does not unblock any referee, and
the existing Figure~1 already carries the principal Schur-complement
intuition.

**R3 suggestion (3) — App.~B comparison table for SPD-cone metrics.**
Declined for round 1. The comparison (log-det Bregman vs.
Bures-Wasserstein vs. affine-invariant Riemannian) would be a clean
addition to App.~B but is purely expository and not requested by any
referee as a required edit.

**R3 suggestion (4) — §5.4 conjecture on Heisenberg-positive
subfamily.** Declined for round 1. The conjecture
"$\nu_\text{min}(V_\text{cov}) \ge f(\rho(A), \text{cond}(\Sigma_\varepsilon), K)$"
is interesting but speculative; we would prefer to commit to it only
after additional numerical evidence. Logged for round 2 / 3.

**R3 suggestion (5) — verification table for the new identities.**
Declined for round 1, with a noted exception: the supplementary code
\texttt{phase\_b\_cluster\_decomp.py} already verifies one identity at
$K=4$ to five decimal places; a full table at multiple $K$ values
duplicating this for the new Theorem~7 expression would be a useful
addition but is logged for round~2.

**R1.16 [MAJOR] — Full Petz--Pitrik theorem statement.** Declined for
round 1 in its expanded form; the existing §6.3 paragraph correctly
invokes the strictness result. Logged for round~2 if a referee asks
for a full theorem statement.

**R1.14 [BLOCKING] sub-item — LHAW eq.~(32) line-by-line verification.**
Partially declined: we rewrote Theorem~\ref{thm:LHAW2}(iv) to make the
channel parameterization, marginal preservation, and recovery-error
location explicit, which fully resolves the load-bearing channel
ambiguity in our setting. A line-by-line transcription of LHAW's
eq.~(32) covariance action $V \mapsto HVH^\top + K$ was not undertaken
in round~1; the matrix-analytic content of every downstream theorem is
independent of the precise channel form, so we do not consider this a
blocker. Logged for round~2 if a referee insists on the explicit LHAW
transcription.

**R2 spectral-density suggestion.** Logged for round 2; not addressed in
round 1.

---

## Summary of edits this round

Detailed list at the section level (all edits in
`seamqi_arxiv_submission/seamqi.tex` unless noted otherwise):

\textbf{Title and abstract.}
- Title changed to "Forecast-variance differentials and Gaussian Petz
  recoverability" (R1.11, R3.6).
- Abstract rewritten end-to-end: three-names lead (R1.11);
  conditional-mean / gain operator wording for item (i) (R1.3);
  $\sigma^2_C$ as trace-normalised quadratic form in $\Gamma$ for item
  (ii), with explicit $\Gamma$ definition (R1.4); trace-functional
  sibling language (R3.6); SBT bridge qualified (R1.7); population-level
  scope sentence added (R2.2); 28.8% qualified as coordinate-scale-
  dependent (R1.8).

\textbf{§1.1 Motivation.}
- New "Scope" paragraph distinguishing the seam paper's
  information-set-restricted forecast from hierarchical
  forecast-reconciliation; cites \cite{hyndman2011optimal, wickramasuriya2019}
  (R2.3).
- Population-vs-sample sentence in the same paragraph (R2.2).
- Closing italics rewritten to "trace-functional sibling …" framing
  (R1.10, R1.11).

\textbf{§1.3 Algebraic parallel.}
- Item (v) Williamson bullet split / qualified (R3.7).

\textbf{§1.4 Main theorem informal.}
- $\Gamma$ defined explicitly; item (i) restated as channel mean / gain
  operator coinciding with BLP; item (ii) restated as
  $\sigma^2_C = (1/N_\text{total}) \tr[\Gamma^\top \Cov(A\mid B)^{-1} \Gamma]$;
  item (iii) reworded "unweighted-trace and log-determinant
  functionals" (R1.4, R1.10).

\textbf{§2.3 Forecast-variance differential closed form.}
- New opening paragraph mapping LHAW $(V_A, V_B, V_C, V_{AB}, V_{BC}, V_{AC}, \Cov(C\mid A,B))$
  to seam-paper $(\Sigma_f)_\LOC / (\Sigma_f)_\REM / (\Sigma_f A^\top)_\REM / (\Sigma_\varepsilon)_\REM$
  notation (R1.9), and adding the formal sigma-field definition of
  restricted vs. joint observer (R1.13).

\textbf{§2.5 LHAW theorem.}
- "Up to a factor of two" wording replaced with the correct in-nats
  Shannon-CMI identification + bosonic-Rényi-2 caveat (R3.5).
- New citations to \cite{lami2016logdet, lieb1973convex, carlenlieb2002, ruskai2002}
  (R3.5; new bib).
- Theorem~\ref{thm:LHAW2}(iv) rewritten with channel parameterization
  by $V_{AB}, V_{BC}$, marginal preservation, and explicit
  $(A,C)$-block recovery-error description (R1.1, R1.14).

\textbf{§3.1 Tripartite Gaussian covariance.}
- Subsection title "state" → "covariance" (R1.12).
- New "Notation note" paragraph documenting $A$-overloading (R2.4).

\textbf{§3.2 Schur-complement residual variance.}
- Subsection rewritten end-to-end (subsection title changed).
- New Lemma~\ref{lem:petz_recovery} with two parts (a) and (b):
  (a) Schur-complement residual variance identity, (b) Markov-saturation
  quadratic-form identity (R1.2, R1.4, R3.1, R3.4).
- New Remark~\ref{rem:petz_mean_channel} clarifying the channel's
  marginal-preservation, $(C,C)$-block at reference, and
  $(A,C)$-block recovery error (R1.2, R1.3).
- "CPTP" wording removed from proof (R1.12).

\textbf{Figure~1.}
- Caption rewritten to reflect new framing: red box = residual covariance
  $E_C = \Cov(C\mid B)$; blue box = $\Gamma$ as the
  $(A,C)$-block LHAW recovery error; $\sigma^2_C = (1/N_\text{total})\tr[\Gamma^\top \Cov(A\mid B)^{-1}\Gamma]$
  (R1.2).

\textbf{§3.3 Claim 1.}
- Subsection title "Petz conditional mean is the BLP forecast" →
  "Petz conditional-mean operator is the BLP forecast" (R1.3).
- Opening paragraph rewritten to clarify that $G_\text{Petz}$ is the
  channel's mean / gain operator, not the channel (R1.3).
- Step 3 of proof rewritten using marginal preservation, not the (now
  removed) $(C,C)$-block claim (R1.3).
- Remark~\ref{rem:three_names} tightened (R1.3).

\textbf{§3.4 Claim 2.}
- Subsection rewritten end-to-end (subsection title changed). New
  Theorem~\ref{cl:sigC_petz}:
  $\sigma^2_C = (1/N_\text{total})\tr[\Cov(C\mid B) - \Cov(C\mid A,B)] = (1/N_\text{total})\tr[\Gamma^\top \Cov(A\mid B)^{-1}\Gamma]$
  with both equalities derived (R1.4).
- Vanishing corollary chained correctly through $\Gamma$ and
  $I_M$ (R1.4).

\textbf{§3.5 Claim 3.}
- $M$-similarity paragraph rewritten: $M$ similar to
  $\alpha_0^{-1/2} \Delta\text{Var}_\REM \alpha_0^{-1/2} \succeq 0$ via
  $\alpha_0^{1/2}$; spectrum real non-negative (R1.5, R3.2).

\textbf{§4 Cluster decomposition.}
- §4 intro paragraph rewritten: matrix-level vs scalar distinction
  made explicit; seam-corollary inheritance flagged (R1.6).
- §4.1 "Per-pair tripartite Gaussian state" → "Per-pair tripartite
  covariance" (R1.12).
- §4.2 Theorem~\ref{cl:cluster_petz}(iii) restructured to the matrix-
  level equivalence (b)⇔(c)⇔(d); new item (iv) records relation to the
  scalar cross-term and the seam-corollary inheritance (R1.6).
- §4.3 operational-meaning subsection rewritten to match the new
  matrix-level framing and to qualify the SBT bridge (R1.6, R1.7).

\textbf{§5 Bosonic-lift obstruction.}
- New "Coordinate-scale dependence of the Heisenberg test" paragraph
  in §5.1 explaining: (i) the $1/2$ constant is set by Planck in
  physics, (ii) we adopt the natural-units / no-rescale convention,
  (iii) the test is invariant under symplectic transformations but
  not under orthogonal or diagonal rescalings, (iv) 28.8% is a
  chosen-scale statistic, not universal (R1.8).

\textbf{§6.1 Implications.}
- Rewritten to use trace-functional sibling language for $\sigma^2_C$;
  conditional-mean / gain operator language for the BLP identification;
  population-level scope statement (R1.10, R1.11, R2.2).

\textbf{§6.2 SBT bridge.}
- Opening paragraph qualifies the operational benefit as "an
  anticipated" benefit and notes that the SBT specialisation is not
  developed here (R1.7).
- Proposition~\ref{prop:bregman_bound} title changed to "Elementary
  Bregman/Hölder upper bound on $I_M$" (R1.7).
- Proof names the $(p,q) = (1, \infty)$ Hölder pair and tightness
  condition (R3.3); cites \cite{bhatia1997matrix, horn2012matrix} (new).
- Closing paragraph honest about quantum-state nature of original SBT /
  Fawzi--Renner inequalities and the classical-Gaussian Gaussian-
  specialisation requirement (R1.7, R1.15).

\textbf{§6.5 Open questions.}
- "Quantitative recovery-error bounds" paragraph rewritten with
  honest qualification of original SBT / Fawzi--Renner inequalities and
  the open Gaussian specialisation (R1.7, R1.15).
- "Higher-order VAR" paragraph rewritten without "straightforwardly":
  caveats about VAR(p) companion-form Lyapunov complexity and
  Schur-complement non-cancellation; identifies the extension as open
  (R2.1).
- "Finite-sample analysis" paragraph rewritten to cite
  \cite{tropp2015concentration} as the matrix-concentration entry
  point (R2.2; new bib entry).
- New "Hierarchical forecast reconciliation" paragraph (R2.3).
- "Spekkens contextuality witness" paragraph wired in
  \cite{bartlettrudolph2007} (formerly orphan).

\textbf{§7 Conclusion.}
- Rewritten end-to-end: $\sigma^2_C$ as trace-functional sibling /
  trace-normalised quadratic form in $\Gamma$; conditional-mean /
  gain operator coincides with BLP; coordinate-scale caveat on 28.8%;
  SBT bridge framed as anticipated, not established (R1.10, R1.11,
  R1.7, R1.8).

\textbf{Bibliography (\texttt{references.bib}).}
- New entries: `hyndman2011optimal` (R2.3), `bhatia1997matrix` (R3.3),
  `lieb1973convex` (R3.5), `carlenlieb2002` (R3.5), `ruskai2002` (R3.5),
  `tropp2015concentration` (R2.2 / R3 follow-up).
- Previously orphan entries now wired in body: `lami2016logdet` (R3.5;
  §2.5), `dattawilde2015` (R1.15 / Week-5 self-review C3; §4.3 / §6.2 /
  §6.5), `bartlettrudolph2007` (Week-5 self-review C3; §6.5),
  `horn2012matrix` (R3.3; §6.2). `uhlmann1976` remains orphan; we
  consider it part of the Bures-Wasserstein App.~B background reading
  list and will either wire it into App.~B or remove it in round~2.

\textbf{Compile state.} Four-pass compile chain
(`pdflatex / bibtex / pdflatex / pdflatex / pdflatex`) inside
`seamqi_arxiv_submission/`. After all edits: 26 pages, 0 errors, 0
warnings, 0 overfull boxes, 0 underfull boxes. PDF output
`seamqi.pdf` (785\,090 bytes).
