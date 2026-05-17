# Where the Asymmetry Lives

*A philosophical reflection on the seamqi findings — second draft, marked for epistemic status*

**Oleg Roshka, 2026-05-17**

In what follows, statements are flagged for epistemic status:
**[T]** = theorem or directly proved identity, verified numerically.
**[I]** = interpretation of a theorem, defensible as framing but not itself a result.
**[C]** = conjecture or speculation that follows the spirit of the work but is not established by it.

This separation matters. The most useful claims in this document are **[T]**.
The most beautiful are often **[C]**. Mixing them is bad philosophy and worse science.

---

## What we proved

The mathematical content of the work is a small cluster of identities tied to one matrix. **[T]**

1. For a partitioned positive matrix `V_ABC`, define `Γ = V_AC − V_AB V_B⁻¹ V_BC`
   (the LHAW Schur-saturation gap). Then `Cov(C|B) − Cov(C|A,B) = Γᵀ Cov(A|B)⁻¹ Γ`.
2. For a stable partitioned VAR(1), the seam paper's forecast-variance differential
   satisfies `σ²_C = (1/N) tr[Γᵀ Cov(A|B)⁻¹ Γ]`.
3. The matrix `V_CB V_B⁻¹` is simultaneously the Gaussian conditional-expectation
   matrix, the best-linear-predictor coefficient, and the conditional-mean / gain
   operator of the LHAW Gaussian Petz recovery channel.
4. The LHAW Gaussian recovery channel has an explicit covariance-level action
   `R(σ_B) = H σ_B Hᵀ + K` with closed-form `H, K`. The operator-norm recovery
   error at the reference is bounded:
   `‖V_ABC − R(V_B)‖_op ≤ √(λ_max(Cov(A|B)) · N · σ²_C)`.
5. The LHAW log-determinant Markov gap `I_M(A:C|B)` equals the Kullback-Leibler
   divergence `KL(V_ABC ‖ R(V_B))`.
6. The reverse KL is `KL(R(V_B) ‖ V_ABC) = I_M + D_ld`, where `D_ld` is the
   log-determinant Bregman divergence of Theorem 3. The Bregman divergence is
   *exactly* the KL asymmetry.
7. The symmetric Jeffrey divergence is `tr(M) = tr(ΔVar · α₀⁻¹)`, the
   `α₀⁻¹`-weighted version of `N · σ²_C`.
8. Information-bottleneck identity: `I_M(A:C|B) = I(A,B; C) − I(B; C)`.
9. MDL/BIC threshold: the LHAW-saturated model is BIC-preferred over the
   unconstrained joint when `Î_M < (n_A · n_C · log N) / (2N)`. Verified on
   80/80 synthetic configurations.
10. On the HARP panel (83 actors × 61 quarterly observations), the bootstrap
    median `σ²_C` matches the per-actor `ΔR²` to machine precision; the BIC
    threshold prefers LHAW saturation in 28/30 random partitions at
    `(K_LOC, K_REM) = (10, 20)`.

These are the things we proved. Everything below is interpretation built on top.

---

## Five readings of one bridge

The bridge identifies one matrix object across five communities of practice.
Each community sees the same statue from a different side. **[I]**

### Level 1 — The forecaster

**[T]** Compute `σ²_C` from your stationary covariance, compare to the MDL threshold
`n_A · n_C · log N / (2N)`. If `Î_M < threshold`, BIC prefers the LHAW-saturated
model; if `Î_M > threshold`, BIC prefers the free joint.

**[T]** On the HARP panel the threshold sits a hair above the empirical `Î_M`
across random partitions — the panel is at the BIC frontier. Block-specific
information *exists* (σ²_C ≈ ΔR² ≈ 0.1 per actor) but its detectability is
sample-limited.

**[I]** For the forecaster, the bridge is a model-selection tool with a clean
finite-sample threshold. The framework's value at this level is concrete and
limited.

### Level 2 — The statistician

**[T]** The conditional covariance gap `Cov(C|B) − Cov(C|A,B)` factors as
`Γᵀ Cov(A|B)⁻¹ Γ`. The same matrix `Γᵀ Cov(A|B)⁻¹` is the linear coefficient
of the joint observer's *incremental forecast* over the restricted observer,
and its variance is the matrix above.

**[I]** Three statistical quantities — regression coefficient,
residual-covariance gap, information-advantage variance — are coordinate charts
on one structural matrix `Γ`. The matrix `Γ` is the partition's *informativeness*;
σ²_C is one specific scalar functional of it.

