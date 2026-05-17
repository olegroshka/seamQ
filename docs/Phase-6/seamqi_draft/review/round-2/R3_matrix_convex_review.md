# Referee R3 (matrix analysis / convex geometry) — round 1 review

**Reviewer profile.** I am reading this as a matrix analyst / convex-geometer with emphasis on Schur complements, log-determinant geometry on the SPD cone, Burg-Bregman divergences, and norm inequalities for positive matrices. I am not assessing the empirical or domain-specific statistical claims except where they depend on matrix identities.

**Manuscript version.** `seamqi.pdf`, 14 pages. No git SHA was supplied with the upload; for reproducibility I read the PDF with SHA256 `b99223de17949982091311a0e23e52a98652053c7bea8667f165c7189f9ee8f4` and consulted `seamqi.tex` with SHA256 `77f8494ebb367683ceb8eb070c63f20597e5ac917b593c5140e741613b2c8795` for equation labels.

**Overall recommendation.** major revision

**One-paragraph summary in your own words.** The manuscript gives a matrix-analytic dictionary between a forecast-variance differential in a partitioned VAR(1) model and the Schur-saturation gap in the Lami–Hirche–Adesso–Winter log-determinant recovery framework. The main object is the residual cross-block \(\Gamma = V_{AC}-V_{AB}V_B^{-1}V_{BC}\), and the first central identity is the Schur-of-Schur factorisation \(\operatorname{Cov}(C|B)-\operatorname{Cov}(C|A,B)=\Gamma^\top\operatorname{Cov}(A|B)^{-1}\Gamma\). The paper then interprets the forecast-variance scalar \(\sigma_C^2\) as the unweighted trace of this matrix, whereas the LHAW Markov gap is the log-determinant functional of the same SPD displacement. A second layer identifies the LHAW log-det gap with a Gaussian KL divergence from the true covariance to a Markov/Petz-recovered covariance, and identifies the reverse-KL excess with the Burg/log-det Bregman divergence. The paper also writes an explicit covariance-level recovery channel and derives an operator-norm bound on its recovery error in terms of \(\sigma_C^2\). Most of the core Schur, log-det, KL, and norm calculations are correct. However, the explicit VAR(1) specialisation of the recovery channel appears to put the wrong covariance in the \(C\)-noise block, and some wording around the channel says it reproduces the full conditional law \(\mathcal L(A,C|B)\) when it only reproduces the separate conditional marginals and imposes conditional independence. That is a major but fixable issue because it touches an advertised operational contribution.

## Significance and novelty (matrix-analytic angle)

From the matrix-analysis viewpoint, the paper is not proving a new Schur-complement theorem; the central identities are recognizable consequences of the Schur complement of \(V_B\), followed by the Schur complement of \(\operatorname{Cov}(A|B)\). Its contribution is instead a well-formed identification of which matrices from a partitioned time-series problem instantiate the LHAW Schur-saturation geometry. That identification is worth recording: the same \(\Gamma\) simultaneously governs a forecast-variance differential, a log-determinant conditional mutual information, a Gaussian Markov recovery error, and several relative-entropy quantities.

The strongest matrix-analytic portion is the triangle connecting Theorem 3, Theorem 5, Theorem 7, and Corollary 8. The trace/log-det/Bregman/KL dictionary is clean once \(\alpha_0=\operatorname{Cov}(C|A,B)\), \(\beta_0=\operatorname{Cov}(C|B)\), and \(M=(\beta_0-\alpha_0)\alpha_0^{-1}\) are chosen. The author correctly distinguishes the unweighted trace \(\operatorname{tr}(\beta_0-\alpha_0)\) from the \(\alpha_0^{-1}\)-weighted trace \(\operatorname{tr} M\), which is a common place where such papers become imprecise. The operator-norm bound is elementary but useful: it turns a scalar trace quantity plus one spectral condition number into a computable upper bound for the off-saturation block error.

The novelty for a matrix audience is therefore mostly expository and connective, not theorem-building in pure matrix analysis. That is acceptable for the intended interdisciplinary framing, but the explicit recovery-channel section must be corrected. A matrix analyst will immediately check whether \(R(V_B)\) has the right \((C,C)\) block; in the VAR(1) specialisation as written, it generally does not.

## Verified identities (your explicit calculations)

