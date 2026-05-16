# Quantum Information & Quantum Compute Lenses on the Partitioned-VAR Forecast Differential

**Brainstorm seed v2 for follow-up research, anchored in the seam closed form and the harp empirical finding.**

*Author: Oleg Roshka (with research-prompt drafting by Claude). Date: 2026-05-16. Status: brainstorm seed, not a research proposal. **v2 changes vs v1:** added Phase 0 (data-driven density-matrix diagnostics on existing harp data), made the quantum Markov chain connection explicit in B1, added an explicit section on the global/local tensor-product hidden state (§3), added Branch B5 (tensor networks for hierarchical block partition). Core prioritization (B1 as tightest bridge) preserved.*

---

## 1. What we actually have, restated in observer language

The seam paper gives a closed form for one specific quantity:

$$
\sigma^2_C = \frac{1}{N_{\text{total}}}\,\mathrm{tr}\!\left[\,(A\Sigma_f A^\top)_{\text{REM}} - (A\Sigma_f)_{\text{REM}}\,(\Sigma_f)_{\text{REM}}^{-1}\,(\Sigma_f A^\top)_{\text{REM}}\,\right].
$$

The bracketed object is the **Schur complement of $(\Sigma_f)_{\text{REM}}$** in the $2K_{\text{REM}}\times 2K_{\text{REM}}$ block
$\big(\begin{smallmatrix}(\Sigma_f)_{\text{REM}} & (\Sigma_f A^\top)_{\text{REM}}\\(A\Sigma_f)_{\text{REM}} & (A\Sigma_f A^\top)_{\text{REM}}\end{smallmatrix}\big)$.

The harp paper shows this differential is operationally large on real data: a mixed architecture (global pooled AR(1) for shared persistence + block-specific local residual) buys $\Delta R^2 \approx +0.047$ over block-only architectures (10/10 windows, placebo $z=7.82$), with replication on UK/EU and combined-region panels.

**Restated in observer language.** Two forecasters look at the same partitioned VAR(1):

- **Observer J** ("joint") sees $f_{t-1}$ in full.
- **Observer R** ("restricted") sees only $f_{\text{REM},t-1}$.

$\sigma^2_C$ is the information gap between them on MSE scale, normalized per actor. The cluster decomposition (Theorem T2) says this gap decomposes additively along the LOCAL partition, with cross-terms vanishing exactly when REMAINDER d-separates the LOCAL blocks in the Gaussian conditional-independence graph (Lauritzen).

This is the object we want to look at through a quantum lens.

---

## 2. The mathematical bridge that justifies looking at all

Several quantum-information primitives are *defined* by the same Schur-complement-of-a-covariance-matrix operation that defines $\sigma^2_C$:

1. **Gaussian conditioning under homodyne measurement.** For a multimode bosonic Gaussian state with covariance $V_{AB} = \big(\begin{smallmatrix}V_A & V_{AB}\\ V_{BA} & V_B\end{smallmatrix}\big)$, homodyne measurement of mode $B$ leaves mode $A$ in a Gaussian state with covariance $V_A - V_{AB}V_B^{-1}V_{BA}$. Same algebraic move as seam's restricted-forecast variance.
2. **Gaussian quantum mutual information.** $I(A{:}B) = S(V_A) + S(V_B) - S(V_{AB})$, with $S$ the symplectic entropy. The vanishing condition is off-diagonal-block-zero on a Schur complement — quantum analog of Corollary `cor:cond-indep`.
3. **Gaussian quantum discord** (Adesso-Datta 2010, Giorda-Paris 2010): the part of quantum correlations not extractable by classical measurement. Closed form for two-mode Gaussian states is explicitly Schur-complement-based.
4. **Williamson symplectic diagonalization.** Every positive-definite $2K$-dim covariance matrix admits a normal form via $\mathrm{Sp}(2K,\mathbb{R})$. The symplectic eigenvalues $\nu_k \ge 1/2$ carry the quantum-information content.
5. **Quantum Markov chains and Petz recovery** (Hayden-Jozsa-Petz-Winter 2004). A tripartite quantum state $\rho_{ABC}$ is a *quantum Markov chain* iff the quantum conditional mutual information $I(A{:}C|B) = 0$, iff there exists a Petz recovery map $\mathcal{R}_{B\to BC}$ such that $\rho_{ABC} = (\mathrm{id}_A \otimes \mathcal{R}_{B\to BC})(\rho_{AB})$. **This is the exact quantum target for the quantum extension of Theorem T2 and Corollary `cor:cond-indep`:** seam's classical conditional-independence-iff-cross-term-vanishing has a quantum analog whose recoverability content (via Petz) is operationally stronger than the classical analog.

