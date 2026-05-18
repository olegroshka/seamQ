# Referee R2 (stats / econometrics) — round 3 review

**Reviewer profile.** I am a senior mathematical statistician and time-series econometrician, with deep expertise in stationary VAR(p) processes, the discrete-time Lyapunov equation, and Gaussian graphical models (particularly the Lauritzen conditional independence framework). I regularly review for the Annals of Statistics, JASA, and JRSS-B.

**Manuscript version.** `seamqi.tex` (source provided) / `seamqi.pdf` (23 pages).

**Overall recommendation.** accept

**One-paragraph summary in your own words.** The manuscript formalizes a dictionary mapping classical partitioned VAR(1) forecasting onto the Lami–Hirche–Adesso–Winter (LHAW) Gaussian recoverability framework from quantum information. The core observation rests on the equivalence between the best linear predictor (BLP) coefficient matrix of econometrics, the classical Gaussian conditional expectation matrix, and the LHAW Petz-recovery channel's mean operator. Through this lens, the author demonstrates that the forecast-variance differential ($\sigma^2_C$) at the REMAINDER block and the LHAW log-determinant conditional mutual information ($I_M$) are unweighted-trace and log-determinant functionals, respectively, of a shared Bregman displacement on the symmetric positive-definite cone. Moving beyond algebraic rebranding, the paper leverages the explicit covariance-level LHAW channel to derive an operator-norm upper bound on the recovery error, controlled solely by the scalar $\sigma^2_C$ and the conditioning of the restricted past-LOC covariance. The paper concludes by showing that the cluster-decomposition cross-term operates as a bilinear contraction of per-pair LHAW Schur gaps. The author has successfully addressed previous rounds of review by correctly situating classical regression theory and strictly bounding the finite-sample empirical claims.

## Significance and novelty (statistics angle)

The author has successfully clarified the novelty boundary. By explicitly acknowledging in Remark 4 that the equivalence between the Gaussian conditional expectation and the BLP is universally unified in classical regression theory, the paper appropriately highlights its true contribution: identifying that the quantum information and positive-matrix recoverability traditions share this exact same Schur-complement operator. 

The primary statistical novelty remains highly actionable: Theorem 10. By porting the explicit LHAW Gaussian recovery channel into the VAR(1) setting, the author provides a tight, computable operator-norm bound on the full reconstructed covariance matrix, controlled by the scalar $\sigma^2_C$ and $\lambda_{\max}(\Cov(A|B))$. Bounding the operator norm of the recovery error uniformly controls the discrepancy of arbitrary linear functionals constructed from the partial-information covariance (such as portfolio hedge ratios, betas, or exposure measurements). The author's handling of the VAR(p) extension in Section 5 is also a welcome clarification, properly tracking the dimension scaling $n_A n_C = (p K_{\LOC}) K_{\REM}$ required for the state-space stacked past vectors.

## Substantive concerns

None blocking. The author has engaged seriously with the previous round of feedback, particularly regarding the statistical validity of the empirical application.

- **[MINOR]** — Appendix D — The high-dimensional regime. The author correctly added the necessary statistical caveats, explicitly noting that a 30-dimensional sample covariance matrix estimated with 61 observations sits squarely in the Marchenko–Pastur regime where classical Wilks-style $\chi^2$ asymptotics fail. Bracketing the $28/30$ selection count as a "purely descriptive algebraic artifact" rather than a valid model-selection inference completely resolves my previous major concern. 
- **[MINOR]** — Appendix C — Algorithmic CMI. The addition of the "Audience and scope" disclaimer is appreciated. By explicitly warning the statistical reader that the i.i.d.-sampling hypothesis breaks the time-series dependence and that this is not an econometric finite-sample estimator, the theoretical translation is preserved for the AIT audience without misleading the econometric practitioner.

## Framing concerns

- **[MINOR]** — Section 2 / Table 1 — Overloading of $A$ and $\mathbf{A}$. The visual friction of using italic $A$ for the block label and boldface $\mathbf{A}$ for the autoregressive coefficient remains. The author has elected to keep it and provides sufficient warning to the reader. While I still believe adopting Lütkepohl's $\Phi$ or Hamilton's $A_1$ would be cleaner, the current notation is rigorously defined and I will not block acceptance over it.

## Citation / attribution concerns

The positioning relative to the hierarchical forecasting literature remains crisp and accurate. The distinction between an information-set restriction (hiding the LOCAL block) and a constraint-based forecast combination (reconciliation) is well-handled. 

## Suggestions (author's discretion)

- In the operator-norm recovery-error bound (Theorem 10), the discussion of the two independent slack steps (the Schatten step and the Loewner step) is an excellent pedagogical addition. The author might briefly note in the main text whether the empirical observation that the Schatten step accounts for most of the residual slackness is expected to hold universally or if it is an artifact of the specific isotropic generation of the VAR(1) instances in the numerical sweep. 

## Confidence

High. I have reviewed the structural revisions, the Schur-complement matrix algebra, and the boundary condition updates regarding the finite-sample empirical claims and the AIT subsampling arguments. The manuscript is mathematically rigorous and its claims are appropriately bounded.