- Schur-of-Schur Markov-saturation identity (Lemma 2(b)):
  verified. Starting from \(V_{ABC}\succ0\), the Schur complement of \(V_B\) in the \((A,B,C)\) covariance is
  \[
  \begin{pmatrix}
  V_A-V_{AB}V_B^{-1}V_{BA} & V_{AC}-V_{AB}V_B^{-1}V_{BC}\\
  V_{CA}-V_{CB}V_B^{-1}V_{BA} & V_C-V_{CB}V_B^{-1}V_{BC}
  \end{pmatrix}
  =
  \begin{pmatrix}\operatorname{Cov}(A|B)&\Gamma\\\Gamma^\top&\operatorname{Cov}(C|B)\end{pmatrix}.
  \]
  Taking the Schur complement of \(\operatorname{Cov}(A|B)\succ0\) gives \(\operatorname{Cov}(C|A,B)=\operatorname{Cov}(C|B)-\Gamma^\top\operatorname{Cov}(A|B)^{-1}\Gamma\). The vanishing equivalence follows because \(\operatorname{Cov}(A|B)^{-1}\succ0\).

- Bridge identity for \(\sigma^2_C\) (Theorem 3, eq. labelled `eq:bridge`):
  verified, conditional on the seam-paper identity quoted in eq. `eq:sigC` and on Appendix Lemma 13. Substituting Lemma 2(b) into \(N_{\rm total}\sigma_C^2=\operatorname{tr}[\operatorname{Cov}(C|B)-\operatorname{Cov}(C|A,B)]\) yields exactly `eq:bridge`. The positivity and the zero-gap equivalence follow from the positive definiteness just noted and from the LHAW equivalences.

- Bregman / log-det duality (Theorem 5, eqs. `eq:bregman_trace`, `eq:bregman_logdet`):
  verified. Since \(\alpha_0\succ0\) and \(\beta_0\succ0\), and since \(\beta_0-\alpha_0=\Gamma^\top\operatorname{Cov}(A|B)^{-1}\Gamma\succeq0\), the similarity
  \(M\sim \alpha_0^{-1/2}(\beta_0-\alpha_0)\alpha_0^{-1/2}\) is correct. The determinant chain rule gives
  \(I_M=\tfrac12\log\det(\beta_0\alpha_0^{-1})=\tfrac12\log\det(I+M)\). The Burg divergence normalisation is also correct:
  \[D_{\rm ld}(\beta_0\|\alpha_0)=\operatorname{tr}(I+M)-\log\det(I+M)-n=\operatorname{tr}M-\log\det(I+M),\]
  hence \(I_M=\tfrac12\operatorname{tr}M-\tfrac12D_{\rm ld}\). The \(-n\) constant is correctly retained.

- Incremental-forecast decomposition (Proposition 6, eq. `eq:incremental_decomp`):
  verified. This is the standard conditional-regression update
  \[
  \mathbb E[C|A,B]=\mathbb E[C|B]+\operatorname{Cov}(C,A|B)\operatorname{Cov}(A|B)^{-1}(A-\mathbb E[A|B]),
  \]
  with \(\mathbb E[C|B]=V_{CB}V_B^{-1}B\), \(\mathbb E[A|B]=V_{AB}V_B^{-1}B\), and \(\operatorname{Cov}(C,A|B)=\Gamma^\top\). The covariance of the incremental signal is \(\Gamma^\top\operatorname{Cov}(A|B)^{-1}\Gamma\), as stated.

- KL identification of Markov gap (Theorem 7, eq. `eq:KL_eq_IM`):
  verified for the abstract recovered covariance \(Q\) that matches the \((A,B)\) and \((B,C)\) marginals and has zero conditional \((A,C)\) block. Because \(Q^{-1}_{AC}=Q^{-1}_{CA}=0\) and \(P-Q\) is supported only on the \((A,C)\) and \((C,A)\) blocks, \(\operatorname{tr}Q^{-1}(P-Q)=0\). Thus the Gaussian KL reduces to \(\tfrac12\log\det QP^{-1}\). Schur determinant factorisation gives \(\det Q/\det P=\det\operatorname{Cov}(C|B)/\det\operatorname{Cov}(C|A,B)\), which is exactly \(e^{2I_M}\).

- KL asymmetry = Bregman divergence (Corollary 8, eqs. `eq:KL_reverse`, `eq:KL_asym`, `eq:KL_sym`):
  verified. In the Schur-complement coordinates after conditioning on \(B\), the inverse of
  \(\begin{psmallmatrix}S&\Gamma\\\Gamma^\top&\beta_0\end{psmallmatrix}\), where \(S=\operatorname{Cov}(A|B)\), has lower-left block \(-\alpha_0^{-1}\Gamma^\top S^{-1}\). Therefore \(\operatorname{tr}P^{-1}(P-Q)=-2\operatorname{tr}(\alpha_0^{-1}\Gamma^\top S^{-1}\Gamma)=-2\operatorname{tr}M\). Applying the Gaussian KL formula in the reverse direction gives \({\rm KL}(Q\|P)=\operatorname{tr}M-I_M=I_M+D_{\rm ld}\), since \(D_{\rm ld}=\operatorname{tr}M-2I_M\). The difference and sum identities follow.

