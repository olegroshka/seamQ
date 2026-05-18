# Referee R3 (matrix analysis / convex geometry) — round 5 review

**Reviewer profile.** Senior researcher in matrix analysis, operator
algebras, convex geometry on the SPD cone, and Bregman / log-determinant
methods.

**Manuscript version.** `seamqi.tex` and `seamqi.pdf` (May 18; PDF
$26$ pages). This is the first round in which I see the rendered PDF
matching the source — the prior PDFs in rounds 2–4 were stale relative
to the .tex revisions. Confirmed: every round-2, round-3, and round-4
source revision I logged is now visible in the rendered output.

**Overall recommendation.** **Accept** (unchanged from rounds 3 and 4).

## Summary

The fresh PDF closes the procedural item from pass 4 and reveals
additional substantive material not present in the v4 .tex I read in
round 4. The author has used the recompile occasion to add several
useful references, a new Fisher-information identification, important
hedges on Appendix C and on the HARP empirical reading, and explicit
disambiguation of the "Gaussian channel" terminology. All additions are
correct as stated.

## Round 2–4 fixes — now visible in the PDF

The following fixes flagged in earlier rounds are all rendered correctly
in this PDF: Theorem 12 (formerly 11) now lists items (a)–(d) (round-2
fix, with the new (a) being $I_M^{(j,k)} = 0$); Corollary 11
(`cor:IM_holder`) at page 14 (round-3 fix, the $\sigma^2_C$-based
upper bound on the Markov gap); Theorem 10's saturation statement is
the two-step enumerated version with the v4 sweep-distribution caveat
(rounds 3–4); the abstract scope disclaimer is positioned in the
middle of the abstract with "*Scope.* ... Within that scope, ..."
framing (round 4); the information-bottleneck identity is now eq.~(21);
Lemma 2(a) disambiguates $V_{BC}$ as the principal $(B \cup C)$
sub-matrix; the explicit $\alpha_0^{1/2}$-conjugation is in the
Theorem 5 proof; the relative-novelty paragraph attributes Theorem 7 as
"an exact equality proved by a direct Schur-determinant calculation"
with the quantum approximate-recovery references cited as conceptual
neighbours rather than proof inputs.

## New material in v5 (beyond what I reviewed in round 4)

Eight substantive additions, listed in order of impact:

### 1. HARP appendix high-dimensional caveat — substantive scholarly self-correction

(Page 24, second-to-last paragraph.) The author has rewritten the
HARP empirical evaluation to correctly flag that with $n_A n_C = 200$
dropped covariance parameters against $N = 61$ paired observations, the
configuration sits in a high-dimensional regime where "the classical
Wilks-style $\chi^2_{n_A n_C}$ asymptotics underlying (34) are
fundamentally invalid: the test statistic's sampling distribution is
governed by high-dimensional random-matrix theory rather than the
fixed-dimension $\chi^2$ limit." The reported "BIC-preferred in 28/30
partitions" is now correctly reframed as "a purely descriptive
algebraic artifact of the plug-in estimator on the HARP panel —
evidence that the population identity $\widehat{\sigma}^2_C \approx
\Delta R^2$ continues to hold on the empirical covariance — and not as
a valid model-selection inference."

This is exactly the right scholarly self-correction. The Wilks-style
deviance asymptotics presume $n_A n_C$ fixed and $N \to \infty$; with
$n_A n_C = 200 \gg N = 61$, the configuration is well inside the
Marchenko–Pastur regime where the limit theorem fails. Calling the
empirical match a "purely descriptive algebraic artifact" is the
honest reading.

### 2. New references [14], [16], [19] — Petz, Hayden–Jozsa–Petz–Winter, Dempster

Three new references bridge the matrix-analytic content to the
adjacent quantum-information and classical-statistics literatures.
- **[14] Petz (1986)** — the original Petz recovery construction, now
  cited in Theorem 1 alongside [8] Lami–Das–Wilde as the Gaussian
  specialisation. Appropriate.
- **[16] Hayden–Jozsa–Petz–Winter (2004)** — the structural
  characterisation of states saturating strong subadditivity, cited
  after Theorem 7 as the quantum-information underlying Markov-chain
  equality condition. Appropriate.
- **[19] Dempster (1972), "Covariance selection"** — cited in the
  "block-aware reading" paragraph at the bottom of page 10 to identify
  $\mathcal{R}(V_B)$ as the maximum-entropy Gaussian completion along
  the $(A, C)$-zero precision pattern. **Numerically verified:**
  $(Q^{-1})_{AC} = 0$ to relative error $\sim 10^{-17}$, confirming
  that the Petz-recovered $Q = \mathcal{R}(V_B)$ is precisely the
  Dempster maximum-entropy completion. This identification clarifies
  that the new content of Theorem 7 is the *covariance-level
  matrix-analytic realisation* of the classical maximum-entropy
  Markov completion, with the explicit Petz channel structure
  attaching to Dempster's older result.

### 3. Fisher/Mahalanobis local-linearisation remark in Theorem 5 proof

(Page 7, end of proof of Theorem 5.) The Mercator-series second-order
coefficient $-\tfrac{1}{2}\tr[M^2]$ is identified with the negative of
the squared Fisher displacement of $\beta_0$ from $\alpha_0$, recovering
the standard Fisher-information local linearisation of the Gaussian
log-det KL [10].

