# Referee R1 (quantum information) — round 1 review

**Reviewer profile.** I am reviewing as a Gaussian / continuous-variable quantum information theorist with familiarity with Petz recovery, Gaussian Markov conditions, log-det conditional mutual information, and bosonic covariance formalisms. My assessment focuses on the correctness and scope of the quantum-information claims; I do not evaluate the econometric motivation beyond internal consistency.

**Manuscript version.** `0cdb42bd-8d8f-4b12-8de4-b4782be45324.pdf`, 21 pages. Git SHA not supplied. I also used the visible manuscript text and equations in the uploaded source bundle where needed, but this review is keyed to the PDF section/equation/page numbering.

**Overall recommendation.** major revision

**One-paragraph summary in your own words.** The manuscript argues that a forecast-variance differential from a partitioned stationary Gaussian VAR(1) can be interpreted through the Gaussian recoverability framework associated with Lami--Hirche--Adesso--Winter (LHAW). The main advertised identification is that the matrix \(V_{CB}V_B^{-1}\) is simultaneously the Gaussian conditional-expectation matrix, the econometric best-linear-predictor forecast matrix, and the mean component of a Gaussian Petz recovery channel. The manuscript further claims that the seam differential \(\sigma_C^2\) is the trace-normalized \((C,C)\)-block recovery error, that the cluster decomposition admits a per-pair Petz-recoverability reading, and that a Burg/log-det Bregman identity relates the trace forecast object to log-det conditional mutual information. The paper is right to notice that the same Schur-complement algebra underlies Gaussian conditioning, regression, and log-det Markov gaps. The manuscript is also commendably explicit that the two-time covariance \(V_{\mathrm{cov}}\) is not generically a bosonic covariance matrix; Section 5's numerical obstruction is an honest limitation rather than an afterthought. However, the current paper repeatedly conflates a conditional mean map, a Gaussian channel, a conditional covariance, and a Petz recovery error. As written, the central claim that \(\sigma_C^2\) is a channel-information-theoretic invariant of a Gaussian Petz recovery channel is not established. A correct and interesting paper may be recoverable if the authors recast the result as a classical-Gaussian Schur-complement / log-det Markov-gap identification and precisely state which part of the Gaussian recovery channel coincides with the restricted observer's forecast.

## Significance and novelty (QI angle)

There is a potentially worthwhile observation here. The matrix \(V_{CB}V_B^{-1}\) is indeed the regression/conditional-mean coefficient for a jointly Gaussian vector, and in Gaussian-channel language it is naturally the gain matrix associated with predicting or reconstructing \(C\) from \(B\). Bringing this into contact with partitioned forecasting could be useful: it may allow tools from Gaussian Markov structure, log-det conditional mutual information, and matrix recovery inequalities to be used as diagnostics for forecast information gaps. The Bregman/log-det identity in §3.5 is also a useful way to prevent the common mistake of treating an unweighted trace as if it were a log-det information quantity.

That said, I do not yet see a secure quantum-information theorem in the present form. Most of the algebra presently shown is classical Gaussian conditioning and Schur-complement manipulation. That is not a fatal criticism: re-skinning can be valuable if it opens new bounds or conceptual tools. But the paper must be exact about what is being re-skinned. At present the manuscript makes stronger claims than the derivations support: it identifies the BLP matrix with "the recovery channel," treats \(Z^\top V_B^{-1}Z\) as a recovered covariance block, and calls \(\operatorname{Cov}(C\mid B)\) a Petz recovery error. These are distinct objects.

The bosonic-lift obstruction in §5 is one of the more honest parts of the manuscript. It prevents a much worse paper: one that simply calls an arbitrary time-series covariance a bosonic Gaussian state. However, once the bosonic interpretation is removed, the remaining framework is no longer a standard continuous-variable quantum-state framework. It is a positive-matrix / classical Gaussian framework with some formal resemblance to Petz recovery. That can still be interesting, but the title, abstract, and main theorem need to be phrased so that Quantum readers do not infer a bosonic CPTP-channel statement where none has been proved.

## Substantive concerns

