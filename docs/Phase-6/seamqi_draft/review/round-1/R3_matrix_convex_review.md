# Referee R3 (matrix analysis / convex geometry) — round 1 review

**Reviewer profile.** Senior matrix analyst with working interests in
Schur complements, the geometry of the SPD cone, the Burg-entropy
Bregman divergence and the log-det divergence family, Williamson
symplectic normal forms, and operator-Jensen / matrix-Hölder
inequalities. Refereeing background: SIAM J. Matrix Analysis &
Applications, Linear Algebra and its Applications, Mathematical
Programming.

**Manuscript version.** `seamqi.pdf`,
md5 `a7e639cba0bc6ac08f759b9a6cef05f4`, 21 pages, A4, compiled
2026-05-17 with `pdfTeX-1.40.29` from the `quantumarticle` class.
LaTeX source `seamqi.tex`,
md5 `f7a02fe9ccf9fbad604763e3caab9f6b`.

**Overall recommendation.** Major revision.

**One-paragraph summary in your own words.** The paper takes a scalar
forecast-variance differential `\sigma^2_C` from a partitioned VAR(1)
companion paper and identifies it as a trace functional on a
Schur-complement matrix that lives on the SPD cone. The same matrix
also carries a log-determinant Conditional Mutual Information `I_M`
that the Lami–Hirche–Adesso–Winter (LHAW) 2017 recoverability theorem
controls. The principal matrix-analytic contributions are: (i) a clean
restatement of the `V_{CB} V_B^{-1}` operator as the simultaneous
Gaussian-conditional-mean / BLP regression / "Petz mean" map; (ii) the
identification of the seam paper's `\Delta\text{Var}_\text{REM}` with a
Schur-complement difference of two conditional covariances; and (iii) a
Burg-entropy Bregman-divergence identity that places `\sigma^2_C`
(unweighted trace of a Schur-complement displacement) and `I_M`
(log-determinant of the same displacement) on a common geometric footing.
A short symplectic-eigenvalue sweep then establishes that the natural
"bosonic lift" of the two-time covariance is generically unavailable,
with the framework cleanly insulated against this obstruction. The
matrix-analytic content is correct in essentially every algebraic
respect, but the channel-theoretic framing of Lemma 4 — the central
"(C,C) recovery-error" identity — has a vocabulary problem that, until
fixed, will be a hard target for any quantum-information referee.

## Significance and novelty (matrix-analytic angle)

Stripped of its three-language framing, the matrix-analytic core of
this paper is a *trace/log-det duality on a Bregman displacement*
between two SPD matrices `\alpha_0 \preceq \beta_0`, where `\alpha_0 = (\Sigma_\varepsilon)_\text{REM}`
is the innovation-marginal covariance and `\beta_0 = \alpha_0 + \Delta\text{Var}_\text{REM}`
is the (C|B) conditional covariance. The identity

\[
\tfrac{1}{2}\log\det(I + M) \;=\; \tfrac{1}{2}\tr[M] \;-\; \tfrac{1}{2}\,D_\text{ld}(\beta_0\,\|\,\alpha_0),
\quad M := \Delta\text{Var}_\text{REM}\,\alpha_0^{-1},
\]

is not new on its own — it is essentially the Burg-divergence/Stein-loss
identity that has been kicked around the matrix-nearness literature since
Dhillon–Tropp 2007. What is new, and worth a paper on its own, is the
*identification of which two matrices to put into it* in the partitioned
forecasting setting, and the resulting structural reading of `\sigma^2_C`
as the unweighted-trace functional sibling of the LHAW log-det Markov
gap. This is a clean and reusable matrix-analytic identification.

The bonus is the precise statement of the failure of the bosonic lift
(§5). It is rare to see a paper invoke Williamson normal form and then
honestly report that the Heisenberg-positivity condition fails on 71%
of a 600-instance sweep; rarer still to see the matrix-analytic core
constructed in such a way that the failure costs nothing. The
symplectic content is auxiliary, not load-bearing. This is the right
architectural choice and deserves a positive mention.

