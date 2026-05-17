# Self-review pass before round 2

**Reviewer:** Claude (response agent, Opus 4.7)
**Date:** 2026-05-17
**Manuscript:** `seamqi_arxiv_submission/seamqi.tex`, 14 pages, post-round-1 +
multi-step extensions (KL identities, MDL threshold, HARP empirical, AIT
remarks)
**Compile state at intake:** 14 pages, 0 errors / 0 warnings / 0 boxes,
clean four-pass build.

---

## Severity legend

**P0** — real error in the paper (math, factual, or attribution). Must fix.
**P1** — defensible but referee-bait; should fix before round 2.
**P2** — discretionary / cosmetic. Author's call.

---

## P0 issues (must fix before round 2)

### P0.1 — Normalisation inconsistency between `σ²_C` definition and HARP empirics

**Where.** §2.3 line 224 states `N_total = K` (the total dimension of `f_t`).
The HARP empirical paragraph (§3.5, line 670) reports `σ²_C median = 0.095`
and asserts this "tracks the per-actor `ΔR²` between restricted and joint
linear regressions to machine precision (bootstrap median `ΔR² = 0.097`)".

**Problem.** Two issues compounded:
1. The HARP reproduction script `c_harp_empirical.py` normalises by
   `K_REM`, not `K`. With `K_LOC = 10, K_REM = 20, K = 30`, the reported
   `σ²_C = 0.095` is `(1/K_REM) · trace`, not `(1/K) · trace`. Under the
   paper's stated convention (`N_total = K`), the correct value would be
   `0.063`.
2. The "machine precision" match between `σ²_C` and `ΔR²` is true only
   under (a) `K_REM` normalisation AND (b) standardised per-actor data.
   It is *not* a machine-precision identity in general.

**Verification I did.** With standardisation, `σ²_C (K_REM-norm) = mean ΔR²
per actor` to machine precision (numerically confirmed: `0.000e+00`
difference). Without standardisation, the two differ by per-actor variance
weighting. Under `K`-normalisation, `σ²_C (K-norm) = (K_REM/K) · mean ΔR²`,
so the two are not equal even on standardised data.

**Recommended fix.** Two paths.
- **Path A** (minimal change): Change §2.3 line 224 to explicitly state
  `N_total = K_REM` (the per-REM-actor normalisation). The seam paper's
  original convention is ambiguous between `K` and `K_REM`; we pick
  `K_REM` because the forecast target is REMAINDER and the natural
  per-actor scale is over REMAINDER. All structural identities (the
  bridge, the operator-norm bound, the Bregman duality) are invariant
  under this choice because they depend on `N_total · σ²_C = trace` and
  `I_M` (a log-det, no N_total dependence). The HARP paragraph then becomes
  honest as-is, with "to machine precision" replaced by "exactly under
  per-actor standardisation".
- **Path B**: keep `N_total = K`, re-run HARP code with `K` normalisation,
  update numbers (0.095 → 0.063 median), reword the σ²_C ≈ ΔR² claim as
  "differ by the known per-REM-actor factor `K_REM/K`".

Path A is cleaner. Recommend that.

### P0.2 — "Brudno-type theorems imply" overstates the algorithmic CMI claim

**Where.** §3.5 line 705-713, algorithmic conditional mutual information
remark.

**Problem.** Brudno (1983) proves that algorithmic per-symbol entropy
of a typical ergodic sequence converges almost surely to the Shannon
entropy rate. This is for *unconditional* entropy. Our remark states
`(1/N) [K(c^N | b^N) - K(c^N | a^N, b^N)] → I_M(A:C|B)` almost surely.
This is a *conditional CMI* statement; the conditional-Kolmogorov-complexity
extension of Brudno is not a direct corollary and requires separate
machinery (see e.g. Levin, Gács-Vovk-Vyugin work on algorithmic CMI for
ergodic processes).

**Recommended fix.** Soften to: "Under the algorithmic-CMI analogues of
Brudno's theorem (see Li-Vitanyi for the relevant framework), one expects
the per-observation algorithmic CMI to converge to the Shannon `I_M`...".
Keep as a heuristic remark, mark it explicitly as such.

