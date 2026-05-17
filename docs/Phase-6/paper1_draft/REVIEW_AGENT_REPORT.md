# Pre-submission Review — Paper 1 (`paper1.tex`)

**Reviewer:** Claude (agent review)
**Date:** 2026-05-17
**Source:** `docs/Phase-6/paper1_draft/paper1.tex` (1566 lines, 8640 words) + `references.bib`

---

## PART 1 — Substantive mathematical / scientific concerns

### S1 (BLOCKING). Lemma 3.1 (Petz action) is not the action of a Gaussian channel as written

**Location.** §3.2 (`sec:main_petz`), eq. (3.5)–(3.7), p. 9.

**Issue.** The lemma defines the recovered tripartite covariance as
```
\widehat{V}_{ABC}(V_B') = ( α,        X,        Y^rec ;
                            X^⊤,      V_B',     Z ;
                            (Y^rec)^⊤, Z^⊤,      γ^rec(V_B') )
```
with α, X, Z held fixed and `Y^rec = X V_B^{-1} V_B' V_B^{-1} Z`. A Gaussian channel acts on covariances affinely: `Σ ↦ M Σ M^⊤ + N`. The lemma is therefore not the channel action; it is a *partial-restoration* construction where the (A,A) block α and the (B,A), (B,C) cross-blocks are forced to remain at their original values regardless of the input. The action of the actual LHAW Petz map `R_{B→AC}` outputs an `(α^rec, X^rec, Z^rec, γ^rec)` quadruple that varies affinely with `V_B'` — see LHAW eq. (32) (`V' = H V H^⊤ + K`).

The proof handwaves with "the action on covariance matrices is the covariance-linear reduction" and cites `[Section IV]{lami2017logdet}`, but the exact form of `H_R, K_R` is not reproduced. The audit `p5_lami_haw_prior_art_audit.md` §7 item 2 explicitly flagged this: "Eq. (32) form of the Petz map. I have only a high-level rendering `V' = H V H^⊤ + K`. The exact `H_R, K_R` should be transcribed from the paper itself before we write the 'Petz map = VAR forecast' identification down formally." That to-do has not been completed.

**Why it matters.** Claim 1 (Theorem 3.2 — Petz mean = BLP) depends on `G_Petz := V_{CB} V_B^{-1}` being the LHAW Petz channel mean operator. If the lemma is wrong about the action, the load-bearing intellectual contribution of the paper is on shaky ground.

**Fix.** Either (a) transcribe LHAW eq. (32) exactly and reduce it to Lemma 3.1 by explicit substitution, exhibiting `H_R, K_R`; or (b) keep the present form but restate the lemma as "the *Petz-reconstructed* (C,C) block, when applied at the original `V_B`, equals `Z^⊤ V_B^{-1} Z`" — i.e. evaluate at `V_B' = V_B` only and never claim a channel action. (b) is the minimal-risk fix. The downstream proofs of Theorems 3.2, 3.4 only use the `V_B' = V_B` evaluation, so (b) loses no content.

---

### S2 (CONCERN). Claim 1's identification of `G_Petz` with the BLP regression matrix is presented as if it is the LHAW Petz *channel mean*, but it is actually the Gaussian *conditional expectation* — the bridge to LHAW Petz needs one extra line

**Location.** §3.3 (`sec:main_claim1`), Theorem 3.2 + Remark 3.3 (Three names), pp. 9–10.

**Issue.** `V_{CB} V_B^{-1}` is the Gaussian conditional-expectation matrix; this is textbook. The non-trivial claim the paper *needs* is that this matrix coincides with the LHAW Gaussian Petz channel's mean operator. The proof of Theorem 3.2 only checks the textbook BLP identification; it never traces back to LHAW's eq. (32) to show that the LHAW Petz mean is `V_{CB} V_B^{-1}` rather than something more elaborate (e.g. weighted by `(V_C - Z V_B^{-1} Z)^{1/2}` or by the Williamson dilation factor). Until that calculation appears, Remark 3.3's "three names for one matrix" is asserted rather than proved.

**Why it matters.** This is the headline contribution per the task description ("the dynamical reading 'Petz channel mean = BLP forecast operator' is the load-bearing intellectual contribution"). It needs an airtight one-equation derivation.

