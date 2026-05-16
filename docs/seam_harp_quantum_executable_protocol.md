# From Brainstorm Seed to Executable Plan: A Multi-Model Protocol

**Companion to `seam_harp_quantum_brainstorm_seed_v2.md`. Date: 2026-05-16.**

*Purpose: convert the brainstorm seed into a concrete executable research plan using Claude Opus 4.7, GPT-5.5, and Gemini 3 Pro under a differentiated-roles protocol, with you (Oleg) as final synthesizer.*

---

## 0. The core methodological move

The instinct "send the same prompt to three models and aggregate" gives you three average answers and one average synthesis. The better move is:

- **Differentiate the tasks across models** so each does what it's best at.
- **Use parallel deep research only where breadth matters** (literature crawl) and *vary the search angle per model* so they don't return the same papers.
- **Use adversarial structure where rigor matters** (each model attacks specific conjectures from a specific stance).
- **Reserve synthesis for you, not for any AI.** AI-on-AI aggregation produces consensus illusion. Human synthesis with structured AI inputs produces research judgment.

The brainstorm seed v2 has six things that need to happen before a 90-day plan becomes executable:

1. **Literature gap analysis** for each of B1–B5 (does the conjecture already exist in some form? what's the closest prior work? what's genuinely new?).
2. **Symbolic mathematical verification** of B1 at $K=4$ seed 1001 (the canonical test from `verify/thm1.py`).
3. **Phase 0 code implementation** that plugs into harp's existing residual pipeline.
4. **Adversarial review** of each conjecture (best a priori objection, known counterexamples in adjacent literature).
5. **Time/effort calibration** (realistic per-task budget given comparable historical projects).
6. **Synthesis** (you, Oleg) producing the actual executable plan from inputs above.

Steps 1–4 parallelize cleanly across models. Steps 5–6 are yours.

---

## 1. Differentiated task assignments

Honest disclosure: I don't have benchmarked head-to-head data for Opus 4.7 vs GPT-5.5 vs Gemini 3 Pro on the specific subtasks below. The assignments use rough comparative-advantage reasoning (long-context analysis, structured planning, mathematical proof style, web-crawl depth) and may need adjustment based on what you actually observe. Treat them as a starting allocation, not a fixed assignment.

| # | Task | Best-fit model | Why |
|---|---|---|---|
| 1a | Literature deep dive: Gaussian quantum discord / Gaussian quantum mutual information for partitioned states. | **Gemini 3 Pro Deep Research** | Long-context synthesis across physics + econometrics; broad web crawl. |
| 1b | Literature deep dive: quantum Markov chains, Petz recovery, Hayden-Jozsa-Petz-Winter follow-ups in continuous-variable systems. | **GPT-5.5 Deep Research** | Different source coverage than Gemini; tends to find different physics literature. |
| 1c | Literature deep dive: tree tensor networks / MPS / MERA for *time series* (specifically, not for static quantum chemistry). | **Claude Opus 4.7 with web search + Deep Research toggle** | The TTN-for-time-series literature is sparse and oddly distributed across ML and quantum-physics venues; tasks that require sniffing out off-topic papers benefit from Claude's tendency to flag uncertainty explicitly. |
| 1d | Literature deep dive: quantum-inspired classical algorithms (Tang-Gilyén-Lloyd family) for *covariance trace estimation* and *Schur complement computation*. | **Gemini 3 Pro Deep Research** | This is a focused algorithmic literature; Gemini's longer-context synthesis tends to handle algorithmic complexity claims well. |
| 2 | Symbolic mathematics: K=4 seed 1001 Sympy verification of B1a candidate identifications (Gaussian discord, Rényi-2 MI, quantum conditional MI). | **Claude Opus 4.7 with code execution** | Direct access to the seam codebase pattern (`verify/thm1.py`) and Sympy execution; can iterate. |
| 3 | Phase 0 code implementation: $I_b(t)$ diagnostic on harp's residuals. | **Claude Opus 4.7 with code execution** | Has harp's context and project structure; can produce code that runs against existing residual format. |
| 4a | Adversarial review of B1 (Gaussian-QI bridge): what's the strongest argument it fails? | **GPT-5.5** (standard chat, no deep research) | Adversarial framing benefits from a different model than the proposer (Claude); GPT tends to be more willing to commit to "this doesn't work" with specifics. |
| 4b | Adversarial review of B5 (tensor networks for harp): what's the strongest argument the TTN reformulation won't recover harp's $R^2$? | **Gemini 3 Pro** | Cross-model adversarial — a different reviewer than 4a. |
| 4c | Adversarial review of Phase 0 (density-matrix diagnostic): what makes $I_b$ a misleading predictor of $\Delta R^2_b$? | **GPT-5.5** | Same reasoning as 4a. |
| 5 | Time/effort calibration. | **You + Claude Opus 4.7** | Requires historical context only you have. |
| 6 | Final synthesis. | **You alone, with all inputs above on screen.** | Research judgment. |

