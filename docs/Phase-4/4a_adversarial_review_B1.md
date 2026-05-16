# Critical Review of Conjecture B1

## Verdict

Conjecture B1 is not a theorem waiting to be proved. In its present form it is not even a well-defined conjecture. It conflates three different objects:

1. the covariance of the forecastable signal \(A f_{t-1}\),
2. the two-time covariance of the actual process \(f_t=A f_{t-1}+\varepsilon_t\),
3. a bosonic covariance matrix for noncommuting canonical quadratures.

Those are not interchangeable. The seed itself defines \(\sigma_C^2\) as a Schur complement involving  
\[
\begin{pmatrix}
\Sigma_f & \Sigma_f A^\top\\
A\Sigma_f & A\Sigma_f A^\top
\end{pmatrix},
\]
but B1 proposes to quantize instead
\[
V_{\rm cov}=
\begin{pmatrix}
\Sigma_f & \Sigma_f A^\top\\
A\Sigma_f & \Sigma_f
\end{pmatrix}.
\]
The lower-right block has changed from \(A\Sigma_f A^\top\) to \(\Sigma_f\). That is not cosmetic. It adds the innovation covariance \(Q=\Sigma_f-A\Sigma_f A^\top\). Quantum conditioning of \(V_{\rm cov}\) sees the innovation noise; \(\sigma_C^2\) is about the forecastable component. This alone breaks B1 before one reaches discord, Rényi-2 mutual information, or Petz recovery.

---

## O1. \(V_{\rm cov}\) is generally not a valid bosonic covariance matrix

For \(K\) bosonic modes in the ordering \((q_1,\dots,q_K,p_1,\dots,p_K)\), a real symmetric matrix \(V\) is a physical covariance matrix only if  
\[
V+\frac{i}{2}\Omega_K\succeq 0,\qquad 
\Omega_K=
\begin{pmatrix}
0&I_K\\
-I_K&0
\end{pmatrix},
\]
equivalently all Williamson symplectic eigenvalues satisfy \(\nu_j(V)\ge 1/2\). This is a constraint, not a construction. “Adding \(i\Omega/2\)” does not promote a classical covariance into a quantum covariance; it is the test the matrix must pass. The multimode Robertson–Schrödinger uncertainty relation is a necessary second-moment constraint, and Gaussian QI is built around that covariance-matrix formalism.

Write
\[
V=
\begin{pmatrix}
\Sigma & C^\top\\
C&\Sigma
\end{pmatrix},
\qquad C=A\Sigma .
\]
For any \(u,v\in\mathbb R^K\), the two canonical observables
\[
Q_u=u^\top q,\qquad P_v=v^\top p
\]
must satisfy the \(2\times2\) Robertson–Schrödinger inequality
\[
\big(u^\top\Sigma u\big)\big(v^\top\Sigma v\big)
-
\big(u^\top C^\top v\big)^2
\;\ge\;
\frac{(u^\top v)^2}{4}. \tag{1}
\]
This gives explicit obstruction classes.

### Class 1: small marginal variance, impossible with fixed marginals

If
\[
\lambda_{\min}(\Sigma)<\frac12,
\]
then there exists \(u\ne0\) with
\[
u^\top\Sigma u<\frac{\|u\|^2}{2}.
\]
Taking \(v=u\) in (1),
\[
\big(u^\top\Sigma u\big)^2-\big(u^\top C^\top u\big)^2
\le
\big(u^\top\Sigma u\big)^2
<
\frac{\|u\|^4}{4}.
\]
So the Heisenberg condition fails for every \(A\), and indeed for every possible cross-block completion \(C\), as long as the one-time marginal blocks remain \(\Sigma\).

That means: if the econometric covariance scale is below the quantum vacuum scale in even one direction, no additive tinkering with the off-diagonal block can fix the problem. A symplectic dilation cannot fix it either if \(V\) is supposed to be the covariance of a subsystem, because every principal subsystem covariance of a valid bosonic covariance matrix must itself satisfy the same local uncertainty constraint.

