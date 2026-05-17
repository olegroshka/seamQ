# Referee R1 (quantum information) — round 2 review

**Reviewer profile.** Senior researcher in Gaussian / continuous-variable quantum information, working familiarity with the LHAW log-determinant Markov-gap framework, the Lami–Das–Wilde Gaussian Petz construction, and the Fawzi–Renner / Sutter–Berta–Tomamichel approximate-recoverability inequalities. Round-1 R1 reviewer of the same manuscript.

**Manuscript version.** `seamqi.tex` (round 2 revision, file id `1779048139985_seamqi.tex`, 1563 lines, expected page count ≈ 16–17 with the new cluster-KL material). Git SHA not stated.

**Overall recommendation.** accept with minor corrections.

**One-paragraph summary of what changed.** The revision addresses the round-1 MAJOR positioning concern (relative novelty of Theorems 5, 7, and Corollary 8 against LHAW / LDW / Junge–Renner / Amari / Carlen) by adding an explicit "Relative novelty" paragraph in §1 and an inline literature comparison at the head of §3.1, with appropriate new citations. The round-1 MINOR concern about the $(P^{-1})_{CA}$ derivation in Corollary 8 is now resolved with a full block-inverse computation citing Horn–Johnson. More importantly, the revision adds substantively new theoretical content beyond closing round-1 flags: a "block-aware reading" of the KL identities (§3.1) that distinguishes the LHAW-recovery KL from the abstract Shannon CMI, an explicit "hierarchy of three functionals" on the same Bregman displacement (eq.~hierarchy), and — most consequentially — Theorem 13 (per-pair KL identities + bilinear cluster coupling) and Remarks 14–15 that lift the §4 cluster decomposition into block-aware KL language and observe that the cluster cross-term is a *non-additive* bilinear contraction of per-pair LHAW Schur gaps through the autoregressive matrix. This last is, in my judgment, the most distinctive piece of QI content the paper now contains, and it was not in the round-1 version. With one small technical correction (the Jeffrey-KL uniqueness claim near eq.~hierarchy is overstated; $I_M$ is also invariant under the rescalings in question) and a handful of cosmetic items, I would accept.

## Significance and novelty (QI angle), updated

The round-1 review identified four pieces of QI content (Theorem 5 Bregman duality, Theorem 7 KL identification, Corollary 8 KL asymmetry, Lemma 9 + Theorem 10 explicit channel and operator-norm bound) and noted that of these, Corollary 8 was the cleanest "I have not seen this elsewhere" item. The round-2 revision strengthens the contribution along a different axis: cluster structure.

**Theorem 13 (per-pair KL identities + bilinear cluster coupling)** is the new headline result. Part (a) lifts Theorem 7 / Corollary 8 to a pair-wise statement: for each $(\mathrm{LOC}_j, \mathrm{LOC}_k)$ pair, the seam-cluster matrix $M(\mathrm{LOC}_j, \mathrm{LOC}_k)$ is exactly the LHAW Schur gap of the past-only tripartite covariance $V_{\mathrm{LOC}_j, \mathrm{REM}, \mathrm{LOC}_k}$, the per-pair forward KL equals the per-pair Markov gap $I_M^{(j,k)}$, and the per-pair Jeffrey-KL equals the Mahalanobis-weighted Schur-gap norm. Part (b) records the genuinely interesting observation: the seam-paper cluster cross-term $\sigma^2_{C,\mathrm{cross}}$ is a *bilinear* contraction of the per-pair gaps through the autoregressive coupling $\mathbf{A}_{\mathrm{REM}, \mathrm{LOC}_\cdot}$, and is therefore *not* determined by the per-pair Jeffrey-KLs alone. The proof of (b) constructs the two extreme cases explicitly — amplification by alignment ($\kappa$ small, $c$ large: per-pair KL $\sim \kappa^2$, contracted trace $\sim \kappa c^2$) and cancellation by orthogonality ($\kappa$ large, rows orthogonal: per-pair KL large, contracted trace zero) — which makes the non-additivity concrete.

This is content that LHAW 2017 and LDW 2018 do not address: those papers stop at the tripartite level. Cluster sub-partitions of the tripartite covariance under joint dynamics, with the explicit bilinear cross-term through the autoregressive coupling, are new material to my knowledge. A QI reader looking at recoverability under structured aggregation walks away with a worked example of how the recovery-channel comparison behaves under sub-partitioning of one block — and a clean characterisation of when per-pair recovery is sufficient (Lauritzen d-separation) versus when an irreducible bilinear floor persists.

**The hierarchy of three functionals (eq.~hierarchy)** is a small but valuable expository contribution. Stating $\Ntot\,\sigma^2_C$, $\mathrm{KL}_{\mathrm{sym}}$, and $2I_M$ as the unweighted-trace, Mahalanobis-trace, and log-det functionals of the same SPD displacement $\alpha_0 \to \beta_0$ — and observing that they agree to first order but diverge globally with the conditioning of $\alpha_0$ — gives a reader a clean mental picture. It also motivates the symmetric-KL machine-learning reading.