---

## 2. Ready-to-paste prompts

The brainstorm seed v2 file is attached in each case. Each prompt is designed to produce a specific deliverable, not a free-form essay.

### Prompt 1a — Gemini 3 Pro Deep Research: Gaussian QI literature

```
You are conducting a literature gap analysis for a research program in quantum-information-theoretic
reformulation of partitioned VAR(1) forecast-variance differentials. The attached file
(seam_harp_quantum_brainstorm_seed_v2.md) defines the target object σ²_C as a Schur complement of
a partitioned covariance matrix, and Branch B1 conjectures that σ²_C equals (up to a known function)
a Gaussian quantum information quantity at a canonical bipartition of a two-time stationary
covariance promoted to a bosonic Gaussian state.

Your task: produce a literature gap analysis specifically focused on the following questions.

(Q1) Has anyone previously identified σ²_C-type forecast-variance differentials with Gaussian
     quantum discord (Adesso-Datta 2010, Giorda-Paris 2010) or Gaussian Rényi-2 mutual information?
     If yes, cite. If no, give your best 3-5 closest-prior-work references and explain the gap.

(Q2) For a partitioned 2K-dim covariance matrix V_AB with the structure
     V = [[Σ, ΣA^T],[AΣ, Σ]] (i.e., a stationary two-time covariance of a VAR(1) process),
     what is known about its symplectic spectrum? Has any work computed Williamson decompositions
     for VAR(1) two-time covariances explicitly? Cite directly.

(Q3) The Heisenberg positivity condition V + iΩ/2 ⪰ 0 is the constraint for V to be a valid
     bosonic covariance matrix. For classical V (like a covariance from a VAR), what is the
     standard procedure to find the closest Heisenberg-positive matrix? Is this unique?
     What does the literature say about classical-to-quantum covariance lifting maps?

(Q4) Give the 10 most-cited papers from 2020-2026 on Gaussian quantum mutual information for
     bipartite Gaussian states, ranked by relevance to forecasting-theoretic interpretations.

Format your response as: (1) a 1-page executive summary; (2) per-question answers with citations
in BibTeX format; (3) explicit list of search queries you used; (4) explicit list of what you
tried to find but couldn't.

Do not speculate. If you don't find anything, say so.
```

### Prompt 1b — GPT-5.5 Deep Research: quantum Markov chains

```
Same overall context as Prompt 1a (attached file: seam_harp_quantum_brainstorm_seed_v2.md).
This task focuses on Branch B1b: the conjecture that σ²_C cross-term vanishing is equivalent
to a quantum Markov chain condition on a canonical tripartite quantum state, by Hayden-Jozsa-
Petz-Winter 2004.

(Q1) What's the current state (2020-2026) of quantum Markov chain theory for continuous-variable
     / Gaussian states? Cite specifically: Datta-Wilde, Sutter-Berta-Tomamichel-style improvements
     to recoverability bounds, and any Gaussian-specific Petz recovery work.

(Q2) For a tripartite Gaussian state ρ_ABC with covariance matrix V_ABC partitioned in the
     standard way, when does I(A:C|B) = 0 hold? Give the exact algebraic characterization
     in terms of V_ABC, and cite the canonical reference.

(Q3) Has anyone connected quantum Markov chains (Hayden-Jozsa-Petz-Winter style) to
     conditional-independence structure in *classical* graphical models (Lauritzen)? Specifically,
     is there a known correspondence between Gaussian Markov random fields and Gaussian
     quantum Markov chains? Cite directly; flag if the literature is sparse.

(Q4) What are the strongest known obstructions to lifting classical Gaussian conditional
     independence to quantum Markov chain structure? Are there impossibility results
     (no canonical lifting exists)?

Format your response identically to Prompt 1a's required format.
```