**This is the only "automatic" bridge.** Everything else — quantum causal structure, variational quantum circuits, observer frames in a Bartlett-Rudolph-Spekkens sense — has to earn its keep relative to (1)–(5) by showing it computes something this bridge doesn't already give.

---

## 3. The global/local hidden-state interplay as a tensor-product structure

This is the section that operationalizes the framing you asked about.

Harp's two-stage architecture is doing two things in sequence:

- **Stage 1** estimates a hidden state that is *shared* across all actors: the pooled AR(1) coefficient + fixed effects capture common persistence. Call this hidden state $h^{\text{glob}}_t$.
- **Stage 2** estimates hidden states that are *block-specific*: each block $b$ has its own residual dynamics $h^{\text{loc}}_{b,t}$ extracted by within-block PCA + ridge.

The full hidden state is therefore *tensorially structured*:
$$
\mathcal{H}_{\text{hidden}} = \mathcal{H}_{\text{glob}} \otimes \bigotimes_b \mathcal{H}_{\text{loc},b}.
$$

In classical Stage-2 language this is just "the residual covariance is block-diagonal after the global projection," which is unremarkable. But the quantum reading is sharper:

**Claim (informal).** Harp's mixture architecture is structurally a **classical shadow** of a quantum hidden Markov model on $\mathcal{H}_{\text{glob}} \otimes \bigotimes_b \mathcal{H}_{\text{loc},b}$ where:

- The global subsystem $\mathcal{H}_{\text{glob}}$ carries the shared persistence and is *coupled to all blocks*.
- The local subsystems $\mathcal{H}_{\text{loc},b}$ carry block-specific residual dynamics and are *coupled only to the global subsystem*, not to each other.
- Forecasting = sequential conditional measurement: measure the global subsystem (Stage 1) producing a residual; conditional on that, measure each local subsystem (Stage 2 per-block).

**The Markov-chain content.** The cluster-decomposition cross-term $\sigma^2_{C,\text{cross}}$ vanishes (Corollary `cor:cond-indep`) iff $f_{\text{LOC}_j} \perp f_{\text{LOC}_k} \mid f_{\text{REM}}$ for all $j \ne k$. In the tensor-product framing this is *exactly* the condition that the local subsystems form a quantum Markov chain conditional on the global subsystem:
$$
I(\mathcal{H}_{\text{loc},j} : \mathcal{H}_{\text{loc},k} \mid \mathcal{H}_{\text{glob}}) = 0 \quad \forall j \ne k.
$$
Under this condition, by Hayden-Jozsa-Petz-Winter, there exists a Petz recovery map from the global subsystem alone to the joint global+local state. **The operational content of "REMAINDER d-separates the LOCAL blocks" is exactly that you can recover all local residual dynamics from the global state via a Petz map.** This is operationally stronger than the classical "you can predict local from global"; the quantum statement is that *the whole local quantum state* (including phase information classical conditional independence cannot see) is recoverable.

**What this buys us.**

- A clean quantum-information vocabulary for what the harp architecture exploits: *Stage-1-then-Stage-2 sequential conditional measurement on a tensor-product hidden state with conditional-independence structure*.
- A natural quantum extension of the cluster decomposition Theorem T2: $\sigma^2_C$ generalizes to a sum of pairwise $I(\mathcal{H}_{\text{loc},j} : \mathcal{H}_{\text{loc},k} \mid \mathcal{H}_{\text{glob}})$ terms, with the cross-term-vanishing condition becoming the quantum Markov chain condition. This is *the* extension question for the quantum version of seam.
- A target object for measurement: the *Petz recovery error* on the harp data is a directly testable diagnostic of how well the mixture architecture's tensor-product hidden state actually decomposes.

