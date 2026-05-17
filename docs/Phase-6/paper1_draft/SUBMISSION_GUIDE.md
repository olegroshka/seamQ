# Paper 1 — Submission guide

**Last updated:** 2026-05-17. **Strategy:** arXiv preprint first, then Quantum journal.
**Master source:** `quantum-journal/paper1.tex` (quantumarticle class, onecolumn,
21 pages). Same source is used for both arXiv and Quantum submission.

This doc is the step-by-step submission walkthrough for Paper 1. It covers
arXiv (the immediate-visibility preprint) and Quantum journal (the
peer-reviewed publication target). Both are free.

---

## Why this path

Per the cost/fit analysis (committed earlier in the project):

- **IEEE Transactions on Information Theory** — Free to submit and publish
  non-OA; ~$2K APC only if you opt into open access. The original target.
- **IEEE QCE 2026 conference** — Registration fee ~$1K-1.5K minimum for at
  least one author to attend; tech-paper deadline missed (April 27); poster
  Phase 1 deadline June 1 still open. Fit is mixed: a quantum-conference
  audience may push back on "where's the quantum" given that we explicitly
  show V_cov is not generically bosonic.
- **arXiv preprint** — Free, immediate, establishes priority date,
  community-standard for QI/info-theory.
- **Quantum journal** (https://quantum-journal.org) — Free, peer-reviewed,
  community-supported (no APC), perfect audience match for Gaussian-QI /
  Petz / log-det CMI / recoverability work. Same kind of papers as LHAW 2017
  and Lami-Das-Wilde 2017.

The strategy combines arXiv (immediate visibility) and Quantum (peer review)
without paying any open-access fee or registration fee.

---

## Step 1 — arXiv preprint

### Prerequisites

1. **arXiv account.** If you don't have one, register at
   https://arxiv.org/user/register. First-time submitters go through a
   moderation queue (1–3 days typically).
2. **ORCID iD** (optional but recommended). Register at https://orcid.org
   (free). Link to your arXiv account.
3. **Affiliation.** "Independent researcher" is fine if you have no
   institutional affiliation.

### Submission package

The submission bundle is `paper1_arxiv_submission.tar.gz` (in this folder),
built from the `quantum-journal/` master copy. It contains:
- `paper1.tex` — the LaTeX source (quantumarticle class, onecolumn)
- `references.bib` — the BibTeX bibliography
- `paper1.bbl` — the pre-built `.bbl` file (arXiv does not run BibTeX;
  this is required for citations to appear)
- `p3_heisenberg_scatter.png` — Figure 2

To re-build the tarball after edits to `quantum-journal/paper1.tex`:
```
cd docs/Phase-6/paper1_draft
# Refresh the staged copies from the master quantum-journal/ directory
cp quantum-journal/paper1.tex \
   quantum-journal/references.bib \
   quantum-journal/paper1.bbl \
   quantum-journal/p3_heisenberg_scatter.png \
   paper1_arxiv_submission/
# Rebuild the tarball
tar -czvf paper1_arxiv_submission.tar.gz \
  -C paper1_arxiv_submission \
  paper1.tex references.bib paper1.bbl p3_heisenberg_scatter.png
```

Note: `paper1.bbl` is the build artefact. Regenerate it by running the full
compile chain inside `quantum-journal/` first:
```
cd docs/Phase-6/paper1_draft/quantum-journal
pdflatex paper1.tex && bibtex paper1 && pdflatex paper1.tex && pdflatex paper1.tex
```
Then re-stage as above.

### arXiv metadata to fill in

**Title:** Forecast-variance differentials as Gaussian Petz recovery errors

**Authors:** Oleg Roshka (independent researcher)

**Abstract** (paste the abstract from paper1.tex; ~280 words):

> The matrix $V_{CB} V_B^{-1}$ has three names in three disconnected
> literatures: the Gaussian conditional-expectation matrix (probability),
> the best linear predictor (econometrics), and the Gaussian Petz channel
> mean (quantum information). We use this identification to place the
> seam paper's forecast-variance differential $\sigma^2_C$ for a stationary
> partitioned vector autoregression of order one inside the Gaussian
> information-theoretic recoverability framework of
> Lami--Hirche--Adesso--Winter (2017). Specifically: (i) the LHAW Gaussian
> Petz recovery channel from the past-REM marginal, when restricted to the
> (present-REM | past-REM) channel, coincides with the best linear
> predictor / restricted-observer one-step forecast operator; (ii) the
> $(C,C)$-block Petz recovery error trace-normalises to $\sigma^2_C$ minus
> the innovation-noise marginal; (iii) the seam Theorem T2 cluster
> decomposition acquires a per-pair Petz-recoverability reading by LHAW
> Theorem 2 applied pair-wise. We also give a Burg-entropy Bregman-divergence
> identity relating $\sigma^2_C$ (an unweighted trace) to the log-determinant
> Gaussian conditional mutual information (a weighted log-det), and a
> Bregman/Hölder upper bound on the Petz Markov gap by $\sigma^2_C$ that
> combines with Sutter--Berta--Tomamichel approximate-recovery inequalities
> to control the operator-norm recovery error in terms of $\sigma^2_C$. A
> direct strengthening to a bosonic-state interpretation of the two-time
> covariance $V_{\mathrm{cov}}$ is not available generically: in a numerical
> sweep over six hundred random stable VAR(1) instances at dimensions
> $K \in \{4, 6, 8, 12\}$, $V_{\mathrm{cov}}$ passes the Heisenberg
> uncertainty condition in only $28.8\%$ of cases. None of our identifications
> depend on the bosonic lift; the classical-Gaussian framework suffices uniformly.

**Comments** (optional, for "Comments" field):

> 21 pages, 2 figures. Author email: oleg.roshka.pp@gmail.com. Companion
> empirical paper (Paper 2) in preparation. Supplementary code at
> [repository URL TBD if you choose to publish it].

**Primary subject category:**
- `cs.IT` (Computer Science: Information Theory)

**Cross-list categories** (pick at least one; suggest all three):
- `math.ST` (Mathematics: Statistics Theory) — for the seam-paper /
  partitioned-VAR audience
- `quant-ph` (Quantum Physics) — for the Petz recovery / Gaussian QI
  audience
- `math.PR` (Mathematics: Probability) — for the Gaussian conditional
  expectation / Schur complement structure

**MSC2020 codes** (optional but useful):
- `62M10` (Time series, auto-correlation, regression, etc.)
- `94A17` (Measures of information, entropy)
- `81P45` (Quantum information, communication, networks)
- `60J60` (Diffusion processes; Markov processes) — for the recoverability
  angle

**ACM classifications** (optional):
- `G.3` (Probability and Statistics)
- `E.4` (Coding and Information Theory)

**License:** arXiv non-exclusive license to distribute (default,
recommended). Allows you to keep copyright and submit to journals later.
Do NOT pick CC-BY/CC-BY-NC unless you intend to make the preprint fully
open-licensed.

### Submission workflow

1. Go to https://arxiv.org/submit and start a new submission.
2. Upload `paper1_arxiv_submission.tar.gz`.
3. Verify the compiled PDF preview looks right.
4. Fill in metadata (title, authors, abstract, categories per above).
5. Submit. First submission goes to moderation (1–3 days); subsequent
   submissions are usually instant.
6. Receive arXiv ID (e.g., `arXiv:2605.XXXXX`) and DOI.

### After arXiv

Once the preprint is live:
- Update the project's INDEX.md / FINDINGS.md with the arXiv ID for
  citation tracking.
- Email collaborators / mention on whatever channel you use.
- Move on to Step 2.

---

## Step 2 — Quantum journal submission

### Why Quantum

- **No APC.** Community-supported via SCOAP3-style model.
- **Peer-reviewed.** Reasonable turnaround (3–4 months median to first
  decision).
- **Perfect audience.** LHAW 2017, Lami-Das-Wilde 2017, Adesso et al
  papers regularly published here.
- **arXiv-friendly.** Quantum requires papers to be on arXiv before
  submission; they link to the arXiv version.

### Prerequisites

1. **Quantum journal account.** Register at https://quantum-journal.org.
2. **Live arXiv preprint** (Step 1 complete) — Quantum requires arXiv ID.
3. **`quantumarticle` LaTeX class** — Quantum has a specific document
   class. Download from https://quantum-journal.org/papers/q-recent/.
   - It's based on `revtex4-2` with custom journal formatting.
   - Some adjustments needed: title, abstract, author block.
4. **ORCID iD** — Quantum requires ORCID for at least the corresponding
   author.

### Source is already in Quantum format

`quantum-journal/paper1.tex` is already the `quantumarticle` version. It
uses `\documentclass[a4paper,onecolumn,11pt]{quantumarticle}` and the
revtex-style `\author{}\affiliation{}\email{}` author block. Compile chain
inside `quantum-journal/`:
```
pdflatex paper1.tex
bibtex paper1
pdflatex paper1.tex
pdflatex paper1.tex
pdflatex paper1.tex     # 4th pass settles xrefs in some kernels
```
Compiles to **21 pages, 0 errors, 0 warnings, 0 overfull/underfull boxes**
under TeX Live 2026 / LaTeX 2025-11-01.

### Quantum submission workflow

1. Go to https://quantum-journal.org/papers/ and click "Submit".
2. Enter the arXiv ID of your preprint.
3. Fill out the submission form:
   - **Suggested editors:** look at Quantum's editorial board; pick 2-3
     working on Gaussian quantum information / Petz recovery / continuous
     variable systems. Likely candidates: Gerardo Adesso, Andreas Winter,
     Mark Wilde, Ludovico Lami (if not author).
   - **Suggested referees:** 3-5 names. Avoid LHAW 2017 co-authors
     (conflict of interest); include 1–2 econometric statisticians.
   - **Conflicts:** disclose any co-author conflicts.
4. Upload the Quantum-formatted PDF + LaTeX source.
5. Submit.

### After Quantum submission

Quantum will:
1. Run an editorial assessment (~2–4 weeks).
2. If accepted for review, send to ~2 referees (~6-12 weeks).
3. First decision: accept, minor/major revision, or reject.
4. Revision cycles as needed.
5. Final acceptance + DOI assignment + publication on quantum-journal.org.

Total expected time arXiv → published: ~4–6 months.

---

## Step 3 — Post-publication

After Quantum acceptance + DOI:
- Update arXiv with the journal-reference (linking the preprint to the
  published version).
- Update INDEX.md with the DOI and citation.
- Decide on Paper 2 venue (likely JMLR or similar — see
  `paper2_frame_incompatibility_diagnostic_outline.md`).

---

## Backup options if Quantum rejects

In rough order of preference:
1. **Information and Inference** (Oxford) — free, peer-reviewed, broader
   audience.
2. **Open Systems & Information Dynamics** (Sky Tree / Springer) — free,
   QI-friendly, smaller readership.
3. **Bernoulli** (free, statistics audience) — would need econometric
   framing emphasis.
4. **Annals of Statistics** (free, statistics audience) — top-tier;
   slower; some preference for original methodology.
5. **arXiv-only** — leave as preprint; many in QI cite preprints.

**Avoid as primary targets** (cost-prohibitive or wrong fit):
- IEEE TIT (free to submit; only OA costs money; viable but slower than Quantum).
- Conferences in general (registration fees + travel; not free).
- MDPI journals (Entropy, Mathematics, etc. — APC ~$2K).

---

## Pre-arXiv-submission checklist

Before clicking "submit" on arXiv:
- [x] `quantum-journal/paper1.pdf` compiles cleanly with
      `pdflatex && bibtex && pdflatex && pdflatex && pdflatex` —
      zero errors, zero warnings, zero overfull/underfull boxes
      (verified 2026-05-17 on TeX Live 2026 / LaTeX 2025-11-01).
- [x] All citations resolve (no `[?]` in the rendered PDF).
- [x] `paper1_arxiv_submission.tar.gz` compiles standalone (no BibTeX
      needed) — verified by extracting to a clean directory and running
      pdflatex three times. Output: 21 pages.
- [x] Figures render correctly.
- [ ] Abstract and title match the LaTeX source (no orphaned text from
      Week 5 polishing).
- [ ] Author re-read complete (cool-off + critical pass).
- [ ] Optionally: `/ultrareview` run + feedback addressed (user-triggered).
- [ ] Optionally: trusted-reviewer pass complete (~1 week external review).

The arXiv preprint is the lowest-risk publication step; you can update
the preprint at any time after submission. Many authors do an initial
arXiv post + revise as Quantum review comes in.

---

*End of submission guide. Next concrete action: run author re-read + (optional)
/ultrareview, then submit `paper1_arxiv_submission.tar.gz` to arXiv per Step 1.*
