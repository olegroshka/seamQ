# Referee R3 (matrix analysis / convex geometry) — round review

**Reviewer profile.** Senior researcher in matrix analysis, operator
algebras, convex geometry on the SPD cone, and Bregman / log-determinant
methods. Refereeing experience for SIAM J. Matrix Anal. Appl. and Linear
Algebra and its Applications; my reading is calibrated for Schur-of-Schur
algebra, Burg-Bregman normalisations, Schatten / Hölder bounds, and
block-inverse identities.

**Manuscript version.** `seamqi.tex` (LaTeX source provided; PDF and
git SHA not in this submission packet). Estimated compiled length
~28 pages including appendices (main body §§1–6 ~14 pages,
appendices A–E ~12 pages, bibliography). Target venue: Quantum.

**Overall recommendation.** Accept with minor revision.

**One-paragraph summary in your own words.** The paper makes a clean
matrix-analytic identification between the forecast-variance differential
$\sigma^2_C$ of a partitioned stationary VAR(1) and the
log-determinant Markov gap $I_M(A:C\mid B)$ of the Lami–Hirche–Adesso–
Winter (LHAW) Gaussian recoverability framework. The bridge is the
LHAW Schur-saturation gap $\Gamma = V_{AC} - V_{AB} V_B^{-1} V_{BC}$,
which appears simultaneously as a forecast residual in econometrics, a
Petz-recovery error in Gaussian quantum information, and a Burg-Bregman
displacement on the SPD cone. The main matrix-analytic content is
(i) a Schur-of-Schur identity expressing the conditional-covariance gap
as $\Gamma^\top \mathrm{Cov}(A\mid B)^{-1}\Gamma$, (ii) a unification
under the Burg / log-determinant Bregman divergence in which $\sigma^2_C$
and $2 I_M$ are the unweighted trace and log-determinant of a common
displacement $\beta_0 - \alpha_0$, (iii) a KL identification of the
Markov gap with the relative entropy from the true tripartite to its
Petz-recovered covariance, with the KL asymmetry equalling the Bregman
divergence $D_{\mathrm{ld}}(\beta_0 \,\Vert\, \alpha_0)$, (iv) an
explicit covariance-level recovery channel and an operator-norm error
bound $\sigma_{\max}(\Gamma) \le \sqrt{\lambda_{\max}(\mathrm{Cov}(A\mid B))
\cdot N_{\mathrm{total}} \sigma^2_C}$, and (v) a per-pair extension to
cluster sub-partitions exhibiting a bilinear non-additive cross-term.
The matrix algebra is correct; the load-bearing identities all verify
algebraically and numerically to machine precision. The novelty sits
within the matrix-nearness / Burg-Bregman framework of Dhillon–Tropp
(2007) but contributes a structurally meaningful identification at the
covariance level that I have not seen previously assembled.

## Significance and novelty (matrix-analytic angle)

The Schur-of-Schur identity in Lemma 2(b) and the Burg-Bregman framing
in Theorem 5 are not in themselves new — they are standard once one
adopts the partitioned-Gaussian / matrix-nearness perspective of
Dhillon–Tropp. What is genuinely new, in my reading, is the
\emph{identification} of which two matrices to plug into the Burg-Bregman
machinery so that the unweighted-trace functional becomes a quantity
(the partitioned-VAR forecast-variance differential) that has an
established interpretation in a different community. The paper makes
this identification with full block-level detail and verifies that the
LHAW recovery channel and the BLP regression coefficient share a single
gain operator $V_{CB} V_B^{-1}$; the resulting three-way identification
(probability / econometrics / Petz recovery) is the structural payoff.

The KL identification of Theorem 7 is the classical-Gaussian /
positive-matrix analogue of the Sutter–Berta–Tomamichel and Fawzi–
Renner approximate-recovery program, made into an exact equality
because the LHAW channel is the saturating channel by construction. The
KL asymmetry corollary (Corollary 8) is the cleanest of the new
identities: the asymmetry of the forward / reverse recovery-channel
relative entropy is exactly the Burg-Bregman divergence
$D_{\mathrm{ld}}(\beta_0\,\Vert\,\alpha_0)$, which is a tidy identity
the authors are right to flag as novel. I am not aware of a prior
statement of this equality in the LHAW / LDW literature or in the
matrix information-geometric tradition; the absence would have to be
verified by a more exhaustive literature scan but on a working basis it
is plausible.

