# seamqi — Forecast-variance differentials and the LHAW Schur-saturation gap

**Repository:** https://github.com/olegroshka/seamQ

This repository contains the paper **"Forecast-variance differentials and the
LHAW Schur-saturation gap"** by Oleg Roshka, together with the Python scripts
and CSV data that reproduce every numerical claim in the paper.

The paper places a stationary partitioned-VAR(1) forecast-variance differential
inside the Lami–Hirche–Adesso–Winter (LHAW) log-determinant recoverability
framework of Gaussian quantum information. The headline result is that the
matrix $V_{CB} V_B^{-1}$ — the Gaussian conditional-expectation operator —
is simultaneously the best-linear-predictor coefficient of econometrics and
the conditional-mean / gain operator of the LHAW Gaussian recovery channel,
which makes the forecast-variance differential $\sigma^2_C$ and the
log-determinant conditional mutual information $I_M(A:C \mid B)$ the
unweighted-trace and log-determinant functionals of a common Burg /
log-determinant Bregman displacement on the SPD cone.

Three concrete deliverables follow from this bridge:

1. **Trace / Jeffrey / log-det hierarchy** on a common SPD displacement
   (Theorem 5, equation (20)): $\sigma^2_C$, $\mathrm{KL}_{\rm sym}$, and
   $2 I_M$ are three increasingly metric-aware scalarisations of the same
   covariance defect $\beta_0 - \alpha_0 = \Gamma^\top \mathrm{Cov}(A\mid B)^{-1}\Gamma$.
2. **Explicit covariance-level recovery channel** for partitioned VAR(1)
   (Lemma 9) and an operator-norm recovery-error bound controlled by the
   scalar $\sigma^2_C$ (Theorem 10), with a complementary
   $\sigma^2_C$-based upper bound on $I_M$ itself (Corollary 11).
3. **Per-pair / cluster** reading: the seam paper's cluster decomposition
   acquires a matrix-level per-pair LHAW reading with per-pair KL
   identities, and the cross-term $\sigma^2_{C,\mathrm{cross}}$ is a
   bilinear contraction of per-pair Schur gaps through the autoregressive
   coupling, non-additive in the per-pair gaps (Theorems 12 and 14,
   Remarks 13 and 15).

The contribution is structural and translational: all identities live at the
level of classical positive matrices and Gaussian stochastic kernels. No
physical bosonic Gaussian-state interpretation of the two-time covariance is
assumed (see §5 of the paper).

---

## Files in this repository

### Paper

- `seamqi.tex` — LaTeX source (27 pages).
- `seamqi.pdf` — compiled paper.
- `references.bib` — bibliography.
- `b_scout_fig_ablations.{pdf,png}` — Figure 1 in the paper
  (slackness of the operator-norm bound against the true
  $\sigma_{\max}(\Gamma)$, across the 3000-instance structured sweep).
- `b_scout_fig.{pdf,png}` — supplementary figure (referenced in the
  Appendix-E reproduction discussion).

### Reproduction scripts

- `b_scout_bound.py` — single-$K$ comparison of the Theorem-10 bound
  against the elementary Frobenius and triangle-inequality alternatives
  (600 instances, runs in ~1 s).
- `b_scout_ablations.py` — **headline Appendix-E sweep**: 3000 random
  stable VAR(1) instances structured across $K \in \{4, 8, 16, 32, 64\}$,
  $K_{\rm LOC}/K \in \{0.25, 0.5, 0.75\}$, and spectral radius
  $\rho(\mathbf{A}) \in [0.1, 0.95]$, plus ablations over the
  autoregressive matrix structure, innovation conditioning, and seed
  sensitivity (~5 s).
- `b_scout_pushtest.py` — extrapolation to $K \in \{128, 256\}$, an
  adversarial-conditioning sweep, and a VAR($p=2$) bridge-identity
  sanity check (~5 s).
- `c_ait_explore.py` — Appendix-B MDL/BIC threshold verification on
  80 random configurations and a check of the information-bottleneck
  identity $I_M(A:C\mid B) = I(A,B;C) - I(B;C)$ (~1 s).
- `c_harp_empirical.py` — Appendix-D empirical check on the HARP
  93-actor quarterly intensity panel. **Requires external data** — see
  the *HARP data* note below.

### Data

- `b_scout_results.csv` — 600-row CSV output of `b_scout_bound.py`.
- `b_scout_ablations_results.csv` — 3000-row CSV output of
  `b_scout_ablations.py`, used to produce Figure 1.

---

## How to reproduce

### Requirements

- **Python 3.11+** with `numpy`, `scipy`, `pandas`, `matplotlib`. A
  recent Anaconda or Miniconda environment works; alternatively
  `pip install numpy scipy pandas matplotlib`. The paper's headline
  was originally produced with NumPy 1.26 / SciPy 1.13, but the
  scripts also reproduce bit-stably under NumPy 2.x / SciPy 1.15.
- (For `c_harp_empirical.py` only:) `pyarrow` and the HARP panel data
  (see below).
