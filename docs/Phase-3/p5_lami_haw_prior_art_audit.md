# Prior-Art Audit: Lami-Hirche-Adesso-Winter (LHAW) and the Phase-2 Seam Identity

**Date:** 2026-05-16
**Scope:** Verify whether the Phase-2 log-det / Schur-complement identity for
`σ²_C ↔ I_2(past_LOC : present_REM | past_REM)` is already in the LHAW 2017
Gaussian-recoverability theorem, and decide framing for the B1 paper.

---

## TL;DR Verdict

**Yes, our claim is essentially correct.** The five-way equivalence we
hypothesised is **Theorem 2** of:

> L. Lami, C. Hirche, G. Adesso, A. Winter,
> *"From log-determinant inequalities to Gaussian entanglement via
> recoverability theory"*,
> **arXiv:1703.06149** (v1: March 2017; IEEE Trans. Inf. Theory **63**(11):
> 7553–7568, Nov 2017).

Note: the correct arXiv id is **1703.06149**, *not* 1703.02555 as remembered
in the brief. The earlier guess does not exist as a quant-ph preprint.

LHAW prove exactly the equivalence chain we use, but **for a generic positive
covariance matrix** `V_ABC > 0`, not for the partitioned-VAR forecast
covariance. They do not compute `σ²_C`, they do not connect to forecasting,
and they do not develop the weak-signal Taylor expansion in the
Schur-complement perturbation. **All four of our candidate "new" items
(a)–(d) survive as genuine contributions of Phase-2.**

Recommended framing: a hybrid of options (b) and (c) — see §6 below.

---

## 1. The paper

| Field | Value |
|---|---|
| Title | *From log-determinant inequalities to Gaussian entanglement via recoverability theory* |
| Authors | Ludovico Lami, Christoph Hirche, Gerardo Adesso, Andreas Winter |
| arXiv | **1703.06149** |
| Journal | IEEE Trans. Inf. Theory **63**(11), 7553–7568 (Nov 2017) |
| DOI | 10.1109/TIT.2017.2737546 |

Sections relevant to us: II (Schur complement / geometric mean toolbox),
III (SSA saturation and exact recovery — our main hit), IV (Gaussian
recoverability, defining the classical-Gaussian Petz map), V (lower bounds /
faithfulness inequalities), VI (quantum-covariance strengthenings, Rényi-2
squashed entanglement).

---

## 2. Verification of the theorem statement

### Definitions used by LHAW

- **Log-det entropy** (their Eq. 8):
  `M(V) := (1/2) ln det V`.

- **Log-det conditional mutual information** (their Eq. 10):

  `I_M(A:B | C)_V := (1/2) ln [ (det V_AC · det V_BC) / (det V_C · det V_ABC) ]`

  which is equivalently `M(V_AC) + M(V_BC) − M(V_ABC) − M(V_C)`.

- For quantum Gaussian states `M(V) = S_2(ρ) = −ln Tr ρ²`, the Rényi-2 entropy
  (their Eq. 16). This is the Adesso–Girolami–Datta Rényi-2 Gaussian
  information measure (arXiv:1203.5116).

### Theorem 1 (preparatory identities, their Section III)

For `V_ABC > 0`, three identities:

1. `I_M(A:B | C)_V = I_M(A:B)_{V_ABC / V_C}` (Schur-complement reduction)
2. `I_M(A:B | C)_V = I_M(A:B)_{V^{-1}}` (inverse symmetry)
3. Geodesic convexity in the trace metric.

### **Theorem 2 (saturation, their Section III) — the one we need**

For any `V_ABC > 0`, the following are equivalent:

(i)   `I_M(A:B | C)_V = 0`   (log-det SSA saturation)
(ii)  `V_ABC / V_BC = V_AC / V_C`   (equality of Schur complements onto `A`)
(iii) `(V^{-1})_{AB} = (V^{-1})_A ⊕ (V^{-1})_B`   (block-diagonality of the inverse)
(iv)  `X = Y · C^{-1} · Z^⊤`   (off-diagonal cross-block constraint, with
       `X, Y, Z` the AB, AC, BC cross-covariances in their notation)
(v)   There exists a **classical Gaussian channel** `N: C → BC` (a Gaussian
       Petz recovery map) such that `(I_A ⊕ N)(V_AC) = V_ABC`.