**The block-aware framing (§3.1 paragraph after Corollary 8)** is the right elevation of Theorem 7. The contrast with the abstract Shannon identity $I(A:C\mid B) = \mathrm{KL}(P_{ABC} \| P_{A\mid B} P_B P_{B\mid C})$ is now made explicit: the Petz-recovery surrogate $\mathcal{R}(V_B)$ preserves the $(A, B)$ and $(B, C)$ marginals exactly, so the KL is an isolated coding cost for the residual seam coupling $\Gamma$ alone, not a mixed score over variance, intra-block, and cross-block disagreements. This is the right way to sell Theorem 7 to a QI audience.

**Net assessment.** Round 1 I assessed the paper as a structural-dictionary contribution with one genuinely new identity (Corollary 8) and a useful operator-norm bound. The revision adds a second genuinely new piece (Theorem 13(b) cluster bilinearity) and improves the framing of the existing content. With the round-1 positioning concerns addressed, the paper is now publishable as-is modulo small corrections below.

## Substantive concerns

**[MINOR] Jeffrey-KL "uniqueness" of invariance claim, near eq.~hierarchy.** §3.1.

The paragraph on the hierarchy of three functionals states: "The Jeffrey-KL is the unique functional of the three that is invariant under invertible block-diagonal rescalings of $(A, C)$ ... $\sigma^2_C$ chases the rescaling, and $I_M$ is invariant only up to an additive determinant constant."

This last clause is incorrect. Under congruence $S = \mathrm{diag}(S_A, I, S_C)$ acting on $V_{ABC}$:
- $\beta_0 \to S_C \beta_0 S_C^\top$, $\alpha_0 \to S_C \alpha_0 S_C^\top$,
- $M = (\beta_0 - \alpha_0)\alpha_0^{-1} \to S_C M S_C^{-1}$ (similarity, since one $S_C^\top$ from $\beta_0 - \alpha_0$ cancels with $S_C^{-\top}$ from $\alpha_0^{-1}$),
- $I_M = \tfrac{1}{2}\log\det(I + M) \to \tfrac{1}{2}\log\det(S_C(I+M)S_C^{-1}) = \tfrac{1}{2}\log\det(I+M)$ (similarity-invariant).

So $I_M$ is exactly invariant under $(A,C)$-block-diagonal congruence, not "invariant only up to an additive determinant constant". The Jeffrey-KL uniqueness claim is therefore overstated: both $I_M$ and the Jeffrey-KL are invariant under this rescaling; only $\sigma^2_C$ is non-invariant.

Resolution: replace "the unique functional of the three that is invariant" with "the unique functional of the three among $\{\sigma^2_C, \mathrm{KL}_{\mathrm{sym}}, I_M\}$ that is invariant under invertible $(A, C)$ rescalings while remaining a trace-functional of $\beta_0 - \alpha_0$" — or more simply, drop the uniqueness claim and state cleanly: "$\sigma^2_C$ chases the rescaling, while both $\mathrm{KL}_{\mathrm{sym}}$ and $I_M$ are invariant." The Jeffrey-KL retains the privileged role of being the *trace-linear* invariant functional, which is the property that matters for the ML-reading.

This correction also has a downstream effect on the "Machine-learning reading" paragraph: the property "scale-invariant under invertible block-diagonal rescalings of $(A, C)$, while $\sigma^2_C$ alone is not" distinguishes Jeffrey-KL and $I_M$ jointly from $\sigma^2_C$, not Jeffrey-KL uniquely. A practitioner choosing between Jeffrey-KL and $I_M$ as a loss must appeal to other properties (closed-form gradient via the recovery channel parameters, penalisation of both KL directions, trace-linear sensitivity that is easier to differentiate than $\log\det$). The author should briefly distinguish the two on those grounds, or note that either is a viable choice.

**[MINOR] Operator-norm-of-block-antidiagonal-symmetric-matrix step.** §3.3, proof of Theorem 10, p. ~10.

Still phrased as "the operator norm of such a block-off-diagonal symmetric matrix is the top singular value $\sigma_{\max}(\Gamma)$". One half-line invoking the Jordan–Wielandt embedding (the eigenvalues of $\begin{pmatrix}0 & \Gamma\\ \Gamma^\top & 0\end{pmatrix}$ are $\pm \sigma_i(\Gamma)$) would tighten the argument. The $B$-block contributes a zero direct summand, so the spectrum of $V_{ABC} - \mathcal{R}(V_B)$ is $\{\pm \sigma_i(\Gamma)\} \cup \{0\}$ and the operator norm is $\sigma_{\max}(\Gamma)$.

**[MINOR] §3.5 algorithmic-CMI remark, still present.** p. 8–9.

The hedging is sufficient and the remark is in the "Coding-cost, model-selection, and information-bottleneck readings" sub-section, which I read in round 1 as tangential to the LHAW Petz-recovery content. I am no longer asking for removal — the round-2 framing of §3.5 now treats it as one of several interpretive remarks alongside MDL/BIC and IB, all clearly labelled. I record it as a "consider trimming" item the author may exercise discretion on, especially given the page count is climbing.

## Framing concerns