**Fix.** Add a short lemma (or expand Lemma 3.1) of the form: "LHAW eq. (32) instantiated at the tripartite split `(A,B,C)` of Theorem~\ref{thm:LHAW2} gives `H_R = (V_{AC,B} V_B^{-1})` with the mean-channel block on `C` equal to `V_{CB} V_B^{-1}`." One paragraph and one display, but currently missing.

---

### S3 (CONCERN). Proposition 6.1 is a trivial matrix-inequality chain mis-marketed as "an SBT bound"

**Location.** §6.2 (`sec:disc_SBT`), Proposition 6.1, p. 16.

**Issue.** The proposition states `0 ≤ I_M ≤ (1/2) tr[M] ≤ (1/2) N_total σ²_C ||(Σ_ε)_REM^{-1}||_op`. None of these inequalities is the Sutter–Berta–Tomamichel bound. The first is non-negativity of CMI (LHAW). The second is `log det(I+M) ≤ tr[M]` (elementary). The third is Hölder for the trace. The SBT bound goes the *other way*: it lower-bounds `I_M` by `-log F(ρ, R(ρ))`, hence gives a *lower* bound on fidelity. The paragraph after the proposition correctly says "combined with SBT, this yields an operator-norm estimate of the recovery deviation, controlled by σ²_C", but the proposition itself contains zero SBT content — it would be true for any tripartite positive matrix without invoking SBT.

**Why it matters.** The whole "principal operational benefit" framing (§6.2 opening, §7 third paragraph, conclusion) rests on this being a genuine bridge into the SBT machinery. As written it is a one-line application of `log det(I+M) ≤ tr[M]`.

**Fix.** Either (a) state the actual SBT chain explicitly: `1 - F(ρ_ABC, R(ρ_B)) ≤ √(1 - exp(-2 I_M)) ≤ √(2 I_M) ≤ √(tr[M]) ≤ √(N_total · σ²_C · ||α_0^{-1}||_op)`, making the SBT step visible; or (b) rename Proposition 6.1 to "Elementary log-det / trace bound on the LHAW conditional MI" and demote the SBT connection to a remark. (a) is more honest to the framing in §1 and §7.

---

### S4 (CONCERN). Claim 3 / Theorem 3.4 conflates the "trace-linear part of `I_M`" with σ²_C; the framing inherited from the p6 Bregman audit slips back in places

**Location.** §3.5 (`sec:main_claim3`), Theorem 3.4 eq. (3.13)–(3.14); §1 abstract third sentence; §7 conclusion second paragraph.

**Issue.** The trace-linear part of `I_M = (1/2) log det(I + M)` is `(1/2) tr[M] = (1/2) tr[ΔVar α_0^{-1}]`, the *Mahalanobis*-weighted trace of ΔVar. The seam paper's σ²_C is the *unweighted* trace `(1/N_total) tr[ΔVar]`. These differ by the `α_0^{-1}` weighting. Remark 3.5 correctly states this and notes the empirical ratio is `1.75 ± 1.20`. But:

- The Theorem 3.4 statement still calls σ²_C and `I_M` "the trace-linear and log-determinant functionals of the Bregman displacement". Strictly, σ²_C is not the *trace-linear part of `I_M`*; it is the *unweighted-trace functional of the same SPD displacement*. The audit `p6_bregman_info_geometry_audit.md` (§6, "What the B1 framing can defensibly claim") gives the exact wording that survives reviewer scrutiny — the paper's version is a small step weaker than that.
- The abstract says "σ²_C and the log-det conditional mutual information are the trace-linear and log-determinant functionals of the same Schur-complement matrix". Same issue: it's the same Schur-complement *matrix*, but they pair through *different inner products* (unweighted Frobenius vs. Mahalanobis), and the abstract's wording reads as if they are first- and full-order coefficients of the same Bregman expansion. They are not — σ²_C is missing the `α_0^{-1}` weight.

**Why it matters.** The audit explicitly warned that this is the place where information-geometry referees push back. The fix is one sentence in the abstract and one phrase in Theorem 3.4.

**Fix.** Replace "trace-linear" with "unweighted-trace" in eq. (3.13) and in the abstract. Theorem 3.4 should read: "σ²_C is the unweighted-trace functional of `ΔVar`, while `(1/2) tr[M]` is the trace-linear part of `I_M`; the two scalar functionals differ by the Mahalanobis weighting α_0^{-1}." The statement is then bulletproof.

---

