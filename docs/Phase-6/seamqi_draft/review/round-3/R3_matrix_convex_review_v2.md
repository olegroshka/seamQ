# Referee R3 (matrix analysis / convex geometry) — round 2 review

**Reviewer profile.** Senior researcher in matrix analysis, operator
algebras, convex geometry on the SPD cone, and Bregman / log-determinant
methods. Refereeing experience for SIAM J. Matrix Anal. Appl. and Linear
Algebra and its Applications.

**Manuscript version.** `seamqi.pdf` (23 pages compiled, including
appendices A–E and bibliography; main body §§1–5 plus appendices A–E
spans pages 1–22, references on pages 22–23) and `seamqi.tex`. No git
SHA in the submission packet. Compiled output renders cleanly:
equations (1)–(34) all numbered, Figure 1 on page 22 legible, Table 1
on page 4 with correct block correspondence.

**Overall recommendation.** Accept with minor revision (unchanged from
round 1). One new editorial defect identified in the second pass;
prior concerns either remain or are clarified.

**One-paragraph summary in your own words.** Unchanged from round 1.
The paper identifies the partitioned-VAR(1) forecast-variance
differential $\sigma^2_C$ with the unweighted-trace functional of the
Burg / log-determinant Bregman displacement
$\alpha_0 \to \beta_0$ on the SPD cone, whose log-determinant
functional is the LHAW Markov gap $I_M(A : C \mid B)$. The KL
divergence from $V_{ABC}$ to its Petz-recovered approximation
$\mathcal{R}(V_B)$ equals $I_M$; the KL asymmetry equals the Bregman
divergence $D_{\mathrm{ld}}(\beta_0 \,\Vert\, \alpha_0)$. The matrix
algebra is correct.

## Status of round-1 findings, after second reading

The round-1 verification of the ten load-bearing identities holds. On
this pass I independently re-verified all of them on three additional
random partitioned-VAR(1) instances ($K \in \{6, 10, 12\}$, varying
$K_{\LOC}$ and spectral radii), with $36/36$ identities passing at
relative error $\le 4 \times 10^{-14}$. I also independently verified
the per-pair Jeffrey-KL formula (28) by direct two-sided
Gaussian-KL calculation on the past-only tripartite
$V_{\LOC_j, \REM, \LOC_k}$: my predicted
$\tr[M^\top \Cov(\LOC_j\mid\REM)^{-1} M (\alpha_0^{(j,k)})^{-1}]$ and the
direct $\mathrm{KL}(P_{\rm per}\,\Vert\,Q_{\rm per}) +
\mathrm{KL}(Q_{\rm per}\,\Vert\,P_{\rm per})$ agree to $1.7 \times 10^{-15}$.

The PDF-visible equation numbers (1)–(34) are stable; in what follows I
reference equations by these compiled numbers.

The three minor algebraic clarifications from round 1
(notation collision on $V_{BC}$ in Lemma 2(a); under-specified
saturation phrasing in Theorem 10; one-line spelling-out of the
$\alpha_0^{1/2}$-conjugation in Theorem 5) all remain. They are still
minor and still not blocking.

## New finding (round 2): missing item (a) in Theorem 11

This is the most concrete new defect identified on the second pass.

**[MAJOR – editorial; trivial to fix]** *(Theorem 11, page 13.)* The
matrix-level equivalence theorem reads:

> *The following matrix-level conditions are equivalent:*
> *(b) $M(\LOC_j, \LOC_k) = 0$ for all $j \ne k$;*
> *(c) for every $j \ne k$ there exists a marginal-preserving Gaussian channel ...*
> *(d) $f_{\LOC_j, t-1} \perp\!\!\!\perp f_{\LOC_k, t-1} \mid f_{\REM, t-1}$ for all $j \ne k$ ...*

There is no item **(a)**. The numbering starts at (b). The body of the
manuscript references the theorem as "Theorem 11(b)–(d)" (e.g.\ in
Theorem 12(a), in (28)'s vanishing condition, and in
Remark 14(i)), so the (b)–(d) labels are consistent across the paper;
but the missing (a) is conspicuous and a reader will wonder what was
elided.

The most likely explanation is editorial: an earlier draft contained an
item (a) (perhaps the seam-paper scalar vanishing $\sigma^2_{C, \rm cross}
= 0$, or an analogue of LHAW 1(i) namely $I_M^{(j,k)} = 0$ for all
$j \ne k$) that was removed during a revision pass, but the item labels
were not renumbered. Either restoring the missing item or relabelling
(b)–(d) as (a)–(c) would close the gap. The restoration option is the
better one structurally because the *full* matrix-level equivalence with
**all four LHAW conditions applied pair-wise** is what the theorem is
trying to assert:

