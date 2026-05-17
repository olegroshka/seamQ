# Paper 1 — Week 4 status

**Date:** 2026-05-17.
**Plan:** `../paper1_execution_plan_S2_S6.md` §S5 Week 4.
**Goal:** Complete §6 (Discussion), §7 (Conclusion), Appendix A (proofs),
Appendix B (Bregman), Appendix C (sweep methodology) — full first draft.

---

## Deliverables produced

| Item | Status | Notes |
|---|---|---|
| §6.1 Implications for the brainstorm-seed program | DONE | ~250 words; three features (algebraic, classical-Gaussian, dynamical reading) |
| §6.2 Proposition 6.1 — SBT bound on Petz Markov gap by σ²_C | DONE | ~350 words; formal Proposition with proof, ties σ²_C to recoverability |
| §6.3 B1b signature mismatch obstruction | DONE | ~250 words; signed σ²_{C,cross} cannot equal non-negative QCMI; Petz-Pitrik strictness |
| §6.4 What this paper does NOT claim | DONE | ~200 words; explicit 5-item non-claims list |
| §6.5 Open questions | DONE | ~300 words; 6 directions (SBT bounds, VAR(p), finite-sample, Spekkens, CMI-difference, companion paper) |
| §7 Conclusion | DONE | ~220 words |
| Appendix A — Proofs + Lemma A.1 (joint-past conditional cov = innovation marginal) | DONE | ~175 words; references §3-§4 plus the one auxiliary lemma |
| Appendix B — Burg-entropy Bregman on SPD | DONE | ~345 words; Burg potential + gradient + Hessian + 3 distinguishing properties (asymmetry, KL connection, affine invariance) + BW sibling note |
| Appendix C — Sweep methodology | DONE | ~325 words; full instance-generation protocol, Heisenberg test, reproducibility |
| LaTeX compiles clean (21 pp.) | DONE | All cross-refs, citations, theorem numbers, equation labels resolved |
| Cosmetic: hyperref texorpdfstring for §6.2 title (math in title) | DONE | |

## Word counts

| Section | This week (target) | Words |
|---|---|---|
| §1 Introduction (Week 1) | -- | ~925 |
| §2 Preliminaries (Week 1) | -- | ~937 |
| §3 Main theorem (Week 2) | -- | ~2130 |
| §4 Cluster decomposition (Week 3) | -- | ~886 |
| §5 V_cov no-go (Week 3) | -- | ~1010 |
| §6 Discussion (Week 4) | ~1300 | **1315** |
| §7 Conclusion (Week 4) | ~200 | **224** |
| Appendix A Proofs (Week 4) | ~500 | 175 |
| Appendix B Bregman (Week 4) | ~500 | 345 |
| Appendix C Sweep methodology (Week 4) | ~250 | 323 |
| **Total content words** | | **~8270** |
| **Total .tex words** | | **8640** |
| **PDF page count** | | **21 pages** |

Week 4 content delivered: ~2380 words across §6, §7, A, B, C.
Slight undershoot on Appendix A (175 vs 500 target) — by design: the
appendix references the proofs in §3-§4 rather than restating them, which
is cleaner. Appendix B slightly under target (345 vs 500); Appendix C
slightly over (325 vs 250). All within reasonable bounds.

## Mathematical content delivered

### §6 — Discussion

**§6.1.** Three structural features of the identification:
- *Algebraic* (not phenomenological): derived from direct manipulation.
- *Classical-Gaussian* (not bosonic): doesn't depend on P3-killed bosonic lift.
- *Dynamical reading*: the load-bearing observation — same matrix in three
  vocabularies (Gaussian conditional expectation = BLP = Petz channel mean).

**§6.2 — Proposition 6.1.** The SBT bound:
```
0 ≤ I_M(A:C|B) ≤ (1/2) tr[M] ≤ (N/2) σ²_C ||(Σ_ε)_REM^{-1}||_op
```
Combined with SBT approximate recovery, this gives operator-norm distance
between V_ABC and the Petz-recovered state ≤ Const · √σ²_C. Concrete
operational content of the identification.

**§6.3.** Two obstructions to a HJPW bosonic quantum Markov chain
reading of σ²_{C,cross}:
- Signature mismatch (signed vs non-negative).
- Petz-Pitrik strictness (CCR/quasi-free Markov is strictly stronger
  than classical Gaussian).

**§6.4.** Explicit 5-item non-claims list (V_cov not bosonic; no numerical
identification σ²_C = I_M; no Adesso-Datta discord equivalence;
no HJPW interpretation of σ²_{C,cross}; no Spekkens sectorisation).

**§6.5.** Six open directions, each ~50 words.

### §7 — Conclusion