**Risk.** This is a structural claim, not yet a theorem. The hard part is identifying the canonical encoding map (classical residual → quantum state on $\mathcal{H}_{\text{glob}} \otimes \bigotimes_b \mathcal{H}_{\text{loc},b}$) and showing that the encoded state's quantum conditional mutual information reduces (under a known marginalization) to the classical seam $\sigma^2_C$. Branch B1 below targets this; the symbolic verification on $K=4$ is the entry point.

---

## 4. Phase 0: data-driven density-matrix diagnostics on the existing harp panel

Before any branch in §5 starts, there is a *purely classical, data-driven* test that takes 2–3 days and either supports the entire program or kills it.

**Construction.** For block $b$, define the block-local residual covariance state:
$$
\rho_{b,t}^{(\lambda)} = \frac{\sum_{\tau \le t} \lambda^{t-\tau}\, r_{b,\tau} r_{b,\tau}^\top}{\mathrm{tr}\!\left[\sum_{\tau \le t} \lambda^{t-\tau}\, r_{b,\tau} r_{b,\tau}^\top\right]}.
$$
This is a valid density operator (positive, trace 1) on the actor-vector space restricted to block $b$. Define the global residual covariance state $\rho_{g,t}^{(\lambda)}$ analogously over all actors.

**The single-equation diagnostic.** Define a per-block *frame-incompatibility score*:
$$
I_b(t) \;=\; 1 - F\!\left(\rho_{b,t}^{(\lambda)},\; \mathcal{N}\!\left[P_b\, \rho_{g,t}^{(\lambda)}\, P_b\right]\right),
$$
where $F$ is the Bures fidelity, $P_b$ is the orthogonal projector onto block $b$, and $\mathcal{N}[\cdot]$ renormalizes to a density operator.

**Operational content.** $I_b(t)$ measures the discrepancy between (i) the block-local residual covariance state and (ii) the globally-pooled residual covariance state restricted to the same block. If the global frame is "right" for block $b$, the two states should be close ($I_b$ near 0). If the global frame is "wrong" for block $b$ — i.e., block $b$ is one of the ones that gets hurt by global augmentation — then $I_b$ should be large.

**The testable conjecture (C5 below).** $I_b(t)$ correlates with the per-block harp gain $\Delta R^2_b$ at $r \ge 0.6$ across the 10 rolling windows. Specifically: the diversified block (where harp shows degradation under global augmentation) should have the largest $I_b$; the technology/healthcare block (largest local gain) should have the next largest; macro/institutional and remainder blocks should have low $I_b$.

**Why this matters before any quantum branch.** If $I_b$ predicts $\Delta R^2_b$, we have *operationally validated that quantum-information primitives (fidelity, density operators, projected reduced states) are doing real work on harp data, without needing any quantum theory or hardware*. The classical structure of harp would have been re-derived from a quantum-information vocabulary. This makes the entire research program empirically grounded before we open any of the branches below.

If $I_b$ does *not* predict $\Delta R^2_b$, we have a sharp negative result that the quantum-information vocabulary is not picking up the actual mechanism, and the program needs to be rethought.

**Cost.** 2–3 days on existing harp residuals. Code is essentially: compute exponentially-weighted covariances per block, take Bures fidelity, correlate with block-level $\Delta R^2$.

---

## 5. Five research branches, ordered by tightness of the bridge

### B1. $\sigma^2_C$ as a Gaussian quantum information quantity, with explicit Markov-chain content

**Conjecture B1.** There exists a canonical Gaussian quantum state $\rho_{AB}$ built from $(A,\Sigma_f)$ via the stationary two-time covariance
$$
V_{\text{cov}} = \begin{pmatrix}\Sigma_f & \Sigma_f A^\top\\ A\Sigma_f & \Sigma_f\end{pmatrix}
$$
(promoted to a valid bosonic covariance matrix via Heisenberg-positive symmetrization, e.g. adding $i\Omega/2$ where $\Omega$ is the symplectic form, or applying a specific symplectic dilation), such that:

- **(B1a)** $\sigma^2_C$ at the (REM-past, REM-present) bipartition equals, up to a known function, a Gaussian quantum information quantity — candidates: Gaussian quantum discord (Adesso-Datta), Gaussian Rényi-2 mutual information (trace-scale analog of log-determinant entropy), or quantum conditional mutual information at a three-way (LOC, REM, time) splitting.
- **(B1b)** The cluster decomposition (Theorem T2) becomes the *quantum Markov chain decomposition* of $\rho$ at the LOCAL partition: $\sigma^2_{C,\text{cross}}$ vanishing iff $I(\mathcal{H}_{\text{loc},j}{:}\mathcal{H}_{\text{loc},k}|\mathcal{H}_{\text{rem}}) = 0$ for all $j\ne k$, equivalently the existence of a Petz recovery map from the REM subsystem to the joint state.

**Why it matters.** If B1a holds, seam's $\sigma^2_C$ is operationally a Gaussian-QI invariant, and the symplectic-eigenvalue structure of $V_{\text{cov}}$ gives new identities. If B1b holds — and this is the *stronger* result — then Theorem T2 is the *first non-trivial example of a forecasting-theoretic quantity whose classical conditional-independence-decomposition lifts to a quantum Markov chain decomposition with operational Petz-recoverability content*. That alone is the headline of a theoretical paper.

**Minimum viable experiment.** $K=4$, partition $(2,2)$, Sympy seed 1001 instance already in seam's `verify/thm1.py`. (a) Construct $V_{\text{cov}}$. (b) Test Heisenberg positivity of candidate symmetrizations. (c) Compute symplectic eigenvalues; check whether $\sigma^2_C$ matches a Gaussian-discord, Rényi-2-MI, or quantum-conditional-MI closed form. (d) Construct $\rho_{ABC}$ for tripartite (LOC$_1$, LOC$_2$, REM) splitting; compute $I(A{:}C|B)$ symbolically; verify against $\sigma^2_{C,\text{cross}}$. 5–7 days.

**Risk.** $V_{\text{cov}}$ may not admit a canonical Heisenberg-positive symmetrization that preserves cluster-decomposition structure. The map from $(A,\Sigma_f)$ to a quantum state has free choices; identifying the *canonical* choice is the substantive question. A negative result here is a publishable obstruction theorem.

---

### B2. Quantum-inspired classical algorithms for $\sigma^2_C$ estimation

**Setup.** Seam's plug-in $\widehat\sigma^2_{C,T}$ requires inverting $(\widehat\Sigma_f)_{\text{REM}}$ ($O(K_{\text{REM}}^3)$) and trace computations on block products. Harp documents low-rank residual structure. This is the regime of Gilyén-Lloyd-Tang quantum-inspired classical algorithms.

**Conjecture B2.** Under the harp scope condition (low-rank residual structure, dispersed AR coefficients across blocks), $\widehat\sigma^2_{C,T}$ can be estimated to additive error $\epsilon$ in time **polylogarithmic in $K$** via a quantum-inspired classical algorithm, with sample complexity polynomial in effective rank.

**Why it matters.** Harp uses $K \approx 93$–$202$. Research-program scaling is $K \sim 10^4$ (full COMPUSTAT equivalent). A polylog-$K$ algorithm makes $\sigma^2_C$ a routine diagnostic at scale.

**Minimum viable experiment.** Frieze-Kannan-Vempala sketch of $(\widehat\Sigma_f)_{\text{REM}}$ + Gilyén-Su-Low-Wiebe-style trace estimator. Benchmark vs exact at $K\in\{100,500,2000\}$, fixed effective rank. 2–3 weeks.

**Risk.** Seam's $1/\lambda_{\min}^4$ near-degeneracy translates to prohibitive sample complexity precisely where $\sigma^2_C$ is informationally small. Honest output: a *map* of the conditioning frontier — useful, not heroic.

---

### B3. Variational quantum / parameterized-circuit block discovery via $\sigma^2_C$ optimization

**Connection to standing follow-up paper.** Your memory flags $\sigma^2_C$ as candidate objective for data-driven block discovery via SGD (Roshka 2027/2028). This branch is the quantum-compute reading.

**Setup.** Encode the soft block assignment as a parameterized unitary $U(\theta)$ on $\lceil\log_2 K\rceil$ qubits. Block-of-actor-$i$ = measurement statistics of $U(\theta)|i\rangle$. Objective: maximize $\sigma^2_C(\theta)$ (good partitions have *large* cross-block coupling). Optimize via parameter-shift gradients.