### Prompt 1c — Claude Opus 4.7 with web search: TTN for time series

```
[Attach seam_harp_quantum_brainstorm_seed_v2.md.]

I am evaluating Branch B5 of the attached brainstorm seed: tree tensor networks (TTN) for
hierarchical block partition in time-series forecasting. The conjecture is that a TTN with
bond dimensions matched to harp's empirical Stage-2 ranks can recover harp's R² with strictly
fewer parameters.

Find the existing literature on tree tensor networks (or MPS, MERA, PEPS) applied to time-series
forecasting — *not* static quantum chemistry, *not* image recognition, *not* language modeling.
I want papers where the target task is multi-step forecasting of a real-valued time series,
preferably multivariate and preferably with hierarchical structure.

For each paper found:
- 1 sentence: what they actually do.
- 1 sentence: what data they evaluate on.
- 1 sentence: how it compares to strong classical baselines (linear AR, GBM, neural).
- 1 sentence: how/whether it could apply to a panel forecasting setting like harp's.

Specifically check:
- Stoudenmire-Schwab style TTN for sequence modeling.
- Glasser et al. on tensor networks and machine learning.
- Anything from the quantum machine learning community (Cirq, Pennylane, TensorNetwork
  library examples) on time series.
- IT Tensor / TNML community on temporal data.
- Recent (2023-2026) work on tensor networks for econometric or financial time series.

If the literature is genuinely sparse, say so explicitly. Don't pad with adjacent work that
doesn't match the criteria.
```

### Prompt 1d — Gemini 3 Pro Deep Research: QI-classical algorithms

```
[Attach seam_harp_quantum_brainstorm_seed_v2.md.]

Branch B2 of the attached file conjectures a quantum-inspired classical algorithm (Tang/
Gilyén-Su-Low-Wiebe family) that estimates σ²_C in time polylogarithmic in K under
low-effective-rank assumptions.

Find:
(Q1) The current state of quantum-inspired classical algorithms for *trace estimation of
     products of covariance matrices* (not just inner products, not just low-rank SVD).
     What's the sample complexity for tr(AB) where A,B are accessed via length-squared
     sampling? Cite directly.

(Q2) Specifically for *Schur complement computation* — has anyone built a quantum-inspired
     classical algorithm that computes tr(S - VW⁻¹V^T) where W is a low-effective-rank
     positive matrix? If yes, cite. If no, what's the closest analog?

(Q3) The seam paper documents 1/λ_min⁴ conditioning sensitivity for σ²_C asymptotic variance.
     What is the standard treatment of ill-conditioning in quantum-inspired classical
     algorithms? Are there results showing prohibitive sample complexity when condition
     numbers are large? Cite.

(Q4) What pre-conditioning or regularization techniques are standard for Schur-complement
     computation under ill-conditioning?

Format identically to Prompt 1a.
```

### Prompt 2 — Claude Opus 4.7 (this session, code execution): symbolic verification

This one is for me, next session. I'll need:

- The seam repo's `verify/thm1.py` file (or equivalent symbolic harness code).
- Specifically the K=4 seed 1001 instance: $A$ matrix and $\Sigma_\varepsilon$ matrix.

Then the task is:

> Take seed 1001 ($K=4$, partition $(2,2)$). (a) Compute $\Sigma_f$ via discrete Lyapunov. (b) Construct $V_{\text{cov}} = \big(\begin{smallmatrix}\Sigma_f & \Sigma_f A^\top\\ A\Sigma_f & \Sigma_f\end{smallmatrix}\big)$ symbolically. (c) Test whether $V_{\text{cov}} + i\Omega/2 \succeq 0$ (Heisenberg positivity). If not, find the smallest scalar $c$ such that $V_{\text{cov}} + c\Omega/2$ is Heisenberg-positive. (d) Compute symplectic eigenvalues of the resulting $V_{\text{quant}}$ via Williamson decomposition. (e) Compute Gaussian Rényi-2 mutual information at the (REM-past, REM-present) bipartition: $I_2 = \frac{1}{2}\log\frac{\det V_A \det V_B}{\det V}$. (f) Compare numerically to $\sigma^2_C$ from `verify/thm1.py` on the same seed. (g) Repeat for Gaussian quantum discord (Adesso-Datta closed form for two-mode Gaussian states, adapted to this bipartition). (h) Repeat for quantum conditional mutual information at a tripartite (LOC$_1$, LOC$_2$, REM) splitting and compare to $\sigma^2_{C,\text{cross}}$.

