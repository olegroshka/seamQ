# Paper 1 — Week 1 status

**Date:** 2026-05-16.
**Plan:** `../paper1_execution_plan_S2_S6.md` §S5 Week 1.
**Goal:** Self-contained §1 + §2 + complete `references.bib` + draft figure.

---

## Deliverables produced

| Item | File | Status |
|---|---|---|
| `references.bib` (all key citations) | `references.bib` | DONE (1.3K words, 26 entries) |
| §1 Introduction (1.1–1.4 + notation) | `paper1.tex` | DONE (~1400 words) |
| §2 Preliminaries (2.1–2.5) | `paper1.tex` | DONE (~1300 words) |
| Sections 3–7 placeholders | `paper1.tex` | placeholder text |
| Appendices A–C placeholders | `paper1.tex` | placeholder text |
| LaTeX builds cleanly | `paper1.pdf` (8 pp.) | DONE — no warnings |
| Figure (Schur complement picture) | TBD | **DEFERRED to Week 2-3** |

## Word counts (verified)

- Abstract: ~280 words
- §1 Intro (1.1 motivation + 1.2 σ²_C recap + 1.3 Gaussian-QI parallel + 1.4 main theorem + 1.5 notation): ~1400 words
- §2 Preliminaries (2.1 VAR(1) + 2.2 V_cov + 2.3 σ²_C closed form + 2.4 cluster decomposition + 2.5 LHAW Theorem 2): ~1300 words

**Total Week 1 content:** ~3000 words (target was ~2400). Above plan, headroom for tightening.

## Compilation

Single command:
```
cd docs/Phase-6/paper1_draft
pdflatex paper1.tex && bibtex paper1 && pdflatex paper1.tex && pdflatex paper1.tex
```
Output: `paper1.pdf` (8 pages, 393 KB, clean compile, all citations resolved).

## What's in §1 (the central setup the rest of the paper needs)

### §1.1 Motivation
Establishes the partitioned-VAR forecasting context, introduces σ²_C from the seam paper,
cites the harp paper's empirical anchor (ΔR² ≈ +0.047 on 10/10 windows), and frames the
algebraic homology with Gaussian QI as the paper's question.

### §1.2 σ²_C closed form (Eq. (\ref{eq:sigC_closedform}))
States the explicit closed form as a Schur complement, with explicit reference to seam
Theorem T1 and the cluster decomposition T2.

