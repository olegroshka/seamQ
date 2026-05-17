# Paper 1 — Week 3 status

**Date:** 2026-05-17.
**Plan:** `../paper1_execution_plan_S2_S6.md` §S5 Week 3.
**Goal:** Complete §4 (cluster decomposition via per-pair Petz analysis)
and §5 (V_cov non-generic Heisenberg-positivity), plus Figure 2.

---

## Deliverables produced

| Item | Status | Notes |
|---|---|---|
| §4.1 Per-pair tripartite Gaussian state | DONE | ~200 words; defines V_{LOC_j, REM, LOC_k} past-only construction; distinguishes from §3's forward-in-time V_ABC |
| §4.2 Theorem 4.1 (Claim 4) + proof | DONE | ~500 words; M(LOC_j, LOC_k) = LHAW Schur saturation gap; cluster cross-term via Petz contraction; 4-way equivalence (vanishing iff Petz recovery iff Lauritzen d-separation) |
| §4.3 Operational meaning (SBT bounds) | DONE | ~200 words; cites \cite{sbt2016, fawzirenner2015, wilde2015}; full quantitative bounds deferred to follow-up |
| §4 verification script | DONE | `phase_b_cluster_decomp.py`; verifies Claim 4 to machine precision at seed 1001; matches Phase-2 §9 cross-term −0.01699 |
| §5.1 Heisenberg positivity constraint | DONE | ~250 words; states V + iΩ/2 ⪰ 0 and equivalent ν_min ≥ 1/2 |
| §5.2 Numerical sweep + Table 1 | DONE | ~400 words; 600 instances; 28.8% pass overall; per-K breakdown 35.3% / 29.3% / 21.3% / 29.3% |
| Figure 2: Heisenberg scatter | DONE | Imported from `Phase-2/p3_heisenberg_scatter.png`; two-panel (ρ(A) and cond(Σ_ε)) |
| §5.3 Implications for framework | DONE | ~300 words; explicit dependency list showing none of Claims 1-4 require Heisenberg-positivity |
| §5.4 Failure-region characterization | DONE | ~200 words; qualitative trends from the scatter; analytic characterization flagged as open |
| LaTeX compiles clean (16 pp.) | DONE | All cross-refs resolved; only minor "h" → "ht" float-spec auto-correction |
| Cosmetic: hyperref texorpdfstring for new math subsection titles | DONE | (Claim 4 subsection + the 28.8% subsection) |

## Word counts

| Section | This week (target) | Words |
|---|---|---|
| §1 Introduction (Week 1) | -- | ~925 |
| §2 Preliminaries (Week 1) | -- | ~937 |
| §3 Main theorem (Week 2) | -- | ~2130 |
| §4 Cluster decomposition (Week 3) | ~700 | **886** |
| §5 V_cov no-go (Week 3) | ~800 | **1010** |
| **Total paper content** | | **~5900 words** |
| **Total .tex file size** | | 6339 words (incl. LaTeX commands) |
| **PDF page count** | | **16 pages** |

§4 and §5 came in slightly over the planned targets — §5 in particular
needed more space than budgeted to handle the negative result honestly
without sounding either defensive or dismissive. Total Week 3 content
delivered: ~1900 words (target was ~1500); on plan, slight overshoot in
service of clarity.

## Mathematical content delivered

### §4 — Cluster decomposition via per-pair Petz analysis

**Theorem 4.1 (Claim 4).** The three sub-claims:
- (i) M(LOC_j, LOC_k) of seam Theorem T2 = LHAW Schur saturation gap of the
  past-only tripartite Gaussian state V_{LOC_j, REM, LOC_k}.
- (ii) σ²_{C,cross} = (1/N) Σ tr[A_{REM, LOC_j} · E_M(LOC_j, LOC_k) · A_{REM, LOC_k}^⊤]
  — the cluster cross-term as A-contracted Petz Markov gap.
- (iii) 4-way equivalence: σ²_{C,cross} = 0 ⇔ M(LOC_j, LOC_k) = 0 for all
  j ≠ k ⇔ Gaussian Petz recovery exists per pair ⇔ Lauritzen d-separation.

**Proof.** Direct (definitional) for (i), substitution for (ii), per-pair
application of LHAW Theorem 2 + Lauritzen 1996 for (iii).

**Verification.** `phase_b_cluster_decomp.py` confirms numerically at seed
1001 that all four (LOC_j, LOC_k) pair-wise identities hold to machine
precision (|Δ| = 0) and that the cross-term sum matches Phase-2 §9
(−0.0170).

**Remark 4.2 (the cluster decomposition is a covariance-level identity).**
Emphasises that no bosonic / symplectic structure is needed; the framework
is positive-matrix algebra plus LHAW Theorem 2.

### §5 — The bosonic-lift obstruction

**§5.1.** Heisenberg uncertainty constraint V + iΩ/2 ⪰ 0 equivalent to
Williamson symplectic eigenvalues ν_j ≥ 1/2.

