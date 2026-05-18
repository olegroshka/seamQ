# Referee R2 (stats / econometrics) — round N review

**Reviewer profile.** I am a senior mathematical statistician and time-series econometrician, with deep expertise in stationary VAR(p) processes, the discrete-time Lyapunov equation, and Gaussian graphical models (particularly the Lauritzen conditional independence framework). I regularly review for the Annals of Statistics, JASA, and JRSS-B.

**Manuscript version.** `seamqi.tex` (source provided) / `seamqi.pdf` (23 pages).

**Overall recommendation.** minor revision

**One-paragraph summary in your own words.** The manuscript formalizes a dictionary mapping classical partitioned VAR(1) forecasting onto the Lami–Hirche–Adesso–Winter (LHAW) Gaussian recoverability framework from quantum information. The core observation rests on the equivalence between the best linear predictor (BLP) coefficient matrix of econometrics, the classical Gaussian conditional expectation matrix, and the LHAW Petz-recovery channel's mean operator. Through this lens, the author demonstrates that the forecast-variance differential ($\sigma^2_C$) at the REMAINDER block and the LHAW log-determinant conditional mutual information ($I_M$) are unweighted-trace and log-determinant functionals, respectively, of a shared Bregman displacement on the symmetric positive-definite cone. Moving beyond algebraic rebranding, the paper leverages the explicit covariance-level LHAW channel to derive an operator-norm upper bound on the recovery error, controlled solely by the scalar $\sigma^2_C$ and the conditioning of the restricted past-LOC covariance. The paper concludes by showing that the cluster-decomposition cross-term operates as a bilinear contraction of per-pair LHAW Schur gaps, providing a structural variance-reduction target that circumvents standard Lauritzen d-separation heuristics. For the classical statistician, the value of the paper lies in importing these explicit operational bounds and metric-aware divergence hierarchies from quantum information to evaluate partial-information forecast efficiency.

## Significance and novelty (statistics angle)

As the author rightfully acknowledges, the Schur-complement identity for the Gaussian conditional expectation ($V_{CB} V_B^{-1}$) is foundational textbook material (e.g., Anderson, Hamilton, Lauritzen). If the paper’s only contribution were pointing out that this matrix is also the LHAW recovery operator, it would be a purely taxonomic exercise of little interest to a statistical audience. 

However, the statistical novelty here is genuine and highly actionable. The primary contribution for an econometrician is Theorem 10. By porting the explicit LHAW Gaussian recovery channel into the VAR(1) setting, the author provides a tight, computable operator-norm bound on the full reconstructed covariance matrix, controlled by the scalar $\sigma^2_C$ and $\lambda_{\max}(\Cov(A|B))$. In classical forecasting, we typically only bound the mean-squared forecast error (a trace functional). Bounding the operator norm of the recovery error uniformly controls the discrepancy of *any* arbitrary linear functional constructed from the partial-information covariance (such as portfolio hedge ratios, betas, or exposure measurements). Furthermore, the bilinear cluster coupling (Theorem 12(b)) reveals how per-pair Schur gaps contract through the autoregressive coupling $\mathbf{A}_{\REM, \LOC_\cdot}$. This demonstrates that $\sigma^2_C$ can be large due to "amplification by alignment" even when individual pairs are nearly d-separated, offering a novel, differentiable block-aware loss function for structural discovery in large VARs that purely graphical / conditional-independence methods would miss. 

## Substantive concerns

**[MAJOR]** — Appendix D / Section 3.5 — Finite-sample regime and the BIC threshold. 
While you correctly state that the theoretical identities are population-level, the empirical application to the HARP panel in Appendix D is statistically reckless as currently presented. You are evaluating a system with $K = 93$ actors, partitioned into $K_{\LOC} = 10$ and $K_{\REM} = 20$ (totaling a 30-dimensional sub-system). You drop the $(A,C)$ block, which contains $n_A n_C = 10 \times 20 = 200$ free parameters. You are doing this on a standardized sample size of $N = 61$. A 30-dimensional sample covariance matrix estimated with 61 observations is heavily ill-conditioned (we are squarely in the Marchenko–Pastur regime). A nested-Gaussian likelihood-ratio $\chi^2$ deviance test with 200 degrees of freedom on $N=61$ samples is mathematically meaningless; standard Wilks' theorem asymptotics fail entirely here. 
*Resolution:* You cannot wave this away as merely "introducing finite-sample bias." The test statistic’s sampling distribution is entirely different in this high-dimensional limit. You must explicitly state that the HARP empirical check operates in a high-dimensional regime ($n_A n_C > N$) where classical BIC thresholds are fundamentally invalid, and that the $28/30$ selection count is a purely descriptive algebraic artifact of the plug-in estimator, not a valid statistical inference.

