# Referee R2 (stats / econometrics) — round 4 review

**Reviewer profile.** I am a senior mathematical statistician and time-series econometrician, with deep expertise in stationary VAR(p) processes, the discrete-time Lyapunov equation, and Gaussian graphical models (particularly the Lauritzen conditional independence framework). I regularly review for the Annals of Statistics, JASA, and JRSS-B.

**Manuscript version.** `seamqi.pdf` (26 pages).

**Overall recommendation.** accept

**One-paragraph summary in your own words.** The manuscript formalizes a dictionary mapping classical partitioned VAR(1) forecasting onto the Lami–Hirche–Adesso–Winter (LHAW) Gaussian recoverability framework from quantum information. The core observation rests on the equivalence between the best linear predictor (BLP) coefficient matrix of econometrics, the classical Gaussian conditional expectation matrix, and the LHAW Petz-recovery channel's mean operator. Through this lens, the author demonstrates that the forecast-variance differential ($\sigma^2_C$) at the REMAINDER block and the LHAW log-determinant conditional mutual information ($I_M$) are unweighted-trace and log-determinant functionals, respectively, of a shared Bregman displacement on the symmetric positive-definite cone. Moving beyond algebraic rebranding, the paper leverages the explicit covariance-level LHAW channel to derive an operator-norm upper bound on the recovery error, controlled solely by the scalar $\sigma^2_C$ and the conditioning of the restricted past-LOC covariance. The paper concludes by showing that the cluster-decomposition cross-term operates as a bilinear contraction of per-pair LHAW Schur gaps. The author has successfully addressed previous rounds of review by correctly situating classical regression theory and strictly bounding the finite-sample empirical claims.

## Significance and novelty (statistics angle)

The author has successfully clarified the novelty boundary. By explicitly acknowledging in Remark 4 that the equivalence between the Gaussian conditional expectation and the BLP is universally unified in classical regression theory, the paper appropriately highlights its true contribution: identifying that the quantum information and positive-matrix recoverability traditions share this exact same Schur-complement operator. 

The primary statistical novelty remains highly actionable: Theorem 10. By porting the explicit LHAW Gaussian recovery channel into the VAR(1) setting, the author provides a tight, computable operator-norm bound on the full reconstructed covariance matrix, controlled by the scalar $\sigma^2_C$ and $\lambda_{\max}(\Cov(A|B))$. Bounding the operator norm of the recovery error uniformly controls the discrepancy of arbitrary linear functionals constructed from the partial-information covariance (such as portfolio hedge ratios, betas, or exposure measurements). The author's handling of the VAR(p) extension in Section 5 is also a welcome clarification, properly acknowledging the structural complexity of explicitly mapping the companion-form blocks.

## Substantive concerns

None blocking. The author has engaged seriously with the previous rounds of feedback, particularly regarding the statistical validity of the empirical application.

- **[MINOR]** — Appendix D — Finite-sample propagation. The author has appropriately bounded the claims regarding the HARP empirical check. By explicitly stating that the test operates in the Marchenko-Pastur regime where classical Wilks-style asymptotics fail, the text correctly brackets the test as a "purely descriptive algebraic artifact" rather than a valid high-dimensional inference. This perfectly resolves the population vs. sample ambiguity.
- **[MINOR]** — Appendix C — Algorithmic CMI. The appendix effectively contextualizes the theoretical translation for the algorithmic information theory audience. The "Audience and scope" disclaimer and the acknowledgement that the single-trajectory version is degenerate due to the shift overlap ($c_t = b_{t+1}$) correctly preserves the time-series boundary for statistical readers.

## Framing concerns

- **[MINOR]** — Section 2 / Table 1 — Overloading of $A$ and $\mathbf{A}$. The visual friction of using italic $A$ for the block label and boldface $\mathbf{A}$ for the autoregressive coefficient remains in this version. The author provides sufficient warning to the reader in Table 1 and Section 2. While I maintain that adopting Lütkepohl's $\Phi$ or Hamilton's $A_1$ would be structurally cleaner, the current notation is rigorously defined and consistently applied, so I will not block acceptance over it.

## Citation / attribution concerns

The positioning relative to the hierarchical forecasting literature is crisp and mathematically accurate. Section 5 rightly notes that the "restricted-vs-joint observer" framework is conceptually distinct from forecast reconciliation. The citations to Hyndman (2011) and Wickramasuriya (2019) are appropriate and adequately distinguish an information-set restriction from a constraint-based forecast combination. 

## Suggestions (author's discretion)

- In the numerical assessment of the operator-norm bound (Appendix E), the observation that the Frobenius norm intermediate bound ($||\Gamma||_F$) accounts for most of the residual slackness (median 1.27 vs 1.63 total) is an excellent pedagogical addition. The author might briefly note whether this tight tracking of the Schatten step is expected to hold universally across more extreme anisotropic VAR(1) generation methods, or if it is a specific feature of the current sampling distribution.

## Confidence

High. I have reviewed the structural revisions, the Schur-complement matrix algebra, and the boundary condition updates regarding the finite-sample empirical claims and the AIT subsampling arguments. The manuscript is mathematically rigorous and its claims are appropriately bounded.