> *(a) $I_M^{(j,k)} = 0$ for all $j \ne k$;*
> *(b) $M(\LOC_j, \LOC_k) = 0$ for all $j \ne k$;*
> *(c) for every $j \ne k$ there exists a marginal-preserving Gaussian channel ...;*
> *(d) $f_{\LOC_j, t-1} \perp\!\!\!\perp f_{\LOC_k, t-1} \mid f_{\REM, t-1}$ ...*

The four conditions are pair-wise equivalent by LHAW Theorem 1 applied
to each $(\LOC_j, \REM, \LOC_k)$ tripartite. Restoring (a) makes the
theorem's link to the original LHAW equivalence explicit and avoids the
asymmetric appearance of starting at (b).

This is editorial / structural, but for a Quantum journal submission a
referee should not let it pass without flagging.

## Further substantive concerns surfaced on second reading

- **[MINOR]** *(§5 elementary Hölder bound is a substantive result
  shelved in "Scope and limitations".)* The bound
  $I_M(A : C \mid B) \le \tfrac{1}{2} N_{\rm total} \sigma^2_C
  \|(\Sigma_\varepsilon)_\REM^{-1}\|_\infty$ at the bottom of page 16
  is derived in full, with an independent proof chain (eigenvalue-wise
  $\log(1 + \lambda) \le \lambda$, then matrix Hölder at the
  $(1, \infty)$ Schatten pair, then $\|\beta_0 - \alpha_0\|_1 =
  \tr(\beta_0 - \alpha_0)$ on PSD). It is a $\sigma^2_C$-based upper
  bound on $I_M$, complementary to Theorem 10's $\sigma^2_C$-based
  bound on the operator-norm recovery error. Numerically verified on
  three seeds (slackness 2.3, 12.6, 15.0); the bound holds but is
  considerably looser than the Theorem 10 op-norm bound for
  ill-conditioned $\alpha_0$.

  This is a publishable, self-contained inequality on the LHAW Markov
  gap, and it is buried in a paragraph titled "Sharper recovery-error
  bounds via approximate-recovery theory" that begins by describing a
  direction *not* pursued. A reader skimming §5 for scope items will
  miss it. I recommend elevating it to a labelled **Corollary** (after
  Theorem 5 in §3.1 would be the natural home, or after Theorem 10 in
  §3.2 if the authors prefer to group both $\sigma^2_C$-bound results),
  with a one-line statement and the existing proof. This is purely
  presentational; the algebra is correct.

- **[MINOR]** *(Theorem 10 saturation remark, second look.)* The
  current phrasing "saturated, up to the matrix-norm step $\sigma_{\max}
  \le \|\cdot\|_F$, when the top singular direction of $\Gamma$ aligns
  with the top eigenvector of $\Cov(A\mid B)$" remains imprecise — full
  saturation of (24) requires both rank-1 $\Gamma$ *and* alignment of
  its left singular vector with the top eigenspace of $\Cov(A\mid B)$
  (round-1 observation). On re-read, the parenthetical "up to the
  matrix-norm step" was clearly an author attempt to flag the rank-1
  gap, but it reads as a hedge rather than a precise statement. I
  suggest rewriting as:

  > "The bound is sharp up to two slack steps: (i) the Schatten step
  > $\sigma_{\max}(\Gamma) \le \|\Gamma\|_F$, with equality iff
  > $\Gamma$ is rank-1; and (ii) the Loewner step
  > $\Cov(A\mid B)^{-1} \succeq \lambda_{\max}^{-1} I$, with equality
  > iff $\Gamma$'s left singular vectors lie in the top eigenspace of
  > $\Cov(A\mid B)$. Both slack steps simultaneously saturate when
  > $\Gamma$ is rank-1 with left singular vector spanning the top
  > eigenspace."

  This makes the slack accounting explicit and matches the empirical
  observation in Appendix E that the Frobenius bound (median slackness
  $1.27$) and the full bound (median slackness $1.63$) are close: the
  rank-1 step contributes most of the residual slack.

