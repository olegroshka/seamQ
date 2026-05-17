# Referee R2 (stats / econometrics) — round 1 review

**Reviewer profile.** I am a senior mathematical statistician and time-series econometrician, regularly reviewing for JASA, the Annals of Statistics, and the Journal of Econometrics. My expertise centers on multivariate time series, stationary VAR processes, best linear predictors, and structural graphical models. 

**Manuscript version.** `seamqi.tex` (21 pages).

**Overall recommendation.** major revision

[cite_start]**One-paragraph summary in your own words.** The manuscript establishes an algebraic and structural equivalence between a forecast-variance differential in partitioned VAR(1) models (denoted $\sigma^2_C$) and the Markov gap of a Gaussian Petz recovery channel from continuous-variable quantum information (QI) theory[cite: 372, 400]. [cite_start]The core mathematical result demonstrates that the conditional-expectation matrix governing the restricted observer's one-step forecast coincides exactly with the Lami-Hirche-Adesso-Winter (LHAW) Petz channel mean operator[cite: 401, 559]. [cite_start]Building on this, the paper shows that $\sigma^2_C$ is the trace-normalised Petz recovery error minus the innovation-noise marginal [cite: 574, 575][cite_start], and reframes a previously derived cluster decomposition as a per-pair Petz recoverability condition[cite: 662]. [cite_start]For the statistics and econometrics community, the paper's value lies not in proposing new classical estimators or forecasting algorithms, but in building a formal dictionary that allows approximate-recovery bounds from quantum information (e.g., Sutter-Berta-Tomamichel inequalities) to bound classical forecast-variance differentials[cite: 786]. However, the manuscript currently isolates itself from the modern statistical literature on forecast reconciliation and requires clearer boundaries regarding its population-level scope.

## Significance and novelty (statistics angle)

[cite_start]To a statistician, the foundational identity—that the BLP matrix $V_{CB} V_B^{-1}$ can be expressed via a Schur-complement Gaussian conditional expectation—is textbook material, tracing back to Anderson and Cramér[cite: 554, 563]. [cite_start]The author is commendably transparent about this, acknowledging that the novelty is not the statistical object itself, but its identification with the Petz channel mean[cite: 563, 564]. 

The pertinent question is whether this identification yields actionable statistical tools. [cite_start]The immediate payoff presented—Proposition 13—is an elementary Bregman/Hölder upper bound[cite: 773, 775]. [cite_start]The stronger claim of utility rests on importing Sutter-Berta-Tomamichel (SBT) approximate-recovery bounds[cite: 782]. If these QI bounds provide sharper finite-sample or population constraints on hierarchical forecast differentials than classical matrix concentration inequalities, the contribution is highly significant. [cite_start]At present, the paper outlines this bridge but defers the actual Gaussian specialisation of the SBT bounds to future work[cite: 785]. As it stands, the contribution is a mathematically rigorous structural curiosity; it builds the bridge but leaves the heavy statistical traffic for later. It is acceptable as a foundational mapping, provided its limitations and positioning are aggressively clarified.

## Substantive concerns

**MAJOR** — Section 6.5 (Open questions, "Higher-order VAR", page 17) — VAR(1) to VAR(p) hand-wave. 
[cite_start]The manuscript claims the reading "generalises straightforwardly to VAR(p) for $p > 1$" by stacking the history into a $p$-history vector[cite: 815]. This is a severe oversimplification. In VAR(p), the stationary covariance matrix does not simply replicate the VAR(1) block structure; the Lyapunov equation expands into a companion form where the top-left block of the extended state covariance is the marginal covariance, but the off-diagonal blocks involve complex convolutions of the parameter matrices. The exact Schur-complement cancellations that yield $\sigma^2_C$ will be substantially messier and the Petz Markov gap will not map 1:1 without extensive algebraic reconstruction. 
*Resolution:* Remove the claim that this is "straightforward" or provide the explicit extended Lyapunov algebra to prove it.

**MAJOR** — Throughout (e.g., Section 2.3, Section 3.4) — Population vs. Sample ambiguity. 
[cite_start]The manuscript operates entirely on the population stationary covariance $\Sigma_f$[cite: 417, 816]. [cite_start]While Section 6.5 acknowledges finite-sample analysis as open [cite: 816, 817][cite_start], the abstract and introduction heavily frame this around "multivariate time-series forecasting" and "econometric panels" [cite: 363]—realms where $\Sigma_f$ is never known and where sample estimators $\widehat{\Sigma}_f$ dictate forecast variance. 
*Resolution:* Add a single, sharp sentence to the abstract and Section 1.1 stating explicitly that all identities are population-level algebraic equivalences and do not currently account for estimation error.

**MINOR** — Section 3.1, Equation (18) — Notation drift. 
[cite_start]The designation of $(A, B, C)$ for past-LOC, past-REM, and present-REM is clear [cite: 493][cite_start], but the use of the symbol $A$ for both the autoregressive coefficient matrix (e.g., $A\Sigma_f$) [cite: 494] and the block index is occasionally jarring. 
*Resolution:* Clarify the overloading of $A$ early in Section 3.1 or use a different index letter for the block.

## Framing concerns

**BLOCKING** — Section 1.1 / Section 6.1 — Framing against existing literature. 
[cite_start]The manuscript pitches a scenario of a "joint forecaster" vs. a "restricted forecaster" who sees only a subset of the past[cite: 364]. This dynamic is the exact premise of the massive modern literature on forecast reconciliation (e.g., hierarchical forecasting). The paper completely ignores this. 
*Resolution:* The manuscript must explicitly distinguish its forecast-variance differential from reconciliation gains (in the sense of Hyndman, Wickramasuriya, Athanasopoulos). If it is orthogonal, state why. If it is a special case, map it. You cannot publish a paper on partitioned econometric forecasting without defining your relationship to trace-minimization reconciliation.

## Citation / attribution concerns

The complete absence of the hierarchical/grouped time-series forecasting literature is glaring. You must cite Wickramasuriya et al. (2019) "Optimal Forecast Reconciliation for Hierarchical and Grouped Time Series Through Trace Minimization" (JASA) and foundational work by Hyndman and Athanasopoulos. [cite_start]The "restricted vs. joint observer" paradigm [cite: 377] is functionally parallel to base forecasts vs. reconciled forecasts.

## Suggestions (author's discretion)

[cite_start]The numerical sweep in Section 5 (Figure 2) is a nice sanity check [cite: 713][cite_start], but the heuristic explanation for why higher spectral radius $\rho(A)$ correlates with higher symplectic eigenvalues [cite: 751] is slightly loose. Consider framing this explicitly in terms of the spectral density of the VAR(1) process concentrating near frequency zero, rather than "tightening the constraint." 

## Confidence

I am highly confident in the statistical and econometric assessments. I have verified the Lyapunov and Schur complement claims, which are standard in time-series literature. [cite_start]I have taken the LHAW Petz recovery formulas [cite: 476, 506] on faith as accurate representations of the continuous-variable quantum information literature, as per my reviewing instructions.