- **[BLOCKING] — §2.5, Theorem 3; §3.2, Lemma 4; §3.4, Corollary 8 — Recovery from \(V_B\) alone is not the usual Petz recovery statement.**  
  The manuscript repeatedly states that there exists a Gaussian recovery channel \(R_{B\to AC}\) such that \(R_{B\to AC}(V_B)=V_{ABC}\), and later says exact recovery reconstructs \(V_{ABC}\) from \(V_B\). This is not the usual Petz/Markov recovery structure. The recovery map should act on the \(B\)-part while leaving \(A\) intact, schematically
  \[
  (\mathrm{id}_A\otimes R_{B\to BC})(V_{AB}) = V_{ABC}
  \]
  in the exact Markov case. From \(V_B\) alone one cannot reconstruct arbitrary \(A\)-\(B\) and \(A\)-\(C\) correlations unless those correlations are hard-coded into the map. That would be a reconstruction rule parameterized by the target covariance, not a recovery channel in the standard sense.  
  **Resolution:** Restate the LHAW theorem exactly, with the correct domain and codomain. Rewrite every occurrence of "recovering \(V_{ABC}\) from \(V_B\)" unless the authors can quote a precise LHAW construction that really has this form and explain how it avoids the loss of \(A\)-correlations.

- **[BLOCKING] — §3.2, Lemma 4; Figure 1; §3.3 Step 3 — The \((C,C)\)-block of a recovered covariance is confused with the covariance of a conditional mean.**  
  Lemma 4 states
  \[
  [R_{B\to AC}(V_B)]_{CC}=Z^\top V_B^{-1}Z,
  \]
  so that the "recovery-error matrix" is
  \[
  E_C=V_C-Z^\top V_B^{-1}Z=\operatorname{Cov}(C\mid B).
  \]
  But \(Z^\top V_B^{-1}Z\) is the covariance of the conditional mean \(E[C\mid B]\), not the full covariance of a recovered \(C\)-marginal. A genuine Gaussian conditional channel has both a gain and an additive noise:
  \[
  C = V_{CB}V_B^{-1}B+\eta,\qquad
  \operatorname{Cov}(\eta)=V_C-V_{CB}V_B^{-1}V_{BC}.
  \]
  Its output marginal covariance is \(V_C\), not \(V_{CB}V_B^{-1}V_{BC}\). If the channel is exact, its recovered \((C,C)\)-block should match \(V_C\), not the explained covariance.  
  **Resolution:** Give the actual Gaussian Petz/LHAW channel parameters: gain matrix and additive noise matrix. Then identify which component, if any, equals \(V_{CB}V_B^{-1}\). Do not call \(V_C-Z^\top V_B^{-1}Z\) a Petz recovery error unless it is explicitly the channel noise or a defined error functional, not the missing part of a mean-only projection.

- **[BLOCKING] — §3.3, Theorem 5; §6.1; §7 — The restricted observer's forecast is conflated with the full recovery channel.**  
  The equality
  \[
  V_{CB}V_B^{-1}=(A\Sigma_f)_{\mathrm{REM}}(\Sigma_f)_{\mathrm{REM}}^{-1}
  \]
  is a correct Gaussian BLP / conditional-expectation identity. It supports the statement that the restricted observer's one-step forecast is the conditional mean \(E[C\mid B]\). It does not support the stronger statement that "the recovery channel coincides with the restricted-observer one-step forecast operator" unless "coincides" is explicitly restricted to the channel's mean/gain part. A forecast is a conditional mean; a Gaussian channel is a conditional law with gain plus noise.  
  **Resolution:** Define the restricted observer as an information-set-restricted predictor, e.g.
  \[
  \mathcal F^R_{t-1}=\sigma(f_{\mathrm{REM},t-1}),\qquad
  \mathcal F^J_{t-1}=\sigma(f_{t-1}),
  \]
  and state that the conditional-mean/gain part of the relevant Gaussian channel equals the restricted BLP forecast. Remove all formulations saying that the channel itself is the forecast.

- **[BLOCKING] — §3.4, Theorem 7 — \(\sigma_C^2\) is shown to be a conditional-variance gap, not a Petz recovery error.**  
  Theorem 7 proves
  \[
  \sigma_C^2=\frac{1}{N_{\mathrm{total}}}\operatorname{tr}\{\operatorname{Cov}(C\mid B)-(\Sigma_\varepsilon)_{\mathrm{REM}}\}.
  \]
  Since \((\Sigma_\varepsilon)_{\mathrm{REM}}=\operatorname{Cov}(C\mid A,B)\) in the VAR(1), this is the ordinary restricted-vs-joint conditional-variance gap:
  \[
  \sigma_C^2=\frac{1}{N_{\mathrm{total}}}\operatorname{tr}\{\operatorname{Cov}(C\mid B)-\operatorname{Cov}(C\mid A,B)\}.
  \]
  This is valuable but it is not, as written, a Petz recovery-error identity.  
  **Resolution:** Either define a legitimate recovery-error functional whose trace is exactly this quantity, or downgrade the theorem to a Schur-complement / conditional-noise-gap identity. A strong corrected theorem would express the gap as a whitened quadratic norm of the LHAW Schur-saturation gap:
  \[
  \operatorname{Cov}(C\mid B)-\operatorname{Cov}(C\mid A,B)
  =
  \Gamma^\top\, \operatorname{Cov}(A\mid B)^{-1}\,\Gamma,
  \]
  with
  \[
  \Gamma=V_{AC}-V_{AB}V_B^{-1}V_{BC}.
  \]
  This would directly connect \(\sigma_C^2\) to the Markov/Petz saturation gap without misidentifying a conditional covariance as a recovery error.