**Verified algebraically and numerically.** Direct computation gives
$\tr[M^2] = \tr[(\beta_0 - \alpha_0)\alpha_0^{-1}(\beta_0 - \alpha_0)
\alpha_0^{-1}] = \tr[(\alpha_0^{-1}(\beta_0 - \alpha_0))^2]$, which is
exactly the squared Fisher length of the displacement at base point
$\alpha_0$ under the standard Fisher metric $g_{\alpha_0}(H, H) =
\tr[(\alpha_0^{-1} H)^2]$ on $\mathbb{S}^n_{++}$. The Mercator residual
scales as $\varepsilon^3$ for a rescaled displacement $\varepsilon M$
(numerical check: residual $7 \times 10^{-7}$ at $\varepsilon = 0.01$,
$\sim 10^{3}\times$ smaller at $\varepsilon = 0.001$), confirming the
local linearisation.

### 4. Theorem 1 "Gaussian channel" / Petz kernel terminology disambiguation

(Page 5, paragraph after Theorem 1.) The new wording explicitly
disambiguates: "Throughout this paper, 'Gaussian channel' in the sense
of (iv) denotes the classical Gaussian stochastic kernel /
covariance-level positive-matrix Petz kernel of [8] — a positive-matrix
map acting on Gaussian covariances — and not necessarily a physical
bosonic Gaussian channel, which would additionally require the
multimode Heisenberg-positivity constraint $V_{ABC} + (i/2)\Omega
\succeq 0$ on the input; the latter is not assumed at any point in this
paper..." This is a useful clarification for the Quantum-journal
reader who would default to the bosonic reading.

### 5. Theorem 12 proof tightened with explicit LHAW (i)–(iv) cross-references

(Page 15, proof of Theorem 12.) The proof now reads: "The equivalences
(a)$\Leftrightarrow$(b)$\Leftrightarrow$(c) all follow from Theorem 1
(LHAW Theorem 2) applied pair-wise to each $(\LOC_j, \REM, \LOC_k)$
tripartite: (a)$\Leftrightarrow$(b) is LHAW (i)$\Leftrightarrow$(ii)
($I_M^{(j,k)} = 0$ iff $\Gamma$-block vanishes); (b)$\Leftrightarrow$(c)
is LHAW (ii)$\Leftrightarrow$(iv) (saturation iff a marginal-preserving
recovery channel exists at the reference)." Cleaner than the round-3
proof, which had the new (a) but didn't explicitly map each equivalence
to its LHAW (i)–(iv) counterpart.

### 6. Two-distinct-invariance-groups remark in the hierarchy paragraph

(Page 10–11, immediately before the explicit $S_A$-cancellation
calculation.) The new sentence: "Two distinct invariance groups
underlie this: the Burg divergence $D_{\mathrm{ld}}$ on the SPD cone is
congruence-invariant under simultaneous conjugation $\beta \mapsto
S\beta S^\top$, $\alpha \mapsto S\alpha S^\top$ ($S$ invertible), while
$\log\det(I+M)$ is invariant under similarity $M \mapsto S M S^{-1}$;
the two groups coincide here because $\widetilde M$ is the symmetric-PSD
representative of $M$'s similarity orbit." This directly addresses my
round-2 framing concern that the congruence and similarity groups need
to be separated explicitly. Now they are.

### 7. Appendix C audience / scope hedging

(Page 20.) New opening paragraph: "Audience and scope: this appendix
is a theoretical translation of Theorem 7 into algorithmic-information /
computer-science language [...] It is not an econometric finite-sample
estimator: the i.i.d.-sampling hypothesis breaks the time-series
dependence that defines a VAR(1) process [...] readers focused on the
matrix bridge and the operator-norm bound can skip this appendix
without loss." Additionally: explicit computability hypothesis on
$V_{ABC}$ (each entry a computable real number, so the
$\varepsilon$-quantised probabilities are computable uniformly in
$\varepsilon$), Elias gamma/delta encoding specification for the lattice
points, and an explicit "Then, up to the standard $o(N)$ remainder
terms of the Brudno / Shannon–McMillan and Kolmogorov–Levin theorems"
qualifier on Proposition 18. These pre-empt a careful
information-theory referee's concerns about the universal-machine
dependence and finite-error terms.

The NCD caveat at the end of Appendix C ("NCD is a similarity score
rather than a conditional-coding cost; not a direct estimator of $I_M$")
is also new and correct.

### 8. VAR(p) extension paragraph expanded

(Page 18, §5.) New text explains that for VAR($p$), $A$ becomes the
state-space stacked past vector $(\mathbf{f}_{\LOC, t-1}, \ldots,
\mathbf{f}_{\LOC, t-p})$, $B$ similarly stacked, and "the relevant
past-side ambient dimensions are multiplied by $p$, so the MDL/BIC
threshold of (34) inherits the scaling through $n_A n_C =
(p K_{\LOC}) K_{\REM}$ — the count of free covariance parameters in
the conditional $A$–$C$ block dropped under LHAW saturation [...] so
the relative cost of the LHAW-saturated test grows linearly in $p$."
Correct and useful: the past-vector stacking is what restores Markov
property to the VAR($p$) setting, and the linear-$p$ cost scaling is the
right inheritance from the past dimensionality.

## Substantive concerns

None. All new content is correct as written; no new defects identified
on this read.

## Confidence

This is the fifth round and the first in which I see the rendered PDF
matching the source. Across rounds 1–5 I have verified the load-bearing
identities on at least six independent random VAR(1) instances and
spot-verified each new identity or remark as it was added. The
matrix-analytic content is correct, the scholarly framing is tight,
and the v5 hedges on Appendix C and on the HARP empirical reading are
exactly the right scholarly self-corrections for an external referee
to expect.

**Final recommendation: accept.** The manuscript is ready in its
current form. The author's responsiveness across five rounds has been
exemplary; from a matrix-analysis referee standpoint there is nothing
further I would block on.