---

## P1 issues (should fix before round 2)

### P1.1 — 24 orphan bibliography entries

**Where.** `references.bib`.

**Problem.** The bibliography contains 45 entries; only 21 are cited in the
body. 24 are orphans, all leftovers from the longer (26-page) version of
the paper that have not been pruned. A careful referee will run `bibcheck`
and flag this.

Specifically: `adesso2010discord, adesso2012renyi2, adessoreview2014,
amari2016infogeom, banerjee2005bregman, bartlettrudolph2007,
bhatia2019burwasserstein, bregman1967, carlenlieb2002,
cichocki2015divergences, dattawilde2015, giorda2010discord, hjpw2004sat,
horn2012matrix, hyndman2011optimal, jencova2017, lieb1973convex,
nielsen2020divergences, petzpitrik2018, ruskai2002, tropp2015concentration,
uhlmann1976, wickramasuriya2019, williamson1936`.

**Recommended fix.** Either (a) prune `references.bib` to the 21 cited
entries, or (b) keep but add a short comment block separating "cited" from
"background reading kept for context." Path (a) is cleaner.

### P1.2 — `V_BA` / `V_CB` / `V_CA` notation used without definition

**Where.** §3.4 proof of Proposition 4 (lines 470-478). Uses `V_BA, V_CA`
without defining them as `V_AB^⊤, V_AC^⊤`.

**Problem.** A reader who hasn't internalised the partitioned-matrix
convention may stumble on `[V_CA, V_CB]` and on the block matrix inverse
which uses `V_BA`. The paper does say `V_XY` denotes the cross-covariance
between blocks `X` and `Y`, but doesn't explicitly state symmetry
`V_YX = V_XY^⊤`.

**Recommended fix.** One sentence at the start of §2 or §3.4 stating
`V_YX = V_XY^⊤` for any block labels `X, Y`. Minor but easy.

### P1.3 — Theorem 5 (KL = I_M) proof block-trace step is correct but awkward

**Where.** §3.4 Theorem `thm:KL` proof, lines 510-516.

**Problem.** The argument "Each diagonal block of `Q^{-1} Δ` involves a
sum `∑_X (Q^{-1})_{YX} Δ_{XY}` over an intermediate block `X`; every such
sum vanishes because the only nonzero `Δ_{XY}` entries pair `X ∈ {A,C}`
with `Y ∈ {C,A}`, and the corresponding `(Q^{-1})_{YX}` involves a `(C,A)`
or `(A,C)` block, which is zero" is correct but reads as a verbal proof of
a routine matrix-algebra fact. A careful R3 reader might prefer the explicit
calculation.

**Recommended fix.** Rewrite as: "Direct calculation:
- `(Q^{-1} Δ)_{AA} = (Q^{-1})_{AC} · Γ^⊤ = 0 · Γ^⊤ = 0` (using LHAW (iii));
- `(Q^{-1} Δ)_{BB} = 0` (Δ has zero rows/columns in B);
- `(Q^{-1} Δ)_{CC} = (Q^{-1})_{CA} · Γ = 0 · Γ = 0`.
Hence `tr(Q^{-1} Δ) = 0`."

Three lines, no ambiguity. Recommend swapping.

### P1.4 — `(short version)` header comment in `.tex`

**Where.** Line 2 of `seamqi.tex`.

**Problem.** Internal note from a previous iteration. Doesn't appear in
the compiled PDF, but is visible in arxiv source.

**Recommended fix.** Trim the header to just title + author + compile chain.

### P1.5 — `Cov(C|B)` defined twice with different presentations

**Where.** Lemma 1(a) (lines 290-297) defines `E_C := γ − Z^⊤ V_B^{-1} Z =
Cov(C|B)`. Then `β_0 := Cov(C|B)` appears in Theorem 3 (line 373) as a
separately-introduced quantity.