- **[MAJOR] — §3.5, Theorem 9; Remark 10 — The Bregman/log-det identity is plausible but needs cleaner matrix handling.**  
  The identity
  \[
  I_M(A:C\mid B)=\frac12\log\det(I+\Delta\mathrm{Var}_{\mathrm{REM}}(\Sigma_\varepsilon)_{\mathrm{REM}}^{-1})
  \]
  is the right kind of statement, and the manuscript properly notes that \(\sigma_C^2\) is an unweighted trace while the log-det CMI is weighted by \(\alpha_0^{-1}\). However, the text says \(M=\Delta\mathrm{Var}_{\mathrm{REM}}\alpha_0^{-1}\) "may have arbitrary real eigenvalues but is positive semi-definite in the natural Loewner ordering modulo \(\alpha_0\)." This is imprecise. \(M\) is generally not symmetric, but it is similar to
  \[
  \alpha_0^{-1/2}\Delta\mathrm{Var}_{\mathrm{REM}}\alpha_0^{-1/2}\succeq0,
  \]
  so its eigenvalues are nonnegative real. Also, statements involving Loewner order should be made for the symmetric congruence form, not for \(M\) itself.  
  **Resolution:** Rewrite Theorem 9 using the symmetric matrix
  \[
  \widetilde M=\alpha_0^{-1/2}\Delta\mathrm{Var}_{\mathrm{REM}}\alpha_0^{-1/2}.
  \]
  Then \(\log\det(I+M)=\log\det(I+\widetilde M)\), and all positivity statements become standard.

- **[BLOCKING] — §4.2, Theorem 11(iii) — Scalar cross-term vanishing is not equivalent to pairwise conditional independence without additional assumptions.**  
  Theorem 11 asserts that \(\sigma^2_{C,\mathrm{cross}}=0\) is equivalent to \(M(\mathrm{LOC}_j,\mathrm{LOC}_k)=0\) for all \(j\ne k\), hence to pairwise Petz recoverability. But the displayed cross-term is a signed sum of contractions:
  \[
  \sum_{j\ne k}\operatorname{tr}\{A_{\mathrm{REM},\mathrm{LOC}_j}M_{jk}A_{\mathrm{REM},\mathrm{LOC}_k}^\top\}.
  \]
  Such a scalar can vanish by cancellation or because the \(A\)-blocks annihilate directions in \(M_{jk}\). The manuscript itself reports a negative seed-1001 cross-term, confirming that the terms are not generically nonnegative. Thus the implication from scalar vanishing to all \(M_{jk}=0\) is not established by the formula.  
  **Resolution:** Either import and state the precise assumptions from the seam theorem that make this implication valid, prove a faithfulness/non-cancellation condition, or move the Petz equivalence to the matrix-level condition \(M_{jk}=0\). The per-pair Petz statement is valid for \(M_{jk}=0\); it is not automatically valid for scalar \(\sigma^2_{C,\mathrm{cross}}=0\).

- **[MAJOR] — §4.3 and §6.2, Proposition 13 — Approximate-recovery claims are theorem-by-citation chains.**  
  The manuscript says Sutter--Berta--Tomamichel/Fawzi--Renner-type approximate-recovery bounds control an operator-norm recovery error in terms of \(\sigma_C^2\). This is not proved. The usual approximate-recovery inequalities concern quantum states, relative entropy / fidelity, and recovery maps, not arbitrary non-bosonic positive covariance matrices with a Euclidean operator norm. The manuscript later defers the constants, but the abstract and conclusion present the consequence as if it is already established.  
  **Resolution:** Either supply a precise theorem in the positive-matrix Gaussian setting with explicit norm, constants, channel, and hypotheses, or remove the claim from the abstract/conclusion. A safe current statement is: "Proposition 13 gives a trace/log-det upper bound that suggests, but does not yet establish, quantitative recovery-error bounds."