This is not a pathological class. Econometric covariances have arbitrary physical units. Rescale the data by \(10^{-6}\), and the same VAR becomes nonphysical as a bosonic covariance. A proposed “canonical” quantum identification that depends on the arbitrary units of accounting data is not canonical.

### Class 2: stable scalar VARs that are classically valid but quantum-invalid

Take \(K=1\),
\[
\Sigma=s>0,\qquad A=a,\qquad |a|<1.
\]
Then
\[
V=s
\begin{pmatrix}
1&a\\
a&1
\end{pmatrix}.
\]
This is a perfectly valid classical two-time covariance whenever \(|a|\le1\). The single symplectic eigenvalue is
\[
\nu(V)=\sqrt{\det V}=s\sqrt{1-a^2}.
\]
The Heisenberg condition is therefore
\[
s^2(1-a^2)\ge \frac14. \tag{2}
\]
Hence every scalar stable VAR satisfying
\[
s<\frac{1}{2\sqrt{1-a^2}}
\]
is a classical stationary covariance but not a physical one-mode bosonic covariance. For fixed finite \(s\), sufficiently persistent \(a\) violates (2). Near-unit-root but stable classical dynamics are therefore exactly where the proposed quantization fails.

### Class 3: deterministic or near-deterministic directions

More generally, if for some \(u\ne0\)
\[
\left|u^\top \Sigma A^\top u\right|
\approx u^\top\Sigma u,
\]
then the left side of (1) is close to zero, while the right side remains \(\|u\|^4/4\). Thus highly predictable directions, which are entirely ordinary in forecasting, are precisely hostile to the bosonic uncertainty constraint.

If “additive symmetrization” means arbitrary addition of positive noise \(V\mapsto V+cI\), then yes, for large enough \(c\) one can make almost any positive definite real covariance pass the Heisenberg test. But then the conjecture becomes empty. The Schur complement changes to
\[
(\Sigma+cI)-C(\Sigma+cI)^{-1}C^\top,
\]
which is not the seam \(\sigma_C^2\), and as \(c\to\infty\) it is dominated by the artificial noise floor. The added noise is doing the physics, not the econometric object.

---

## O2. The encoding map is not canonical

B1 needs a map
\[
(A,\Sigma_f)\longmapsto \rho_{AB}.
\]
There is no canonical such map. Worse, the natural choices give inequivalent answers.

### Encoding 1: past and present as \(q\) and \(p\)

The \(2K\times2K\) matrix \(V_{\rm cov}\) can be read as a \(K\)-mode covariance matrix with “past” variables as \(q\)-quadratures and “present” variables as \(p\)-quadratures. But then past and present are not two tensor factors. They are noncommuting quadratures of the same \(K\) modes. Gaussian discord, quantum mutual information, and Petz recovery are bipartite or tripartite tensor-product notions. A split between \(q\) and \(p\) of the same mode is not a subsystem split.

So this encoding makes \(V_{\rm cov}\) dimensionally convenient but destroys the claimed “REM-past / REM-present” bipartition.

### Encoding 2: past and present as two \(K\)-mode subsystems

If past and present are genuinely two bosonic subsystems, each scalar econometric coordinate needs both a \(q\) and a \(p\) quadrature. The covariance matrix should then be \(4K\times4K\), not \(2K\times2K\). One must invent conjugate momenta:
\[
V_{\rm full}=
\begin{pmatrix}
V_{qq} & V_{qp}\\
V_{pq} & V_{pp}
\end{pmatrix},
\]
where \(V_{qq}\) may contain the classical two-time covariance, but \(V_{pp}\) and \(V_{qp}\) are arbitrary padding. Different padding choices produce different symplectic eigenvalues, different entropies, different discord, and different Rényi-2 mutual information. There is no canonical choice.

### Encoding 3: coherent-state or thermal-noise embedding

Another natural embedding is to represent a classical Gaussian law as a mixture of coherent states. Then the quantum covariance is the classical covariance plus vacuum noise. But the amount and placement of the vacuum or thermal noise depends on the chosen representation. Changing the padding changes the Gaussian QI quantities while leaving the classical \(\sigma_C^2\) unchanged.

