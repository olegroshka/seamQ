# Referee R3 (matrix analysis / convex geometry) — round 3 review

**Reviewer profile.** Senior researcher in matrix analysis, operator
algebras, convex geometry on the SPD cone, and Bregman / log-determinant
methods.

**Manuscript version.** `1779092677463_seamqi.pdf` / `.tex`
(23 pages compiled). Diff against the round-2 manuscript: $+127$ lines
of source, all in revisions targeting the round-2 findings.

**Overall recommendation.** **Accept.** No further revision required
from a matrix-analytic standpoint.

## Summary

The revision is comprehensive and responsive. Every substantive concern
flagged in rounds 1 and 2, including the new editorial defect surfaced
in round 2 (missing item (a) in the cluster theorem), has been
addressed. Several round-2 suggestions also produced unprompted
improvements that strengthen the matrix-analytic exposition beyond what
I asked for.

## Round-2 concerns: status check

| Round-2 item | Status |
|---|---|
| **Missing item (a) in Theorem 11** (MAJOR editorial) | **Fixed.** Item (a) $I_M^{(j,k)} = 0$ for all $j \ne k$ added (line 1241–1242); preamble now reads "labels (a)–(d) below match Theorem 1 (LHAW Theorem 2) applied pair-wise", exactly the framing I suggested. The scalar trace condition $\sigma^2_{C,\rm cross} = 0$ has been pulled out into a separate Remark 13 ("Scalar converse to Theorem 11"), correctly identifying it as a non-equivalent scalar consequence. |
| **§5 Hölder bound elevation to Corollary** (MINOR) | **Fixed.** Now Corollary 11 (`cor:IM_holder`), $I_M \le \tfrac{1}{2} N_{\rm total} \sigma^2_C \|(\Sigma_\varepsilon)_\REM^{-1}\|_\infty$, placed after Theorem 10 in §3.2 with full proof. The corollary text explicitly notes "complementary to Theorem 10" and incorporates the round-2 empirical slackness numbers $2.3, 12.6, 15.0$ verbatim. |
| **Theorem 10 saturation phrasing** (MINOR) | **Fixed.** Now enumerated (i) Schatten step (rank-1 condition) + (ii) Loewner step (top-eigenspace condition), with simultaneous saturation locus identified. Empirical Schatten-step slack $1.27$ and Loewner-step contribution $1.28$ on the median are now stated in the body. |
| **Congruence-invariance group made explicit** (MINOR) | **Fixed.** Lines 879–895 now spell out the $S = \mathrm{diag}(S_A, I, S_C)$ action block-by-block, showing $S_A$ cancels in the Mahalanobis combination so $M \mapsto S_C M S_C^{-1}$ is similarity by $S_C$ alone. This is exactly the two-line calculation I suggested. |
| **Label the information-bottleneck identity** (MINOR) | **Fixed.** Now eq.\ (`eq:bottleneck`), $I_M(A:C\mid B) = I(A,B;C) - I(B;C)$. |
| **Spell out $\alpha_0^{-1/2} M \alpha_0^{1/2} = \widetilde M$** (MINOR) | **Fixed.** Added at lines 541–549 with the $\alpha_0^{-1}\alpha_0^{1/2} = \alpha_0^{-1/2}$ cancellation made explicit. Numerically re-verified (rel err $2.3 \times 10^{-15}$). |
| **Disambiguate $V_{BC}$ in Lemma 2(a)** (MINOR) | **Fixed.** Lemma 2(a) now reads "Schur complement of $V_B$ in the principal two-party sub-matrix $V_{B \cup C} := (V_{ABC})_{B \cup C, B \cup C}$ (so that $V_{BC}$ here is read as a square principal sub-matrix...)". |
| **Note rank bound on $\widetilde M$** (suggestion #5) | **Fixed.** Line 552 now states "$\widetilde M$ inherits the rank bound" $\min(K_\LOC, K_\REM)$. |
| **Correct "600-instance" → "3000"** (suggestion #10) | **Fixed.** Introduction (lines 153–154) now reads "$3000$-instance structured sweep ($600$ instances per dimension stratum)". |
| **Clarify Figure 1 caption** (suggestion #11) | **Fixed.** Caption now reads "Frobenius / op-norm ratio... is a theoretical lower bound on the slackness of (24)... median value 1.27 against median (24)-slackness of 1.63, so the Loewner step contributes $\sim\!28\%$ residual slack on top of the rank-1 Schatten step." Exactly the rephrasing I proposed. |
| **Worked $K=2$ example** (optional suggestion #4) | Not done. Was optional in round 1; not blocking. |

The single unaddressed item was always discretionary. **All others
addressed.**

## Pass-3 algebraic verification of new content

I verified the newly-added or revised algebra on a fresh instance
($K = 10$, $K_\LOC = 4$, seed $2026$):

- **The new explicit $\alpha_0^{1/2}$-conjugation chain in Theorem 5:**
  $\alpha_0^{-1/2} M \alpha_0^{1/2} = \widetilde M$ holds to relative
  error $2.3 \times 10^{-15}$. $\widetilde M$ is symmetric to
  $7.8 \times 10^{-16}$, PSD with min eigenvalue $-2.9 \times 10^{-16}$
  (numerical zero), and has $\mathrm{rank}\,\widetilde M = 4 =
  \min(K_\LOC, K_\REM) = \mathrm{rank}\,\Gamma$, confirming the rank
  bound now noted at line 552.

- **The new Corollary 11 (`cor:IM_holder`):** the full proof chain
  $I_M \le \tfrac{1}{2}\tr\widetilde M \le \tfrac{1}{2}\|\beta_0 -
  \alpha_0\|_1 \|\alpha_0^{-1}\|_\infty$ verifies step-by-step, with
  $\|\beta_0 - \alpha_0\|_1 = \tr(\beta_0 - \alpha_0)$ (PSD case)
  holding exactly. Slackness on this instance is $5.5$, well within the
  range $2.3$–$15.0$ reported in the body.

- **The new "excess-MSE decomposition" in the post-Theorem 10 paragraph
  (lines 1181–1190):** $\tr\Cov(C\mid B) = \tr(\Sigma_\varepsilon)_\REM
  + N_{\rm total}\,\sigma^2_C$ holds to $1.2 \times 10^{-16}$, confirming
  the decomposition of the restricted observer's total MSE into
  irreducible innovation plus $\Ntot\,\sigC$ excess.

- **The new Theorem 11 item (a) $\Leftrightarrow$ (b) equivalence:** by
  LHAW Theorem 1 applied to the per-pair tripartite, $I_M^{(j,k)} = 0
  \Leftrightarrow \Gamma^{(j,k)} = M(\LOC_j, \LOC_k) = 0$. On the test
  instance both are non-zero (off saturation), as expected.

## Unprompted improvements I would also like to flag

A few revisions that I did not specifically request but which strengthen
the matrix-analytic exposition:

- **The Remark 4 ("three names") rewrite** (lines 480–497) now
  correctly distinguishes the *fully-unified-already* pair (i)/(ii) —
  Gaussian conditional expectation and BLP, classical material — from
  the *genuinely new* (ii)$\leftrightarrow$(iii) bridge to the LHAW
  Petz channel. This is more honest scholarly framing than the round-2
  version.

- **The new channel-subscript clarification** (lines 366–372) explains
  what $\mathcal{R}_{B \to AC}$ means as a *conditional / completion
  direction*, with the $B$-row and $B$-column of the output equalling
  the input via the identity action. This pre-empts a common reader
  confusion about whether the channel input is $|B|$-dimensional or
  $|A| + |B| + |C|$-dimensional.

- **The abstract bosonic-state disclaimer** ("The paper operates at the
  level of classical positive matrices and Gaussian stochastic kernels;
  no physical bosonic Gaussian-state interpretation of the two-time
  covariance is assumed") is well-placed for the Quantum-journal
  venue, where the natural reader expectation is the bosonic
  interpretation. The §5 "Bosonic strengthening" paragraph already
  flagged this in the body; the abstract acknowledgement helps the
  reader calibrate from the first paragraph.

## Confidence

I have now read the manuscript three times across two versions; verified
the ten load-bearing identities on at least five independent random
instances ($K \in \{6, 8, 10, 12\}$, varying $K_\LOC$ and spectral
radii); and re-verified the four pieces of newly-added algebra in this
round. The matrix-analytic content is correct, the exposition is now
tight, and the round-1–2 concerns are fully resolved.

**Final recommendation: accept.**