- **[MAJOR] — §5, numerical Heisenberg-positivity sweep — The bosonic-lift no-go is useful but coordinate-scale dependent.**  
  Treating \(V_{\mathrm{cov}}\) as a bosonic covariance matrix requires a canonical choice of \(q/p\) units and symplectic form. Economic variables have no natural Planck scale or canonical coordinate normalization. The pass rate "28.8%" is therefore not an invariant property of stable VAR(1) processes under arbitrary rescaling of variables or changes of coordinate units. The result is still useful as a warning that the naive lift is not automatic, but it should not be overinterpreted as a universal proportion of a mathematical family.  
  **Resolution:** State the scaling convention explicitly and describe the sweep as evidence against a naive, convention-fixed bosonic identification. Add a short invariance discussion: orthogonal transformations preserving the chosen Euclidean scale are harmless; arbitrary diagonal rescalings are not.

- **[MINOR] — §2.3, Eq. (9) notation — Conditional covariance formula likely has a diagonal-block typo.**  
  Eq. (9) is written in the preliminaries as
  \[
  \operatorname{Cov}(f_{\mathrm{REM},t}\mid f_{\mathrm{REM},t-1})
  =
  (\Sigma_f)_{\mathrm{REM}}-(A\Sigma_f)_{\mathrm{REM}}(\Sigma_f)_{\mathrm{REM}}^{-1}(\Sigma_f A^\top)_{\mathrm{REM}},
  \]
  while the introductory closed form for \(\sigma_C^2\) involves \((A\Sigma_fA^\top)_{\mathrm{REM}}\) before applying the Lyapunov identity. The conditional covariance of present REM given past REM should have \(V_C=(\Sigma_f)_{\mathrm{REM}}\) as the leading term; the forecast-variance differential after subtracting innovation becomes the expression involving \((A\Sigma_fA^\top)_{\mathrm{REM}}\). The manuscript mostly handles this correctly, but the notation \((\cdot)_{\mathrm{REM}}\) is overloaded enough that a reader can lose track.  
  **Resolution:** Introduce explicit \(A,B,C\) covariance notation before Eq. (9) and rewrite the seam expression as conditional variance minus innovation variance.

## Framing concerns

- **[MAJOR] — Abstract and §1.4 — "Channel-information-theoretic invariant" is too strong as currently supported.**  
  The trace \(\operatorname{tr}(\Delta\mathrm{Var})\) is not an information invariant under general invertible coordinate transformations of \(C\). It is invariant under orthogonal transformations in the chosen Euclidean coordinate system, whereas log-det CMI is affine-invariant in a different sense. Calling \(\sigma_C^2\) a channel-information-theoretic invariant risks Markov-gap inflation.  
  **Resolution:** Use "trace functional of the conditional-noise gap" or "trace-normalized Schur-complement displacement" unless the authors define the invariance group precisely.

- **[MAJOR] — Title, abstract, §6.1, §7 — The paper overstates "Petz recovery error" language.**  
  The most defensible result is that the restricted forecast is the mean/gain part of a Gaussian conditional/recovery map, and that \(\sigma_C^2\) is the trace of a conditional-noise gap linked to the log-det Markov gap. The current wording says the forecast variance differential "is" a Petz recovery error and that the recovery channel "coincides" with the restricted forecast. This is the anti-pattern "conflation of channel objects."  
  **Resolution:** Rephrase the headline claim as: "The restricted BLP is the conditional-mean/gain component of the relevant Gaussian recovery map; \(\sigma_C^2\) is the trace-normalized conditional-variance gap between restricted and full-past Gaussian forecast channels."

- **[MINOR] — Use of "state" and "CPTP" outside the bosonic setting.**  
  The manuscript sometimes calls arbitrary positive matrices "tripartite Gaussian states" and refers to a "CPTP Gaussian map" while also emphasizing that no bosonic structure is assumed. In a Quantum submission, "state" and "CPTP" have specific meanings.  
  **Resolution:** Use "classical Gaussian covariance" or "positive covariance matrix" unless a bona fide density operator or bosonic Gaussian state is being discussed. If LHAW uses a generalized positive-matrix channel language, state that terminology explicitly.

- **[MINOR] — "Restricted observer" is good terminology but needs formal definition.**  
  The observer language is useful and should be kept, but it should be defined as a sigma-field restriction, not as a quantum observer.  
  **Resolution:** Define the restricted observer as a predictor measurable with respect to \(\sigma(f_{\mathrm{REM},t-1})\), and the joint observer as measurable with respect to \(\sigma(f_{t-1})\). Then the forecast is the conditional mean under squared-error loss.