**Conjecture B3.** On synthetic VAR(1) with planted block structure, variational block discovery with $O(\log K)$ qubits and $O(\mathrm{poly}\log K)$ circuit depth recovers the true partition with success comparable to classical greedy local search but with *fewer objective evaluations*, because parameter-shift gradients aggregate landscape information that pointwise evaluations miss.

**Minimum viable experiment.** First the classical greedy local-search baseline already queued in your memory. Then 4–6 qubit Pennylane/Qiskit simulator. Synthetic VAR(1), planted blocks at $K=16,32$. Sample-complexity ratio, not wall-clock.

**Risk.** Barren plateaus. Seam's $1/\lambda_{\min}^4$ structure → ill-conditioned gradients near degenerate partitions. Honest output: barren-plateau diagnostic for $\sigma^2_C$'s loss landscape — itself a publishable paper.

---

### B4. Process matrices / quantum causal structure (highest-risk, longest-horizon)

**Setup.** Costa-Shrapnel 2016 process-matrix framework gives covariant generalization of causal structure. The joint-vs-restricted predictor distinction is exactly the kind of causal-access statement this framework refines.

**Conjecture B4.** There exists a non-classical process matrix at the LOCAL/REMAINDER bipartition such that the analog of $\sigma^2_C$ is strictly larger than classical $\sigma^2_C$ — quantum observer protocols give strictly larger forecast-information differential than classical correlations under the same marginal distributions.

**Why this is highest-risk.** (a) Statistical-inference theory for process matrices is essentially nonexistent. (b) "Advantage" only operationally meaningful with a procedure for instantiating quantum-observer protocols on classical data — choice of encoding map currently unconstrained. (c) Without sharp encoding criterion, reduces to "if we pick an encoding that adds information, the answer is more informative" — circular.

**MVE.** Skip until B1 is settled. If B1 gives a canonical quantization map, B4 becomes well-posed.

---

### B5. Tensor networks for hierarchical block partition

**Setup.** The harp panel has a hierarchical structure:
$$
\text{actors} \times \text{time} \times \text{block} \times \text{regime}.
$$
The economic blocks (macro / institutional / tech-health / diversified / remainder) form a *tree* under reasonable taxonomies. **Tree tensor networks (TTN)** are the natural compression for tree-structured hierarchical data.

**Specific correspondences.**

- **Bond dimension at internal node $\leftrightarrow$ local rank $K_b$ in harp's Stage 2.** A TTN with bond dimension $\chi$ at the node above block $b$ is *literally* a low-rank residual model for that block, with $\chi$ = effective Stage-2 rank.
- **Root-level bond dimension $\leftrightarrow$ global persistence rank.** Stage-1 pooled AR(1) corresponds to bond dimension 1 at the root (single shared coefficient) plus actor-fixed-effect diagonal.
- **Tree topology $\leftrightarrow$ block taxonomy.** Different choices of tree correspond to different block partitions; learning the tree topology corresponds to data-driven block discovery — connecting back to B3.

**Conjecture B5.** A tree tensor network with bond dimensions $(\chi_{\text{root}}, \chi_b)_b$ matched to harp's empirical Stage-1 / Stage-2 ranks recovers the harp out-of-sample $R^2 = 0.677$ within $\pm 0.01$, with strictly fewer parameters than harp's mixture architecture, and the recovered tree topology matches harp's economic block partition.

**Why it matters.** This is the cleanest "quantum-inspired but fully classical" instantiation of the harp principle. It runs on existing hardware, uses well-developed software (ITensor, TensorNetwork, quimb), and provides a *parameter-efficient reformulation of harp* whose mathematical structure is shared with Gaussian-QI tensor-network formalisms (PEPS, MERA). If B5 works, harp becomes a low-bond-dimension TTN, and B1's quantum-state interpretation becomes the higher-bond-dimension or non-tree extension.

**Minimum viable experiment.** Build a TTN forecaster matched to harp's block topology with bond dimensions $\chi_b$ set from harp's empirical Stage-2 ranks. Train on the 2005–2014 window; evaluate on 2015–2024. 3–4 weeks. Compare $R^2$, parameter count, and recovered topology to harp's mixture.