### Level 3 — The quantum-information theorist

**[T]** The LHAW Gaussian Petz recovery channel `R_{B→AC}` has an explicit
covariance action with conditional-mean / gain operator equal to the BLP
forecast coefficient. The Markov gap `I_M` is the KL divergence from the true
tripartite covariance to the channel's recovery; the Bregman divergence is the
KL asymmetry. None of this invokes Heisenberg uncertainty, symplectic form, or
non-commutativity.

**[I]** For the QI theorist, the bridge shows: the LHAW recoverability
*fragment* of quantum information theory operates at the positive-matrix level
and is now usable for anyone who can compute Schur complements. The rest of QI
— Stinespring dilations, non-commutative operator inequalities, decoherence,
the genuinely quantum content — is not made more accessible by anything we
did. The bosonic step survives in everything that genuinely needs it.

### Level 4 — The information geometer

**[T]** The Bregman divergence `D_ld(β₀ ‖ α₀)` on the SPD cone equals the
asymmetry of the KL divergence between the true joint and its Petz-recovery
projection.

**[I]** The "trace functional vs log-determinant functional on a common Bregman
displacement" structure of Theorem 3 admits a sharper reading: forward KL and
reverse KL are the m-projection and e-projection costs onto the LHAW
submanifold, and their difference is `D_ld`. The information geometry has a
concrete instance where both projections are computable in closed form. **[I]**

### Level 5 — The ontologist

**[I]** The framework is partition-dependent: change the partition, and every
derived quantity changes. Given a partition, all of `Γ`, `σ²_C`, `I_M`, `D_ld`,
the recovery channel `R(V_B)`, the KL identities, and the MDL threshold follow
deterministically.

**[I]** The MDL threshold acts as an epistemological criterion: it says when
the chosen partition is empirically distinguishable from its
Markov-saturated neighbour at the given sample size. Below the threshold,
the data don't yet have enough evidence to assert the partition has
predictive content.

This is also where the "does randomness flow?" question lands.

**[T]** In our framework, `σ²_C` is a per-step quantity: the trace-normalised
gap between the residual variance of a joint observer and that of a restricted
observer, computed on the stationary covariance.

**[I]** A way to read this: under VAR(1) dynamics, the information advantage
of a joint observer over a restricted observer is replenished at a per-step
rate proportional to `σ²_C`. The matrix `Γ` says in what direction of actor
space this advantage lives.

**[I]** A weaker version of the "randomness flows" framing therefore survives:
not randomness, not probability, but *partition-relative information
asymmetry* has a well-defined per-step rate in our setting. The cut between
observable and unobservable creates a definite asymmetry with a specific
magnitude (`σ²_C`), direction (`Γ`), metric (`Cov(A|B)⁻¹`), and detectability
threshold (MDL).

---

## Where speculation begins

The remainder of this document is **[C]**. These are conjectures — sometimes
strong intuitions — about what *might* be true but is not established by our
work. They are kept because losing them would lose the orientation that
generated the paper in the first place. They are flagged because confusing
them with the proven content would be intellectual fraud.

### **[C]** The partition might be more fundamental than the observables

Throughout our framework, the partition `(A, B, C)` is the input and every
derived structure is the output. One might generalise: in any
information-theoretic description of a multi-component system, the *choice
of how to cut the system into parts* may be a more primitive object than
the random variables being studied. The variables are what is given; the
partition is what the modeller brings.

What our work shows: in this specific setting, the partition determines the
algebraic content. What our work does not show: that this is a general
feature of multi-component statistical systems.

### **[C]** Different sciences may share more algebra than vocabulary admits

The matrix `V_CB V_B⁻¹` has three established names in three communities.
One might speculate that this is one instance of a broader pattern: when
different disciplines develop independently, they often re-discover the
same algebraic structures under different names, and the recognition of
this gives free access to each discipline's tools across the others.

What our work shows: one matrix has three names, and recognising this
allows direct import of LHAW recoverability machinery into the
partitioned-VAR setting. What our work does not show: that this is a
general phenomenon. There are many algebraic structures that *don't* span
sciences.

### **[C]** The LHAW-style "positive-matrix sub-theory" might generalise