### Encoding 4: purification or Stinespring dilation

One can also purify the classical covariance into a larger Gaussian pure state. But purifications are nonunique up to arbitrary symplectic transformations on the environment. Entanglement, discord, and conditional mutual information across the enlarged system depend on how the purification is chosen.

The problem is not technical. It is conceptual. B1 asks for an equality between a classical regression functional and a quantum-information functional without specifying the quantization functor. There is no invariant answer until the encoding is fixed. Once the encoding is fixed, the answer becomes a fact about that encoding, not about \(\sigma_C^2\) itself.

---

## O3. Trace versus log determinant is a fatal scale mismatch

The seam object is trace-scale:
\[
\sigma_C^2
=
\frac1{N_{\rm total}}\operatorname{tr} S,
\]
where \(S\) is a Schur-complement covariance.

Gaussian Rényi-2 entropy is log-determinant-scale. For Gaussian states, the Rényi-2 entropy is built from \(\log\det V\), and the associated mutual-information-type quantities are log-determinant ratios, not traces. Adesso, Girolami, and Serafini introduce Rényi-2 entropy as a Gaussian information measure with strong-subadditivity properties; its covariance dependence is entropic, not linear-trace.

There is no exact functional identity of the form
\[
\operatorname{tr} S = F(\log\det S)
\]
on any nontrivial matrix class of dimension \(>1\). For example,
\[
S_1=
\begin{pmatrix}
1&0\\
0&1
\end{pmatrix},
\qquad
S_2=
\begin{pmatrix}
1/2&0\\
0&3/2
\end{pmatrix}.
\]
Both have trace \(2\), but
\[
\det S_1=1,\qquad \det S_2=3/4.
\]
A log-det Gaussian entropy distinguishes them; \(\sigma_C^2\) does not. Conversely, matrices can have the same determinant and different traces. Thus the trace object is not a Gaussian entropic invariant.

The only rescue is perturbative:
\[
\log\det(I+\varepsilon S)
=
\varepsilon\,\operatorname{tr}S
-
\frac{\varepsilon^2}{2}\operatorname{tr}(S^2)
+
O(\varepsilon^3).
\]
So trace appears as a first-order approximation to log determinant around a high-noise identity background. But then the alleged equality is not exact. It depends on an arbitrary noise scale \(\varepsilon\), and the second-order term already involves \(\operatorname{tr}(S^2)\), not \(\operatorname{tr}S\).

That makes the identification much less interesting than the seed suggests. It is not “\(\sigma_C^2\) is Gaussian Rényi-2 mutual information.” It is “after adding a large arbitrary isotropic noise floor, a log-det quantity linearizes to a trace.” That is a Taylor expansion, not a quantum-information discovery.

---

## O4. Known Gaussian-QI results that obstruct B1

### 1. The uncertainty relation is a constraint, not a promotion recipe

The seed’s phrase “promoted to a valid bosonic covariance matrix via Heisenberg-positive symmetrization, e.g. adding \(i\Omega/2\)” gets the logic backwards. The matrix
\[
V+\frac{i}{2}\Omega
\]
must be positive semidefinite. One does not add \(i\Omega/2\) to create a covariance matrix; one checks whether the proposed real covariance survives the uncertainty constraint. The multimode uncertainty relation is a necessary second-moment condition, and Williamson/symplectic eigenvalue structure is central to Gaussian-state entropy and correlations.

This directly contradicts the casual “promote \(V_{\rm cov}\)” step in B1.

### 2. Gaussian discord is not a bare Schur complement

Gaussian discord is defined through an optimization over local Gaussian measurements. Adesso–Datta compute discord for two-mode Gaussian states by solving an optimization over all Gaussian measurements; Giorda–Paris likewise emphasize that even for squeezed thermal states the optimum can be a generalized measurement rather than a projective one.