**[MINOR]** — Proposition 6 (Eq. 13 & 15) — Incremental-forecast decomposition. 
You acknowledge that this is the standard block-matrix re-expression of the conditional mean of a partitioned multivariate normal. However, elevating this to a named "Proposition" titled "Incremental-forecast decomposition" slightly over-eggs a 1930s textbook result. 
*Resolution:* Demote Proposition 6 to a Remark or simply an inline equation block. It is a necessary and highly useful interpretive step for the reader, but styling it as a Proposition implies a level of novel mathematical derivation that is absent.

**[MINOR]** — Appendix C — Algorithmic conditional mutual information. 
While the reduction via Brudno and the Kolmogorov-Levin chain rule is mathematically correct, the premise of i.i.d. sampling from the stationary tripartite distribution of a VAR(1) destroys the very time-series structure that defines the process. You acknowledge that the true trajectory-level version is degenerate ($c_t = b_{t+1}$). 
*Resolution:* To a statistician, an asymptotic AIT result that requires breaking the time-series dependence to avoid degeneracy is a mere theoretical curiosity. Consider shortening this appendix significantly or explicitly bracketing it as a purely theoretical translation for the computer-science/AIT reader, as it provides no actionable finite-sample estimator for the econometrician.

## Framing concerns

**[MINOR]** — Remark 4 — "Three names for one matrix". 
You state: "(i) the Gaussian conditional-expectation matrix (probability theory...); (ii) the best linear predictor coefficient (econometrics...); (iii) the conditional-mean / gain operator of the LHAW Gaussian recovery channel... three traditions that have been studied in parallel rather than in communication". 
This framing is slightly historically inaccurate. Probability theory and econometrics have not been "in parallel rather than in communication" on this point; the equivalence of the Gaussian conditional expectation and the BLP has been universally unified in introductory statistics and econometrics curricula for over half a century. 
*Resolution:* Rephrase to clarify that traditions (i) and (ii) are already fully unified, and the novel contribution is identifying that tradition (iii)—quantum information and positive-matrix recoverability—shares this exact same Schur-complement operator. 

**[MINOR]** — Section 2 / Table 1 — Overloading of $A$ and $\mathbf{A}$. 
You explicitly warn the reader about the typographic distinction between the italic block label $A$ and the boldface autoregressive coefficient matrix $\mathbf{A}$. While the warning is appreciated and technically disambiguates the text, it introduces persistent visual friction. 
*Resolution:* I will not block the paper on this, but standardizing the autoregressive coefficient to $\Phi$ or $A_1$ (following Lütkepohl or Hamilton conventions) would instantly resolve the cognitive load of squinting at equations to check if a matrix is bolded.

## Citation / attribution concerns

Your positioning relative to the hierarchical forecasting literature is accurate and crisp. Section 5 rightly notes that the "restricted-vs-joint observer" framework is conceptually distinct from forecast reconciliation (where base forecasts are aggregated subject to additive constraints). The citations to Hyndman (2011) and Wickramasuriya (2019) are appropriate. You successfully distinguish an information-set restriction (hiding the LOCAL block) from a constraint-based forecast combination. No further citations are required here.

## Suggestions (author's discretion)

- In the Bregman duality proof (Theorem 5), the reliance on the Mercator series expansion $\log\det(I + M) = \tr[M] - \frac{1}{2}\tr[M^2] + O(\|M\|^3)$ is elegant. It might be pedagogically useful to explicitly state that the second-order term $\frac{1}{2}\tr[M^2]$ represents the Fisher Information metric (the trace of the squared Mahalanobis distance) locally, linking the log-det KL divergence directly to Fisher geometry for the statistical reader.
- For the operator-norm bound in Theorem 10, the Loewner inequality step ($Cov(A|B)^{-1} \succeq \lambda_{\max}(Cov(A|B))^{-1}I$) is the primary source of slackness for highly anisotropic past-LOC covariances. Mentioning whether whitening the data pre-analysis (to drive the conditioning number toward 1) alters the physical interpretation of the trace functional might be a useful sentence for practitioners.

## Confidence

High. I have carefully checked the VAR(1) properties, the Schur-complement matrix algebra, the conditional expectation reductions, and the boundary relative to the hierarchical forecasting literature. I have taken the specific operational properties of the LHAW Gaussian Petz recovery channel as given from the quantum-information literature, trusting they map to the classical Gaussian covariance structures exactly as stated in the text.