Our work demonstrates one instance — LHAW Theorem 2 — where a result from
quantum information theory turns out to operate at the positive-matrix
level, with explicit Gaussian channel and operational closed-form bounds.
One might conjecture: many other QI results have analogous positive-matrix
sub-theories that have not been extracted, and that working
information-theoretically without bosonic structure is a more general
possibility than the QI literature emphasises.

What our work shows: LHAW recoverability is one such sub-theory. What our
work does not show: that this pattern extends. It may be specific to
LHAW's particular structure.

### **[C]** Randomness may have intrinsic partition-relative structure

In our setting, the same joint distribution `V_ABC` exposes different
"amounts" of accessible information depending on the partition. The
restricted observer sees one amount; the joint observer sees more.

One might speculate that this is not specific to multivariate Gaussian
distributions, but a general feature of joint distributions: any joint
distribution has intrinsic partition-relative structure that observers
with different access make differently visible.

What our work shows: for jointly Gaussian variables, this partition-relative
structure is captured by `Γ`, `Cov(A|B)`, and the LHAW recovery channel.
What our work does not show: that the same holds for non-Gaussian
distributions, where the relationships between conditional moments are
not exhausted by covariance structure.

### **[C]** The MDL threshold may suggest a general detectability criterion

In our specific setting, the BIC criterion gives a clean threshold for when
block-specific information is empirically distinguishable from a null model
of conditional independence. One might speculate that an analogous
threshold exists in any structured model-selection problem: the question
"when is partition structure detectable?" might have a universal answer of
the form `evidence per sample > log(parameters) × constant`.

What our work shows: in the Gaussian-graphical-model nested test, the
BIC criterion gives `Î_M_threshold = n_A · n_C · log N / (2N)`. What our
work does not show: that this generalises beyond Gaussian families.

### **[C]** Observation may be the constitutive act

The most speculative claim. One might say: the world doesn't come pre-cut
into observable and unobservable parts. The act of *observation* — choosing
what to measure, what to model, what to ignore — is itself a constitutive
act that *creates* the information asymmetries that statistical and
information-theoretic frameworks then quantify.

In our framework: choose a partition, and the asymmetry follows. There is
no partition-free invariant.

What our work shows: this is true *within* our specific Gaussian /
VAR(1) / LHAW setting. What our work does not show: anything about
observation or measurement in general. The above is one slogan that
might prove generative for further work.

---

## Has QI become more accessible?

**[T]** The LHAW recoverability framework — the Petz recovery channel, the
log-det Markov gap, the conditional-independence equivalences, the explicit
covariance-level action, the operator-norm error bound, the KL identities
— is now usable by anyone who can compute a Schur complement. No bosonic
covariance, no symplectic form, no Heisenberg uncertainty.

**[I]** This makes one fragment of QI — perhaps the most operationally useful
fragment for statistical settings — available as a tool to statisticians and
ML practitioners. The rest of QI is unchanged in accessibility.

**[C]** It may be that this pattern — extracting positive-matrix sub-theories
of QI for use without quantum-physical scaffolding — is more general than
LHAW, and that the QI community has tools that haven't been fully extracted
for cross-disciplinary use. Whether or not this turns out to be the case, the
present work makes one instance of such an extraction explicit and complete.

---

## Closing

**[T]** The matrix `V_CB V_B⁻¹` has three names. **[T]** The LHAW recoverability
framework operates without bosonic structure. **[T]** The Markov gap is exactly
a KL relative entropy, and the Bregman divergence is exactly a KL asymmetry.
**[T]** On the HARP panel, the framework's predictions match the empirical
forecast-variance gap to machine precision.

**[I]** These results suggest a way of thinking — partition-relative information
asymmetry as a usable, measurable, sample-limited quantity. The way of thinking
is consistent with our results; the results are well-defined without it.

**[C]** The thinking may turn out to be useful beyond the specific setting it
emerged from. It may also turn out to be a felicitous metaphor that doesn't
generalise. We do not yet know.

The honest moral is the simplest one we can defend: **inside a fixed Gaussian
multivariate VAR(1) setting, the act of partitioning into observable and
unobservable parts creates measurable information asymmetries whose
magnitude, direction, and metric are all computable in closed form, and whose
empirical detectability has a clean MDL threshold.** Everything beyond this
sentence is interpretation or speculation, marked as such.

What is gained by the bridge is access — across communities, across
vocabularies, across the bosonic / non-bosonic divide for one specific
fragment of QI. What is not yet gained, and may or may not ever be gained,
is a universal claim about reality. We leave that as an open question, and
treat the access as the result.