A single econometric Schur complement
\[
S=A-BC^{-1}B^\top
\]
is therefore not “the Gaussian discord formula.” It is at most one conditional covariance appearing inside a measurement-optimized entropic expression. B1 suppresses the optimization, the measurement seed covariance, and the distinction between homodyne, heterodyne, and general Gaussian POVMs.

Worse, standard Gaussian discord has the wrong zero structure for the proposed identification. For Gaussian states, Gaussian-discord-type nonclassical correlation vanishes exactly for product states, and nonproduct Gaussian states carry the corresponding Gaussian quantum correlation.

Now take a block-diagonal VAR:
\[
A=
\begin{pmatrix}
A_{\rm REM}&0\\
0&A_{\rm LOC}
\end{pmatrix},
\qquad
\Sigma=
\begin{pmatrix}
\Sigma_{\rm REM}&0\\
0&\Sigma_{\rm LOC}
\end{pmatrix},
\]
with \(A_{\rm REM}\Sigma_{\rm REM}\ne0\). The joint forecaster and restricted forecaster have the same information for the REM block; the omitted LOC block adds nothing. Thus the seam gap for REM is zero. But the REM past/present two-time Gaussian covariance is nonproduct because the REM time blocks are correlated. Standard Gaussian discord or Gaussian nonproduct correlation across the REM-past / REM-present split is therefore positive under the usual Gaussian-state reading. Zero on the econometric side, positive on the Gaussian-discord side. That kills exact identification.

### 3. Quantum Markov structure is much stronger than Gaussian graphical d-separation

The seed wants classical conditional-independence separation to become a quantum Markov/Petz recovery statement. But the exact quantum theorem is much more rigid: equality in strong subadditivity, i.e.
\[
I(A:C|B)_\rho=0,
\]
has a specific structural characterization as a short quantum Markov chain. Hayden–Jozsa–Petz–Winter explicitly characterize states saturating strong subadditivity; Fawzi–Renner later show that small quantum conditional mutual information controls approximate recoverability.

Classical Gaussian d-separation is a statement about zeros in a precision matrix. Quantum Markovness is a statement about recoverability of a density operator through a completely positive map and, in the equality case, a special operator-algebraic decomposition of the conditioning system. Those are not the same condition. A covariance zero pattern does not by itself provide the Petz decomposition.

Thus B1b is not a “lift” of the seam theorem. It is an additional, highly nongeneric quantum constraint. The seed treats it as if Gaussian conditional independence automatically upgrades to quantum recoverability. It does not.

### 4. Gaussian entropic quantities are symplectic-invariant; \(\operatorname{tr}S\) is not

Gaussian von Neumann entropy, Rényi-2 entropy, mutual information, and discord depend on symplectic invariants of the covariance matrix. The literature explicitly emphasizes symplectic eigenvalues and symplectic invariants as the quantities determining Gaussian entropies and correlations.

The trace of an econometric Schur complement is not a symplectic invariant. It changes under ordinary coordinate rescalings and rotations of the actor basis. Unless the actor coordinates are endowed with a physically meaningful canonical symplectic structure, \(\operatorname{tr}S\) is just a basis-dependent MSE scale. A basis-dependent MSE trace cannot be exactly equal to a standard Gaussian-QI invariant without adding extra noncanonical structure.

---

## Bottom-line rejection

The strongest objection is not merely that B1 is unproved. It is that B1 has no invariant mathematical content until the encoding is specified. Under the most literal \(2K\times2K\) encoding, \(V_{\rm cov}\) often fails the Heisenberg condition. Under padding or noise-inflated encodings, it can be made physical, but the resulting Gaussian QI quantities depend on arbitrary padding/noise choices and no longer equal the original \(\sigma_C^2\). Under standard Gaussian-QI normalizations, the candidate quantities are log-det/symplectic-eigenvalue objects, whereas \(\sigma_C^2\) is a trace of a regression Schur complement.

So the Annals-level objection is simple:

**B1 is not false in a subtle way; it is under-specified in a way that lets the author choose the answer. Once the author fixes any standard encoding, the proposed exact identification is generically false.**