**Problem.** Reader has to track `E_C ≡ β_0 ≡ Cov(C|B)`. Not wrong, but
the multiple names are minor cognitive overhead.

**Recommended fix.** Either drop the `β_0` rename in Theorem 3 and use
`Cov(C|B)` directly, or note explicitly that `β_0 = E_C = Cov(C|B)` to
flag the identifications. Minor — leave alone if other fixes lengthen the
paper.

### P1.6 — Diagonal-A saturation remark is one line short

**Where.** Remark 9 (`rem:diag_A`), lines 870-880.

**Problem.** The remark shows `V_AC = (Σ_f)_{LOC,REM} · diag(A_REM)` and
`V_AB V_B^{-1} V_BC = (Σ_f)_{LOC,REM} · diag(A_REM)`. The intermediate
step — that `V_BC = (Σ_f)_{REM,REM} · diag(A_REM)` for diagonal `A`, hence
`V_AB V_B^{-1} V_BC = V_AB · diag(A_REM)` — is implicit. A careful reader
might trip.

**Recommended fix.** Add one intermediate line: "For diagonal `A`,
`V_BC = (Σ_f A^⊤)_{REM,REM} = (Σ_f)_{REM,REM} · diag(A_{REM})`, hence
`V_AB V_B^{-1} V_BC = (Σ_f)_{LOC,REM} (Σ_f)_{REM,REM}^{-1} (Σ_f)_{REM,REM}
· diag(A_REM) = (Σ_f)_{LOC,REM} · diag(A_REM) = V_AC`."

---

## P2 issues (discretionary)

### P2.1 — Title may undersell the now-substantial content

The current title is "Forecast-variance differentials and the LHAW
Schur-saturation gap". The paper now contains:
- Bridge identity (Theorem 2)
- Bregman / log-det duality (Theorem 3)
- Incremental-forecast decomposition (Proposition 4)
- KL = I_M (Theorem 5)
- KL asymmetry = D_ld (Corollary 6)
- Explicit Petz channel (Lemma 7)
- Operator-norm recovery-error bound (Theorem 8)
- MDL/BIC threshold + HARP empirical
- Information bottleneck identity
- Algorithmic CMI remark

The title hints at none of the relative-entropy structure. Alternatives:
- "Forecast-variance differentials and Gaussian Petz recoverability:
  a bridge with operator-norm and KL identities" (long)
- "An LHAW Petz-recovery bridge for partitioned VAR(1)" (mid)
- "Forecast-variance differentials, Petz recovery, and relative entropy
  on the LHAW Schur-saturation gap" (long)

Or just keep the current title. The abstract carries the load. Author's
call.

### P2.2 — Abstract is long (~30 lines)

Three readings (structural, operational, info-theoretic) each get their
own emphasis, with numbers. Quantum-journal abstracts allow this length,
but a tighter version is possible.

### P2.3 — Cluster decomposition section is thin

§4 is ~1 page; it consists of Theorem 11 (matrix-level per-pair LHAW
reading) and not much else. The longer paper had more cluster-decomposition
content; the short paper trimmed aggressively. Could add a per-pair Petz
channel explicit form to mirror §3.5 Lemma 7 for the past-only tripartite,
or a per-pair operator-norm bound. Optional — would add ~0.5 page.

### P2.4 — "(C,A) recovery error" framing in Remark 3 vs Theorem 8

Remark 3 says "[the channel] has an (A,C)-block recovery error Γ at the
reference." Theorem 8 (op-norm bound) makes the same point operationally
with `‖V_ABC − R(V_B)‖_op = σ_max(Γ)`. The repetition is fine, but
slightly redundant.

---

## Internal consistency audit

**Cross-references.** 0 refs to undefined labels (verified by Python audit).
**Citations.** 0 undefined citations (verified). 24 orphan bib entries (P1.1).
**Equation numbering.** All `\eqref` resolve correctly.
**Theorem numbering.** Continuous: Thm 1 (LHAW), Lemma 2 (Schur+saturation),
Thm 3 (bridge), Remark 4 (three names), Thm 5 (Bregman), Prop 6
(incremental), Thm 7 (KL), Cor 8 (asymmetry), Lemma 9 (explicit channel),
Thm 10 (op-norm bound), Remark 11 (diagonal A), Thm 12 (cluster), Lemma 13
(Lyapunov). Wait, that's how shared counter renumbers them. Let me verify.

