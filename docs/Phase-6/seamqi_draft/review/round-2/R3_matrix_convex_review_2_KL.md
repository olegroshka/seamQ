# Referee R3 (matrix analysis / convex geometry) — round 2 review

**Reviewer profile.** I am reading as a matrix analyst / convex-geometer with emphasis on Schur complements, log-determinant geometry on the SPD cone, Burg-Bregman divergences, Gaussian covariance geometry, and norm inequalities for positive matrices. I am not assessing the empirical time-series or domain-specific HARP claims except where they depend on matrix identities.

**Manuscript version.** Uploaded TeX file `990b0415-8ae6-45f9-ae80-dd4afd0c9662.tex`, SHA256 `b96ceb3fd46d7eeeee50f2ef885519c536d9833fbf2369ef0e422a96c843778d`. No matching updated PDF or git SHA was supplied. I compiled the TeX locally after inserting a placeholder for the missing figure file `b_scout_fig_ablations.pdf`; the resulting draft is 19 pages. The page count is therefore indicative rather than submission-authoritative.

**Overall recommendation.** minor revision

**One-paragraph summary in your own words.** The revised manuscript gives a matrix-analytic dictionary between a forecast-variance differential in a partitioned VAR(1) model and the Schur-saturation gap in the Lami–Hirche–Adesso–Winter positive-matrix recovery framework. The central residual is still \(\Gamma=V_{AC}-V_{AB}V_B^{-1}V_{BC}\), and the main Schur-of-Schur identity is \(\operatorname{Cov}(C|B)-\operatorname{Cov}(C|A,B)=\Gamma^\top\operatorname{Cov}(A|B)^{-1}\Gamma\). The forecast-variance scalar \(\sigma_C^2\) is the unweighted trace of this positive displacement, whereas the LHAW Markov gap is its log-determinant functional after weighting by \(\alpha_0^{-1}=\operatorname{Cov}(C|A,B)^{-1}\). The revised version substantially strengthens the relative-entropy framing: the comparison covariance \(Q=\mathcal R(V_B)\) preserves the \((A,B)\) and \((B,C)\) two-party marginals and removes only the conditional \((A,C)\) coupling. In that sense the forward KL is genuinely block-aware: it is not a global covariance-mismatch score but the coding cost of deleting the residual seam coupling \(\Gamma\). The previous major problem in the explicit VAR(1) recovery-channel formula has been fixed: the \(C\)-noise block is now \(\operatorname{Cov}(C|B)\), with \((\Sigma_\varepsilon)_{\rm REM}=\operatorname{Cov}(C|A,B)\) correctly reserved for the Bregman/KL base covariance \(\alpha_0\). The new cluster-level KL section is algebraically sound at the pairwise level and useful as a warning that per-pair KL losses do not determine the global seam cross-term. I still find a few local mathematical statements in the new KL-hierarchy discussion incorrect or overclaimed, but they are fixable without changing the main theorems.

## Significance and novelty (matrix-analytic angle)

The revised KL angle makes the paper more valuable. The earlier draft already had a correct identity \(\mathrm{KL}(P\|Q)=I_M(A:C|B)\), but the new framing explains why this is not merely the standard slogan “CMI is a KL.” The comparison covariance \(Q=\mathcal R(V_B)\) has the same \((A,B)\) and \((B,C)\) principal marginals as \(P=V_{ABC}\); the only changed block is the \((A,C)\) block, where \(V_{AC}\) is replaced by the saturated block \(V_{AB}V_B^{-1}V_{BC}\). Consequently \(P-Q\) is supported precisely on the seam blocks \((A,C)\) and \((C,A)\), with entries \(\Gamma\) and \(\Gamma^\top\). This is a clean block-aware covariance comparison, and it is the strongest conceptual addition in the revision.

The matrix-analysis content remains connective rather than theorem-building in the pure-matrix sense. The Schur identities, determinant cancellations, Gaussian KL formula, and Burg divergence constants are classical. The contribution is the placement: the manuscript identifies the forecast-variance trace, the LHAW log-det gap, the forward/reverse Gaussian KLs, and the Petz recovery residual as different functionals of the same Schur displacement. That is worth recording, especially because the channel-level statement now uses the correct \(\operatorname{Cov}(C|B)\) noise block and explicitly distinguishes conditional marginals from the full conditional law.

The new cluster-KL section is also useful, but its value is more interpretive. The pairwise KL identities are direct applications of the already-proved tripartite identities to \((\mathrm{LOC}_j,\mathrm{REM},\mathrm{LOC}_k)\). The genuinely helpful point is the non-additivity warning: scalar per-pair KLs or Jeffrey-KLs do not determine the global seam cross-term because the latter is a bilinear contraction through the autoregressive rows \(\mathbf A_{\rm REM,LOC_j}\). This is exactly the kind of block-aware issue that a matrix reader will understand.