This is **exactly the chain we conjectured**. The "Schur saturation" condition
in our brief is their (ii); the "Y = X B^{-1} Z" condition is their (iv)
under a label permutation (see §3); `(V^{-1})_{AC} = 0` is their (iii).

### Proposition 3 (their Section IV-A) — explicit Gaussian Petz map

For a covariance `V_AC` and a Gaussian channel `N_{C→BC}` extending `C` to
`BC`, the Petz recovery has the affine form `V' = H V H^⊤ + K` with the
matrices `H_R`, `K_R` given by their Eq. (32). This is the classical analogue
of the quantum Petz map; the quantum version for bosonic Gaussian states is
the Lami–Das–Wilde construction (arXiv:1702.04737) — see §5.

### Qualifications and scope

- Theorem 2 holds for **any** `V_ABC > 0`. No symplectic / quantum
  uncertainty constraint is needed. Our VAR(1) stationary `V_cov` is
  classical-positive and falls inside this scope **automatically**.
- The Rényi-2 quantum-state interpretation requires `V_ABC` to be a valid
  quantum covariance matrix (`V + iΩ ≥ 0`). Our forecast covariance is *not*
  a quantum covariance; we use LHAW only in its **classical Gaussian /
  log-det** form. (This is fine: Theorem 2 does not need the quantum part.)
- LHAW's quantum strengthenings (Section VI, definition of Rényi-2 squashed
  entanglement coinciding with Rényi-2 entanglement of formation, etc.)
  are quantum-only and are **not** what we are invoking.

---

## 3. Mapping LHAW → our Phase-2 identity

Relabel: LHAW `A → past_LOC`, `B → past_REM`, `C → present_REM`.

Block structure of the stationary two-time covariance

```
        past_LOC   past_REM   present_REM
past_LOC  [Σ_f^LL]   Σ_f^LR    (Σ_f A^⊤)_{L,REM}
past_REM  [Σ_f^RL]   Σ_f^RR    (Σ_f A^⊤)_{R,REM}
present  [...]^⊤    [...]^⊤    Σ_f^REM (present)
```

After this relabel:

- Our `(Σ_ε)_REM` is the conditional covariance of `present_REM` given
  `past_REM`, i.e. the Schur complement `V_{C ∪ B} / V_B`.
- Our `ΔVar_REM := Cov(present_REM | past_REM) − (Σ_ε)_REM` is the *extra*
  variance reduction one gets by additionally conditioning on `past_LOC`.
  This is the Schur-complement gap appearing inside `I_M`.
- A short calculation gives

  `I_2(past_LOC : present_REM | past_REM)
     = (1/2) ln [ det( I + ΔVar_REM · (Σ_ε)_REM^{-1} ) ]`,

  which is LHAW's `I_M(A:C | B)_V` re-expressed via Theorem 1 identity (1)
  (Schur reduction) applied to the C-conditional Schur complement.

- LHAW Theorem 2 then says: **`I_2 = 0`** ⇔ `ΔVar_REM = 0` ⇔ no extra
  predictive content of `past_LOC` for `present_REM` given `past_REM`,
  which is the seam being "Markov-closed" at the REM cut, i.e. **σ²_C = 0
  in the trace dual**.

So our identity follows by **direct relabeling plus one Schur reduction** —
no extra theorem needed beyond LHAW's Theorem 1(1) + Theorem 2. The "extra
step" is purely the trace-dual passage

`σ²_C = (1/N_total) tr[ ΔVar_REM ]`,

which LHAW do not have because they have no `σ²_C` and no forecast model.

---

## 4. What is genuinely new in Phase-2

All four candidates survive:

**(a) σ²_C as the trace dual of the log-det invariant.** LHAW work entirely
with `det` (Rényi-2 / log-det entropies). They never form a trace functional
of the Schur gap. The identification

`σ²_C = (1/N) tr[ΔVar_REM]   vs.   I_2 = (1/2) ln det[I + ΔVar_REM (Σ_ε)_REM^{-1}]`

as **two scalarizations of the same matrix object `ΔVar_REM`** (trace vs
log-det, i.e. arithmetic vs geometric mean of the eigenvalues of
`M := ΔVar_REM · (Σ_ε)_REM^{-1}`) is new. This is the "trace–logdet duality"
view of forecast information.