Actually I should re-check theorem numbering. The shared counter
(theorem/proposition/corollary/lemma) gives sequential numbers; let me
verify a referee won't get lost.

**Theorem labels in source:** `thm:LHAW2, lem:bridge, thm:bridge,
rem:three_names, thm:bregman, prop:incremental, thm:KL, cor:KL_asym,
lem:explicit_channel, thm:opbound, rem:diag_A, thm:cluster,
lem:joint_cond_lyapunov`. After shared counter:
1. thm:LHAW2 (Theorem 1)
2. lem:bridge (Lemma 2)
3. thm:bridge (Theorem 3)
4. rem:three_names (Remark 4)
5. thm:bregman (Theorem 5)
6. prop:incremental (Proposition 6)
7. thm:KL (Theorem 7)
8. cor:KL_asym (Corollary 8)
9. lem:explicit_channel (Lemma 9)
10. thm:opbound (Theorem 10)
11. rem:diag_A (Remark 11)
12. thm:cluster (Theorem 12)
13. lem:joint_cond_lyapunov (Lemma 13)

13 named items in 14 pages. Reasonable density. Abstract refers to
Theorem 3, Lemma 9, Theorem 10, Proposition 6, Theorem 5, Theorem 7,
Corollary 8 — checks out.

---

## Round-1 compliance check

I went back over the round-1 referee findings and confirmed each is
addressed in the current paper:

**R1 (QI):**
- BLOCKING #1-4 (Petz/Schur conflation): ✅ Lemma 2 rewritten as
  Schur+Markov-saturation; Remark 3 Petz reading; Theorem 3 bridge.
- BLOCKING #6 (cross-term scalar/matrix asymmetry): ✅ Theorem 12 matrix
  equivalences (b)⇔(c)⇔(d) primary; scalar via seam corollary.
- BLOCKING #8 (LHAW theorem statement): ✅ Theorem 1 (iv) rewritten with
  marginal-preservation, channel parameterisation, (A,C) recovery error.
- MAJOR #5 (M-matrix wording): ✅ Theorem 5 (Bregman) M similarity.
- MAJOR #7 (bosonic-lift coordinate scale): Acknowledged in §5 scope.
- MAJOR #9 (SBT bridge qualification): ✅ §5 scope honestly notes Theorem
  10 is Loewner-step, not full SBT.
- MAJOR #10 (channel-info-theoretic-invariant): ✅ "trace-functional
  sibling" framing throughout.
- MAJOR #11 ("Petz recovery error" overstatement): ✅ Title now neutral;
  body uses "recovery error" only in the (A,C)-block sense, with Γ.

**R2 (stats):**
- BLOCKING (forecast reconciliation): NOT addressed in the short paper.
  The shorter version dropped the hierarchical-forecasting positioning
  paragraph. **This is a real round-1 regression** — R2 may flag it again.
  Recommended: add a one-sentence note in §5 scope referring to
  reconciliation literature.
- MAJOR (VAR(p) hand-wave): ✅ §5 scope: bridge identity extends; explicit
  closed-form blocks for VAR(p) are open.
- MAJOR (population vs sample): ✅ Abstract states "all identities are
  population-level"; §5 scope explicit on finite-sample as open.
- MINOR (A symbol overloading): ✅ §2 explicit note.

**R3 (matrix):**
- MAJOR (Lemma 4 framing): ✅ Lemma 2 pure Schur-complement.
- MINOR (M similarity): ✅ Theorem 5.
- MINOR (Hölder pair): Partially addressed. §5 references the (1,∞) pair
  and cites Bhatia. But the full Hölder bound is no longer the headline
  bound; Theorem 10 is.