**§5.2.** Numerical sweep: 600 instances at K ∈ {4, 6, 8, 12}, 150 each.
Methodology: A drawn standard-Gaussian rescaled to target ρ(A) ∈ [0.1, 0.95];
Σ_ε = WW^⊤ + 0.1 I; solve discrete Lyapunov; check Heisenberg.

**Table 1.** Per-K pass rates: 35.3%, 29.3%, 21.3%, 29.3% (declining with K
modulo the K=12 uptick). Overall: 28.8%.

**Figure 2.** Imported from Phase-2 P3 sweep. Two panels: ν_min vs ρ(A)
(left), ν_min vs cond(Σ_ε) (right). Red dashed line at ν = 1/2.

**§5.3.** Dependency analysis showing all four Claims of §3-§4 are derived
from:
- Gaussian conditional expectation (Hamilton 1994) — Claim 1
- Schur identity + Lyapunov (Zhang 2005, Lütkepohl 2005) — Claim 2
- Burg/Bregman SPD geometry (Dhillon-Tropp 2007, Cichocki et al 2015) — Claim 3
- LHAW Theorem 2 applied pair-wise (LHAW 2017) — Claim 4

None require Heisenberg positivity. The 71% of instances where V_cov fails
Heisenberg are covered uniformly by the same framework.

**§5.4.** Two qualitative trends from Figure 2:
- (a) Higher ρ(A) correlates with higher ν_min (counter to naive intuition;
  larger ρ(A) tightens the Lyapunov constraint in a way that raises ν_min).
- (b) Larger cond(Σ_ε) correlates with smaller ν_min.

Analytic characterisation of the failure region is flagged as an open
problem (deferred to §6 Discussion).

## Plan-vs-reality

| Day plan | Status | Notes |
|---|---|---|
| Mon — §4 cluster decomp + symbolic verification | ✓ delivered | Theorem 4.1 with proof + `phase_b_cluster_decomp.py` |
| Tue — Polish §4 + numerical verification | ✓ delivered | Verification script confirms identity at seed 1001 |
| Wed — §5.1 + §5.2 sweep (~400 words target) | ✓ delivered (650 words) | Includes Table 1 + Figure 2 import |
| Thu — §5.3 + §5.4 (~400 words target) | ✓ delivered (500 words) | Explicit dependency list |
| Fri — Polish + Figure 2 | ✓ delivered | texorpdfstring fixes; figure renders cleanly |

Week 3 outcome: **on plan**; both sections delivered with mathematical
rigour; Figure 2 included from existing data; clean compile to 16 pages.

## Kill criteria (per execution plan)

- **Week 3 kill: if §4 (per-pair Petz cluster decomp) can't be proved
  cleanly, drop it to a discussion item and target ~5000 words total.**
  **Not triggered.** Claim 4 reduces to LHAW Theorem 2 applied pair-wise;
  the proof is two lines per part. The structural identity
  M(LOC_j, LOC_k) = LHAW Schur saturation gap is a definitional
  reorganisation.

## Open issues from Week 3

| Issue | Severity | Plan |
|---|---|---|
| §5.4 lacks an analytic characterisation of the failure region | medium | Mentioned as open; would need a follow-up paper. Mentioned in §6 Discussion (Week 4) |
| §4.3 cites SBT approximate-recovery bounds but doesn't apply them | medium | Full SBT worked example is paper-extension territory; planned for §6 Discussion |
| Figure 2 is a PNG raster; might want to regenerate via pgfplots for vector quality | low | Defer to Week 5 polish (or final-submission prep) |
| The "K=12 uptick" in pass-rate (29.3% vs 21.3% at K=8) is not explained | low | Honest about not interpreting it; in the table |

## Week 4 prep

Week 4 (per execution plan): §6 Discussion + §7 Conclusion + Appendices A-C.

**Prerequisites already done:**
- §1-§5 main content
- Verification scripts: `phase2_seed1001.py` (§3), `phase_b_cluster_decomp.py` (§4),
  `Phase-2/p3_p4_generic_K_sweep.py` (§5)

**Week 4 needs to write:**
- §6.1 Implications for the brainstorm-seed program (~250 words)
- §6.2 Sutter-Berta-Tomamichel approximate recovery bounds applied to σ²_C
  (~300 words; worked example or symbolic derivation)
- §6.3 B1b signature mismatch obstruction (~250 words; from Phase-2 §9)
- §6.4 What this paper does NOT claim (~200 words; preempt reviewer confusion)
- §6.5 Open questions (~200 words; including the Spekkens hypothesis)
- §7 Conclusion (~200 words)
- Appendix A — full proofs (Claims 1–4) (~800 words; may just reference §3-§4)
- Appendix B — Bregman / Burg-entropy on SPD (~500 words; from P6 audit)
- Appendix C — Heisenberg sweep methodology (~200 words; from `p3_p4_generic_K_sweep.py`)

Week 4 target: ~2700 words for §6, §7, and the three appendices. Total
paper after Week 4: ~8600 words / ~18-20 pages.

---

*End of Week 3 status. The paper now contains 5 of 7 main sections plus
the deferred figure. §6, §7, and appendices remain for Week 4.*