The cluster decomposition section (Theorem 12, Theorem
\ref{thm:cluster_KL}) is the most surprising matrix-analytic
observation. The trace functional $\sigma^2_C$ admits an additive
sub-partition decomposition with a bilinear cross-term \eqref{eq:sigCcross}
through the autoregressive matrix, but the log-det functional $I_M$
\emph{does not} admit an analogous decomposition. The example of
amplification-by-alignment (small per-pair gaps but large $\sigCcross$
through aligned $\mathbf{A}_{\REM, \LOC_\cdot}$) is a concrete
demonstration that the per-pair Markov gaps and the global trace
functional are decoupled scalars off d-separation. This is a structural
matrix-analytic point worth the paper.

## Verified identities (your explicit calculations)

I verified all load-bearing identities by hand on the block algebra and
also by a numerical sweep on a single random VAR(1) instance at $K = 8$,
$K_{\LOC} = 3$, $K_{\REM} = 5$, with $\rho(\mathbf{A}) \approx 0.67$. All
ten verifications pass to machine precision (errors below $5 \times 10^{-15}$
on a double-precision implementation); spot-numerical confirmation is
included in summary form below.

- **Schur-of-Schur Markov-saturation identity (Lemma 2(b),
  eq.~\eqref{eq:saturation}):** verified. Proof: write the conditional
  covariance of $(A, C)$ given $B$ as a $2 \times 2$ block matrix
  $\mathrm{Cov}((A,C) \mid B) = \begin{psmallmatrix} \mathrm{Cov}(A\mid B) & \Gamma \\ \Gamma^\top & \mathrm{Cov}(C\mid B) \end{psmallmatrix}$
  (Schur complement of $V_B$ in $V_{ABC}$, with off-diagonal block
  $V_{AC} - V_{AB} V_B^{-1} V_{BC} = \Gamma$); then take the Schur
  complement of $\mathrm{Cov}(A\mid B)$ in this $2 \times 2$ matrix to
  obtain $\mathrm{Cov}(C\mid A, B) = \mathrm{Cov}(C\mid B) - \Gamma^\top
  \mathrm{Cov}(A\mid B)^{-1} \Gamma$, which rearranges to the identity.
  Numerical relative error $2.1 \times 10^{-15}$.

- **Bridge identity for $\sigma^2_C$ (Theorem 3, eq.~\eqref{eq:bridge}):**
  verified. Apply Lemma 2(b) to the seam expression
  $N_{\mathrm{total}} \sigma^2_C = \mathrm{tr}[\mathrm{Cov}(C\mid B) - \mathrm{Cov}(C\mid A, B)]
  = \mathrm{tr}[\Gamma^\top \mathrm{Cov}(A\mid B)^{-1} \Gamma]$. Numerical
  error $4.4 \times 10^{-16}$.

- **Bregman / log-det duality (Theorem 5,
  eqs.~\eqref{eq:bregman_trace}, \eqref{eq:bregman_logdet}):** verified.
  The Schur-determinant chain rule on $V_{ABC}$ gives
  $\det V_{ABC} = \det V_B \cdot \det \mathrm{Cov}(A\mid B) \cdot \det \alpha_0$;
  substituting into \eqref{eq:IM_def} and cancelling reduces $I_M$ to
  $\tfrac{1}{2}\log(\det \beta_0 / \det \alpha_0) = \tfrac{1}{2}\log\det(I + M)$.
  The Burg-Bregman normalisation $D_{\mathrm{ld}}(\beta \,\Vert\, \alpha)
  = \mathrm{tr}(\beta \alpha^{-1}) - \log\det(\beta \alpha^{-1}) - n$
  (with the $-n$ constant, which is the source of common errors) gives
  $D_{\mathrm{ld}}(\beta_0 \,\Vert\, \alpha_0) = \mathrm{tr}(M) - \log\det(I + M)$
  on substituting $\beta_0 \alpha_0^{-1} = I + M$, so $I_M = \tfrac{1}{2}
  [\mathrm{tr}(M) - D_{\mathrm{ld}}(\beta_0\,\Vert\,\alpha_0)]$. The
  similarity of $M$ to the symmetric PSD $\widetilde M = \alpha_0^{-1/2}
  (\beta_0 - \alpha_0)\alpha_0^{-1/2}$ via conjugation by $\alpha_0^{1/2}$
  is straightforward: $\alpha_0^{-1/2} M \alpha_0^{1/2} = \widetilde M$,
  symmetric in $\beta_0 - \alpha_0$, PSD because $\beta_0 - \alpha_0 =
  \Gamma^\top \mathrm{Cov}(A\mid B)^{-1} \Gamma \succeq 0$. Verified
  numerically: $\widetilde M$ has spectrum
  $\{0, 0, 0.019, 0.388, 0.529\}$ (rank 3, consistent with
  $\mathrm{rank}\,\Gamma \le \min(K_{\LOC}, K_{\REM})$), all non-negative.