- Explicit Petz channel covariance action (Lemma 9, eq. `eq:channel_explicit`):
  verified for the abstract formula with
  \(K=\operatorname{blockdiag}(\operatorname{Cov}(A|B),0,\operatorname{Cov}(C|B))\). For \(\sigma_B=V_B\), the \((A,B)\), \((B,C)\), \((A,A)\), \((B,B)\), and \((C,C)\) blocks are correct, and the recovered \((A,C)\) block is \(V_{AB}V_B^{-1}V_{BC}\). However, the VAR(1) specialisation in `eq:channel_VAR1` is not verified and appears wrong: it replaces the \(C\)-noise block \(\operatorname{Cov}(C|B)\) by \((\Sigma_\varepsilon)_{\rm REM}=\operatorname{Cov}(C|A,B)\). This loses the marginal-preserving \((C,C)\) property unless \(\Gamma=0\).

- Operator-norm recovery-error bound (Theorem 10, eq. `eq:opbound`):
  verified, provided the recovery channel is the abstract one with the correct \(C\)-noise block. The recovery error has block form \(\begin{psmallmatrix}0&0&\Gamma\\0&0&0\\\Gamma^\top&0&0\end{psmallmatrix}\), whose operator norm is \(\sigma_{\max}(\Gamma)\). Then
  \(\sigma_{\max}^2(\Gamma)\le \|\Gamma\|_F^2=\operatorname{tr}\Gamma^\top\Gamma\), and \(S^{-1}\succeq\lambda_{\max}(S)^{-1}I\) for \(S=\operatorname{Cov}(A|B)\), giving \(\|\Gamma\|_F^2\le\lambda_{\max}(S)N_{\rm total}\sigma_C^2\).

- Information-bottleneck identity (eq. `eq:bottleneck`):
  verified. The identity \(I(A:C|B)=I(A,B;C)-I(B;C)\) is the chain rule for mutual information; in the Gaussian case it is equivalently a one-line Schur-determinant calculation.

- Cluster-decomposition Schur-saturation gap identification (Theorem 12):
  verified at the matrix-identification level. For the past-only covariance with tripartition \((\mathrm{LOC}_j,\mathrm{REM},\mathrm{LOC}_k)\), the LHAW gap is precisely
  \((\Sigma_f)_{\mathrm{LOC}_j,\mathrm{LOC}_k}-(\Sigma_f)_{\mathrm{LOC}_j,\mathrm{REM}}(\Sigma_f)_{\mathrm{REM}}^{-1}(\Sigma_f)_{\mathrm{REM},\mathrm{LOC}_k}\), which is `eq:Mab`. I did not independently verify the external seam-paper non-cancellation corollary for the scalar converse \(\sigma^2_{C,{\rm cross}}=0\Rightarrow M=0\); the manuscript correctly does not derive it from `eq:sigCcross` alone.

## Substantive concerns

- **[MAJOR]** — Lemma 9 / eq. `eq:channel_VAR1` / page 9 — the VAR(1) specialisation of the recovery channel puts \((\Sigma_\varepsilon)_{\rm REM}\) in the \(C\)-block of \(K_{\rm VAR(1)}\). The abstract channel in `eq:channel_explicit` requires \(K_C=\operatorname{Cov}(C|B)\), not \(\operatorname{Cov}(C|A,B)\). In the VAR(1) notation, \(\operatorname{Cov}(C|B)=(\Sigma_\varepsilon)_{\rm REM}+\Delta V_{\rm REM}\), generally strictly larger in Loewner order. With the innovation covariance alone, \(R(V_B)_{CC}=V_{CB}V_B^{-1}V_{BC}+(\Sigma_\varepsilon)_{\rm REM}=V_C-\Delta V_{\rm REM}\), so the channel is not marginal-preserving on \(C\) unless the gap vanishes. Replace the final block in `eq:channel_VAR1` by \(\operatorname{Cov}(C|B)\), and then say separately that \(\operatorname{Cov}(C|A,B)=(\Sigma_\varepsilon)_{\rm REM}\) enters \(\alpha_0\), not the Petz channel noise block.

- **[MAJOR]** — Lemma 9 proof / page 9 — the proof says the channel “reproduces the conditional law \(\mathcal L(A,C|B)\) at the reference” while simultaneously imposing conditional independence and a block-diagonal conditional covariance. Off saturation, the true conditional covariance of \((A,C)|B\) has off-diagonal block \(\Gamma\), so the full conditional law is not reproduced. What is reproduced are the conditional marginals \(\mathcal L(A|B)\) and \(\mathcal L(C|B)\), with the joint conditional replaced by the product/Markov conditional. Rewrite this sentence; otherwise it contradicts the very definition of the recovery error.