### S5 (CONCERN). Claim 2's `E_C` identification implicitly uses Lemma 3.1; the role of "Petz" is then circular

**Location.** §3.4 (`sec:main_claim2`), Theorem 3.4-but-labelled-`cl:sigC_petz`, p. 11.

**Issue.** The proof of Claim 2 says: "By Lemma 3.1 and (2.12), `E_C = Cov(f_REM,t | f_REM,t-1)`." But Lemma 3.1 *defines* the recovery-error matrix as `V_C - Z^⊤ V_B^{-1} Z`, which is the Gaussian Schur complement, which is `Cov(C | B)` by textbook Gaussian conditioning. The "Petz" content of Claim 2 is then exactly the renaming of `Cov(C | B)` as a "Petz recovery error". If Lemma 3.1 is the only place where "Petz" enters Claim 2, then Claim 2 is — as proved — a textbook Schur identity dressed in Petz language. The Petz reading only becomes substantive once the LHAW eq. (32) computation is exhibited (see S1, S2).

**Why it matters.** This is not a bug, but a presentational risk. A skeptical referee will read §3.4 and conclude "Theorem 3.4 is `σ²_C = tr[Cov(C|B)] / N − tr[Σ_ε,REM] / N`, which is in the seam paper already." The Petz reading needs to add operational content (recoverability bounds via SBT) — which is exactly what §6 is supposed to do, but §6 is currently weak (see S3).

**Fix.** Add at the end of §3.4 a one-sentence forward-reference: "The Petz reading of E_C becomes operationally substantive in §6.2, where it converts approximate-recovery bounds (SBT, Fawzi–Renner) into operator-norm bounds on `R(V_B) - V_{ABC}`." Then back this up by strengthening §6.2 per S3.

---

## PART 2 — Framing / exposition issues

### F1. Title is verbose and buries the dynamical reading

**Current title.** "The Gaussian Petz recovery channel is the partitioned VAR(1) restricted forecast: A channel-information-theoretic identification of forecast-variance differentials"

**Issue.** Three clauses, 25 words. The phrase "channel-information-theoretic identification of forecast-variance differentials" is what the paper is *about*; the equality "Petz channel = restricted forecast" is the *theorem*. Title-as-theorem is a fine convention, but the present title states neither clearly: "Petz recovery channel IS the restricted forecast" is the identity but the casual reader doesn't know what either object is, while the subtitle is descriptive prose.

**Suggested rewrite.** "The Gaussian Petz recovery channel is the partitioned VAR(1) restricted forecast" — drop the colon and subtitle entirely; let the abstract carry the rest. Or alternative: "Forecast-variance differentials as Gaussian Petz recovery errors". Either is more punchy.

---

### F2. Abstract is dense and front-loads the negative result

**Location.** Abstract.

**Issue.** Three of the abstract's seven sentences are about the bosonic-lift no-go (the `28.8%` finding), but the paper's actual positive contribution — "Petz channel mean = BLP forecast" — is buried in sentence two, expressed as a side-clause inside a long passive construction. A reader skimming will come away thinking the paper is about a failed bosonic lift.

**Suggested rewrite.** Lead with the dynamical reading: "We show that the Gaussian Petz recovery channel of Lami–Hirche–Adesso–Winter, applied to the past-REM marginal of a stationary partitioned VAR(1), has mean operator exactly equal to the restricted-observer one-step forecast. As an immediate consequence, the seam paper's forecast-variance differential σ²_C is the trace-normalised recovery error of this channel, ..." Then `(28.8%, Heisenberg)` becomes the scope-clarifying second paragraph, not the headline.

---

### F3. §5 is well-written, but the *position* in the paper signals defensiveness

**Location.** §5 (`sec:nogo`), pp. 13–15.

**Issue.** A no-go that takes up 8% of the paper, prominently labelled "The bosonic-lift obstruction", placed *between* the main theorem and the discussion, reads to a referee as "the authors anticipated rejection on bosonic-lift grounds and pre-emptively defended". Within §5 the framing is correct (it scopes the framework rather than apologising), but the chapter weight is wrong.

**Suggested rewrite.** Demote §5 to a single ~2-page subsection of §6 (Discussion) titled "Scope: the bosonic lift fails generically". Move the `28.8%` numerical sweep + Table 1 + Figure 2 to the appendix. The body of the paper then runs Intro → Preliminaries → Main theorem → Cluster decomposition → Discussion, with the no-go appearing where it belongs: as scope-clarification in the discussion. This is also more honest about the structural role of §5: it is *defining the scope* of the LHAW-based framework, not establishing a new result.