## Verified identities (your explicit calculations)

- Schur-of-Schur Markov-saturation identity (Lemma 2(b)):
  verified. Conditioning on \(B\), the Schur complement of \(V_B\) in \(V_{ABC}\) is
  \[
  \begin{pmatrix}
  \operatorname{Cov}(A|B)&\Gamma\\
  \Gamma^\top&\operatorname{Cov}(C|B)
  \end{pmatrix}.
  \]
  The Schur complement of \(\operatorname{Cov}(A|B)\succ0\) gives \(\operatorname{Cov}(C|A,B)=\operatorname{Cov}(C|B)-\Gamma^\top\operatorname{Cov}(A|B)^{-1}\Gamma\). Positivity of \(V_B\) and of the conditional block follows from \(V_{ABC}\succ0\).

- Bridge identity for \(\sigma^2_C\) (Theorem 3, eq. labelled `eq:bridge`):
  verified, conditional on the seam-paper expression for \(\sigma_C^2\). Substituting Lemma 2(b) into \(N_{\rm total}\sigma_C^2=\operatorname{tr}[\operatorname{Cov}(C|B)-\operatorname{Cov}(C|A,B)]\) gives the displayed trace of \(\Gamma^\top\operatorname{Cov}(A|B)^{-1}\Gamma\).

- Bregman / log-det duality (Theorem 5, eqs. `eq:bregman_trace`, `eq:bregman_logdet`):
  verified. With \(\alpha_0=\operatorname{Cov}(C|A,B)\), \(\beta_0=\operatorname{Cov}(C|B)\), and \(M=(\beta_0-\alpha_0)\alpha_0^{-1}\), one has \(M\sim\alpha_0^{-1/2}(\beta_0-\alpha_0)\alpha_0^{-1/2}\succeq0\). The determinant chain rule gives \(I_M=\frac12\log\det(\beta_0\alpha_0^{-1})=\frac12\log\det(I+M)\). The Burg/log-det Bregman constant is correct:
  \[
  D_{\rm ld}(\beta_0\|\alpha_0)=\operatorname{tr}(I+M)-\log\det(I+M)-n=\operatorname{tr}M-\log\det(I+M).
  \]

- Incremental-forecast decomposition (Proposition 6, eq. `eq:incremental_decomp`):
  verified. This is the conditional-regression update \(\mathbb E[C|A,B]=\mathbb E[C|B]+\operatorname{Cov}(C,A|B)\operatorname{Cov}(A|B)^{-1}(A-\mathbb E[A|B])\), with \(\operatorname{Cov}(C,A|B)=\Gamma^\top\). The covariance of the incremental signal is the bridge matrix.

- KL identification of Markov gap (Theorem 7, eq. `eq:KL_eq_IM`):
  verified. For \(P=V_{ABC}\) and \(Q=\mathcal R(V_B)\), the recovered covariance has \((Q^{-1})_{AC}=(Q^{-1})_{CA}=0\), and \(P-Q\) is supported only on \((A,C)\) and \((C,A)\). Thus \(\operatorname{tr}Q^{-1}(P-Q)=0\), and the Gaussian KL reduces to \(\frac12\log\det(QP^{-1})\). Schur determinant factorisation gives \(\det Q/\det P=\det\operatorname{Cov}(C|B)/\det\operatorname{Cov}(C|A,B)\), hence the LHAW log-det CMI.

- KL asymmetry = Bregman divergence (Corollary 8, eqs. `eq:KL_reverse`, `eq:KL_asym`, `eq:KL_sym`):
  verified. In the \((A,C)|B\) conditional coordinates, the lower-left block of \(P^{-1}\) is \(-\alpha_0^{-1}\Gamma^\top S^{-1}\), where \(S=\operatorname{Cov}(A|B)\). Hence \(\operatorname{tr}P^{-1}(P-Q)=-2\operatorname{tr}(\alpha_0^{-1}\Gamma^\top S^{-1}\Gamma)=-2\operatorname{tr}M\). The reverse Gaussian KL is therefore \(\operatorname{tr}M-I_M=I_M+D_{\rm ld}\), and the difference/sum identities follow.