- (For recompiling `seamqi.pdf`:) any standard TeX Live / MiKTeX
  distribution. The paper uses the `quantumarticle` document class; the
  paper compiles with the standard four-pass chain
  `pdflatex × 4 + bibtex × 1`.

### Run the experiments

The scripts are self-contained (except `c_harp_empirical.py`) and write
their outputs to the same directory. From the repository root:

```bash
python b_scout_bound.py       # ~1 s,  prints headline + writes b_scout_results.csv
python b_scout_ablations.py   # ~5 s,  prints headline + writes b_scout_fig_ablations.{pdf,png} + CSV
python b_scout_pushtest.py    # ~5 s,  prints push-test + VAR(2) bridge check
python c_ait_explore.py       # ~1 s,  prints MDL/BIC 80/80 + IB identity
```

On Windows, set `PYTHONIOENCODING=utf-8` first so the printed Unicode
$\sigma$ / $\Gamma$ characters render correctly:

```powershell
$env:PYTHONIOENCODING = "utf-8"
python b_scout_ablations.py
```

### Expected numerical output

Each script's headline numbers match the values reported in the paper to
the digits shown. As of the most recent reproduction (Python 3.13,
NumPy 2.1.3, SciPy 1.15.3, May 2026):

| Script | Paper claim | Reproduced |
|---|---|---|
| `b_scout_ablations.py` | median slackness 1.63 over 3000 instances | **1.627** |
| `b_scout_ablations.py` | mean 1.78 | **1.775** |
| `b_scout_ablations.py` | 95th percentile 2.97 | **2.966** |
| `b_scout_ablations.py` | max 3.43 | **3.427** |
| `b_scout_ablations.py` | Frobenius median 1.27 | **1.272** |
| `b_scout_ablations.py` | tighter than triangle 97.1% | **97.1%** |
| `b_scout_ablations.py` | per-$K$ medians 1.05 / 1.26 / 1.57 / 2.04 / 2.76 | **1.049 / 1.257 / 1.567 / 2.044 / 2.763** |
| `b_scout_pushtest.py` | $K=128$ median 4.00 | **4.001** |
| `b_scout_pushtest.py` | $K=256$ median 5.50 | **5.495** |
| `b_scout_pushtest.py` | VAR(2) bridge identity, 20/20 at $<10^{-14}$ | **20/20 at $\le 9.4 \times 10^{-15}$** |
| `c_ait_explore.py` | MDL ordering matches BIC on 80/80 configs | **80/80** |
| `c_ait_explore.py` | IB identity $I_M = I(A,B;C) - I(B;C)$ to $2\times10^{-15}$ | **$1.4\times10^{-15}$** |

The scripts use fixed seeds, so the match is bit-stable across runs on
the same NumPy version. Tiny third-decimal differences across major
NumPy versions are expected and benign.

### HARP data (Appendix D)

`c_harp_empirical.py` reads the 93-actor × 84-quarter intensity panel
from a separate research project at
`C:\Users\olegr\PycharmProjects\harp\data\intensities\experiment_a1_intensities.parquet`
(the path is currently hard-coded at the top of the script). The
underlying empirical analysis and the panel itself are described in the
companion paper

> Roshka, O. (2026). *Global Persistence, Local Residual Structure:
> Forecasting Heterogeneous Investment Panels.* arXiv:2604.09821.

Users who only want to verify the matrix-bridge identities and the
Appendix-E numerical sweep can skip this script — it is a plug-in
empirical sanity check that does not enter any of the load-bearing
theorems. The paper's HARP discussion is also explicitly bracketed as
a *descriptive* high-dimensional plug-in, not as a valid model-selection
inference at the present $(n_A n_C, N) = (200, 61)$ scaling (Appendix
D, last paragraph). If you have access to the HARP parquet, edit the
`HARP_DIR` constant at the top of `c_harp_empirical.py` to point at
your local copy.

### Recompile the paper

```bash
pdflatex seamqi.tex
bibtex   seamqi
pdflatex seamqi.tex
pdflatex seamqi.tex
pdflatex seamqi.tex
```

The build should be impeccable: 0 errors, 0 warnings, 0 overfull /
underfull boxes, 27 pages.

---

## Citing

If you find this work useful, please cite the paper directly:

```bibtex
@misc{roshka2026seamqi,
  author       = {Roshka, Oleg},
  title        = {Forecast-variance differentials and the {LHAW} {S}chur-saturation gap},
  year         = {2026},
  howpublished = {arXiv preprint},
  url          = {https://github.com/olegroshka/seamQ}
}
```

(The arXiv identifier will be filled in once the preprint is posted.)

The companion seam and HARP papers, which provide the partitioned
VAR(1) setting and the empirical panel data respectively, are:

- Roshka, O. (2026). *Asymptotic variance reduction at remainder blocks
  under joint VAR(1) over per-block AR(1)*. SSRN preprint
  (abstract id 6721240).
- Roshka, O. (2026). *Global Persistence, Local Residual Structure:
  Forecasting Heterogeneous Investment Panels.* arXiv:2604.09821.

---

## License

This repository is released under the MIT License. See `LICENSE`.