I would happily see this paper in print at LAA or SIMAX as a pure
matrix-analysis result, modulo the framing issues below. Whether
*Quantum* is the right venue is a question for the editorial board, not
me; the matrix-analytic content stands on its own.

## Verified identities (your explicit calculations)

These are the load-bearing identities in the paper. I verified each
both by hand and by a short NumPy reproduction on randomly drawn PD
matrices; all algebraic claims hold to machine precision.

- **Schur complement identity for `E_C` (eq. 20, §3.2).** Verified
  symbolically: for a positive partitioned `V_{ABC}` with blocks
  `(\alpha, X, Y; X^T, \beta, Z; Y^T, Z^T, \gamma)`, the matrix
  `\gamma - Z^T \beta^{-1} Z` is the Schur complement of `\beta` in the
  (B,C) marginal, equal to `\text{Cov}(C\mid B)`. This is Zhang
  Theorem 1.1; no quibble.

- **Log-det Markov-gap reduction (eq. 30, §3.5).** Verified
  symbolically and numerically. The identity
  `I_M(A:C\mid B) = \tfrac{1}{2}\log[\det V_{C\mid B}/\det V_{C\mid AB}]`
  follows from the Schur-determinant chain rule
  `\det V_{ABC} = \det V_B \cdot \det V_{A\mid B} \cdot \det V_{C\mid AB}` (eq. 29)
  by cancellation. I checked numerically on a random PD `V_{ABC}` of
  block sizes (3,4,2): both forms agree to 6e-15 in absolute error,
  and the determinant chain rule itself holds to relative error
  <1e-12. Verified.