- Explicit Petz channel covariance action (Lemma 9, eq. `eq:channel_explicit` and `eq:channel_VAR1`):
  verified in the revised version. The abstract formula with \(K=\operatorname{blockdiag}(\operatorname{Cov}(A|B),0,\operatorname{Cov}(C|B))\) gives the correct \((A,A)\), \((B,B)\), \((C,C)\), \((A,B)\), and \((B,C)\) blocks at \(\sigma_B=V_B\), and replaces only \((A,C)\) by \(V_{AB}V_B^{-1}V_{BC}\). The VAR(1) specialisation now correctly keeps \(K_C=\operatorname{Cov}(C|B)=(\Sigma_\varepsilon)_{\rm REM}+\Delta V\), and explicitly states that \((\Sigma_\varepsilon)_{\rm REM}\) is \(\alpha_0=\operatorname{Cov}(C|A,B)\), not the channel noise block.

- Operator-norm recovery-error bound (Theorem 10, eq. `eq:opbound`):
  verified. The recovery error is a symmetric block-off-diagonal matrix with nonzero blocks \(\Gamma\) and \(\Gamma^\top\), so its operator norm is \(\sigma_{\max}(\Gamma)\). Then \(\sigma_{\max}^2(\Gamma)\le\|\Gamma\|_F^2\), and \(S^{-1}\succeq\lambda_{\max}(S)^{-1}I\) gives \(\|\Gamma\|_F^2\le\lambda_{\max}(S)N_{\rm total}\sigma_C^2\).

- Information-bottleneck identity (eq. `eq:bottleneck`):
  verified. \(I(A:C|B)=I(A,B;C)-I(B;C)\) is the chain rule for mutual information; in the Gaussian covariance language it is the same Schur determinant cancellation.

- Cluster-decomposition Schur-saturation gap identification (Theorem 12 / `thm:cluster`):
  verified at the matrix-identification level. For the past-only tripartition \((\mathrm{LOC}_j,\mathrm{REM},\mathrm{LOC}_k)\), the LHAW gap is exactly \((\Sigma_f)_{j,k}-(\Sigma_f)_{j,\rm REM}(\Sigma_f)_{\rm REM}^{-1}(\Sigma_f)_{{\rm REM},k}\). I did not independently verify the external seam-paper non-cancellation corollary for the scalar converse; the revised text correctly warns that the contracted bilinear form can cancel in the absence of the seam-paper assumptions.

- Per-pair KL identities and bilinear cluster coupling (Theorem `thm:cluster_KL`):
  verified as a direct pairwise restriction of Theorem 7 and Corollary 8. For each pair, the symmetric KL formula is \(\operatorname{tr}[M_{jk}^\top\operatorname{Cov}(\mathrm{LOC}_j|\mathrm{REM})^{-1}M_{jk}(\alpha_0^{jk})^{-1}]\). The bilinear cross-term is not determined by the scalar per-pair KLs alone, because it also depends on the orientation and contraction of \(M_{jk}\) against \(\mathbf A_{{\rm REM},j}\) and \(\mathbf A_{{\rm REM},k}\).

## Substantive concerns

- **[MAJOR]** — §3.1, “Block-aware reading”, abstract/introduction formula for the generic Shannon identity — the displayed generic comparison uses \(P_{A|B}P_B P_{B|C}\). This should be \(P_{A|B}P_B P_{C|B}\), equivalently \(P_{AB}P_{BC}/P_B\). As written, \(P_{A|B}P_B P_{B|C}\) is not the standard normalized Markov distribution over \((A,B,C)\). This is not a problem with Theorem 7, but it is a visible formula in the new KL framing and should be corrected.

- **[MAJOR]** — §3.1, hierarchy paragraph following `eq:hierarchy` — the sentence that “all three agree to first order” is false as written. The Jeffrey KL and \(2I_M\) agree to first order: \(2I_M=\operatorname{tr}[(\beta_0-\alpha_0)\alpha_0^{-1}]+O(\|\beta_0-\alpha_0\|^2)\). But \(N_{\rm total}\sigma_C^2=\operatorname{tr}(\beta_0-\alpha_0)\), which is not first-order equal to the Mahalanobis trace unless \(\alpha_0=I\) or a scalar multiple of identity. The fix is to say that \(\sigma_C^2\) is the unweighted-trace sibling, while in \(\alpha_0^{-1/2}\)-whitened \(C\)-coordinates the unweighted trace of the whitened displacement agrees with the Jeffrey trace.

- **[MAJOR]** — §3.1, lines around the claimed scale invariance of the hierarchy — the claim that the Jeffrey KL is the unique invariant functional among the three, and that \(I_M\) is invariant only up to an additive determinant constant, is incorrect. Gaussian KL and conditional mutual information are invariant under invertible block transformations; in the covariance formula the determinant constants cancel exactly in \(\log\det(\beta_0\alpha_0^{-1})\). The correct contrast is: \(N_{\rm total}\sigma_C^2\) is not invariant under rescaling of the \(C\)-coordinates; the Jeffrey KL and \(I_M\) are invariant under invertible congruence transformations of the relevant blocks.