This is the actual Q1 from the brainstorm seed §9. Probably 1–2 sessions of focused work; will produce either a positive identification (paper is launched) or a sharp obstruction (also a paper).

### Prompt 3 — Claude Opus 4.7 (this session, code execution): Phase 0 implementation

Also for me. Needs:

- Harp's residual format (output of Stage 1 pooled AR(1) for each actor at each time, organized by block).
- The block partition (macro / institutional / tech-health / diversified / remainder, with actor → block mapping).
- The per-block $\Delta R^2_b$ values from harp's mixture vs global-only ablation.

Task:

> Implement the frame-incompatibility diagnostic $I_b(t) = 1 - F(\rho_{b,t}^{(\lambda)}, \mathcal{N}[P_b\rho_{g,t}^{(\lambda)}P_b])$ from §4 of the brainstorm seed. Use Bures fidelity. Sweep $\lambda \in \{0.85, 0.9, 0.95, 0.99\}$. Compute $I_b$ averaged across the 10 rolling windows. Correlate $I_b$ vs $\Delta R^2_b$ across the 4–5 blocks (Pearson and Spearman). Report: correlation coefficients, scatter plot, per-block table. If $r \ge 0.6$ in at least one $\lambda$ setting, the C5 conjecture is supported and Phase 0 passes.

### Prompt 4a — GPT-5.5: adversarial review of B1

```
You are an expert reviewer in econometrics + quantum information theory writing a critical
review for the Annals of Statistics. The attached file contains a research brainstorm seed
proposing that the seam paper's σ²_C closed form admits a quantum-information identification
(Branch B1).

Your task: write the most rigorous a priori objection you can to Conjecture B1. Specifically:

(O1) The two-time stationary covariance V_cov = [[Σ_f, Σ_f A^T],[A Σ_f, Σ_f]] is in general
     NOT a valid bosonic covariance matrix (Heisenberg positivity may fail). Show by explicit
     argument what classes of (A, Σ_f) produce V_cov that cannot be made Heisenberg-positive
     by any additive symmetrization.

(O2) Even if V_cov is symmetrizable, the identification of σ²_C with Gaussian quantum discord
     requires a specific encoding map. Argue that the encoding is not canonical: that there
     are multiple inequivalent natural choices, and that the answer (which Gaussian-QI quantity
     σ²_C equals) is encoding-dependent.

(O3) Quantum Rényi-2 mutual information uses log-determinant; σ²_C uses trace. Argue that the
     scale mismatch (trace vs log-det) makes the identification at most asymptotic, not exact,
     and that asymptotic identifications are less interesting than the brainstorm seed suggests.

(O4) Find 2-3 known results from Gaussian quantum information that directly contradict the
     conjectured identification, or that show the conjectured identification cannot hold under
     standard normalizations.

Be rigorous and adversarial. Do not be polite. The goal is to find the strongest objection
the program will face from a real reviewer. Cite specific papers and theorems where possible.
```

### Prompt 4b — Gemini 3 Pro: adversarial review of B5

```
You are an expert reviewer in tensor networks and time-series forecasting writing a critical
review for the Journal of Machine Learning Research. The attached file proposes (Branch B5)
that a tree tensor network forecaster with bond dimensions matched to harp's empirical Stage-2
ranks recovers harp's out-of-sample R² with strictly fewer parameters.

Your task: write the strongest adversarial review.

(O1) Tree tensor networks impose a *tree* topology on the dependency structure. The harp paper
     documents that the four-block partition is "economically motivated" — argue that the true
     dependency structure of the panel is *not* a tree, and that any tree TTN will therefore
     leave systematic structure unexplained.

(O2) TTN training on time-series data with rolling windows has specific failure modes (mode
     collapse, training instability under distribution shift). Cite known results.

(O3) The "bond dimension = local rank" correspondence is informally appealing but mathematically
     non-trivial. Argue that the empirical Stage-2 PCA ranks in harp are *not* directly the
     bond dimensions a TTN would need; the relationship is non-linear and the matching may
     fail by a constant or scaling factor that destroys the parameter-count comparison.

(O4) Strongest classical baselines: hierarchical mixed-effects models, hierarchical Bayesian
     factor models, hierarchical reconciliation methods (Wickramasuriya et al.). Argue that
     TTN's parameter efficiency over harp's *mixture* is not the right comparison; the right
     comparison is against established hierarchical models, where TTN may have no advantage.

Be rigorous and adversarial. Cite specific papers.
```

