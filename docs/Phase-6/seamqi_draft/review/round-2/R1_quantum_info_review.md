# Referee R1 (quantum information) — round 1 review

**Reviewer profile.** Senior researcher in Gaussian / continuous-variable quantum information, with working familiarity with the LHAW log-determinant Markov-gap framework (Lami–Hirche–Adesso–Winter 2017), the Lami–Das–Wilde Gaussian Petz construction (2018), and the Fawzi–Renner / Sutter–Berta–Tomamichel approximate-recoverability inequalities. I have refereed for Quantum journal previously and have published on bosonic Gaussian state recoverability.

**Manuscript version.** `seamqi.pdf`, 14 pages including references and one figure. LaTeX source supplied. Git SHA not stated in the PDF metadata.

**Overall recommendation.** minor revision.

**One-paragraph summary in your own words.** The paper identifies the forecast-variance differential σ²_C from the author's companion econometrics paper (a per-actor trace of a Schur-complement difference of two conditional covariances on a stationary partitioned VAR(1)) with the LHAW Schur-saturation gap Γ of the past-past-future tripartite covariance, via a clean trace identity (Theorem 3). On top of this bridge it lays out four further structural results: a Bregman / log-determinant duality between σ²_C and the LHAW log-det CMI I_M on a common SPD displacement α_0 → β_0 (Theorem 5); an exact KL identification of I_M with the relative entropy from the true tripartite covariance V_ABC to its Gaussian Petz recovery R(V_B) (Theorem 7); a closed form for the KL asymmetry as the log-det Bregman divergence of Theorem 5 (Corollary 8); and an explicit covariance-level Gaussian recovery channel for partitioned VAR(1) with an operator-norm recovery-error bound controlled by σ²_C and the conditioning of Cov(A|B) (Lemma 9, Theorem 10). The paper is honest that it does not strengthen the construction to a bosonic state on K modes — Heisenberg positivity fails for most stable VAR(1) instances — and that a full SBT / FR specialisation to the classical-Gaussian case is left for future work. For the QI community the value is a clean classical-Gaussian / positive-matrix dictionary between econometric forecast-variance functionals and LHAW Petz recoverability, together with a small handful of identities (Theorems 5, 7, Corollary 8) that I believe are not all explicit in LHAW, LDW, or the downstream recoverability literature — though some are close enough that the paper should explicitly check.

## Significance and novelty (QI angle)

The QI content of the paper is honest in its claims: it sits entirely inside the positive-matrix LHAW framework (Theorem 1 / LHAW 2017 Theorem 2, which holds for arbitrary V_ABC ≻ 0 and does not require symplectic structure), and does not attempt a bosonic strengthening. The §5 scope note correctly discloses that the multimode Heisenberg-positivity constraint V_cov + (i/2)Ω ⪰ 0 fails for the majority of stable VAR(1) instances in the natural-units convention. Given this scope, the question for a Quantum journal referee is whether the paper produces non-trivial QI content beyond a translation exercise.

I think it does, on four counts. First, Theorem 7 (the KL between V_ABC and its Petz approximation equals the LHAW log-det CMI exactly) is the classical-Gaussian / positive-matrix analogue of well-known approximate-recoverability inequalities (FR 2015, SBT 2017, Wilde 2015). Equality holds because the Petz channel is by construction the saturating channel; the proof is a two-step block-trace + Schur-determinant calculation. Whether this exact identity is *new* depends on a literature check (see Substantive concerns below); but at minimum it is a clean explicit statement of an identity that is at most implicit in LHAW / LDW.

Second, Corollary 8 (the KL asymmetry KL(R(V_B) ‖ V_ABC) − KL(V_ABC ‖ R(V_B)) equals the log-det Bregman divergence D_ld(β_0 ‖ α_0)) is a genuinely pretty identity that I have not seen elsewhere. The proof rests on computing (P⁻¹)_{CA} via iterated Schur complements; the result identifies three concrete relative-entropy quantities (forward KL, reverse KL, symmetric/Jeffrey KL) with three functionals of the SPD displacement (the log-det functional I_M, I_M + D_ld, and tr[M]). The Jeffrey-KL = tr[ΔVar_REM α_0⁻¹] reading is a natural Mahalanobis-weighted partner of the unweighted-trace σ²_C of the seam paper, and the ML-implication paragraph after the corollary correctly identifies forward-vs-reverse KL training as the relevant translation.