**(b) Weak-signal Taylor expansion in eigenvalues of M.** LHAW prove
saturation (M = 0) and give faithfulness bounds (Section V), but they do
not Taylor-expand `(1/2) ln det(I + M) = (1/2) [tr M − (1/2) tr M² + …]`
and use this to relate **σ²_C (which is `~ (Σ_ε)_REM · tr M / N`) to I_2
through the spectral profile of M**. Our spectral analysis of M is new.

**(c) Application to VAR(1) forecasting.** LHAW have *no* dynamics in the
picture; their tripartite split is static. The reading "A = past local,
B = past remote, C = present remote" comes from the seam paper's
partitioned-VAR forecast and is unique to us. As a corollary we get a
**dynamical** interpretation of LHAW Theorem 2(v): the Gaussian Petz
recovery channel `N: past_REM → past_REM ∪ present_REM` is literally the
one-step **forecast** built from `(A_R, (Σ_ε)_R)`. This is a new
operational reading of their Petz map.

**(d) Cluster-decomposition cross-term ↔ QCMI signature mismatch.** Out of
scope of LHAW entirely. They do not discuss two-cluster sums of
log-det-CMI's nor the sign of the cross-term. Phase-2 keeps full credit.

---

## 5. Adjacent literature to cite / be aware of

| Paper | arXiv | What it gives us |
|---|---|---|
| Adesso–Girolami–Datta 2012 | **1203.5116** (PRL 109, 190502) | Original definition of Rényi-2 Gaussian entropy `(1/2) ln det V` and proof that SSA holds for it. The log-det `I_M` we are using **is** their Rényi-2 conditional MI. Cite as the foundational definition. |
| Lami–Das–Wilde 2017 | **1702.04737** ("Approximate reversal of quantum Gaussian dynamics") | Petz recovery map of a *quantum* bosonic Gaussian state along a Gaussian channel is itself a bosonic Gaussian channel — explicit formula. Companion to LHAW for the quantum side; not strictly needed since our `V` is classical, but worth a citation as confirmation that the Petz construction is closed under the Gaussian hypothesis at every level. |
| Sutter–Berta–Tomamichel 2015 | **1504.07251** + **1509.07127** | Universal recovery map and approximate Markov chains. Gives `I(A:C|B) ≥ −log F(ρ, R(ρ))` for *general* (non-Gaussian) states. We do **not** need this for the equality case, but it is the standard reference if a reviewer asks "what about approximate recovery?" — answer: LHAW gives the equality-case characterisation specialized to Gaussians, SBT gives the inequality for the general case. |
| Fawzi–Renner 2015 | (Commun. Math. Phys. 340) | The first recoverability bound `I(A:C|B) ≥ −2 log F(ρ_ABC, R(ρ_AB))`. Foundational; cite alongside SBT for context. |
| Datta–Wilde 2015 | **1501.05636** | Exact Markov-sufficiency characterisation of quantum channels via Rényi divergences. Proves that short quantum Markov chains (CMI = 0) are exactly the recoverable ones — the quantum predecessor to LHAW Theorem 2(i)⇔(v). Cite as the quantum-CMI version of our equality. |
| Hayden–Jozsa–Petz–Winter 2004 | quant-ph/0304007 | Original structural theorem on quantum Markov chains (`I(A:C|B) = 0` ⇔ a direct-sum decomposition). Worth citing for completeness, though it's the quantum non-Gaussian case. |
| Lami 2016 | **1607.05285** (with Adesso, Hiroshima, Ohya) | "Schur complement inequalities for covariance matrices and monogamy of quantum correlations" — direct precursor to LHAW; develops the Schur-complement / log-det monogamy machinery we are riding on. |

**Bottom line on adjacent literature:** Phase-2 lands cleanly in the
**Adesso–Datta–Girolami → Lami et al.** Gaussian-Rényi-2 / log-det
recoverability lineage. The only result we actually invoke is LHAW
Theorem 2 (equality case, classical Gaussian covariance). Everything else
in the table is context. There is **no** later paper (2018–2026) that
preempts our forecasting / trace-dual application — I searched for
"log-det conditional mutual information Gaussian VAR / forecasting"
and found nothing connecting LHAW to time-series forecasting.

---

## 6. Framing recommendation for the B1 paper

I recommend a hybrid of options **(b)** and **(c)**, with (a) demoted to
context:

> **Proposed framing.** "Forecast-variance differentials live on a
> Gaussian-Rényi-2 Schur-saturation manifold: `σ²_C` and the log-det
> conditional mutual information `I_2(past_LOC : present_REM | past_REM)`
> are the trace and log-det scalarizations of the same Schur-complement
> matrix `ΔVar_REM`, and both vanish precisely on the Lami–Hirche–Adesso–
> Winter recoverability locus. Phase-2 reads the LHAW classical Gaussian
> Petz channel as the one-step VAR forecast and derives the weak-signal
> Taylor coordinates on this manifold."

Reasons:

- **Option (a)** ("first application of LHAW to forecasting") undersells
  what we did. We don't merely apply their result — we identify a
  trace-dual scalarization they don't have, and we put dynamics on their
  static recoverability condition.
- **Option (b)** ("`σ²_C` and Rényi-2 Gaussian CMI as dual coordinates")
  captures item 4(a)+(b) accurately. This is the technically tightest
  framing.
- **Option (c)** ("forecast-variance differentials live in the Schur-
  saturation framework") captures item 4(c) — that the *seam* itself
  is a coordinate patch on LHAW's saturation locus. This is the framing
  most likely to land with the quantum-information audience.

A subordinate clause about (a) ("the first forecast-theoretic instance of
LHAW recoverability") can sit in the intro, but should not be the
headline claim. The headline should be the **trace–log-det duality**
plus the **dynamical reading of the Petz map as the VAR one-step
forecast**.

Suggested title (working): *"Forecast-variance differentials are the
trace dual of Gaussian Rényi-2 conditional mutual information:
a recoverability-theoretic reformulation of the seam invariant."*

---

## 7. Uncertainty / open flags

1. **Exact theorem numbering inside LHAW.** The summary above lists their
   Theorem 1, Theorem 2, Proposition 3 as I extracted them from the
   ar5iv HTML rendering of arXiv:1703.06149. The PDF was downloaded but
   password-protected in the read pipeline; I could not re-verify the
   numbering character-by-character. **Action: open the PDF locally and
   confirm "Theorem 2" is the saturation theorem before submission.**
   (The *content* of the equivalence chain is robustly attested across
   the abstract, the Nottingham talk slides, and the IEEE entry.)
2. **Eq. (32) form of the Petz map.** I have only a high-level rendering
   `V' = H V H^⊤ + K`. The exact `H_R, K_R` should be transcribed from
   the paper itself before we write the "Petz map = VAR forecast"
   identification down formally.
3. **Whether "(V^{-1})_{AB} = 0" or "(V^{-1})_{AC} = 0" is the right
   shorthand** for our split. LHAW write it as `(V^{-1})_{AB}` with
   `B` the conditioned-on system. Under our relabel `(A, B, C) = (past_LOC,
   past_REM, present_REM)`, condition (iii) becomes `(V^{-1})_{AC} = 0`,
   i.e. the past-LOC ↔ present-REM block of the precision matrix vanishes
   — **this is what the brief states**, and it is consistent.

---

## Sources

- Lami, Hirche, Adesso, Winter (2017), *From log-determinant inequalities
  to Gaussian entanglement via recoverability theory*, **arXiv:1703.06149**;
  IEEE Trans. Inf. Theory **63**(11): 7553–7568.
  <https://arxiv.org/abs/1703.06149>
- Adesso, Girolami, Datta (2012), *Measuring Gaussian quantum information
  and correlations using the Rényi entropy of order 2*, **arXiv:1203.5116**;
  PRL **109**, 190502.
- Lami, Das, Wilde (2017), *Approximate reversal of quantum Gaussian
  dynamics*, **arXiv:1702.04737**.
- Sutter, Berta, Tomamichel (2015), *Universal recovery map for approximate
  Markov chains*, **arXiv:1504.07251**; and *Universal recovery maps and
  approximate sufficiency of quantum relative entropy*, **arXiv:1509.07127**.
- Datta, Wilde (2015), *Quantum Markov chains, sufficiency of quantum
  channels, and Rényi information measures*, **arXiv:1501.05636**.
- Lami, Adesso, Hiroshima (2016), *Schur complement inequalities for
  covariance matrices and monogamy of quantum correlations*,
  **arXiv:1607.05285**.
- Fawzi, Renner (2015), *Quantum conditional mutual information and
  approximate Markov chains*, Commun. Math. Phys. **340**.