- **[MINOR]** *(Hierarchy paragraph, ll. just after (20), on congruence
  invariance.)* On the second read I want to refine round 1's
  framing concern. The paragraph states "Under invertible
  block-diagonal congruence $\mathrm{diag}(S_A, I, S_C)$ on $V_{ABC}$,
  $M \to S_C M S_C^{-1}$ (similarity), so $\mathrm{KL}_{\rm sym} = \tr M$
  and $2 I_M = \log\det(I + M)$ are both invariant." This is correct as
  stated (similarity preserves trace and log-det of any matrix
  function), but a careful reader will want to know *why* the
  block-diagonal congruence $\mathrm{diag}(S_A, I, S_C)$ on $V_{ABC}$
  acts on $M$ as similarity rather than as a more general congruence.
  The short answer is that under $V_{ABC} \to S V_{ABC} S^\top$ with
  $S = \mathrm{diag}(S_A, I, S_C)$:
    - $V_B \to V_B$ (unchanged, since the $B$-block of $S$ is $I$);
    - $\Cov(A\mid B) \to S_A \Cov(A\mid B) S_A^\top$;
    - $\Gamma \to S_A \Gamma S_C^\top$;
    - $\alpha_0 \to S_C \alpha_0 S_C^\top$;
    - $\beta_0 - \alpha_0 = \Gamma^\top \Cov(A\mid B)^{-1} \Gamma \to S_C (\beta_0 - \alpha_0) S_C^\top$.

  Then $M = (\beta_0 - \alpha_0) \alpha_0^{-1} \to S_C (\beta_0 -
  \alpha_0) S_C^\top \cdot S_C^{-\top} \alpha_0^{-1} S_C^{-1} = S_C M
  S_C^{-1}$ — similarity by $S_C$ alone, the $S_A$ cancels in the
  $\Gamma^\top \Cov(A\mid B)^{-1} \Gamma$ Mahalanobis combination.
  This is a clean two-line calculation worth including (perhaps as a
  remark or footnote) because it makes the invariance group concrete:
  the loss-design discussion in the next paragraph references "scale
  invariance under $(A, C)$ rescalings", and the careful reader will
  want to see that the $A$-side rescaling is what cancels through the
  Mahalanobis metric.

## Pass-2 framing and presentation observations

- **[MINOR]** *(Abstract / Introduction count of instances.)* The
  Introduction (page 2, third paragraph of §1) describes Theorem 10's
  bound as "numerically within a small constant factor of the true
  recovery error on a $600$-instance sweep", while Appendix E (page
  21) reports a $3000$-instance sweep at $K \in \{4, 8, 16, 32, 64\}$
  with $600$ instances *per $K$*, plus a push-test of $100$ instances
  at $K = 128$ and $50$ at $K = 256$. The "$600$-instance sweep" in
  the Introduction reads as the per-stratum count, but a casual reader
  may mistake it for the total. I suggest "across a $3000$-instance
  sweep" in the Introduction; otherwise the headline number is
  understated.