### Prompt 4c — GPT-5.5: adversarial review of Phase 0

```
You are an expert reviewer in econometric methodology. The attached file proposes a "Phase 0"
diagnostic (§4): a frame-incompatibility score I_b based on Bures fidelity between block-local
and globally-projected residual density matrices. The conjecture is that I_b correlates with
per-block harp gain ΔR²_b at r ≥ 0.6.

Your task: identify the strongest objection.

(O1) The density-matrix-from-residuals construction ρ_t = r_t r_t^T / tr(...) treats outer
     products of cross-sectional residuals as density operators. Argue that this is a category
     error: residuals are *time-series* draws, but density operators encode *quantum* state
     information, not statistical sampling. The map is purely syntactic, not structural.

(O2) Bures fidelity is one of several distance measures on density operators. Argue that the
     choice is arbitrary and that the conjectured r ≥ 0.6 correlation is sensitive to the
     choice (would the result hold under trace distance? quantum relative entropy?). If
     the choice of distance is what determines the conclusion, the program is fragile.

(O3) Per-block ΔR²_b is a small-sample noisy quantity (4-5 blocks, 10 rolling windows = 40-50
     observations total). Argue that any r ≥ 0.6 correlation in this regime is likely
     spurious, and that the diagnostic is testing on a sample size where it can't reliably
     fail.

(O4) The exponential weighting parameter λ is a hyperparameter swept over {0.85, 0.9, 0.95, 0.99}.
     With 4 settings and 4-5 blocks, there's a multiple-testing concern: the best-λ correlation
     is upward-biased. Argue the diagnostic needs a held-out validation procedure.

Be rigorous and adversarial.
```

---

## 3. Synthesis protocol (your job, not an AI's)

Once you have outputs from prompts 1a, 1b, 1c, 1d, 2, 3, 4a, 4b, 4c, the synthesis step looks like this:

**Step S1 — Read all 9 outputs once, no notes.** Just absorb. Total reading time: ~2-3 hours. Don't take notes yet.

**Step S2 — On a single piece of paper, write down:**
- The 3 strongest pieces of evidence that the program is worth running.
- The 3 strongest objections that it isn't.
- The 1 fact you didn't know before.
- The 1 fact you expected to find but didn't.

**Step S3 — Decision tree for the 90-day plan:**

```
IF Phase 0 (Prompt 3 result) shows r ≥ 0.6 for I_b vs ΔR²_b:
    IF symbolic verification (Prompt 2 result) confirms B1a or B1b at K=4:
        → Full 90-day plan: B1, B2, B5 in parallel; B3, B4 deferred.
    ELSE IF Prompt 2 result is a sharp obstruction:
        → Modified plan: B2 + B5 only; B1 reframed as obstruction paper.
ELSE IF Phase 0 r < 0.4:
    → Stop the program; write 2-page note on why quantum-info vocabulary
      doesn't map harp's mechanism. (Negative result is still publishable.)
ELSE IF Phase 0 r is between 0.4 and 0.6:
    → Re-run Phase 0 with held-out validation on UK/EU panel (harp's
      replication panel). If r recovers, proceed as if ≥ 0.6. If not, stop.
```

**Step S4 — Adversarial inputs:**
- For each branch you decide to keep, write *one paragraph* responding to the adversarial review (Prompts 4a-c). If you can't write a credible response, drop the branch.
- This is where most quantum-finance research programs fail: they don't pre-bake adversarial responses, and the first peer reviewer kills them. Force the response now.

