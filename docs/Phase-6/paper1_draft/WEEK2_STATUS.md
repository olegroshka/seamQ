# Paper 1 — Week 2 status

**Date:** 2026-05-17.
**Plan:** `../paper1_execution_plan_S2_S6.md` §S5 Week 2.
**Goal:** Complete §3 (main theorem with three formal Claims + proofs) and
the Schur-complement figure deferred from Week 1.

---

## Deliverables produced

| Item | Status | Notes |
|---|---|---|
| §3.1 The tripartite Gaussian state on V_cov | DONE | ~400 words; explicit V_ABC block decomposition via Eq.~\ref{eq:VABC_VAR}; stationarity collapses V_B = V_C; A^⊤ in V_AC carries time gap; **no bosonic hypothesis** required |
| §3.2 Gaussian Petz recovery channel | DONE | ~500 words; Lemma 3.1 (Petz action on covariance); the (C,C) recovery error E_C = Cov(C|B) |
| Figure 1: Schur-complement block diagram | DONE | TikZ; matrix layout of V_ABC with (C,C) and (A,C) blocks highlighted |
| §3.3 Claim 1: Petz mean = BLP forecast | DONE | ~400 words; Theorem \ref{cl:petz_blp}; proof + Remark 3.3 (three names for one matrix) |
| §3.4 Claim 2: σ²_C = trace Petz gap | DONE | ~350 words; Theorem \ref{cl:sigC_petz}; proof + Corollary on vanishing |
| §3.5 Claim 3: Bregman-dual functionals | DONE | ~600 words; Theorem \ref{cl:bregman_duality}; proof + Remark 3.6 (the duality framing) |
| LaTeX compiles clean (12 pp.) | DONE | No errors, no warnings (1 file rerun message, normal) |
| All cross-references resolved | DONE | Equations, lemmas, theorems, remarks all numbered consistently |

## Word counts

- §1 Introduction: ~925 words (Week 1, unchanged)
- §2 Preliminaries: ~937 words (Week 1, unchanged)
- §3 Main theorem: **~2130 words** (Week 2 deliverable; plan target was ~2500)
- **Total so far:** ~4000 words content; 12 pages.

Note: §3 came in slightly below target. The proofs are mathematically
tight and padding would hurt rather than help. Per the kill criterion, the
section serves its purpose.

## Mathematical content delivered

### Lemma 3.1 (Petz recovery and the (C,C) recovery-error matrix)

The Gaussian Petz recovery channel from V_B preserves matching cross-blocks
and the recovered (C,C)-marginal is the Schur completion `Z^⊤ V_B^{-1} Z`.
The (C,C) recovery-error matrix is `E_C = V_C - Z^⊤ V_B^{-1} Z = Cov(C|B)`,
the standard Gaussian conditional covariance via \cite{zhang2005schur}.

### Theorem 3.2 (Claim 1: Petz channel mean = BLP forecast)

The Petz conditional-mean matrix `G_Petz = V_CB V_B^{-1} = (AΣ_f)_REM (Σ_f)_REM^{-1}`
is the BLP regression matrix for the restricted observer. The proof is a
direct identification via Gaussian conditioning (Hamilton 1994 Thm A.2).

**The result is a Tarski-style identity** ("morning star = evening star"):
the same matrix has three labels in three different communities (Gaussian
conditional expectation; BLP; Petz channel mean). This is *the* paper-worthy
single observation. (Stated in Remark 3.3.)

### Theorem 3.4 (Claim 2: σ²_C = trace-normalised Petz Markov gap)

`σ²_C = (1/N_total) tr[E_C − (Σ_ε)_REM]`. The proof uses Lemma 3.1 + the
Lyapunov-implied identity Cov(C|A,B) = (Σ_ε)_REM. The σ²_C trace gap is
the channel-information-theoretic statement of "information loss from
restricting to past_REM only".

### Theorem 3.6 (Claim 3: Bregman-dual functionals on a common Schur matrix)

The unified statement:
```
σ²_C       = (1/N_total) tr[ΔVar_REM]
I_M(A:C|B) = (1/2) log det[I + M] = (1/2) tr[M] − (1/2) D_ld(β_0 ‖ α_0)
```
where `α_0 = (Σ_ε)_REM`, `β_0 = α_0 + ΔVar_REM = Cov(C|B)`,
`M = ΔVar_REM α_0^{-1}`. The Bregman-gap formula is proved by:
1. Schur determinant identity → I_M = (1/2) log[det β_0 / det α_0]
2. Burg-divergence definition → D_ld(β_0 ‖ α_0) = tr[M] − log det(I + M)
3. Algebraic rearrangement.

Remark 3.7 addresses the framing: the duality is *not* a numerical equality
σ²_C ≈ I_M, but a *structural* relationship through a common Schur-complement
matrix. Numerical ratio σ²_C / I_M varies widely across instances
(P4 sweep result, cited).

## Key design choices made in Week 2