- **[MINOR]** *(Figure 1 caption, "elementary Frobenius bound $\|\Gamma\|_F$
  ... is a theoretical lower bound on slackness and is itself tightly
  tracked by (24)".)* On second reading I find this caption phrasing
  hard to parse without retracing the proof. The intended meaning is:
  $\|\Gamma\|_F / \sigma_{\max}(\Gamma) \le \text{bound (24)} / \sigma_{\max}(\Gamma)$,
  so the Frobenius / op-norm ratio is a lower bound on the slackness of
  (24); empirically the median Frobenius slackness is $1.27$ vs the
  median (24)-slackness of $1.63$, so (24) is within $\sim\!28\%$ of
  this elementary lower bound. A clearer phrasing:

  > "The Frobenius / op-norm slackness $\|\Gamma\|_F / \sigma_{\max}(\Gamma)$
  > is a theoretical lower bound on the slackness of (24) (because
  > $\sigma_{\max}(\Gamma) \le \|\Gamma\|_F \le \text{bound (24)}$);
  > empirically its median is $1.27$, against $1.63$ for (24), so the
  > Loewner step contributes $\sim\!28\%$ residual slack on top of the
  > rank-1 Schatten step."

  This re-read aligns with my Theorem-10 saturation refinement above.

- **[MINOR]** *(Three Roshka self-references.)* The bibliography has
  three Roshka entries: [2] the SSRN seam paper (cited as
  `roshka2026seam`), [18] the arXiv HARP paper (cited as
  `roshka2026harp`), and the paper itself. This is appropriate
  self-citation. The SSRN preprint listing for [2] could helpfully also
  list an arXiv mirror if the authors have one, for venue completeness;
  Quantum publishes with arXiv-permanent links and a non-arXiv preprint
  reference is mildly unusual. Not a defect.

- **[MINOR]** *(Information-bottleneck identity, still unlabeled,
  page 10.)* From round 1: the identity $I_M(A : C \mid B) =
  I(A, B; C) - I(B; C)$ at l.~822 (LaTeX) / page 10 paragraph 5 of the
  PDF is inline only, no equation label. This affects the R3
  reusable-prompt verification checklist, which lists
  "eq:\texttt{bottleneck}", but more importantly it makes the identity
  hard to cite in follow-up work. A labelled equation would help both.

## Citation / attribution concerns (round 2)

The 29-entry bibliography is, after second-look review, appropriate for
the Quantum journal venue. All matrix-analytic load-bearing references
are present: Horn–Johnson [15], Zhang [14], Bhatia [20], Dhillon–Tropp
[3], Carlen [11], Amari [10]. The quantum-recovery program is well
cited via Fawzi–Renner [4], Sutter–Berta–Tomamichel [5], Wilde [6], and
Junge–Renner–Sutter–Wilde–Winter [7]. The Gaussian Petz channel is
attributed to Lami–Das–Wilde [8], and the parent LHAW log-determinant
result to [1, 9].

Round-1 suggestions (Sra 2007, Cherian–Sra survey, Bhatia–Holbrook /
Bhatia–Jain–Lim Bures–Wasserstein) on reconsideration do not need to be
added: [3] Dhillon–Tropp already covers the matrix-Bregman framework, and
the paper does not use Bures–Wasserstein. I withdraw those round-1
citation suggestions.

One reference I would like to see for the Corollary 8 novelty claim is
**Pinski–Stuart–Theil (2015, "Kullback–Leibler approximation for
probability measures on infinite-dimensional spaces")** or the more
classical **Olkin–Pukelsheim (1982)** on Wasserstein and KL on Gaussians
— both contain various asymmetry computations on Gaussian relative
entropy and would let the authors say "no prior statement of the
specific KL-asymmetry-equals-Bregman identity (18) in the LHAW /
Gaussian-Petz setting" with more bibliographic backing. Currently the
novelty claim rests on the authors' own scan; one or two additional
"checked, not found" citations would strengthen the claim. Author's
discretion.

## Suggestions (author's discretion)

Carried over from round 1 (still applicable on second read):

1. Label the information-bottleneck identity at page 10.
2. One-line algebraic step in Theorem 5 spelling out
   $\alpha_0^{-1/2} M \alpha_0^{1/2} = \widetilde M$.
3. Disambiguate $V_{BC}$ in Lemma 2(a).
4. Optional worked $K = 2$, $K_{\LOC} = K_{\REM} = 1$ example in an
   appendix.
5. Note that $\widetilde M$ has rank $\le \min(K_{\LOC}, K_{\REM})$
   when $M$ is introduced.

New in round 2:

6. **Fix the missing item (a) in Theorem 11.** Restoration is preferred
   over relabelling, because the full four-condition equivalence
   (including $I_M^{(j,k)} = 0$) matches LHAW Theorem 1 applied
   pair-wise and is structurally cleaner.

7. **Elevate the §5 Hölder bound to a labelled Corollary.** It is a
   self-contained inequality controlling $I_M$ by $\sigma^2_C$, and it
   should not be buried in a paragraph titled "Sharper recovery-error
   bounds ... not pursued here".

8. **Refine the Theorem 10 saturation statement** with explicit
   accounting of the Schatten and Loewner slack steps (see the
   bullet above).

9. **Make the congruence-invariance group explicit** in the hierarchy
   paragraph, via the two-line $S_A$-cancellation calculation.

10. **Correct the "$600$-instance" Introduction phrasing** to "$3000$"
    or "$3000+$ instances" to match Appendix E.

11. **Clarify the Figure 1 caption** on the Frobenius slackness reading.

## Confidence

On second reading I verified, independently of round 1, the
load-bearing identities on three additional VAR(1) instances
($K = 6, 10, 12$). All $36/36$ algebraic checks pass at relative error
$\le 4 \times 10^{-14}$. I additionally verified the per-pair Jeffrey-KL
formula (28) in Theorem 12(a) by independent computation
(predicted vs.\ direct two-sided Gaussian-KL agree to
$1.7 \times 10^{-15}$) and the Theorem 11 identification of
$M(\LOC_j, \LOC_k)$ with the past-only LHAW Schur-saturation gap (exact
to floating-point zero).

The PDF compiles cleanly and the figure renders correctly. The only new
defect identified on the second pass is the missing item (a) in
Theorem 11, which is editorial and trivial to fix but should not be
overlooked. The eleven suggestions above are presentation refinements;
none affects the matrix-analytic content.

My recommendation remains: **accept with minor revision**, conditional
on (i) restoring (or relabelling) Theorem 11 items, (ii) elevating the
§5 Hölder bound to a labelled result, and (iii) attending to the
saturation-statement precision in Theorem 10. The remaining items are
author's discretion.
