# Referee R2 (stats / econometrics) — round N review

**Reviewer profile.** Mathematical statistician and time-series econometrician. Expertise in multivariate time series analysis, stationary VAR processes, best linear predictors, and Gaussian graphical models.

**Manuscript version.** `seamqi.tex` (Updated Git Revision), ~14 pages.

**Overall recommendation.** minor revision

**One-paragraph summary in your own words.** The manuscript constructs a formal mathematical dictionary between the econometrics of partitioned VAR(1) processes and the Lami-Hirche-Adesso-Winter (LHAW) quantum information recoverability framework. It establishes that the best linear predictor (BLP) coefficient matrix is mathematically identical to the conditional-mean operator of the LHAW Gaussian Petz recovery channel. In this updated version, the author heavily leverages Kullback-Leibler divergence identities to demonstrate that the LHAW Markov gap is exactly the forward KL divergence from the true tripartite Gaussian to its block-aware Petz approximation. Furthermore, the paper establishes a hierarchy of metric-aware variance functionals (unweighted trace, Mahalanobis trace / Jeffrey-KL, and log-det $I_M$), and extends this to a cluster decomposition showing that block-wise conditional independence metrics couple via a bilinear cross-term determined by the autoregressive matrix. The paper concludes by suggesting the symmetric KL divergence as a block-aware loss function for structural discovery in representation learning.

## Significance and novelty (statistics angle)

The mathematical foundation of this paper relies on standard Schur complement identities and Gaussian conditional expectation. However, the introduction of the Kullback-Leibler identities fundamentally elevates the statistical utility of the manuscript. While the abstract graphical-model identity $I(A:C|B) = \text{KL}(P_{ABC} \| P_{A|B} P_B P_{B|C})$ is standard, the explicit construction via the block-aware Petz recovery channel is highly instructive. To a statistician, identifying the asymmetry of the reverse KL as the Burg/log-det Bregman divergence (Corollary 8) is an elegant, non-standard formulation that directly bridges information geometry with time-series forecast variances. 

The most actionable classical contribution is the block-aware machine learning reading (Remark 14 and §3.1). By demonstrating that the symmetric (Jeffrey) KL divergence equals the Mahalanobis-weighted forecast-variance differential, the author provides a concrete, differentiable loss function for graphical VAR modelers. Furthermore, the cluster decomposition (Theorem 12) provides immediate intuition for why pairwise Lauritzen d-separation does not guarantee global informational redundancy, cleanly formalizing the concepts of "amplification by alignment" versus "cancellation by orthogonality." This provides a rigorous analytical framework for network econometricians dealing with highly coupled multi-actor panels.

## Substantive concerns

**[MINOR]** — §3.2 / §5 — **Population vs. sample boundary.** The manuscript specifies that all derivations are population-level statements evaluated on the stationary covariance $\Sigma_f$. However, the "Empirical check on the HARP panel" paragraph freely substitutes sample estimators $\widehat{I_M}$ and $\widehat{\sigma^2_C}$ into these population identities. The text notes that $\widehat{\sigma^2_C}$ coincides "exactly" with the per-actor mean $\Delta R^2$ under standardization—an algebraically true consequence of the normalization when marginal variances are strictly $1$. Section 5 rightly notes that finite-sample propagation is open, but Section 3.2 should explicitly temper the empirical findings by acknowledging that this is a direct plug-in heuristic lacking finite-sample bias corrections for the trace functionals.
*Resolution:* Add a brief disclaimer in §3.2 clarifying that the HARP evaluation acts as a direct plug-in and reference the finite-sample limitation discussed in §5.

**[MINOR]** — §4 (Remark 14) — **ML Objective coherence.** The author proposes $\sum \text{KL}_{\text{sym}}^{(j,k)}$ as a differentiable penalty for cluster discovery, but immediately notes in Theorem 12(b) that minimizing the per-pair sum does not minimize the global $\sigma^2_C$ due to the irreducible bilinear cross-term. If the ultimate goal is variance reduction, it is slightly contradictory to highlight a loss function that theoretically ignores the cross-coupling. 
*Resolution:* Clarify whether the per-pair Jeffrey-KL is proposed as a structural regularization penalty (to force sparsity/d-separation) or if a hybrid loss incorporating the explicit $\sigma^2_{C,\text{cross}}$ trace is strictly necessary for practical representation learning.

## Framing concerns

**[MINOR]** — §3.1 (Proposition 6) — **Notation of random variables vs. block labels.** The author has excellently resolved the overloading of the $A$ matrix by introducing the boldface $\mathbf{A}$ for the autoregressive coefficient. However, a slight typographical imprecision remains in statistical notation. In Equation (13) and surrounding text, italic $A, B, C$ are used simultaneously as block index labels (e.g., $V_{CB}$) and as the realized random vectors themselves (e.g., $V_{CB} V_B^{-1} B$). 
*Resolution:* While context makes it readable, standard econometric styling would prefer lowercase letters (e.g., $a, b, c$ or explicitly $f_{\text{REM}, t-1}$) when denoting the conditioning random vectors to separate them from the block subset indices.

## Citation / attribution concerns

The author correctly identifies and isolates the present research from the hierarchical forecast reconciliation literature, appropriately citing Hyndman 2011 and Wickramasuriya 2019. 

The addition of the information geometry citations (Amari 2016, Dhillon & Tropp 2007) perfectly anchors the Bregman and KL divergence claims. The explicit acknowledgement that the KL identity is the classical-Gaussian analogue of quantum approximate-recovery (Fawzi-Renner, Sutter-Berta-Tomamichel) ensures accurate cross-disciplinary attribution.

## Suggestions (author's discretion)

The explicit hierarchy of the three functionals (Equation 19) is a superb pedagogical tool. Consider referencing this hierarchy earlier in the introduction when first defining the bridge. It immediately grounds the reader by showing exactly how the unweighted trace, the Mahalanobis trace, and the log-det interact.

## Confidence

High. I have carefully checked the discrete Lyapunov logic, the Schur complement factorizations, and the nested-Gaussian deviance formulations. The addition of the KL divergence algebra (Corollary 8 and Theorem 12) is mathematically sound under the stated Gaussian Petz recovery definitions. The classical statistics foundations are utilized correctly and fairly represented without overclaiming basic covariance algebra as novel discoveries.