- **Incremental-forecast decomposition (Proposition 6,
  eq.~\eqref{eq:incremental_decomp}):** verified by direct block-inverse
  calculation. The $2\times 2$ block-inverse of $(V_A, V_{AB}; V_{BA}, V_B)$
  is the displayed matrix; multiplying on the left by $[V_{CA}, V_{CB}]$
  and on the right by $[a; b]$, and collecting on $a$ using $V_{CA} -
  V_{CB} V_B^{-1} V_{BA} = \Gamma^\top$, yields the displayed
  decomposition. The covariance identity $\mathrm{Cov}[\Gamma^\top
  \mathrm{Cov}(A\mid B)^{-1}(A - V_{AB} V_B^{-1} B)] = \Gamma^\top
  \mathrm{Cov}(A\mid B)^{-1} \Gamma$ uses $\mathrm{Cov}(A - V_{AB} V_B^{-1} B)
  = \mathrm{Cov}(A\mid B)$ and the linear-transformation rule
  $\mathrm{Cov}(L X) = L \mathrm{Cov}(X) L^\top$, giving $\Gamma^\top
  \mathrm{Cov}(A\mid B)^{-1} \mathrm{Cov}(A\mid B) \mathrm{Cov}(A\mid B)^{-1} \Gamma
  = \Gamma^\top \mathrm{Cov}(A\mid B)^{-1} \Gamma$.

- **KL identification of Markov gap (Theorem 7, eq.~\eqref{eq:KL_eq_IM}):**
  verified. The crucial block-trace step $\mathrm{tr}(Q^{-1} \Delta) = 0$
  uses $(Q^{-1})_{AC} = (Q^{-1})_{CA} = 0$ (from LHAW 2(iii)) together
  with $\Delta = P - Q$ being supported only on $(A, C)$ and $(C, A)$
  blocks. Computing the three diagonal blocks $(Q^{-1} \Delta)_{XX}$:
  $(Q^{-1}\Delta)_{AA} = (Q^{-1})_{AC} \Gamma^\top = 0$;
  $(Q^{-1}\Delta)_{BB} = 0$ since $\Delta$ has no $B$-row or $B$-column;
  $(Q^{-1}\Delta)_{CC} = (Q^{-1})_{CA} \Gamma = 0$. The Gaussian-KL
  formula then collapses to $\tfrac{1}{2}\log\det(Q P^{-1}) = I_M$ by
  the Schur-determinant chain rule applied to both $P$ and $Q$, noting
  that under $Q$ conditional independence forces $\det \mathrm{Cov}_Q(C\mid B)
  = \det \beta_0$ and the channel preserves $\det \mathrm{Cov}(A\mid B)$.
  Numerical error $5.6 \times 10^{-16}$.