**Step S5 — Produce the executable plan.** Format: one .md file, max 8 pages, with these sections:
1. Statement of the central claim (1 paragraph).
2. The 3 conjectures you actually believe (after Steps S2-S4).
3. The MVE for each conjecture (1 page each).
4. The kill criteria (when do you stop?).
5. The 90-day Gantt chart.
6. The list of things only you can do (vs the AI subtasks).

Step S5 is the actual deliverable. Steps S1-S4 are the synthesis process; the outputs of those steps stay in your notes, not in the executable plan.

---

## 4. What only a human does

These are non-delegable:

- **Choosing which conjectures to actually pursue.** AIs can analyze conjectures; they can't take the research risk for you. Branch B4 is the highest-risk; the decision to pursue it or skip it is yours.
- **Interpreting whether the obstruction (if B1 fails) is interesting enough to publish as a negative result.** Negative results that *characterize an obstruction* are publishable; negative results that just say "this didn't work" are not. The judgment call is yours.
- **Calibrating against the rest of your research portfolio.** seam v4 is still in the natbib/floats finalization. The standing σ²_C bias-correction queue (Ledoit-Wolf, Pope-Kilian, etc.) is independent. The quantum follow-up should not displace either of these unless its expected value is higher — and only you can make that judgment.
- **Stopping.** Models will keep going. You decide when the marginal information per day drops below your time's value.

---

## 5. Budget and total wall-clock

Realistic estimate, assuming you have access to all three models with deep-research toggles:

| Phase | Wall-clock | Your hands-on time |
|---|---|---|
| Issue prompts 1a–1d to three models | 1 day (mostly waiting for deep research to return) | 1-2 hours |
| Symbolic verification (Prompt 2) | 1-2 sessions with me | 3-4 hours |
| Phase 0 implementation (Prompt 3) | 1-2 sessions with me | 3-4 hours |
| Adversarial reviews (Prompts 4a-c) | Half a day | 1 hour |
| Synthesis (S1-S5) | 1-2 days | 1-2 days (this is concentrated reading and writing) |
| **Total to executable plan** | **5-7 days** | **2-3 days of your time** |

After the executable plan is done, you'll have a clear go/no-go decision and a 90-day Gantt chart. If go: 90 days of execution. If no-go: a 2-page negative-result note and your portfolio rebalanced toward seam bias-correction + the cognitive cartography paper.

---

## 6. Two design choices that might be wrong

These are my methodology calls; if you disagree, the protocol adjusts:

**(D1) GPT-5.5 and Gemini 3 Pro for deep research, Claude for symbolic + code.** This is based on rough comparative advantage, not benchmarks I have. If your direct experience suggests otherwise — e.g., if you've found Gemini better at Sympy than I am, or GPT-5.5 better at literature search than Gemini — swap the assignments. The protocol structure is what matters; the model assignments are tactical.

**(D2) Adversarial reviews from different models than the proposer.** I wrote the brainstorm seed, so I shouldn't be the one defending it adversarially against itself (motivated reasoning). But the symmetric design — having Claude review GPT-proposed branches, GPT review Claude-proposed branches — would be cleaner if we were starting from scratch. Given that I wrote the seed, the natural review-from-outside is GPT and Gemini reviewing what I produced. If you do later iterations, swap the proposer/reviewer roles.

---

## 7. The immediate next action

Pick one of three paths:

- **(A) Run Prompt 3 (Phase 0) first.** Costs me 1-2 hours of code work in our next session. Result determines whether the entire program is viable. If $r \ge 0.6$, everything else proceeds; if $r < 0.4$, you save 87 days. Highest information-per-effort ratio in the protocol.

- **(B) Issue Prompts 1a–1d to GPT and Gemini in parallel.** Lets the deep research grind in background while you do other work. Returns in ~1 day. Best if you want to start the literature work immediately.

- **(C) Run Prompt 2 (symbolic verification on seed 1001) first.** Highest theoretical-payoff path. If B1 lands at $K=4$, the headline of a theory paper is in hand. Slowest information-per-effort because verification at $K=4$ is symbolic and takes 1-2 focused sessions; if it works, $K=6,8$ extensions follow.

My recommendation: **(A) first**, because the result either green-lights or red-lights everything else. (B) and (C) can run in parallel after (A) lands.

What would you like to do next?