### §1.3 The Gaussian-QI parallel
Enumerates five Gaussian-QI primitives that share the Schur-complement operation
(Adesso-Datta, log-det CMI, Petz recovery, Williamson, R\'enyi-2). Notes that this paper
makes ONE specific bridge precise — the LHAW Theorem 2 / Petz recovery one.

### §1.4 Main theorem (informal) — Theorem 1.1
The headline statement, in three parts:
- (i) σ²_C = trace error of Gaussian Petz recovery channel
- (ii) Petz conditional-mean = BLP / restricted forecast
- (iii) σ²_C and I_M(A:C|B) are Bregman-dual functionals on the SPD cone

Plus outline of §3–§7.

### §1.5 Notation
Standard: column vectors, partition notation, M_S submatrix convention, M ≻ 0, the SPD
cone notation 𝒮_n^{++}.

## What's in §2 (the prerequisites for §3)

### §2.1 Partitioned VAR(1)
States the model, Lyapunov equation, citing Hamilton 1994.

### §2.2 V_cov and its block structure
Defines V_cov as a 2K × 2K positive matrix, identifies the (A, B, C) = (past-LOC,
past-REM, present-REM) tripartite splitting that the rest of the paper uses.

### §2.3 Forecast-variance differential closed form
Restates Eq. \ref{eq:Cov_C_given_B}, \ref{eq:DV_def}, \ref{eq:sigC_DV} in the new
notation. Establishes ΔVar_REM as the central object (Phase-2 Path β terminology).

### §2.4 Cluster decomposition (seam Theorem T2)
Defines M(a, b) (Eq. \ref{eq:Mab}), states the decomposition (Eq. \ref{eq:T2}), gives
the explicit cross-term (Eq. \ref{eq:sigCcross}), and the corollary linking to Gaussian
conditional independence (Lauritzen).

### §2.5 LHAW Theorem 2 (Theorem 2.1)
States the five-way equivalence: log-det CMI = 0 ⇔ Schur saturation ⇔ block-diagonal
precision ⇔ Y = X β^{-1} Z ⇔ Gaussian Petz recovery exists. With explicit emphasis that
this holds for any positive V_ABC — no symplectic / Heisenberg constraint required.
Cites \cite{lami2017logdet} with the verified arXiv:1703.06149 from P5 audit.

## Plan-vs-reality

| Plan element | Status | Notes |
|---|---|---|
| Mon: §1.1–1.2 ~600 words | ✓ delivered | as planned |
| Tue: §1.3–1.4 ~600 words | ✓ delivered | as planned |
| Wed: references.bib | ✓ delivered | 26 entries; covers everything needed for §3-§7 |
| Thu: §2.1–2.3 ~600 words | ✓ delivered | as planned |
| Fri: §2.4–2.5 ~600 words | ✓ delivered | as planned |
| **Bonus:** LaTeX compiles | ✓ delivered | early sanity check passed |
| **Deferred:** Schur-complement figure | not started | Week 2 has slack; pull in there |

Week 1 outcome: **on plan, slightly ahead on word count, with the engineering infrastructure
(LaTeX builds, citations resolve, theorem environments) all working.**

## Key design choices made in Week 1

1. **Article class for now.** Will convert to `IEEEtran` when targeting IEEE TIT for
   final submission. Easier to write in standard article while drafting.

2. **The (A, B, C) labeling.** The paper uses (A, B, C) = (past-LOC, past-REM, present-REM)
   per Phase-2 Path β. Stated explicitly in §2.2 to avoid confusion with the seam paper's
   own (A, Σ_f) parameter notation.

3. **N_total = K canonical normalization.** Made explicit in §2.3 so we don't have to
   carry N_total around in every formula.

4. **No bosonic vocabulary in §1, §2.** The framework is "classical Gaussian recoverability"
   throughout. Bosonic / symplectic / Heisenberg appears only in §1.3 (as motivation
   from prior literature) and §5 (the no-go section). The reader who doesn't accept
   bosonic structure can read §1, §2, §3, §4 entirely as classical-Gaussian linear algebra.

5. **LHAW Theorem 2 stated in full.** Five-way equivalence (i)-(iv) made explicit at the
   end of §2. This is the workhorse theorem for §3-§4.

## Risks / open issues from Week 1

| Risk | Mitigation |
|---|---|
| §1.3 "algebraic parallel" framing might be perceived as light "literature dump" | Tighten in Week 5 polish; consider folding (i)-(v) into a single 2-sentence remark with citations |
| §2.5 LHAW Theorem statement is verbatim from the audit; needs verification against the actual paper PDF | Open PDF locally + cross-check theorem numbering before submission |
| Figure deferred | Pull into Week 2; the Schur-complement diagram lives naturally next to Claim 1 |
| The phrase "best linear predictor (BLP)" assumes econometric reader; some QI readers may need it spelled out | Define in §2.3 footnote next time |

## Week 2 prep

Week 2 (per execution plan): §3 main theorem, three Claims, all proofs.

**Prerequisites already done in Week 1:**
- Notation
- LHAW Theorem 2 statement (§2.5)
- σ²_C closed form (§2.3)
- ΔVar_REM definition (Eq. \ref{eq:DV_def})

**Week 2 needs to write:**
- §3.1 Tripartite Gaussian state V_ABC (~400 words)
- §3.2 The Petz recovery map for V_ABC (~600 words; needs explicit Lemma A1 stating
  the LHAW Petz formula in matrix form)
- §3.3 Claim 1: Petz conditional-mean = BLP forecast (~500 words; algebraic proof)
- §3.4 Claim 2: σ²_C = trace error (~500 words; uses Lyapunov identity)
- §3.5 Claim 3: trace-linear / log-det Bregman duality (~500 words; uses the P6 audit
  framework)

**Week 2 figure:** the Schur-complement diagram (originally Week 1 deferred). Will draw
in TikZ or import from existing matplotlib if I had one.

Total Week 2 target: ~2500 words for §3 + figure.

---

*End of Week 1 status. Compile with `pdflatex paper1.tex && bibtex paper1 && pdflatex
paper1.tex && pdflatex paper1.tex` from this directory.*