---

### F4. Terminology drift between "Markov gap", "Schur saturation gap", "Petz recovery error", "log-det CMI"

**Location.** Throughout, but acute in §1.3, §3, §4, abstract, conclusion.

**Issue.** The paper uses at least four labels for what is essentially `I_M(A:C|B)`:
- "Petz Markov gap" (Theorem 3.4, abstract sentence 2)
- "Schur saturation gap" (Theorem 4.1 (i), figure 1 caption)
- "log-det conditional mutual information" (§2.5, abstract sentence 3)
- "Petz recovery error" (§3.2, Lemma 3.1)

And then "the seam Schur saturation gap" (abstract) is yet another label that conflates σ²_C with the Schur complement matrix it traces. A first-time reader will not realise these are mostly the same object.

**Suggested rewrite.** Pick one primary name — "log-det conditional mutual information `I_M(A:C|B)`" is the LHAW convention and is unambiguous — and explicitly cross-reference the synonyms once, in §2.5, with a one-paragraph "Terminology" remark: "We use `I_M` throughout. Equivalents in adjacent literature: the LHAW Schur saturation gap (when interpreted as the matrix `Y - X β^{-1} Z`), the Gaussian Petz recovery error (when interpreted as `1 - F(R(ρ_B), V_ABC)` in the operational reading), the Gaussian Rényi-2 CMI of Adesso–Girolami–Datta (when interpreted as `(1/2) log det V_{C|B} / det V_{C|AB}`)."

Then *never* call it "Schur saturation gap" or "Petz Markov gap" again without parenthesising `(= I_M)`.

---

### F5. The "three names for one matrix" remark (3.3) is the paper's best one-liner; it deserves to be in the abstract

**Location.** Remark 3.3, p. 10.

**Issue.** This is the most quotable observation in the paper — "Gaussian conditional expectation = BLP regression = LHAW Petz channel mean". It is currently a side-remark in §3.3. It should be the *first* sentence of the abstract and the *first* paragraph of the introduction.

**Suggested rewrite.** Lift the three-names observation into the first sentence of the abstract (see F2). In §1.1, after the motivation paragraph, add: "This paper rests on a single algebraic observation: the matrix `V_{CB} V_B^{-1}` admits three names in three disjoint literatures — Gaussian conditional expectation (probability), best linear predictor (econometrics), Lami–Hirche–Adesso–Winter Gaussian Petz channel mean (quantum information). The latter two equivalences are known; the first-to-third bridge is the contribution of this paper, and the entire LHAW recoverability machinery descends from it at zero extra technical cost."

---

## PART 3 — Citation and reference issues

### C1. LHAW Theorem 2 statement omits item (iii)' from the audited reference; the in-paper "4-item" version is acceptable but should be footnoted

**Location.** Theorem 2.2 (the LHAW theorem), p. 6.

**Issue.** The audit (`p5_lami_haw_prior_art_audit.md` §2) extracted LHAW Theorem 2 as a **5-item** equivalence:
1. `I_M(A:B|C) = 0`
2. `V_ABC/V_BC = V_AC/V_C` (Schur-complement equality)
3. `(V^{-1})_{AB} = (V^{-1})_A ⊕ (V^{-1})_B` (block-diagonality of inverse)
4. `X = Y C^{-1} Z^⊤` (off-diagonal cross-block constraint)
5. Petz recovery exists.

The paper compresses (2) and (4) into one item. This is mathematically fine (they are equivalent forms of the Schur saturation condition), but a reviewer will check the original LHAW paper and find a 5-item statement. Add a footnote: "LHAW state this as five equivalences; items (ii) and (iv) there are two algebraic forms of the same Schur saturation condition and we combine them."

### C2. The notational drift between `R_{B→AC}` (Theorem 2.2), `P_{B→ABC}` (Lemma 3.1), and `R_{B→ABC}` (Proposition 6.1, §6.2 text) needs to be unified

**Location.** Theorem 2.2 statement (item iv); Lemma 3.1 (`P_{B→ABC}`); macro `\PBABC = \mathcal{P}_{B\to ABC}`; §6.2 text uses `R_{B→ABC}`.