- **[MINOR]** — §3.1/§3.2, “best block-aware surrogate” wording — the covariance \(Q=\mathcal R(V_B)\) is the unique Gaussian covariance with the prescribed \((A,B)\), \((B,C)\) marginals and \(A\perp C|B\). Calling it “best” is acceptable only if the criterion is specified, e.g. maximum-entropy Markov completion or forward-KL projection onto the corresponding Markov family. Theorem 7 computes the KL cost; it does not by itself state an optimisation theorem.

- **[MINOR]** — compilation bundle — the uploaded TeX references `b_scout_fig_ablations.pdf` and `references.bib`, neither of which was supplied in the updated upload. This does not affect the algebraic review, but the submission bundle should include them.

## Framing concerns

- **[MINOR]** — abstract/introduction — the block-aware KL addition is good, but the phrase “stronger than the abstract graphical-model identity” should be softened or sharpened. The identity \(I(A:C|B)=\mathrm{KL}(P_{ABC}\|P_{AB}P_{BC}/P_B)\) is classical and already block-aware in a probabilistic sense. What is stronger here is the identification of that Markovised distribution with the LHAW/Petz recovered covariance and with the VAR forecast-variance displacement \(\Gamma^\top S^{-1}\Gamma\). Say that directly.

- **[MINOR]** — §4, Theorem `thm:cluster_KL` — the pairwise KL identities are clean, but their ordered-pair notation may invite double counting because \(M(\mathrm{LOC}_j,\mathrm{LOC}_k)=M(\mathrm{LOC}_k,\mathrm{LOC}_j)^\top\). State whether the per-pair KL loss is meant over ordered or unordered pairs and adjust the factor of two accordingly in any proposed ML objective.

- **[MINOR]** — §3.1 ML reading — “closed-form gradients with respect to \(H,K\)” is plausible, but if this remains in the main paper it should be stated as a suggestion, not as an established theorem. The matrix identities establish differentiability; they do not analyze optimisation geometry, convergence, or statistical consistency.

## Citation / attribution concerns

The matrix-side citations are improved. Horn--Johnson is now cited near the block inverse/Jordan--Wielandt steps, Bhatia is cited for the Schatten Hölder inequality, Zhang for Schur complements, Dhillon--Tropp for log-det/Burg matrix nearness, Lauritzen for Gaussian conditional independence, and Amari/Carlen-style sources appear around the information-geometric framing. This is adequate for the matrix-analysis layer.

If the paper keeps the “best block-aware surrogate” language, it should cite or prove the relevant projection/maximum-entropy characterization. If the claim is merely uniqueness under fixed \((A,B)\), \((B,C)\) marginals and \(A\perp C|B\), then a one-sentence proof by Gaussian conditioning suffices and no extra citation is necessary.

## Suggestions (author's discretion)

- Replace the hierarchy paragraph with the cleaner chain
  \[
  \operatorname{tr}\Delta \quad\text{(unweighted seam gain)},\qquad
  \operatorname{tr}(\Delta\alpha_0^{-1}) \quad\text{(Jeffrey / whitened trace)},\qquad
  \log\det(I+\Delta\alpha_0^{-1}) \quad\text{(log-det CMI)},
  \]
  where \(\Delta=\beta_0-\\alpha_0\). Then say explicitly that only the last two share the same first-order term in unwhitened coordinates.

- In Theorem `thm:cluster_KL`, consider adding a one-line statement that scalar pairwise KLs discard orientation. The global cross-term depends on \(M_{jk}\) as a matrix and on its alignment with autoregressive rows; this is the real block-aware lesson.

- The revised Lemma 9 is now correct and should be foregrounded: it fixes the most likely matrix-reader objection by verifying the \((C,C)\) block \([\mathcal R(V_B)]_{CC}=V_{CB}V_B^{-1}V_{BC}+\operatorname{Cov}(C|B)=V_C\).

- If length becomes an issue, trim the algorithmic-Kolmogorov heuristic before trimming the KL block-aware material. The KL material is now the paper’s strongest nontrivial interpretive contribution.

## Confidence

High confidence on the Schur-of-Schur identity, bridge identity, Bregman/log-det constants, incremental-regression formula, forward and reverse KL identities, corrected explicit recovery channel, and operator-norm bound. High confidence that the new block-aware KL framing is algebraically justified, subject to the local corrections above. Medium-high confidence on the per-pair KL and bilinear cluster section; I verified the pairwise algebra and the non-determination logic, but did not verify external seam-paper non-cancellation assumptions. Low confidence on the empirical numerical claims because the scripts, CSVs, HARP data, bibliography, and actual figure file were not included in the updated upload.