Third, the explicit Gaussian recovery channel for partitioned VAR(1) (Lemma 9) and the operator-norm bound (Theorem 10) give an operational handle: σ²_C, a scalar econometric functional, provably controls the operator-norm distance ‖V_ABC − R(V_B)‖_op = σ_max(Γ) up to √(λ_max(Cov(A|B)) · N_total). The bound is sharp only up to the conditioning of Cov(A|B), and the paper is candid about this. The numerical assessment (3000 random VAR(1) instances, K up to 64, push-test to K = 256) reports median slackness ~1.6× the true σ_max(Γ), which is reasonable for a one-shot Loewner-step bound. This is the part of the paper that makes σ²_C *do work* on the QI side, rather than merely being identified with a QI object.

Fourth, Theorem 5's identification of σ²_C and I_M as the trace-functional and log-det-functional siblings on a common SPD Bregman displacement is, I think, the structurally cleanest of the paper's results. It explains *why* the two functionals were never going to be proportional (the α_0⁻¹ weighting in I_M's first-order expansion makes the ratio conditioning-dependent), and it locates both squarely inside the matrix-nearness / Bregman-divergence framework.

What is *not* novel: the matrix-analytic core (Lemma 2(b), the iterated Schur-of-Schur identity) has been in the matrix-nearness literature since at least Dhillon–Tropp 2007 [3]. The bridge identity (10) follows from Lemma 2(b) in one line, and the paper acknowledges this. What is being added is the *identification of which two objects to plug in* on the seam-paper / LHAW sides respectively, plus the four structural consequences above.

I find the contribution adequate for Quantum journal as a short structural-dictionary paper, contingent on the revisions described below.

## Substantive concerns

**[MAJOR] Explicit literature comparisons for Theorems 5, 7, Corollary 8.** §1, §3.1.

The paper presents Theorems 5, 7, and Corollary 8 as new results, but does not explicitly check whether each is already implicit in LHAW 2017 [1], LDW 2018 [7], or the Wilde 2015 / FR 2015 / SBT 2017 literature. For a Quantum journal reader, the positioning matters.

- *Theorem 5* (Bregman / log-det duality): the SPD-cone identity tr[M] = log det(I+M) + D_ld(β ‖ α) is standard log-det Bregman geometry; the genuinely new content is the identification of σ²_C with (1/N_total) tr[β_0 − α_0]. A one-paragraph note stating this would correctly partition credit between Dhillon–Tropp's framework and the present paper's identification.

- *Theorem 7* (KL identification): the classical-Gaussian / positive-matrix Petz recovery channel has been studied at length in LDW 2018 [7]. I would expect equality KL(P ‖ R(V_B)) = I_M to be at most a corollary of their Eq. (3.5) or similar, and a parallel statement is implicit in the FR / SBT framework specialised to Gaussian states. A two-sentence comparison ("LDW Eq. X gives the closely-related identity Y; the present statement makes the saturation structure of the recovery channel explicit") would orient the reader.

- *Corollary 8* (KL asymmetry = Bregman divergence): I do not recall seeing this explicit statement elsewhere. If the author confirms it is new, a sentence to that effect would help. If there is a precedent in information geometry (Amari, Eguchi) or in the matrix-nearness literature, cite it.

None of these is a correctness issue; all three are positioning issues. The resolution is one short paragraph in §1 or §3.1 establishing relative novelty.

**[MINOR] (P⁻¹)_{CA} derivation in the proof of Corollary 8.** p. 7.

The proof relies on (P⁻¹)_{CA} = −α_0⁻¹ Γ⊤ Cov(A|B)⁻¹, sketched as "using the Schur complement of V_B in P followed by block-inversion of [[Cov(A|B), Γ], [Γ⊤, Cov(C|B)]] with respect to Cov(A|B) and Cov(C|A,B) = α_0". I verified this myself (the (C,A)-block of the inverse of the (A,C)|B sub-block is −S⁻¹ Γ⊤ Cov(A|B)⁻¹ with S = α_0; this lifts to P⁻¹ because the (A,C) principal sub-block of P⁻¹ equals the inverse of the (A,C)|B sub-block of P). A reader unfamiliar with iterated Schur complements may struggle to fill in the lift. Two extra lines would help.

**[MINOR] Normalisation convention in the operator-norm bound.** §3.3, Theorem 10 and its numerical assessment.

The bound √(λ_max(Cov(A|B)) · N_total · σ²_C) uses N_total = K_REM (established in §2). At several points (slackness scaling discussion, K = 256 push-test) the reader has to remember this. I would write the bound once explicitly as √(λ_max(Cov(A|B)) · K_REM · σ²_C) in the numerical assessment paragraph, with the symbolic N_total preserved in the theorem statement. This is cosmetic.

**[MINOR] Operator-norm computation, Theorem 10.** p. 10.

The paper writes that "the operator norm of such a block-off-diagonal symmetric matrix is the top singular value σ_max(Γ)". The matrix V_ABC − R(V_B) is symmetric, not merely block-off-diagonal, so this is a top-eigenvalue-magnitude statement. The eigenvalues come in pairs ±σ_i(Γ) (the Jordan–Wielandt form of Γ, with the B-block contributing zeros). Half a line acknowledging the Jordan–Wielandt structure would tighten the proof.

**[MINOR] HARP-panel empirical check (§3.5).** As a QI referee I take the σ²_C ≈ mean ΔR² agreement on faith, but the small sample (N = 61 paired observations, 30 random partitions at (K_LOC, K_REM) = (10, 20)) means the BIC inequality is being evaluated at modest N. One sentence to the effect that the BIC threshold is asymptotic and that the finite-N agreement is heuristic would be appropriate — readers from QI rather than econometrics may not internalise this on their own.

## Framing concerns

**[MINOR] "Three names in three disconnected literatures" framing.** §1, Remark 4.

The framing is striking but slightly overstated. The matrix V_CB V_B⁻¹ has been understood as a regression coefficient since at least Cramér in the 1930s, and information geometry (Amari, Csiszár) has long known the Bregman / Pythagorean structure linking conditional expectations to exponential-family projections. The "disconnect" being repaired is between LHAW Petz recovery (post-2015) and econometric forecast decomposition (post-Hamilton 1994), rather than between the three literatures globally. I would soften "disconnected" to "previously unconnected in this specific identification" or similar. This is purely cosmetic; the substantive identification stands.

**[MINOR] §3.5 algorithmic CMI remark.** p. 8–9.

The algorithmic-CMI claim is honestly hedged ("by analogy with Brudno's theorem"; "heuristic; not proved here"; "outside the scope of the present paper"). The hedge is sufficient. I would, however, suggest the author *consider* removing this paragraph entirely from the Quantum-journal submission: it adds a sentence of speculation on Brudno-style ergodic-process complexity and NCD-based estimation of CMI that is genuinely tangential to the LHAW Petz-recovery content of §3.1–3.3. A reader at Quantum journal will not benefit from it, and §3.5 is already serving three other purposes (MDL/BIC threshold, IB identity, HARP empirics). This is the author's call.

**[NEUTRAL] Bosonic-strengthening scope note (§5).**

The §5 disclaimer is honest. I would suggest one additional sentence: what conditions on (A, Σ_ε) would guarantee Heisenberg positivity for the two-time covariance V_cov + (i/2)Ω ⪰ 0? If the answer is essentially "none in the natural-units convention" — because the cross-block scale of V_cov is generically large compared to the symplectic 1/2 — say so. If there is a non-trivial sub-class of stable VAR(1) for which the constraint holds (perhaps weakly stable, low-variance regimes), name it. This is a natural reader question and a one-sentence answer would close it.

## Citation / attribution concerns

**[MINOR] Recoverability literature.** Two canonical references are absent:

- Junge, Renner, Sutter, Tomamichel, Wilde, "Universal recovery maps and approximate sufficiency of quantum relative entropy", Annales Henri Poincaré 19 (2018) 2955–2978. This is the canonical reference for "Markov gap as relative entropy to a recovery channel" in the quantum case, and would be the natural anchor for Theorem 7.

- Carlen, "Trace inequalities and quantum entropy: an introductory course" (Contemporary Mathematics 529, 2010, AMS). Useful for the classical-Gaussian / positive-matrix specialisations of recoverability bounds, and for log-det inequalities.

Neither is essential; both would help a Quantum journal reader trace the precursor literature.

**[MINOR] Information geometry.** The Bregman duality of Theorem 5 has natural information-geometric precursors (Amari's "Information Geometry and its Applications", Springer 2016; Nagaoka). If the identity (12) — in its general SPD-displacement form, separated from the σ²_C interpretation — is in the information-geometric literature, cite it. If not, a one-line remark stating "we are unaware of a prior statement of (12) in the information-geometric literature" would suffice.

**[NEUTRAL] LHAW Theorem 2 attribution.** Theorem 1 of the paper is correctly attributed to LHAW [1, Thm. 2]. The (iv) clause (explicit Gaussian Petz channel) is jointly attributable to LHAW and LDW [7]. The attribution is correct and the (iv)-clause scope (marginal-preserving Gaussian channels parameterised by V_AB and V_BC) matches the LHAW theorem statement.

## Suggestions (author's discretion)

1. A short Figure 0 / schematic illustrating the (A, B, C) = (past-LOC, past-REM, present-REM) labelling would help readers from a QI background, who do not natively think in past–present–future time labelling on a partitioned VAR. Currently the labelling is established in a single paragraph in §2 and the reader is expected to remember it for ten pages.

2. Theorem 12's converse direction (σ²_{C,cross} = 0 ⇒ (b)) is appropriately attributed to the seam paper's T2 corollary "under the non-cancellation conditions implicit there". A one-sentence statement of what those non-cancellation conditions are (or a precise forward-pointer to the seam paper's relevant proposition) would help a self-contained reading.

3. The B → C block of H_{VAR(1)} in (23) equals (AΣ_f)_REM (Σ_f)⁻¹_REM, the restricted-observer one-step forecast operator. Currently this is mentioned in passing. It deserves a one-line emphasis: the Gaussian Petz channel's mean / gain operator is exactly the restricted observer's regression matrix, which is the empirically computable object on the data side. This is what anchors the "three names" framing materially, not merely linguistically.

4. The §3.5 IB identity I_M(A:C|B) = I(A,B;C) − I(B;C) is the standard Shannon chain rule for jointly Gaussian variables. The phrasing "the identity follows from the Schur-determinant chain rule applied to both terms" is correct but somewhat over-engineered — for QI readers, citing the chain rule of mutual information directly (Cover–Thomas Theorem 2.5.2) would be simpler.

## Confidence

I am confident in the technical correctness of Theorems 3, 5, 7, Corollary 8, Lemma 9, and Theorem 10: I verified each derivation by hand. The Schur-complement algebra is clean. The trace cancellation in the proof of Theorem 7 (tr(Q⁻¹Δ) = 0 because (Q⁻¹)_{AC} = 0 by LHAW (iii)) holds. The (P⁻¹)_{CA} = −α_0⁻¹ Γ⊤ Cov(A|B)⁻¹ formula in Corollary 8 holds (computed via iterated Schur complements). The Loewner-Hölder chain in Theorem 10 is correct. The operator-norm-equals-σ_max(Γ) statement for the block-off-diagonal symmetric error matrix is correct via the Jordan–Wielandt form.

I am moderately confident that Theorems 5 and 7 are at most light extensions of identities already implicit in LHAW / LDW, and that Corollary 8 is the genuinely new identity. A more careful literature check by the author would let me upgrade or downgrade this confidence — that is the main reason for the [MAJOR] flag on literature comparisons. The flag is not a blocker; it is a positioning request.

I did not check the numerical assessment in detail; I trust the median 1.63× / max 3.43× slackness numbers. A separate referee with computational-econometrics background would be appropriate for the empirical HARP-panel sub-section in §3.5. The §3.5 MDL/BIC threshold and IB identity are textbook-level Gaussian computations that I sampled but did not re-derive in full.

I did not check the seam-paper [2] companion derivation of σ²_C; I took it on faith from the paper's restatement at (4) plus Lemma 13 in Appendix A (which derives Cov(C|A,B) = (Σ_ε)_REM from the VAR(1) recursion and is correct).

End of review.