**Risk.** TTN training on time-series data is less developed than for static problems; existing TTN time-series literature is thin. May require some custom development. But this is engineering risk, not theoretical risk.

---

## 6. Falsifiable conjectures, ranked by tractability

| # | Conjecture | Tractable in | Failure mode that teaches us something |
|---|---|---|---|
| **C5** | The frame-incompatibility score $I_b(t)$ predicts per-block harp gain $\Delta R^2_b$ at $r \ge 0.6$. | **2–3 days (Phase 0)** | Failure: quantum-info vocabulary doesn't pick up the harp mechanism. Reconsider whole program. |
| C1 | $\sigma^2_C$ equals (a known function of) a Gaussian quantum information quantity at the canonical bipartition of $V_{\text{cov}}$. | 1 week (B1 MVP) | Failure kills the tight bridge; quantum-info lens reduces to analogy. |
| C2 | $\sigma^2_{C,\text{cross}}$ vanishing iff $I(\mathcal{H}_{\text{loc},j}{:}\mathcal{H}_{\text{loc},k}|\mathcal{H}_{\text{rem}})=0$ for all $j\ne k$, equivalently the existence of a Petz recovery map. | 2 weeks (after C1) | Failure isolates seam's classical structure as having no quantum extension. Publishable negative result. |
| C6 | TTN with bond dimensions matched to harp's empirical Stage-2 ranks recovers harp's $R^2$ within $\pm 0.01$, with topology matching the economic blocks. | 3–4 weeks (B5 MVP) | Failure characterizes a *structural* gap between harp's mixture and tree-decomposable forecasters. |
| C3 | Gilyén-Tang quantum-inspired classical estimator computes $\widehat\sigma^2_{C,T}$ to additive error $\epsilon$ in polylog-$K$ time under effective-rank assumptions. | 3 weeks (B2 MVP) | Failure maps the bad-conditioning frontier — useful for harp scope discussion. |
| C4 | Variational quantum block discovery beats classical greedy local search in sample complexity on synthetic VAR(1) at $K=32$. | 4 weeks (after B3 classical baseline) | Failure with barren-plateau diagnostic is a paper. Failure without diagnostic means we should not start. |

---

## 7. What this is NOT (negative space matters)

- **NOT** "quantum makes forecasting faster." HHL-family speedup for seam's linear systems is killed by the $1/\lambda_{\min}^4$ conditioning seam already documents.
- **NOT** "entanglement = correlation, therefore quantum gives a better forecast." Entanglement-vs-correlation distinctions are statements about which states are physically allowed; they don't automatically translate to forecasting wins.
- **NOT** "observers in QM, observers in forecasting, hence quantum forecasting." The fact that both formalisms make observers explicit is a starting point, not a conclusion. Substance requires showing that the quantum formalism admits a *strictly larger* set of observer protocols (Branch B4) — and that is the hardest branch.
- **NOT** a free pass on benchmarking. Quantum-kernel claims must beat classical RBF, polynomial, random Fourier features, Nyström approximations. Tensor-network claims must beat strong low-rank classical baselines (including harp itself). Variational quantum claims must beat classical greedy local search. No exceptions.
- **NOT** a substitute for standing seam $\widehat\sigma^2_C$ work. Ledoit-Wolf / Pope-Kilian / bootstrap finite-sample bias estimation remains independent and not deprioritized.

---

## 8. Why this branch is worth opening at all

1. **An actual algebraic identification.** Gaussian Schur complements (heart of seam) and Gaussian quantum conditioning (heart of Gaussian QI) are the same operation. Even if the full $\sigma^2_C \leftrightarrow$ Gaussian-discord map fails, partial maps will recover known identities in new forms and produce new identities for $\sigma^2_C$.
2. **Cluster decomposition has graph-theoretic content.** Markov separation in the Gaussian conditional-independence graph; quantum information has a direct parallel (Hayden-Jozsa-Petz-Winter quantum Markov chains). Whether they align is sharply posed.
3. **The harp mixture architecture has clean quantum-information structure.** The tensor-product hidden state $\mathcal{H}_{\text{glob}}\otimes\bigotimes_b\mathcal{H}_{\text{loc},b}$ with conditional-independence at the local factor is a *quantum hidden Markov model* in everything but name. Operationalizing this gives both new diagnostic objects (Phase 0) and a clean target for variational / TTN training.
4. **Quantum-inspired classical algorithms are real and under-exploited in time-series econometrics.** Even negative results sharpen harp's scope conditions.