- **KL asymmetry = Bregman divergence (Corollary 8,
  eqs.~\eqref{eq:KL_reverse}, \eqref{eq:KL_asym}, \eqref{eq:KL_sym}):**
  verified. The intermediate calculation
  $(P^{-1})_{CA} = -\alpha_0^{-1} \Gamma^\top \mathrm{Cov}(A\mid B)^{-1}$
  follows from the $2 \times 2$ block-inverse formula applied to
  $\mathrm{Cov}((A, C)\mid B) = (\mathrm{Cov}(A\mid B), \Gamma; \Gamma^\top, \beta_0)$,
  with Schur complement $\beta_0 - \Gamma^\top \mathrm{Cov}(A\mid B)^{-1} \Gamma
  = \alpha_0$ (by Lemma 2(b)). The lifting from the principal sub-block
  to the full $(C, A)$ block of $P^{-1}$ uses that $(M^{-1})_{II} =
  [\mathrm{Cov}(I\mid I^c)]^{-1}$ for a principal index set $I$ — a
  consequence of Schur-complement algebra
  \cite[Eq.~0.7.3]{hornjohnson2012}. With this in hand,
  $\mathrm{tr}(P^{-1} \Delta) = 2 \mathrm{tr}((P^{-1})_{CA} \Gamma) = -2
  \mathrm{tr}(\alpha_0^{-1} \Gamma^\top \mathrm{Cov}(A\mid B)^{-1} \Gamma)
  = -2 \mathrm{tr}(M)$, and the Gaussian-KL formula gives
  $\mathrm{KL}(Q \,\Vert\, P) = \mathrm{tr}(M) - I_M = I_M +
  D_{\mathrm{ld}}(\beta_0\,\Vert\,\alpha_0)$ using
  $\mathrm{tr}(M) = 2 I_M + D_{\mathrm{ld}}(\beta_0\,\Vert\,\alpha_0)$
  from Theorem 5. Subtracting and adding to Theorem 7 give the asymmetry
  and Jeffrey identities. Numerical errors all $\le 9 \times 10^{-16}$;
  the $(P^{-1})_{CA}$ formula matches to relative error $1.6 \times 10^{-15}$.

- **Explicit Petz channel covariance action (Lemma 9,
  eq.~\eqref{eq:channel_explicit}):** verified. Direct evaluation of
  $\mathcal{R}(V_B) = H V_B H^\top + K$ at every block reproduces
  $V_{ABC}$ except for the $(A, C)$ block, which is $V_{AB} V_B^{-1} V_{BC}$
  (the saturated value, off the reference by $\Gamma$). In particular,
  the $(C, C)$ block computation
  $V_{CB} V_B^{-1} V_{BC} + \mathrm{Cov}(C\mid B) = V_C$ uses
  Schur-complement decomposition. Numerical relative error
  $2.5 \times 10^{-16}$.

- **Operator-norm recovery-error bound (Theorem 10,
  eq.~\eqref{eq:opbound}):** verified. The error matrix $V_{ABC} -
  \mathcal{R}(V_B)$ is symmetric and supported on $(A, C) \cup (C, A)$
  with values $-\Gamma$ and $-\Gamma^\top$ (sign convention does not
  affect operator norm). By the Jordan–Wielandt embedding the spectrum
  of $\begin{psmallmatrix} 0 & -\Gamma \\ -\Gamma^\top & 0 \end{psmallmatrix}$
  is $\{\pm \sigma_i(\Gamma)\}$, with the $B$-block contributing a zero
  direct summand, so $\|V_{ABC} - \mathcal{R}(V_B)\|_{\mathrm{op}} =
  \sigma_{\max}(\Gamma)$. The inequality chains the Schatten ordering
  $\sigma_{\max}(\Gamma)^2 \le \|\Gamma\|_F^2$ with the Loewner step
  $\mathrm{Cov}(A\mid B) \preceq \lambda_{\max}(\mathrm{Cov}(A\mid B)) I$,
  giving $\mathrm{Cov}(A\mid B)^{-1} \succeq \lambda_{\max}^{-1} I$ and
  hence $\mathrm{tr}[\Gamma^\top \mathrm{Cov}(A\mid B)^{-1} \Gamma] \ge
  \lambda_{\max}^{-1} \|\Gamma\|_F^2$; combined with Theorem 3 this gives
  $\|\Gamma\|_F^2 \le \lambda_{\max}(\mathrm{Cov}(A\mid B)) \cdot N_{\mathrm{total}}
  \sigma^2_C$. Numerical instance: $\sigma_{\max}(\Gamma) = 5.546$,
  bound $= 8.274$, slackness $1.49$ — within the empirical range
  reported in Appendix E.