Single-paragraph restatement of the central identification plus
operational consequence (SBT bounds apply to forecasting variance).

### Appendix A — Proofs and supplementary lemmas

**Lemma A.1.** Cov(f_REM,t | f_t-1) = (Σ_ε)_REM. Used in proof of Claim 2.
Other proofs reference the main text.

### Appendix B — Log-det Bregman on SPD

- Burg potential F(X) = -log det X with gradient -X^{-1}, Hessian
  defining the affine-invariant Fisher metric.
- Log-det Bregman divergence D_ld(B||A) = tr(BA^{-1}) - log det(BA^{-1}) - n.
- Three distinguishing properties:
  - Asymmetry (Stein direction matters)
  - KL connection (D_ld = 2 KL between Gaussians)
  - Affine invariance (vs tr which is NOT affine-invariant)
- Note: Bures-Wasserstein is a *sibling*, not a special case.

### Appendix C — Heisenberg sweep methodology

7-step instance generation protocol with explicit parameters:
- A_raw ~ standard Gaussian, rescaled to target ρ ∈ [0.1, 0.95]
- Σ_ε = WW^⊤ + 0.1 I (W Gaussian)
- Σ_f from `scipy.linalg.solve_discrete_lyapunov`, symmetrised
- V_cov via Eq. (Vcov_def)
- min ν(V_cov) via Williamson eigenvalues of iΩV (numpy.linalg.eigvals)

Reproducibility: NumPy seed 20260516. Robustness: ±3pp across 5 re-seedings.

## Plan-vs-reality

| Day plan | Status | Notes |
|---|---|---|
| Mon — §6.1 + §6.2 (~500 words) | ✓ delivered (~600 words) | Proposition 6.1 formal with proof |
| Tue — §6.3 + §6.4 (~400 words) | ✓ delivered (~450 words) | Explicit obstruction + non-claims |
| Wed — §6.5 + §7 (~400 words) | ✓ delivered (~525 words) | 6 open directions |
| Thu — Appendix A (~500 words target) | ✓ delivered (175 words) | By design: references §3-§4 |
| Fri — Appendix B + C (~700 words target) | ✓ delivered (~668 words) | On target |
| **Cosmetic** — final texorpdfstring fix | ✓ delivered | One more title with math |

Week 4 outcome: **on plan**; full first draft assembled at 21 pages /
~8270 content words. The paper has a complete arc: intro → preliminaries →
main theorem → cluster decomp → no-go → discussion → conclusion + 3
appendices.

## Kill criteria

- **No Week 4 kill criterion specified** in the execution plan; the
  draft was assumed to assemble cleanly. It did.

## Open issues for Week 5 (polish + internal review)

| Item | Severity | Plan |
|---|---|---|
| Several Overfull \\hbox warnings in §1, §3.5, §6.2 | low | Line-break / hyphenation fix in Week 5 |
| Appendix A is short (175 words); could expand with explicit Petz-channel covariance derivation | low | Optional Week 5 expansion |
| Proposition 6.1 stated but the full operator-norm recovery error bound (with explicit constant) is deferred to a follow-up | medium | Mentioned in §6.2 as deferred; flag in §6.5 |
| The "K=12 uptick" in pass-rate (5.2 §5.4) doesn't have a satisfying explanation | low | Mentioned in §5.4; flag in §6.5 if reviewer asks |
| The dynamical-Petz reading (Remark 3.3 + §6.1) needs an unambiguous statement of the contribution; currently spread across two locations | medium | Tighten in Week 5; consider promoting to its own paragraph in §6.1 |
| References: 26 entries; should check ordering and consistency | low | Week 5 polish |
| The exact LHAW theorem numbering — P5 audit warned the agent inferred Theorem 2 from arxiv HTML; should verify against the published PDF before submission | medium | Week 5 sanity check |

## Week 5 prep (final week before submission-ready draft)

Week 5 (per execution plan): polish, internal review (rounds 1-2), submission preparation.

**Day-by-day:**
- Mon: Cross-section consistency check; ensure terminology and notation
  match across §1-§7 and appendices. Address Overfull hboxes.
- Tue: `/ultrareview` (multi-agent cloud review).
- Wed: Address ultrareview feedback.
- Thu: Final pass on title, abstract, keywords, figures, references; check
  LHAW theorem numbering against the published PDF.
- Fri: Format for IEEE TIT submission (convert from `article` to `IEEEtran`);
  prepare submission package.

**Post-Week-5 (per execution plan):** rounds 3-4 of internal review (one
trusted reviewer + final response cycle), submission preparation. ~10 days.

---

*End of Week 4 status. Full first draft complete: 21 pages, ~8270 content
words. Ready for Week 5 polish + internal review.*