**[NEUTRAL] Length budget.** The revision adds Theorem 13, two remarks (14 and 15), the hierarchy display, and the relative-novelty paragraph, plus an expanded scope discussion. By my estimate the paper is now ~16–17 pages, up from ~14. This is still well within Quantum journal's range. If the author wishes to keep page count closer to the original, the algorithmic-CMI remark (~1/3 page) is the easiest cut.

**[NEUTRAL] Block-aware loss design (Remark 15).** The remark is honest about the limitation of the per-pair sum (does not minimise global $\sigma^2_C$ off d-separation, because of the bilinear amplification). This is exactly the right caveat to record, and the suggestion that "cluster-aware structure discovery requires either the global trace $\sigma^2_C$ or an explicit $\sigma^2_{C,\mathrm{cross}}$-targeting term in addition to the per-pair sum" is sound. I appreciate the discipline of recording the practical follow-up without overstating its development. One sentence to consider adding: the bilinear coupling through $\mathbf{A}_{\mathrm{REM}, \mathrm{LOC}_\cdot}$ means an SGD-based cluster-discovery objective will have a non-trivial conditioning structure inherited from the autoregressive matrix, which is a concrete optimisation observation rather than an open question.

## Citation / attribution concerns

The round-2 revision now cites Junge–Renner–Sutter–Tomamichel–Wilde 2018 ([junge2018universal]) in §1 and §5, Amari 2016 ([amari2016infogeom]) in §3 and §5, and Carlen 2010 ([carlen2010trace]) in §5. These were the three additions I asked for in round 1; they are now in place. Other attributions remain correct.

One small follow-up worth considering: the "non-cancellation condition" for the converse direction of Theorem 12 (now reformulated in the round-2 paragraph following the (b)–(d) list) is attributed to the seam paper's T2 corollary and now has a one-line description ("pairwise orthogonal under the relevant $\mathbf{A}_{\mathrm{REM}, \cdot}$ contraction"). The forward-pointer is clear. The reader who does not have the seam paper to hand still has a self-contained sense of what the condition means. This addresses my round-1 minor suggestion (item 2).

## Suggestions (author's discretion)

1. **Add a one-line "what's new" pointer near eq.~hierarchy.** The hierarchy display is the right object to anchor the paper's contribution conceptually. Consider naming it explicitly ("the LHAW Bregman hierarchy" or similar) and pointing the reader to Theorem 13 as the cluster-decomposition of the same hierarchy. This is a small expository upgrade that would help the reader who skims and stops at §3.

2. **Table 1 (block correspondence) is a nice addition.** It is precisely the schematic I asked for in round 1 (item 1 under Suggestions). I would only add: a one-line legend below the table noting that the boldface $\mathbf{A}$ row is the only autoregressive coefficient row in the table and that all other rows are static covariance blocks. This will help a QI reader who is not used to autoregressive bookkeeping.

3. **Remark 14 (non-additivity of $I_M$ vs additive cross-term in trace).** This remark is well-placed and well-stated. Consider one extra sentence: the Jeffrey-KL Mahalanobis trace inherits the trace's additivity (with a Mahalanobis-weighted cross-term), which the remark already notes briefly. Making this fully explicit — i.e. writing out the per-pair Jeffrey-KL + Mahalanobis cross-term decomposition — would close the parallel between the trace and the Jeffrey-KL functionals, and would let the author state cleanly that the cluster decomposition is "additive (with bilinear cross-term) in both $\sigma^2_C$ and Jeffrey-KL, but multiplicative (no clean decomposition) in $I_M$." Currently the second clause is asserted and the first is half-stated. (Optional.)

## Confidence

I verified by hand: (i) the $(P^{-1})_{CA} = -\alpha_0^{-1}\Gamma^\top \mathrm{Cov}(A|B)^{-1}$ derivation in the revised proof of Corollary 8 (now full, with Horn–Johnson citation — clean); (ii) the per-pair identification $M(\mathrm{LOC}_j, \mathrm{LOC}_k) = $ LHAW Schur gap of $V_{\mathrm{LOC}_j, \mathrm{REM}, \mathrm{LOC}_k}$ (direct comparison of the two definitions, correct); (iii) the bilinear-cluster coupling examples in the proof of Theorem 13(b) (both numerical examples check out: $\kappa$-small / $c$-large gives small per-pair KL and large contracted trace; orthogonal-row construction zeroes the trace); (iv) the Jeffrey-KL $(j,k)$ formula (eq.~JKL_per_pair): direct application of Corollary 8 to the pair-wise tripartite, correct; (v) the invariance check for the hierarchy claim — Jeffrey-KL and $I_M$ are both invariant, $\sigma^2_C$ is not (basis for the [MINOR] technical correction above).

I am confident that the round-2 contribution is substantively new and that the paper is publishable in Quantum journal subject to the small correction on the Jeffrey-KL uniqueness claim. The other items in this review are cosmetic.

I did not re-derive the numerical assessment of Theorem 10 — I take it as unchanged from round 1.

I did not check the HARP empirical sub-section in detail; the round-2 version now correctly includes a finite-sample heuristic caveat.

End of round-2 review.