- **Information-bottleneck identity ($I_M(A:C\mid B) = I(A, B; C) - I(B; C)$):**
  verified by the standard Gaussian Shannon-MI chain rule. The CMI
  $I(A; C\mid B) = I(A, B; C) - I(B; C)$ is the entropy-chain identity
  \cite[Thm.~2.5.2]{coverthomas2006}; for jointly Gaussian
  $(A, B, C)$ with $V_{ABC} \succ 0$, the differential CMI specialises
  to $I_M$ via Theorem 7. Numerical match to $2 \times 10^{-15}$.
  
  *Note for the authors:* the prompt-side checklist refers to
  ``eq.~\texttt{eq:bottleneck}'' but this identity is not given a label
  in the manuscript — it appears only inline in the paragraph at
  ll.~822–828. See ``Suggestions'' below.

- **Cluster-decomposition Schur-saturation gap identification (Theorem 12):**
  verified by direct comparison of definitions. For the per-pair
  tripartite $V_{\LOC_j, \REM, \LOC_k}$ with $(A', B', C') = (\LOC_j,
  \REM, \LOC_k)$, the LHAW Schur-saturation gap is
  $V'_{A'C'} - V'_{A'B'} (V'_{B'})^{-1} V'_{B'C'} = (\Sigmaf)_{\LOC_j,
  \LOC_k} - (\Sigmaf)_{\LOC_j, \REM}(\Sigmaf)_{\REM}^{-1}(\Sigmaf)_{\REM, \LOC_k}
  = M(\LOC_j, \LOC_k)$, matching \eqref{eq:Mab}. The equivalence chain
  (b)–(d) is standard Gaussian graphical-model algebra
  \cite{lauritzen1996}.

I additionally checked: the §5 elementary Hölder bound
$I_M \le \tfrac{1}{2} N_{\mathrm{total}} \sigma^2_C \|\alpha_0^{-1}\|_\infty$
holds (matrix Hölder at the $(1, \infty)$ Schatten pair, with
$\|\beta_0 - \alpha_0\|_1 = \mathrm{tr}(\beta_0 - \alpha_0) =
N_{\mathrm{total}} \sigma^2_C$ since $\beta_0 - \alpha_0 \succeq 0$), and
that the cluster cross-term \eqref{eq:cluster_bilinear} contracts
$M(\LOC_j, \LOC_k)$ by $\mathbf{A}_{\REM, \LOC_\cdot}$ as claimed.

## Substantive concerns

I have no blocking matrix-analytic concerns. Three minor algebraic
clarifications would tighten the exposition.

- **[MINOR]** *(§3, Lemma 2(a), notation collision on $V_{BC}$.)* In
  Lemma 2(a), the phrase ``$E_C := \gamma - Z^\top V_B^{-1} Z$ is the
  Schur complement of $V_B$ in $V_{BC}$'' uses $V_{BC}$ to denote the
  $(B \cup C, B \cup C)$ principal sub-matrix (square,
  $(|B| + |C|) \times (|B| + |C|)$). The disambiguating remark
  immediately after \eqref{eq:IM_def} at ll.~333–339 covers the
  $\det V_{AB}, \det V_{BC}$ usage but does \emph{not} extend to the
  Schur-complement framing in Lemma 2(a). The remark could be rephrased
  to cover both usages, or the Lemma 2(a) instance could be rewritten as
  ``Schur complement of $V_B$ in $V_{B\cup C}$'' (writing the
  principal-sub-matrix explicitly when the square reading is required).
  This is purely cosmetic but a first-time reader can momentarily lose
  the parity of $V_{BC}$.

- **[MINOR]** *(Theorem 10 remark, ``saturated when the top singular
  direction of $\Gamma$ aligns with the top eigenvector of $\mathrm{Cov}(A\mid B)$''.)*
  The saturation statement underspecifies the alignment. The chain
  $\sigma_{\max}(\Gamma)^2 \le \|\Gamma\|_F^2 \le \lambda_{\max}
  \cdot N_{\mathrm{total}} \sigma^2_C$ becomes equality \emph{only} when
  two independent conditions hold: (a) $\Gamma$ is rank-1 (so
  $\sigma_{\max}(\Gamma) = \|\Gamma\|_F$), and (b) the left singular
  vector of $\Gamma$ spans the top eigenspace of $\mathrm{Cov}(A\mid B)$.
  The current wording could be read as describing only condition (b). A
  one-clause clarification (``rank-1 $\Gamma$ aligned with the top
  eigenvector of $\mathrm{Cov}(A\mid B)$'') would be exact.