**Issue.** The macro is defined `\newcommand{\PBABC}{\mathcal{P}_{B\to ABC}}` (line 59) but then Theorem 2.2 (line 429) writes `\mathcal{R}_{B \to AC}` and §6.2 (line 1253) writes `\mathcal{R}_{B \to ABC}`. The reader sees `R` and `P` for what is the same channel, and `B → AC` vs `B → ABC` for what should be one extension direction. Pick one. The standard quantum-information convention is `R` (for "recovery") and `B → ABC` (the channel inputs B and outputs the full ABC including the recovered A and C plus the preserved B).

### C3. Missing or borderline-missing citations to anchor the prior-art audit's recommendations

- **Adesso–Girolami–Serafini 2012 (arXiv:1203.5116)** — already cited as `adesso2012renyi2`. Good.
- **Lami–Das–Wilde 2017 (arXiv:1702.04737)** — cited as `lami2017gaussianpetz`. Good.
- **Adesso–Hiroshima–Lami 2016 ("Schur-complement inequalities for covariance matrices and monogamy") (arXiv:1607.05285)** — the direct precursor to LHAW for the Schur-complement / log-det monogamy machinery. The audit recommends this. **Missing from bib.** Add it; it's the most natural single complementary citation for §2.5 and §6.1.
- **Datta–Wilde 2015** is in the bib (`dattawilde2015`) but is *never cited* in the body. Either cite it (§4 or §6.1 are natural homes) or remove.
- **Bartlett–Rudolph–Spekkens 2007** (`bartlettrudolph2007`) — likewise in bib but never cited in body. The bib comment says "for Paper 2, cited as background in Paper 1", but no `\cite{bartlettrudolph2007}` appears in `paper1.tex`. Either drop or cite (e.g., in §6.4 open questions about Spekkens sectorisation, where it is the natural reference).
- **Uhlmann 1976** (`uhlmann1976`) — same, in bib but never cited in body. Remove or wire in.

A passing referee will run `bibcheck` and flag these as orphan entries.

---

## OVERALL VERDICT

The paper is **structurally close to submission-ready** for a venue like IEEE Trans. Inf. Theory. The mathematical content is correct in spirit; the LHAW Theorem 2 application is on the right tripartite split (`A`=past-LOC, `B`=past-REM, `C`=present-REM); the bosonic-lift no-go is honestly framed; the cluster-decomposition reading via per-pair Petz analysis (Theorem 4.1) is clean and the four-way equivalence is exactly what the seam paper's T2 needed. The dynamical reading "Petz channel mean = BLP forecast" is genuinely a novel observation in print and is worth a stand-alone publication.

What holds the paper back is **three load-bearing technical gaps that are easy to close** but currently leave the headline contribution under-supported: Lemma 3.1 needs to be reduced to the actual LHAW eq. (32) channel form (S1, S2); Proposition 6.1 needs to either invoke SBT/Fawzi–Renner explicitly or be relabelled (S3); and the trace-linear-vs-unweighted-trace conflation in Theorem 3.4 and the abstract needs the one-sentence audit-recommended rephrasing (S4). Additionally, §5 currently reads more defensive than scope-clarifying (F3); demoting it would strengthen the perceived confidence of the paper.

## TOP 3 FIXES BEFORE SUBMISSION

1. **Fix Lemma 3.1 + add the LHAW-eq.-(32) calculation that closes Claim 1.** This is the load-bearing intellectual contribution and currently rests on a citation rather than an in-paper derivation. One short lemma + one display equation closes it. (Addresses S1, S2.)

2. **Strengthen Proposition 6.1 to actually invoke SBT/Fawzi–Renner, or relabel it.** The proposition as written is `log det(I+M) ≤ tr[M]` + Hölder — zero quantum-information content. The "principal operational benefit" framing in §1, §6, §7 will not survive a referee check unless this is fixed. (Addresses S3.)

3. **Apply the audit-recommended rephrasing in the abstract, Theorem 3.4 title/statement, and §7 (conclusion second paragraph).** Replace "trace-linear and log-determinant functionals of the same Schur-complement matrix" with "unweighted-trace and log-determinant functionals of the same SPD displacement, related by the Stein / log-det Bregman divergence". The audit `p6_bregman_info_geometry_audit.md` §6 gives the exact wording. This single rephrasing eliminates the only place an info-geometry referee will reliably push back. (Addresses S4 and F2 simultaneously.)