- **[MINOR]** — Lemma 2 statement / page 4 — “positivity of the principal sub-blocks \(V_B,V_{AB},V_{BC},V_{ABC}\)” is ambiguous because elsewhere \(V_{AB}\) and \(V_{BC}\) denote both cross-covariance blocks and joint principal blocks depending on context. Cross blocks are not positive definite objects. Use a distinct notation such as \(V_{A\cup B,A\cup B}\) or \(V_{AB}^{\rm joint}\) for principal submatrices, and reserve \(V_{AB}\) for the rectangular cross block only if that convention is intended.

- **[MINOR]** — eq. `eq:IM_def` / page 3 — the same notation collision appears in the log-det CMI formula \(\det V_{AB}\det V_{BC}/(\det V_B\det V_{ABC})\). A matrix analyst will parse \(V_{AB}\) as the cross block already defined later as \(X\), which is not square in general. State explicitly that these determinants are of the two-party principal covariance matrices, not of the rectangular cross blocks.

- **[MINOR]** — §3.3 numerical assessment / pages 10–11 — I did not verify the 3000-instance sweep, push tests, or HARP empirical numbers because the reproduction code and data are not included in the reviewed upload. The magnitudes reported are plausible relative to the proved bound, but the review record should mark them as unverified unless the submission bundle contains the scripts and CSV files named in the text.

## Framing concerns

- **[MINOR]** — abstract/introduction and Lemma 9 — distinguish more sharply between the Petz/LHAW recovery channel as a Markovising approximation and exact recovery. The paper usually does this correctly via \(\Gamma\), but phrases such as “reproduces the conditional law” or “marginal-preserving at the reference” become misleading when placed next to the incorrect VAR(1) \(K\)-block. Exact recovery of the full tripartite covariance occurs only at saturation; off saturation the channel preserves the \(AB\), \(B\), and \(BC\) marginals but not the \(AC\) cross block.

- **[MINOR]** — Theorem 5 discussion / page 5 — “Bregman displacement” is acceptable prose, but it is not a standard single object unless one specifies the potential and orientation. Since the paper uses Burg entropy, say explicitly that \(D_{\rm ld}(\beta\|\alpha)\) is the Bregman divergence generated by \(-\log\det\) at base point \(\alpha\). The identities are correct; the terminology should be anchored.

- **[MINOR]** — §5 Hölder bound / page 12 — the bound \(I_M\le (1/2)N_{\rm total}\sigma_C^2\|\alpha_0^{-1}\|_\infty\) is correct by \(\log\det(I+M)\le\operatorname{tr}M\) plus Schatten Hölder \(|\operatorname{tr}XY|\le\|X\|_1\|Y\|_\infty\). The paragraph should spell out the intermediate \(\log(1+\lambda)\le\lambda\) step, since Hölder alone does not produce the log-det-to-trace comparison.

## Citation / attribution concerns

- The manuscript cites Zhang for Schur complements, Dhillon–Tropp for log-det/Bregman matrix nearness, Bhatia for the Hölder inequality, and Lauritzen for Gaussian conditional independence. These are adequate for the identities under review.

- I could not inspect `references.bib`, so I cannot verify bibliographic completeness or exact reference metadata. If this is submitted to a matrix-analysis-adjacent audience, I would add Horn & Johnson or Bhatia as a general reference near the block inverse / Schur complement identities, not because Zhang is wrong but because these are the canonical matrix-analysis sources readers expect.

- If the paper keeps the phrase “Bregman displacement on the SPD cone,” cite the Burg entropy / log-det divergence source exactly where the phrase first appears, not only in the theorem statement.

## Suggestions (author's discretion)

- Add a small block table after the setup showing, side by side, the abstract \((A,B,C)\) blocks and the VAR(1) blocks. This would reduce the risk created by the overloaded symbol \(A\) for both the block label and the autoregressive matrix.

- In Lemma 9, after correction, include the explicit verification of the \((C,C)\) block:
  \[V_{CB}V_B^{-1}V_{BC}+\operatorname{Cov}(C|B)=V_C.\]
  This one line will prevent the most natural reader objection.

- Consider separating “population identities” from “empirical demonstrations” more visibly. The algebraic core is strong enough; the numerical sweep should be presented as evidence of tightness, not as part of the proof architecture.

- The BIC/MDL and algorithmic-information paragraphs are outside my matrix remit. They are plausible as interpretations, but they broaden the paper substantially. If length pressure arises, the matrix bridge would read more tightly without the algorithmic-Kolmogorov heuristic.

## Confidence

High confidence on the Schur-of-Schur identity, bridge identity, Bregman/log-det constants, incremental-regression formula, KL forward/reverse identities, and operator-norm bound. Medium-high confidence on the abstract Petz covariance action, with the important caveat that the VAR(1) specialisation in `eq:channel_VAR1` is wrong as written. Medium confidence on the cluster-decomposition section because I verified the matrix-gap identification but not the external seam-paper scalar converse. Low confidence on the empirical numerical claims, since I did not run the cited scripts or inspect the missing CSV/data files.
