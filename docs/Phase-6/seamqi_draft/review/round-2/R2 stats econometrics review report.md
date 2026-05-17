# Referee R2 (stats / econometrics) — round N review

**Reviewer profile.** Mathematical statistician and time-series econometrician. Expertise in multivariate time series analysis, stationary VAR processes, best linear predictors, and Gaussian graphical models.

[cite_start]**Manuscript version.** `seamqi.pdf` / `seamqi.tex`, 14 pages[cite: 580].

**Overall recommendation.** minor revision

[cite_start]**One-paragraph summary in your own words.** The manuscript constructs a formal mathematical dictionary between the econometrics of partitioned VAR(1) processes and the Lami-Hirche-Adesso-Winter (LHAW) quantum information recoverability framework[cite: 3, 220]. [cite_start]It establishes that the best linear predictor (BLP) coefficient matrix, familiar to statisticians as the Gaussian conditional-expectation operator, is mathematically identical to the conditional-mean operator of the LHAW Gaussian Petz recovery channel[cite: 3, 60, 61, 219, 314]. [cite_start]Using this bridge, the author demonstrates that the forecast-variance differential ($\sigma^2_C$) of a restricted past-observation set is the unweighted-trace analog of the LHAW log-determinant conditional mutual information ($I_M$) evaluated over a shared Bregman displacement[cite: 4, 66, 68, 221, 321, 323]. [cite_start]Furthermore, the paper provides a specific operator-norm bound on the recovery channel's reconstruction error, controlled strictly by $\sigma^2_C$ and the conditioning of the past-local residual covariance[cite: 6, 223]. [cite_start]For classical statisticians, the paper repackages familiar Gaussian conditioning structures (such as the incremental-forecast decomposition [cite: 82, 336] [cite_start]and Lauritzen d-separation [cite: 195, 517][cite_start]) into QI terminology, proposing a finite-sample BIC threshold for determining when restricted-past models are favorable[cite: 126, 403].

## Significance and novelty (statistics angle)

[cite_start]The mathematical foundation of this paper relies heavily on standard Schur complement identities and Gaussian conditional expectation[cite: 15, 49, 241, 292]. [cite_start]The author is honest about this, explicitly noting that the core matrix analytics have been known since the 2000s [cite: 15, 241] and avoids rebranding classical multivariate theory as a novel discovery. [cite_start]To a statistician, isolating an incremental forecast signal via block matrix inversion (Proposition 6) [cite: 82, 88, 336, 348] [cite_start]or calculating a Burg/log-determinant Bregman divergence between conditional covariances [cite: 66, 70, 321, 325] are standard exercises under different nomenclature. 

However, the genuine novelty lies in the structural mapping to the QI LHAW framework and the resulting bounds. [cite_start]The explicit translation of the LHAW channel into a VAR(1) state space (Lemma 9) [cite: 151, 435] [cite_start]and the subsequent operator-norm bound (Theorem 10) [cite: 161, 449] provide a rigorously established bridge that may inspire cross-disciplinary methodologies. [cite_start]From a purely practical time-series perspective, the most actionable classical contribution is the MDL/BIC threshold logic (Section 3.2), which maps the LHAW Markov gap into a standard likelihood-ratio $\chi^2$ deviance threshold scaled by a BIC penalty[cite: 126, 128, 403, 407]. While the statistical tools are not new to our field, the identification across disconnected literatures is executed cleanly and provides a useful operational lens for network and information-theoretic VAR modelers.

## Substantive concerns

[cite_start]**[MAJOR]** — §3.2 / §5 — **Population vs. sample boundary and empirical substitution.** The manuscript clearly specifies that all derivations are population-level statements evaluated on the stationary covariance $\Sigma_f$[cite: 9, 207, 226, 533]. [cite_start]However, the "Empirical check on the HARP panel" paragraph freely substitutes sample estimators $\widehat{I_M}$ and $\widehat{\sigma^2_C}$ into these population identities[cite: 131, 134, 410, 413]. [cite_start]The text states that $\widehat{\sigma^2_C}$ coincides "exactly" with the per-actor mean $\Delta R^2$ under standardization[cite: 134, 413]. [cite_start]While this is an algebraically true consequence of the normalization $\Ntot \cdot \sigma^2_C = \sum_i \Delta(\sigma_i^2)$ when marginal variances are strictly $1$[cite: 134, 413], applying population bounds to sample data invites finite-sample drift. [cite_start]Section 5 rightly notes that finite-sample propagation is open[cite: 207, 208, 534], but Section 3.2 needs to explicitly temper the empirical findings by acknowledging that this is a direct plug-in substitution lacking finite-sample bias corrections for the trace functionals.
*Resolution:* Add a sentence in §3.2 clarifying that the HARP evaluation acts as a direct plug-in heuristic and formally reference the limitation regarding empirical covariance noise discussed in §5.

[cite_start]**[MINOR]** — §3.3 / Theorem 10 — **Operational utility for classical forecasting.** The operator-norm bound on the recovery error is highlighted as an operational result[cite: 168, 458]. While structurally sound, bounding the operator norm of a $(A, C)$ block discrepancy ($\| \Gamma \|_{\text{op}}$) is not a standard optimization target in classical time series, where mean-squared forecast error reigns. 
*Resolution:* Provide brief commentary connecting why bounding this specific operator norm matters for downstream statistical inference or estimation tasks.

## Framing concerns

[cite_start]**[MINOR]** — §2 — **Notation overloading.** The paper acknowledges the dual use of $A$ as both the "past-LOC" block index and the autoregressive coefficient matrix [cite: 26, 258][cite_start], claiming "context disambiguates"[cite: 27, 259]. [cite_start]While largely true, it introduces friction during matrix derivations, particularly in equations like (13) and (14) where block matrices like $V_{AB}$ mix with conditioning vectors[cite: 83, 86, 337, 342]. 
*Resolution:* Adopt a standard typographic distinction, such as boldface $\mathbf{A}$ for the autoregressive matrix, to eliminate parsing friction.

## Citation / attribution concerns

[cite_start]The author correctly identifies and isolates the present research from the hierarchical forecast reconciliation literature [cite: 209, 536][cite_start], appropriately citing Hyndman 2011 and Wickramasuriya 2019[cite: 575, 577]. [cite_start]The acknowledgment that $\sigma^2_C$ limits the information set rather than reconciling additive aggregation constraints [cite: 209, 538] successfully circumvents a common time-series anti-pattern. 

[cite_start]The reference to Lütkepohl (2005) [cite: 252, 552] is appropriate for the VAR(1) foundation. [cite_start]Consider referencing standard literature on structural VAR testing alongside the MDL/BIC derivation [cite: 126, 403] to ground the nested likelihood-ratio analogy firmly in econometrics.

## Suggestions (author's discretion)

[cite_start]The incremental-forecast decomposition (Proposition 6) [cite: 82, 336] is the strongest conceptual anchor for an econometrics audience. Consider referencing this regression-theory decomposition earlier in the introduction to ground the matrix identities before advancing to the quantum-information specific definitions of Petz recovery channels. 

## Confidence

High. I have carefully checked the discrete Lyapunov logic, the Schur complement factorizations, and the nested-Gaussian deviance formulations for the BIC threshold. I have verified that the classical statistics foundations are correctly utilized and fairly represented. I have evaluated the quantum-information claims strictly as mathematical matrix-level identities based on the referenced LHAW definitions.