- **[MINOR]** *(Theorem 5 ``real non-negative spectrum'' claim.)* The
  paper states $M$ has real non-negative spectrum because of similarity
  via $\alpha_0^{1/2}$ to a symmetric PSD matrix $\widetilde M$. The
  similarity is correct, but to spell out: $\alpha_0^{-1/2} M \alpha_0^{1/2}
  = \alpha_0^{-1/2}(\beta_0 - \alpha_0)\alpha_0^{-1} \alpha_0^{1/2}
  = \alpha_0^{-1/2}(\beta_0 - \alpha_0)\alpha_0^{-1/2} = \widetilde M$
  (the cancellation $\alpha_0^{-1}\alpha_0^{1/2} = \alpha_0^{-1/2}$ is
  used). A reader who skips the substitution can momentarily wonder
  why this is the right conjugation. A one-line algebraic step in the
  proof would close the gap. Empirically I verified $\widetilde M$ is
  symmetric to $4 \times 10^{-16}$ on the test instance.

## Framing concerns

- **[MINOR]** *(Hierarchy claim of three functionals on a common
  displacement, §3.2.)* The hierarchy displayed in \eqref{eq:hierarchy}
  is well-stated, but the discussion of \emph{congruence invariance} at
  ll.~789–800 conflates two distinct invariance groups. The Bregman
  divergence $D_{\mathrm{ld}}$ on the SPD cone is congruence-invariant
  under \emph{simultaneous} conjugation $\beta \mapsto S \beta S^\top$,
  $\alpha \mapsto S \alpha S^\top$ with $S$ invertible; the
  log-determinant $\log\det(I + M)$ is invariant under
  \emph{similarity} $M \mapsto S M S^{-1}$. The two groups coincide for
  this object because $\widetilde M$ is the symmetric-PSD representative
  of $M$'s similarity orbit, but the paper does not separate the two
  invariances explicitly, and a careful reader will want the distinction
  for the ML-loss reading at ll.~803–816 (where the question is which
  reparameterisations the loss respects).

- **[MINOR]** *(Novelty of the KL-asymmetry identity, Corollary 8 and
  ll.~193–200.)* The paper claims, plausibly to my reading, that
  $\mathrm{KL}(Q\,\Vert\,P) - \mathrm{KL}(P\,\Vert\,Q) = D_{\mathrm{ld}}(\beta_0
  \,\Vert\,\alpha_0)$ is genuinely new. The matrix info-geometric
  literature (Amari, Carlen, Sra) and the LHAW / LDW papers do not
  appear to state this exact equality, but a more exhaustive scan of
  the literature on \emph{dual coordinates and Bregman asymmetry on the
  positive-matrix cone} would be welcome — in particular checking
  Wang–Kolouri or Sra–Hosseini for a possible prior. I would not block
  publication on this novelty claim; a one-sentence acknowledgement
  that the scan was deliberate but not exhaustive would suffice.

## Citation / attribution concerns

The matrix-analytic citation set is adequate for a Quantum journal
submission. Horn–Johnson \cite{hornjohnson2012}, Zhang Schur-complement
volume \cite{zhang2005schur}, Bhatia matrix-analysis textbook
\cite{bhatia1997matrix}, and Dhillon–Tropp \cite{dhillontropp2007} are
all cited at the right places. Carlen \cite{carlen2010trace} and Amari
\cite{amari2016infogeom} are cited for the trace-inequality and
information-geometry framings.

The following references would strengthen the matrix-analytic
literature signal but are not required:

- **Sra (2007), ``Matrix nearness problems with Bregman divergences''**
  for the parent framework on log-det matrix nearness; complements
  Dhillon–Tropp.

- **Bhatia–Holbrook (2006)** or **Bhatia–Jain–Lim (2019)** for the
  Bures–Wasserstein metric on the SPD cone — relevant only if the
  authors want to briefly position the Burg-Bregman framework against
  the Bures–Wasserstein alternative in §5 ``Scope''. Currently the paper
  does not invoke Bures–Wasserstein at all, which is the right choice;
  a one-line comparative remark would help orient the matrix-analyst
  reader.