---

## 9. The starting question, refined

Two starting questions, in order. Do **Q0** first.

> **Q0 (Phase 0, 2–3 days).** Compute the block-local and global residual density operators $\rho_{b,t}^{(\lambda)}$, $\rho_{g,t}^{(\lambda)}$ from harp's existing data. Compute the frame-incompatibility score $I_b(t)$ via Bures fidelity between $\rho_{b,t}^{(\lambda)}$ and the projected-renormalized $\mathcal{N}[P_b\rho_{g,t}^{(\lambda)}P_b]$. Correlate $I_b$ across blocks against the per-block harp gain $\Delta R^2_b$. Does $r \ge 0.6$ hold?
>
> **If yes:** the quantum-information vocabulary is doing real work on harp data. Proceed to Q1.
>
> **If no:** the program needs structural rethinking before any branch in §5 is opened.

> **Q1 (B1 MVP, 5–7 days).** Construct $V_{\text{cov}}$ from seam's Sympy seed 1001 ($K=4$, partition $(2,2)$). Find a Heisenberg-positive symmetrization $V_{\text{quant}}$ if one exists. Compute symplectic eigenvalues. **Does $\sigma^2_C$ at the (REM-past, REM-present) bipartition equal a known Gaussian-QI invariant (discord / Rényi-2 MI / quantum conditional MI at the tripartite splitting)?** Then construct the tripartite $\rho_{ABC}$ for (LOC$_1$, LOC$_2$, REM) and check whether $I(A{:}C|B)$ symbolically matches $\sigma^2_{C,\text{cross}}$.
>
> **If yes:** B1a + B1b confirmed at $K=4$; verify at $K=6,8$; this is the headline of a theoretical paper.
>
> **If no:** identify which property of $V_{\text{cov}}$ obstructs Heisenberg positivity or which structural mismatch breaks the quantum-MI identification. The obstruction is itself a publishable result.

---

## 10. Revised 90-day sequence

| Days | Activity | Output |
|---|---|---|
| **1–3** | **Phase 0: density-matrix diagnostics on existing harp data.** Compute $I_b$, correlate with $\Delta R^2_b$. | C5 confirmed or falsified. Either green-light or red-light for the full program. |
| 4–10 | B1 MVP (Q1 above) on Sympy seed 1001, $K=4$. | Either canonical quantization map identified or obstruction characterized. |
| 11–17 | If B1a positive: B1b tripartite Markov-chain check. If B1a negative: write the obstruction up as a 4-page note. | Either C2 confirmed at $K\le 8$ or sharp negative with obstruction. |
| 18–38 | B2 MVP: sketch-based $\widehat\sigma^2_C$ estimator, benchmark vs exact at $K\in\{100,500,2000\}$. | Conditioning-frontier map. |
| 39–66 | B5 MVP: tree tensor network forecaster matched to harp block topology, trained on 2005–2014, evaluated on 2015–2024. | Either $R^2 \ge 0.667$ with matching topology (C6 confirmed) or structural-gap characterization. |
| 67–90 | If B3 looks tractable: classical greedy local-search baseline + 4–6 qubit variational quantum block discovery on synthetic VAR(1). | Barren-plateau diagnostic, sample-complexity ratio, or null result. |

**Stop conditions:**

- C5 false (Phase 0 fails) → stop the program after day 3, write a 2-page note on why quantum-information vocabulary doesn't pick up harp's mechanism.
- C5 true but C1 false → continue to B5 (the tensor-network branch is independent of B1's success) and write the B1 obstruction up.
- C5 true and C1 true → continue all branches; the program has theoretical legs.

---

*End of brainstorm seed v2. Next step: run Phase 0 on the existing harp panel — the cheapest, fastest, highest-information-per-effort test we can do, and the result either green-lights or red-lights everything else.*