## Citation / attribution concerns

- **[BLOCKING] — LHAW theorem statement and numbering must be checked against the source.**  
  The manuscript attributes to LHAW a theorem for arbitrary positive \(V_{ABC}\) with an exact Gaussian recovery channel from \(V_B\) to \(V_{ABC}\). I do not trust this statement as written. The authors must verify the theorem number, scope, and exact recovery-map domain/codomain. If LHAW's result is a log-det conditional mutual information / Markov-chain equivalence for positive matrices, the manuscript should quote it faithfully and not silently import a quantum-channel formulation that requires different objects.

- **[MAJOR] — Approximate recovery references need domain qualification.**  
  Fawzi--Renner and Sutter--Berta--Tomamichel are quantum-state approximate-recovery results. If the manuscript applies them to classical Gaussian covariance matrices not satisfying a bosonic uncertainty relation, the bridge must be explicit. Are the authors using a classical Gaussian relative-entropy theorem, a log-det covariance analogue, or an embedding into density matrices? The present citation chain is not enough.

- **[MAJOR] — Petz/Pitrik and CCR Markov strictness.**  
  §6.3 invokes Petz--Pitrik strictness to argue that bosonic quantum Markov structure is stronger than classical Gaussian conditional independence. This is an important point and should be made more central if correct. It supports the paper's retreat to classical-Gaussian log-det recoverability. The exact theorem statement and assumptions should be summarized, not merely cited.

- **[MINOR] — Classical Gaussian graphical-model references.**  
  The paper cites Lauritzen, which is appropriate. It may also be useful to cite standard Gaussian conditional-independence / Schur-complement references more explicitly near the cluster-decomposition discussion, because much of the paper's substance is classical Gaussian Markov algebra.

## Suggestions (author's discretion)

- Consider reorganizing the main theorem around three distinct objects:
  1. **Mean/gain:** \(G_R=V_{CB}V_B^{-1}\), the restricted BLP coefficient.
  2. **Noise:** \(Q_R=\operatorname{Cov}(C\mid B)\) and \(Q_J=\operatorname{Cov}(C\mid A,B)\).
  3. **Markov saturation gap:** \(\Gamma=V_{AC}-V_{AB}V_B^{-1}V_{BC}\).
  
  Then prove
  \[
  Q_R-Q_J=\Gamma^\top\operatorname{Cov}(A\mid B)^{-1}\Gamma
  \]
  and
  \[
  \sigma_C^2=N_{\mathrm{total}}^{-1}\operatorname{tr}(Q_R-Q_J).
  \]
  This would make the relationship to LHAW's zero-CMI condition much more precise.

- Add a small numerical verification table for the corrected identities: random stable VARs should satisfy the conditional-noise-gap identity and the quadratic Markov-gap identity to machine precision. This is not a substitute for proof, but it will help the response agent and readers see that the corrected theorem is the intended one.

- Use a notation table separating \(V_{AC}-V_{AB}V_B^{-1}V_{BC}\), \(\operatorname{Cov}(C\mid B)\), \(\operatorname{Cov}(C\mid A,B)\), \(I_M(A:C\mid B)\), and \(\sigma_C^2\). The manuscript currently asks the reader to track too many Schur complements with similar visual form.

- The bosonic-lift obstruction would benefit from a short proposition: "There is no coordinate-free canonical bosonic lift of an arbitrary VAR two-time covariance without choosing a symplectic form and scale." This would make the numerical sweep a diagnostic illustration rather than a seemingly universal probabilistic fact.

- If the target remains Quantum, the authors should be explicit about why a classical-Gaussian positive-matrix recoverability result is of interest to the QI community. The best answer is not "because forecasting is quantum-like"; it is "because it exports Gaussian recoverability structure to a non-physics domain and exposes which parts of the formalism survive without bosonic positivity."

## Confidence

I am highly confident in the main objections concerning the conflation of conditional mean, Gaussian channel, conditional covariance, and Petz recovery error. Those issues are visible directly in Lemma 4, Theorem 5, Theorem 7, and the abstract/conclusion. I am moderately confident about the cluster cross-term objection: if the seam paper contains additional non-cancellation assumptions not reproduced here, the authors may be able to rescue the equivalence, but those assumptions must be stated in this manuscript. I did not independently check the LHAW paper line by line during this review, so the authors should verify exact theorem numbering and terminology; however, the manuscript's recovery-from-\(V_B\)-alone formulation is sufficiently suspect that it must be corrected or explicitly justified. I did not review the econometric finite-sample aspects beyond noting that the present paper is population-level.