- **Burg / Bregman identity (eq. 28, §3.5, Theorem 9 proof).**
  Verified symbolically. With `M = \Delta\text{Var}_\text{REM}\alpha_0^{-1}`
  and `\beta_0\alpha_0^{-1} = I+M`, the substitution into the
  log-det Bregman formula
  `D_\text{ld}(\beta\,\|\,\alpha) = \tr(\beta\alpha^{-1}) - \log\det(\beta\alpha^{-1}) - n`
  gives `D_\text{ld}(\beta_0\|\alpha_0) = \tr[M] - \log\det(I+M)`,
  whence `\tfrac{1}{2}\log\det(I+M) = \tfrac{1}{2}\tr[M] - \tfrac{1}{2}D_\text{ld}(\beta_0\|\alpha_0)`.
  The constants and normalisation are correct: the `-n` term in (26)
  is the right Burg-Bregman normalisation (this is where most papers
  trip; the present paper does not). Numerical check at `n=4` on
  random PD `\alpha`, PSD `\Delta\text{Var}`: agreement to 3e-15. The
  first-order Taylor expansion claim
  `\log\det(I+M) = \tr[M] - \tfrac{1}{2}\tr[M^2] + O(\|M\|^3)`
  is the standard Mercator expansion of `\log\det = \tr\log` and is
  correct as stated.

  *One observation.* The matrix `M = \Delta\text{Var}_\text{REM}\,\alpha_0^{-1}`
  is in general non-symmetric. The paper's parenthetical at line 575
  ("may have arbitrary real eigenvalues but is positive semi-definite
  in the natural Loewner ordering modulo `\alpha_0`") is awkward. The
  correct and cleaner statement is that `M` is similar to the
  symmetric PSD matrix
  `\alpha_0^{-1/2} \Delta\text{Var}_\text{REM} \alpha_0^{-1/2}` via
  conjugation by `\alpha_0^{1/2}`, so `M` has *real, non-negative*
  spectrum, and the identities involving `\tr[M^k]` and `\log\det(I+M)`
  are real-valued functions of the (non-negative real) eigenvalues. I
  confirmed this numerically. This is a one-line fix in the paper but
  worth making for the careful reader.

- **Hölder/von-Neumann bound on the Petz Markov gap (Proposition 13,
  eq. 35).** Verified. The chain
  `I_M \le \tfrac{1}{2}\tr[M] \le \tfrac{1}{2}\,\tr[\Delta\text{Var}_\text{REM}]\cdot\|\alpha_0^{-1}\|_\text{op}
   = \tfrac{1}{2} N_\text{total}\,\sigma^2_C \,\|\alpha_0^{-1}\|_\text{op}`
  uses (i) `D_\text{ld}(\beta_0\|\alpha_0) \ge 0` for the first
  inequality, and (ii) the von-Neumann trace inequality
  `\tr(AB) \le \|A\|_1 \|B\|_\infty` with `A = \Delta\text{Var}_\text{REM}` (PSD,
  so trace-norm = trace) and `B = \alpha_0^{-1}`. Both steps correct.
  See the framing concern below on naming the Hölder pair explicitly.

- **Williamson eigenvalue computation (App. C, methodology).**
  Verified the scheme `\nu_j = \text{positive eigenvalues of } i\Omega V`
  by independent reproduction at `K=4` (so `V` is `8\times 8`): the
  eight eigenvalues of `i\Omega V` come in `\pm\nu_j` pairs (machine
  precision), the four positive ones are the Williamson eigenvalues,
  and `\det V = \prod_j \nu_j^2` to relative error <1e-12. The
  equivalence
  `\nu_\min(V) \ge 1/2 \;\Leftrightarrow\; V + (i/2)\Omega \succeq 0`
  also verified by direct eigendecomposition of `V + (i/2)\Omega`.
  The paper's computational scheme is correct.

- **Schur-saturation identity for the per-pair cluster decomposition
  (eq. 32, §4.2).** Verified by direct comparison: the seam paper's
  `M(\text{LOC}_j, \text{LOC}_k)` of (12) and the LHAW Schur saturation
  gap `\mathcal{E}_M(\text{LOC}_j, \text{LOC}_k)` of (32) are literally the same
  matrix once one substitutes `(A,B,C) = (\text{LOC}_j, \text{REM}, \text{LOC}_k)`
  on the past-only stationary covariance `\Sigma_f`. Theorem 11(i) is
  a notational rewrite, correct as stated.

## Substantive concerns

- **[MAJOR] — Lemma 4, eq. (19), §3.2 — the "(C,C) block of `\mathcal{R}_{B\to AC}(V_B)`" is
  not what a quantum-information referee will assume it is.**
  This is the central matrix-analytic concern in the paper, and I will
  spell it out fully.

  In the standard Petz recovery framework (Datta–Wilde, Sutter–Berta–
  Tomamichel, Fawzi–Renner, etc.), the Petz channel `\mathcal{R}^\sigma_{B\to BX}`
  defined from a reference state `\sigma_{BX}` is *marginal-preserving
  at the reference*: `\mathcal{R}^\sigma(\sigma_B) = \sigma_{BX}` exactly,
  and in particular its (C,C) marginal equals `\sigma_C`. For a
  Gaussian reference state with covariance `V_{BC}`, this implies
  `[\mathcal{R}(V_B)]_{CC} = V_C = \gamma`, **not** `Z^T V_B^{-1} Z`.
  The "recovery error" of this channel is zero in every block at the
  reference state; the non-trivial recovery error is exposed only by
  extending to a tripartite recovery `\mathcal{R}_{B\to ABC}` with
  partial reference (the (AB) and (BC) marginals), in which case the
  error appears in the (A,C) block as the Schur-saturation gap
  `V_{AC} - V_{AB}V_B^{-1}V_{BC}` — *not* in the (C,C) block.

  The paper's Lemma 4 instead asserts `[\mathcal{R}_{B\to AC}(V_B)]_{CC} = Z^T V_B^{-1} Z`,
  which is the variance of the *linear regression / BLP prediction* of
  `C` from `B`, not the (C,C) marginal of the standard Petz channel
  output. The Lemma's "proof" is one paragraph and says only "the
  resulting (C,C)-block follows from the covariance-Schur identity
  applied to the channel's output marginal" — which is not a derivation
  but a gesture.

  There is an internal-consistency issue too. The codomain in the
  type signature is `\mathcal{S}^{++}_{n_{ABC}}` (strictly positive),
  but a tripartite Gaussian with (C,C) marginal `Z^T V_B^{-1} Z` and
  (B,C) cross `Z` is *rank-deficient* (Schur complement vanishes by
  construction). The output covariance cannot lie in
  `\mathcal{S}^{++}_{n_{ABC}}`; at best it lies in the closure.

  Three resolutions are possible, in order of how I would prefer to
  see them:

  1. *Reframe via the Schur-saturation gap.* The honest statement of
     the matrix-analytic content is: `\gamma - Z^T\beta^{-1}Z = \text{Cov}(C\mid B)`
     is the Schur complement of `\beta` in the (B,C) marginal (Zhang
     1.1), and the seam paper's `\sigma^2_C` equals the trace gap
     between this Schur complement and `\alpha_0 = (\Sigma_\varepsilon)_\text{REM}`.
     The connection to Petz recovery lives at the level of the *log-det
     conditional mutual information* `I_M(A:C\mid B)` (which is exactly
     LHAW Theorem 2's invariant), and the LHAW Theorem 2 equivalence
     `I_M = 0 \Leftrightarrow \exists \mathcal{R}: \mathcal{R}(V_B) = V_{ABC}`
     is the Petz hook. The (C,C) "recovery error" terminology is a
     decorative bridge that the paper can do without and that costs
     the paper algebraic precision.

  2. *Use a precise non-standard channel.* If the author wants to keep
     the (C,C) language, they need to define carefully *which* Gaussian
     channel they mean (e.g., the "Petz-mean" / linear-prediction
     channel: `\mathcal{R}(b) = V_{CB}V_B^{-1}b` plus deterministic
     extension, output is a degenerate Gaussian on AC concentrated on
     the affine image of B). This is a defensible object but needs to
     be defined as such, the codomain corrected to
     `\mathcal{S}^{+}_{n_{ABC}}` or to `\mathcal{S}^{++}_{n_B}`-image,
     and the relationship to the standard quantum Petz channel
     clarified.

  3. *Provide explicit reference to LHAW Section IV's covariance-level
     channel construction.* If LHAW genuinely define a Gaussian Petz
     map whose (C,C) marginal at the reference is `Z^TV_B^{-1}Z`, the
     paper should quote the specific equation and verify the (C,C)
     reading. The single-sentence proof of Lemma 4 is not adequate
     for what is the load-bearing identification in the abstract.

  Whichever resolution the author chooses, the consequence is the
  same: Theorem 7's statement
  "`\sigma^2_C = \tfrac{1}{N_\text{total}}\tr[E_C - (\Sigma_\varepsilon)_\text{REM}]`
  where `E_C = V_C - [\mathcal{R}_{B\to AC}(V_B)]_{CC}`"
  needs to be either reframed in pure Schur-complement language (no
  channel needed) or made airtight by an explicit covariance-level
  derivation of the channel's (C,C) block. *Resolution.* The simplest
  fix is to rewrite Lemma 4 as a Schur-complement statement (the
  matrix `E_C = \text{Cov}(C\mid B)` is the Schur complement of `V_B`
  in `V_{BC}`) and move the Petz-channel interpretation into a remark.
  The substantive results (Theorems 5, 7, 9, 11) are unaffected
  because they all rest on this Schur complement, not on the channel
  identity.

- **[MINOR] — Theorem 9 and surrounding prose: `M` is similar to a
  symmetric PSD matrix, not "non-symmetric with possibly arbitrary
  spectrum".**
  See the bullet under *Verified identities*. The
  paragraph following eq. (25) is technically correct but pedagogically
  unhelpful; a one-line replacement noting the similarity transform via
  `\alpha_0^{1/2}` would resolve it. *Resolution:* one sentence.

- **[MINOR] — Proposition 13: Hölder pair unnamed.**
  The bound `\tr(AB) \le \|A\|_1 \|B\|_\infty` is the
  matrix-Hölder inequality at the `(p,q) = (1,\infty)` pair (which is
  the von-Neumann trace inequality specialised to PSD `A`). The paper
  invokes "matrix-Hölder" without specifying the pair. A SIMAX
  reviewer will want the pair named, the dependence of the constant on
  `\lambda_\min(\alpha_0)` made explicit, and a one-sentence note on
  tightness (the bound saturates when `\alpha_0^{-1} = c\,I` on the
  support of `\Delta\text{Var}_\text{REM}`; otherwise loose). *Resolution:* two
  sentences and a citation to Bhatia §IX.4 or Horn-Johnson Theorem
  3.7.6.

- **[MINOR] — Lemma 4: positivity preconditions not made explicit.**
  Lemma 4 is stated for "any positive matrix `V_{ABC}`" (good), but
  the (C,C) recovery-error claim uses `V_B^{-1}`, which presumes
  `V_B \succ 0`. This follows from `V_{ABC} \succ 0` by positivity of
  principal submatrices, but should be stated. Similarly the
  conditional-covariance Schur complement
  `\gamma - Z^T\beta^{-1}Z \succ 0` follows from
  `V_{BC} \succ 0`. *Resolution:* one sentence in the Lemma
  statement.

- **[MINOR] — §2.5 prose, "coincides up to a factor of two with the
  classical Gaussian Shannon conditional mutual information."**
  This is loose at best. The formula
  `\tfrac{1}{2}\log[\det V_{AB}\det V_{BC}/(\det V_B \det V_{ABC})]`
  *is* the classical Shannon Gaussian CMI in nats (no factor of two
  out). The Adesso–Girolami–Serafini 2012 framework being cited
  defines a Rényi-2 quantum CMI which agrees with this expression up to
  the `\log 2` constants associated with bosonic ground-state shifts.
  The current wording will confuse a reader. *Resolution:* rephrase
  to "coincides with the classical Shannon Gaussian CMI; see
  [Adesso-Girolami-Serafini 2012] for the Rényi-2 quantum lift, which
  agrees up to additive constants from the bosonic vacuum
  normalisation".

## Framing concerns

- **[MAJOR] — "Petz Markov gap" terminology for `\sigma^2_C`.**
  The phrase "`\sigma^2_C` is the trace-normalised Markov gap of a
  Gaussian Petz recovery channel" (abstract, §1.4 Theorem 1(i), §6.1)
  is the headline claim of the paper, but in the standard QI literature
  a "Markov gap" or "Petz Markov gap" almost always means the
  *non-negative log-det CMI* `I_M(A:C\mid B)`, not a trace functional.
  Theorem 9 of the paper correctly identifies `\sigma^2_C` and `I_M`
  as *different* functionals on the same Bregman displacement (one
  unweighted-trace, one log-det), and Remark 10 honestly reports that
  the ratio varies over `[0.17, 12.5]`. The terminology in the abstract
  and §1.4 contradicts this honest assessment in Remark 10. *Resolution:*
  reframe `\sigma^2_C` as "the trace-functional sibling" or "the
  unweighted-trace partner" of the LHAW Petz Markov gap on a common
  Bregman displacement. The current language overclaims and will draw
  reviewer fire.

- **[MINOR] — §1.3 list (i)–(v): "Williamson symplectic diagonalisation
  for bosonic covariance matrices" listed alongside the channel-theory
  primitives.** Williamson normal form is a fact about *any* SPD
  matrix on `\mathbb{R}^{2K\times 2K}`, not specifically bosonic
  covariances; the Heisenberg constraint is what specialises it. The
  list reads as if Williamson is a bosonic-only object, which it
  isn't. *Resolution:* split the bullet, or qualify with "the
  Williamson eigenvalues of a bosonic covariance carry the additional
  constraint `\nu_j \ge 1/2`".

## Citation / attribution concerns

- **Bhatia, *Matrix Analysis* (1997) or *Positive Definite Matrices*
  (2007).** Not cited. The standard reference for the matrix Hölder
  inequality (§IX.4 of *Matrix Analysis*), the geometry of the SPD
  cone, and the Bures-Wasserstein distance. Should be added at the
  Hölder step in Proposition 13 and at the App. B treatment of
  Bures-Wasserstein.

- **Horn and Johnson, *Matrix Analysis* (2nd ed., 2012).** Not cited.
  Theorem 3.7.6 (von Neumann trace inequality) is the cleanest single
  citation for the inequality used in Proposition 13.

- **Lieb 1973 / Carlen–Lieb 2002 / Ruskai 2002.** The Gaussian
  specialisation of strong subadditivity (which is the operator
  inequality underwriting LHAW Theorem 2) is not cited. Adding a
  one-sentence note in §2.5 with these references will signal to a
  matrix-analysis reader that the author knows where the inequality
  ultimately comes from.

- **Pinsker / reverse Pinsker inequalities (Bhatia–Jain–Lim 2019,
  *Expo. Math.*, also cited as [25]).** The paper cites [25] only in
  App. B; the Bures-Wasserstein vs log-det Bregman distinction
  deserves a remark in the main text, particularly because the paper
  invokes both metrics on the SPD cone. The current treatment (one
  paragraph in App. B) is correct but understated.

- **Tropp, *An Introduction to Matrix Concentration Inequalities*
  (2015), Chapter 8.** If finite-sample propagation of `\sigma^2_C`
  is genuinely a follow-up direction (as §6.5 indicates), this is the
  right entry point for matrix concentration on PSD-cone targets.
  Worth a footnote.

## Suggestions (author's discretion)

- Figure 1 is excellent and is doing a lot of work for the reader. The
  red box (CC) and blue box (AC) labels make the Schur-complement
  structure visible at a glance. Consider duplicating this style for
  the cluster-decomposition setup in §4 — a small TikZ block showing
  the past-only `(\text{LOC}_j, \text{REM}, \text{LOC}_k)` tripartite state and the
  Schur-saturation gap would land the per-pair Petz reading.

- Remark 6 ("three names for one matrix") is the most quotable
  observation in the paper and is currently buried at the end of §3.3.
  Promote it: it deserves a callout box, or at least a separate
  numbered remark with its own theorem-style framing.

- Appendix B is correct but reads as a "matrix-analysis appendix that
  should be in every paper, isn't, and so we wrote it." This is
  exactly the right impulse, but the appendix would benefit from a
  short comparison table: log-det Bregman vs Bures-Wasserstein vs
  affine-invariant Riemannian metric, with columns for symmetry,
  metric-axiom compliance, affine invariance, geodesic form, and
  KL-relationship. Two-thirds of a page; would land the geometric
  positioning cleanly.

- §5.4 ("characterising the failure region"): the qualitative trends
  noted there (Heisenberg-positivity correlates with high `\rho(A)`
  and low `\text{cond}(\Sigma_\varepsilon)`) deserve a one-paragraph
  conjecture. If the author has a sense that the Heisenberg-positive
  subfamily is characterised by something like
  `\nu_\min(V_\text{cov}) \ge f(\rho(A), \text{cond}(\Sigma_\varepsilon), K)` for some
  explicit `f`, even an informal one, that would be a worthwhile
  hostage to fortune.

## Confidence

I verified Theorem 9's Bregman identity and the Schur-determinant
chain rule both by hand and by direct numerical computation on random
PD matrices; agreement to machine precision. I verified the Williamson
eigenvalue scheme of Appendix C independently on a random `8\times 8`
PD matrix; the positive-eigenvalues-of-`i\Omega V` method, the
`\det V = \prod \nu_j^2` check, and the equivalence to
`V + (i/2)\Omega \succeq 0` all hold as the paper states. I verified
Theorem 11(i) (the literal equality of `M(\text{LOC}_j, \text{LOC}_k)` and
`\mathcal{E}_M(\text{LOC}_j, \text{LOC}_k)`) by direct comparison of
expressions. I did **not** independently verify the LHAW Theorem 2
statement (eq. 16 / Theorem 3 of the paper) — I take it on the
authority of the cited LHAW 2017 paper, as a matrix-analyst would.

The substantive concern about Lemma 4 / the (C,C) recovery-error
framing is one I am confident in: the channel-theoretic identity
`[\mathcal{R}(V_B)]_{CC} = Z^T V_B^{-1} Z` does not match the standard
marginal-preserving Petz channel construction, and the paper's
one-sentence proof of Lemma 4 does not bridge the gap. Either the
LHAW Section IV channel is constructed non-standardly (in which case
the paper needs to say so and quote the equation), or the lemma needs
to be reframed as a pure Schur-complement statement (which the
algebraic content fully supports). The downstream theorems (5, 7, 9,
11) survive either resolution; the framing is the issue.

I would happily re-review a revised version.

— R3