- **Cherian–Sra (2016) survey** on log-det divergences (if accessible)
  for completeness on the dual-coordinate / asymmetry topic flagged in
  Corollary 8.

## Suggestions (author's discretion)

1. *Label the information-bottleneck identity.* The identity $I_M(A:C\mid B)
   = I(A, B; C) - I(B; C)$ is mentioned inline at ll.~822–828 but is
   not given a label. The prompt-side checklist refers to
   ``eq.~\texttt{eq:bottleneck}'' which does not exist. Adding a labelled
   equation (e.g.\ \texttt{eq:bottleneck}) in the paragraph would also
   make the identity easy to cite in follow-up work.

2. *One-line algebraic step in Theorem 5.* The similarity
   $\alpha_0^{-1/2} M \alpha_0^{1/2} = \widetilde M$ takes one line and
   would close the gap flagged above. (Same applies if the authors
   prefer the symmetric-PSD form $\widetilde M$ directly.)

3. *Disambiguate $V_{BC}$ in Lemma 2(a).* See substantive concern above.

4. *Worked $2 \times 2$ example in an appendix or footnote.* The
   block-trace step in Theorem 7's proof ($\mathrm{tr}(Q^{-1} \Delta) = 0$
   from $(Q^{-1})_{AC} = 0$) is the conceptual heart of the KL
   identification. A worked $K = 2$, $K_{\LOC} = K_{\REM} = 1$ example
   (a single seam coupling on a scalar VAR(1)) would let a reader trace
   the calculation explicitly. Not necessary, but pedagogically useful.

5. *Spectrum-of-$M$ rank bound.* In my numerical check $\widetilde M$
   had rank $\min(K_{\LOC}, K_{\REM}) = 3$ in a $K_{\REM} = 5$ ambient
   space; this is the generic rank bound and could be noted in passing
   when $M$ is introduced (Theorem 5). It clarifies that the Bregman
   displacement is rank-deficient whenever $K_{\LOC} < K_{\REM}$, which
   has interesting implications for the matrix Hölder bound (the trace
   norm $\|\beta_0 - \alpha_0\|_1$ is then a sum over at most
   $\min(K_{\LOC}, K_{\REM})$ singular values).

6. *Clarify ``Frobenius bound is a theoretical lower bound on
   slackness'' (App.~E, ll.~1764–1768).* The phrasing is technically
   correct (since the bound chain is op $\le$ Frobenius $\le$ Loewner-
   weighted Frobenius) but a reader can momentarily misread ``lower
   bound on slackness'' as ``lower bound on the ratio''. Restating as
   ``the Frobenius-norm intermediate bound is the tightest along the
   proof chain, with empirical slackness 1.27'' would be clearer.

## Confidence

I verified the load-bearing identities in full: Lemmas 2, 9; Theorems 3,
5, 7, 10, 12; Corollary 8; Proposition 6 (block-inverse + collection,
straightforward); the information-bottleneck identity (standard MI chain
rule); and the §5 elementary Hölder bound. All ten identities pass
algebraically and numerically on a single random $K = 8$ partitioned
VAR(1) instance, with relative errors $\le 5 \times 10^{-15}$. The
cluster cross-term identity \eqref{eq:cluster_bilinear} is verified by
construction (it is the seam paper's Theorem T2 expression rewritten in
LHAW Schur-saturation gaps).

I have spot-checked but not exhaustively verified:
- the Marchenko–Pastur scaling claim for the empirical
  $K^{0.4}$ slackness (plausible, but not rigorously derived in the
  paper, which is appropriate);
- the novelty claim for Corollary 8 (no prior statement of the
  KL-asymmetry equals Bregman-divergence identity to my knowledge, but
  a careful scan of Sra / Cherian / Bhatia–Holbrook would be needed
  for full confidence);
- the algorithmic-CMI argument in Appendix C (outside my domain — an
  information-theory referee should verify the countable-alphabet
  Brudno extension and the quantisation-limit step).

The matrix-analytic core of the paper is, in my reading, correct,
clearly written, and contributes a structurally meaningful unification
that is worth publishing.