1. **Two-block reading of Petz recovery error.** Distinguished the (A,C)
   cross-block (LHAW's Schur saturation, Theorem 2 condition) from the (C,C)
   conditional-variance block (our σ²_C connection). Both are in
   Lemma 3.1 + Figure 1. The seam paper's σ²_C is connected to the (C,C)
   block; LHAW Theorem 2 is connected to (A,C). They're distinct but related,
   and §3.5 (Claim 3) is what bridges them via the log-det Schur identity.

2. **Lemma 3.1 deliberately understated.** Cite Lami-Das-Wilde 2017 for the
   Gaussian-channel reduction rather than re-deriving the Petz channel from
   scratch. We use what we need (action on covariance + (C,C) recovery error).

3. **Three Claims with three Theorems.** Each Claim from the informal
   Theorem 1.1 gets a dedicated formal theorem with a proof. Numbered as
   Theorem 3.2 (Claim 1), Theorem 3.4 (Claim 2), Theorem 3.6 (Claim 3).

4. **Remark 3.3 ("three names for one matrix") is the load-bearing
   intellectual claim.** This is what makes Paper 1 non-trivial: by stating
   the identification explicitly, all theorems from any of the three
   communities apply to the others. Especially Sutter-Berta-Tomamichel
   approximate-recovery bounds (deferred to §6.2 in Week 4).

5. **The Schur-complement figure (Figure 1).** TikZ-rendered matrix layout
   with the (C,C) and (A,C) blocks highlighted in red and blue. Sits at
   the end of §3.2 so it's visible while the reader processes Lemma 3.1
   and the start of Claim 1.

## Plan-vs-reality

| Day plan | Status | Notes |
|---|---|---|
| Mon — §3.1 (~400 words) | ✓ delivered | Slightly over, tightened on review |
| Tue — §3.2 + Lemma 3.1 (~600 words) | ✓ delivered | Plus the Schur-complement figure that was deferred from Week 1 |
| Wed — §3.3 Claim 1 + proof (~500 words) | ✓ delivered | Plus Remark 3.3 |
| Thu — §3.4 Claim 2 + proof (~500 words) | ✓ delivered | Plus Corollary |
| Fri — §3.5 Claim 3 + proof (~500 words) | ✓ delivered | Plus Remark 3.7 |
| **Deferred** Schur figure | ✓ pulled into Week 2 Tue | TikZ; renders cleanly |

Week 2 outcome: **on plan**; all three claims formally stated and proved;
the deferred figure is in place; compiles to 12 pages with no errors or
warnings.

## Kill criteria (per execution plan)

- **Week 2 kill: if Claim 1 proof has a hidden subtlety.** **Not triggered.**
  The proof is two lines of Gaussian conditioning + direct substitution.
- **Risk to Week 3 §4 (cluster decomposition):** the proof technique for
  Claim 4 (per-pair Petz cluster decomp) needs to mirror Claim 1 + Claim 2,
  applied to each pair (LOC_j, REM, LOC_k). Phase-2 §9 already verified
  numerically; need to make the argument clean. Tentative plan: state the
  per-pair Petz analysis as a "vector-valued" Claim 4 in §4 and reference
  the proof technique of §3.

## Open issues from Week 2

| Issue | Severity | Plan |
|---|---|---|
| §3.5 proof is the longest (Bregman gap derivation has 3 sub-steps); risk of being seen as overlong | low | Tighten in Week 5 polish if needed |
| The phrase "BLP" assumes econometric reader | low | Defined in §2.3 (Week 1); restated in Theorem 3.2 |
| The Petz channel is cited but not constructed explicitly | medium | If a reviewer asks, we can construct via Stinespring dilation + reduction; deferred to Appendix A |
| The "Mahalanobis-weighted σ²_C" mentioned in Remark 3.7 is not named | low | Could add a footnote: "this is the natural information-geometric pre-conditioning of σ²_C" |

## Week 3 prep

Week 3 (per execution plan): §4 cluster decomposition + §5 V_cov no-go.

**Prerequisites already done:**
- §3.1-§3.5 establish the three Claims; cluster decomp is a per-pair
  application of Claim 2.
- The P3 sweep data exists (`Phase-2/p3_p4_results.json`); §5 just narrates it.

**Week 3 needs to write:**
- §4.1 Per-pair Petz analysis setup (~300 words): tripartite (LOC_j, REM, LOC_k)
  for each pair, applying LHAW Theorem 2 / Claim 2.
- §4.2 Claim 4: σ²_{C,cross}(j,k) = trace contraction of per-pair Petz error
  (~500 words). The proof is symbolic + a verification at K=4 seed 1001
  (already done in Phase-2 §9).
- §5.1 The Heisenberg positivity test (~200 words)
- §5.2 The 600-instance sweep + the headline 28.8% result (~400 words)
- §5.3 What this means for the framework (~300 words; constructive: "classical
  Gaussian recoverability sufficient")
- §5.4 Failure-region characterization (~200 words; scatter plot reference)

Week 3 target: ~2000 words for §4 + §5.

**Week 3 figure:** Two scatter plots from P3 (P3 sweep data already produced):
`min ν(V_cov)` vs `ρ(A)` and vs `cond(Σ_ε)`. Already in
`Phase-2/p3_heisenberg_scatter.png`; will include in §5 either as-is or via
pgfplots regeneration.

---

*End of Week 2 status. Compile via the standard chain. PDF and source
files in repo.*