- MINOR (positivity preconditions): ✅ Lemma 2 statement.
- MINOR ("factor of two with CMI"): ✅ §2 reframed Equation (5).
- MAJOR framing ("Petz Markov gap" terminology): ✅ Now "trace-functional
  sibling" consistently.
- MINOR (Williamson bullet): Williamson is gone from the short paper
  entirely. Not an issue.

**Regression in short paper.** R2's BLOCKING on forecast reconciliation
is not addressed. Short paper dropped the §1.1 forecast-reconciliation
positioning paragraph. Recommend re-adding a one-sentence reference in §5
scope.

---

## Risk assessment for round 2

A round-2 referee reading the current paper will likely find:

**R1-style review** — most concerns addressed. Likely to:
- Be satisfied with Lemma 2 / Theorem 3 / Remark 3 (the core fixes).
- Like Theorem 7 (KL identification) and Corollary 8 (KL asymmetry =
  Bregman) as substantive new content.
- Possibly flag the algorithmic-CMI remark as too loose (P0.2).
- Possibly ask for the full SBT specialisation (we explicitly defer).

**R2-style review** — mostly addressed. Likely to:
- Be satisfied with population-level framing.
- Catch the dropped forecast-reconciliation positioning (P1.7 above).
- Approve of HARP empirical paragraph if normalisation is fixed (P0.1).
- May ask for the MDL threshold derivation in more detail.

**R3-style review** — most concerns addressed. Likely to:
- Approve of Lemma 2 / Theorem 3.
- Flag the orphan bib entries (P1.1).
- Possibly ask for the operator-norm bound to be re-derived using a
  tighter chain (P2.4 of round 1's R3 list).
- Approve of the explicit channel + bound (Lemma 9 + Theorem 10).

**Worst-case risks:**
1. If P0.1 is not fixed, R2 will catch the σ²_C / ΔR² normalisation
   inconsistency and call it a math error.
2. If P0.2 is not softened, R1 may flag the algorithmic-CMI claim as
   overreach.
3. If P1.1 is not pruned, R3 will flag 24 orphan references as sloppy.

Items 4-13 of P1/P2 are quality-of-life; not blockers.

---

## Recommended pre-round-2 patch

In order of priority:

1. **Fix P0.1** (normalisation): change `N_total = K` to `N_total = K_REM`
   in §2.3; rephrase HARP paragraph from "to machine precision" to
   "exactly under per-actor standardisation".
2. **Fix P0.2** (algorithmic CMI): soften "Brudno-type theorems imply" to
   "By analogy with Brudno's theorem for unconditional entropies, one
   expects".
3. **Fix P1.1** (orphan bib): prune `references.bib` to the 21 cited entries
   (or add a comment block separating cited from background).
4. **Fix P1.2** (V_BA symmetry note): one sentence in §2.
5. **Fix P1.3** (KL proof block-trace step): rewrite as three explicit
   diagonal-block calculations.
6. **Fix P1.4** (header comment): trim "(short version)" annotation.
7. **Fix R2 reconciliation regression**: one sentence in §5 scope referring
   to hierarchical forecasting literature.
8. **Optional P1.5/P1.6**: small clarifications.

Total estimated edit time: 30-60 minutes. Compile must remain clean (0/0/0).

---

## Conclusion

The paper is in much better shape than the round-1 version. The math is
sound. The narrative now spans matrix analysis → channel theory →
relative entropy → MDL → empirical (HARP) cleanly. The 14-page length is
appropriate for the content.

The P0 fixes are required (normalisation, algorithmic-CMI claim) before
round 2 to avoid wasting a referee review cycle on items I should catch
myself. The P1 fixes will save round-2 referee time and improve
publication-readiness. P2 items are author's call.

After applying P0 + P1 fixes, my best estimate is round-2 will return:
- R1: minor revision or accept-with-editorial-polish
- R2: minor revision (mostly approving)
- R3: minor revision (some discretionary suggestions on cluster section)

If R2-reconciliation point is fixed too, all three converge on "minor
revision or accept", matching the round-2 acceptance signal from the
methodology document.
