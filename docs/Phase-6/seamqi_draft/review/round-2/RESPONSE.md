# Round 2 response to reviewers

**Manuscript version under review:** SHA `025fa87` (HEAD on `main` at
round-2 intake; 14 pages on intake, 17 pages after round-2 edits, clean
four-pass compile).
**Response drafted:** 2026-05-17.
**Response author:** Claude response agent (Opus 4.7, 1M context).

## Cross-referee summary

All three referees recommend revision after a second cold read: R1
(quantum information) and R2 (statistics / econometrics) both move to
**minor revision**; R3 (matrix analysis / convex) holds at **major
revision** on the strength of a single concrete substantive issue in the
VAR(1) specialisation of the explicit recovery channel (Lemma~9 /
`eq:channel_VAR1`), with every other R3 finding classified MINOR. The
three referees agree that the round-1 fixes resolved the load-bearing
structural concerns; the remaining items are positioning, proof-clarity,
notation, and one genuine substantive bug in Lemma~9.

There is no inter-referee disagreement on any substantive point in this
round. R3's BLOCKING-equivalent MAJOR on Lemma~9 (`eq:channel_VAR1`
puts $(\Sigma_\varepsilon)_\REM$ in the $C$-block of $K_{\rm VAR(1)}$
where it should be $\Cov(C\mid B)$) is verified by hand by R3 against
the abstract channel of `eq:channel_explicit`, and the fix is mechanical
once located: replace one expression in the equation, rewrite the
adjacent proof sentence that conflated "reproduces conditional law"
with the correct "reproduces conditional marginals + imposes
conditional independence", and add an explicit one-line $(C,C)$-block
verification. We adopt R3's fix verbatim.

The other notable cross-cutting items are: (i) R1.MAJOR + R3.MINOR +
R1.MINOR (lit comparisons / Bregman terminology / information geometry)
— addressed by a single new "Relative novelty" paragraph in §1 plus
local terminology anchors; (ii) R2.MAJOR + R1.MINOR (population vs.
sample, plus the BIC asymptotic) — addressed by a single qualifying
paragraph appended to the §3.2 HARP empirical paragraph; (iii) R3.MINOR
+ R2.MINOR (notation: $V_{AB}$ ambiguity and the $A$ overloading) —
addressed by typographic conventions (boldface $\mathbf{A}$ for the
autoregressive matrix, a new side-by-side block-correspondence
table~`tab:block_correspondence`, and an explicit determinant-notation
note after `eq:IM_def`).

We accept every finding above SUGGESTION and adopt every R3 SUGGESTION
that has a non-cosmetic effect; we decline two R3 numerical-presentation
suggestions and one R1 algorithmic-CMI removal suggestion with written
justification at the end of this document.

---

## Response to Referee R1 (quantum information)

**R1's overall recommendation:** minor revision.

**R1's main concerns (in R1's order):**
- MAJOR — §1 / §3.1 — Explicit literature comparisons for Theorems 5, 7, Corollary 8.
- MINOR — p. 7 — $(P^{-1})_{CA}$ derivation in proof of Corollary 8 needs two extra lines.
- MINOR — §3.3 — Normalisation convention in the operator-norm bound: write $\Ntot = K_\REM$ explicitly in the numerical paragraph.
- MINOR — p. 10, Theorem 10 proof — Operator-norm computation needs a Jordan–Wielandt line.
- MINOR — §3.5 — HARP-panel empirical: note BIC threshold is asymptotic; finite-$N$ agreement heuristic.
- MINOR (framing) — §1, Remark 4 — "Three names in three disconnected literatures" is overstated.
- MINOR (suggestion) — §3.5 — Consider removing the algorithmic-CMI remark (author's call).
- NEUTRAL — §5 — Bosonic-strengthening scope note: one sentence on conditions for Heisenberg positivity.
- MINOR (citation) — Recoverability literature: Junge–Renner–Sutter–Tomamichel–Wilde 2018; Carlen 2010.
- MINOR (citation) — Information geometry: Amari precursor, or explicit absence note.
- NEUTRAL — LHAW Theorem 2 attribution: no action needed.
- Suggestions — Figure 0 schematic; T2 non-cancellation conditions; $B \to C$ block emphasis; Cover–Thomas direct cite for IB chain rule.

We thank R1 for the careful re-read and adopt every accept-classifiable item below.

### Point-by-point

**R1.1 [MAJOR] — Explicit literature comparisons for Theorems 5, 7, Corollary 8.**

> "*Theorem 5* (Bregman / log-det duality): the SPD-cone identity $\tr[M] = \log\det(I+M) + D_{ld}(\beta\|\alpha)$ is standard log-det Bregman geometry; the genuinely new content is the identification of $\sigma^2_C$ with $(1/N_\text{total}) \tr[\beta_0 − \alpha_0]$. A one-paragraph note stating this would correctly partition credit between Dhillon–Tropp's framework and the present paper's identification.
>
> *Theorem 7* (KL identification): […] I would expect equality $\mathrm{KL}(P\|R(V_B)) = I_M$ to be at most a corollary of [LDW 2018] Eq. (3.5) or similar […]. A two-sentence comparison […] would orient the reader.
>
> *Corollary 8* (KL asymmetry = Bregman divergence): I do not recall seeing this explicit statement elsewhere. If the author confirms it is new, a sentence to that effect would help."

**Classification:** framing (positioning, not correctness).

**Response.** Accepted. We added a new "Relative novelty" paragraph at
the end of §1 that explicitly partitions credit on each of the three
results in the way R1 suggests: (T5) places the trace/log-det Bregman
geometry in `dhillontropp2007` and identifies the σ²_C interpretation as
the new content; (T7) places the KL identification in the
classical-Gaussian / positive-matrix analogue of the universal-recovery
program of `fawzirenner2015, sbt2016, wilde2015, junge2018universal` and
notes that equality holds because the Petz channel of
`lami2017gaussianpetz` is the saturating channel by construction; (Cor 8)
states that the KL asymmetry identity appears to be the genuinely new
identity in this list, with a literature check across the LHAW / LDW
papers and the matrix information-geometric tradition
(`amari2016infogeom`, `carlen2010trace`). This is the response agent's
honest reading after a literature pass; the author may override the
"genuinely new" attribution if they find a prior statement.

**Proposed edit.** §1 new "Relative novelty" paragraph (applied
in-place; ~25 lines of LaTeX). New bib entries `junge2018universal`,
`carlen2010trace`, `amari2016infogeom` cited there.

---

**R1.2 [MINOR] — $(P^{-1})_{CA}$ derivation in Corollary 8 proof.**

> "The proof relies on $(P^{-1})_{CA} = -\alpha_0^{-1}\,\Gamma^\top\,\Cov(A\mid B)^{-1}$ […] A reader unfamiliar with iterated Schur complements may struggle to fill in the lift. Two extra lines would help."

**Classification:** clarity.

**Response.** Accepted. The Corollary~8 proof now first writes the
principal-$(A\cup C)$ block of $P^{-1}$ as the inverse of the
$(A\cup C\mid B)$-conditional covariance \eqref{eq:2x2} (one Schur step),
then applies the $2\times 2$ block-inverse formula
\cite[Eq.~0.7.3]{hornjohnson2012} with Schur complement
$\alpha_0 = \Cov(C\mid B) - \Gamma^\top \Cov(A\mid B)^{-1}\Gamma$ to
obtain the lower-left $(C, A)$ block (second Schur step), and lifts to
$P^{-1}$ because $(A\cup C)$ is a principal sub-block. The derivation
chain is now explicit in two intermediate steps.

**Proposed edit.** §3.2 Corollary~8 proof, opening sub-paragraph. Cites
`hornjohnson2012` (new bib entry).

---

**R1.3 [MINOR] — Normalisation convention in operator-norm bound; numerical paragraph.**

> "I would write the bound once explicitly as $\sqrt{\lambda_{\max}(\Cov(A\mid B)) \cdot K_\REM \cdot \sigma^2_C}$ in the numerical assessment paragraph, with the symbolic $\Ntot$ preserved in the theorem statement."

**Classification:** clarity.

**Response.** Accepted. The "Numerical assessment" paragraph now opens
with: "The bound \eqref{eq:opbound} is evaluated with $\Ntot = K_\REM$
per the convention of \S\ref{sec:setup}." The symbolic $\Ntot$ is
retained in the theorem statement.

**Proposed edit.** §3.3 numerical assessment paragraph opening.

---

**R1.4 [MINOR] — Operator-norm computation, Theorem 10: Jordan–Wielandt.**

> "The matrix $V_{ABC} - \mathcal{R}(V_B)$ is symmetric, not merely block-off-diagonal, so this is a top-eigenvalue-magnitude statement. The eigenvalues come in pairs $\pm\sigma_i(\Gamma)$ (the Jordan–Wielandt form of $\Gamma$, with the $B$-block contributing zeros). Half a line acknowledging the Jordan–Wielandt structure would tighten the proof."

**Classification:** clarity.

**Response.** Accepted. The Theorem~10 proof now invokes the
Jordan–Wielandt form explicitly: the eigenvalues of
$\begin{psmallmatrix}0 & \Gamma\\ \Gamma^\top & 0\end{psmallmatrix}$
appear in $\pm$-pairs $\pm\sigma_i(\Gamma)$, with the $B$-block
contributing zero eigenvalues, so the operator norm of the full
$V_{ABC} - \mathcal{R}(V_B)$ equals the top eigenvalue magnitude
$\sigma_{\max}(\Gamma)$. Cite \cite[Thm.~7.3.7]{hornjohnson2012}.

**Proposed edit.** §3.3 Theorem~10 proof, first paragraph.

---

**R1.5 [MINOR] — HARP-panel empirical: BIC asymptotic note.**

> "The small sample ($N = 61$ paired observations, 30 random partitions at $(K_\LOC, K_\REM) = (10, 20)$) means the BIC inequality is being evaluated at modest $N$. One sentence to the effect that the BIC threshold is asymptotic and that the finite-$N$ agreement is heuristic would be appropriate."

**Classification:** clarity / framing.

**Response.** Accepted. The HARP-panel paragraph now closes with: "This
empirical evaluation is a direct plug-in heuristic […] The BIC threshold
is asymptotic in $N$; the agreement at $N = 61$ paired observations is
heuristic rather than guaranteed by an asymptotic argument at this
sample size, and finite-sample bias corrections […] are not pursued
here." Same fix simultaneously addresses R2's MAJOR on
population-vs-sample (see R2.1).

**Proposed edit.** §3.2/§3.5 HARP empirical paragraph closing.

---

**R1.6 [MINOR framing] — "Three names in three disconnected literatures".**

> "The matrix $V_{CB} V_B^{-1}$ has been understood as a regression coefficient since at least Cramér in the 1930s, and information geometry (Amari, Csiszár) has long known the Bregman / Pythagorean structure linking conditional expectations to exponential-family projections. The 'disconnect' being repaired is between LHAW Petz recovery (post-2015) and econometric forecast decomposition (post-Hamilton 1994), rather than between the three literatures globally."

**Classification:** framing.

**Response.** Accepted. The abstract's "three names in three
disconnected literatures" is softened to "three names in three
traditions previously unconnected by this identification". §1's quoted
statement is similarly qualified: "three names that have not previously
been collected behind a single Schur-complement identification at the
level of the Petz-recovery channel". Remark~4 (`rem:three_names`) now
acknowledges that the information-geometric structure linking (i) and
(ii) via Bregman / Pythagorean exponential-family projections is itself
classical (citing `amari2016infogeom`), and locates the new content
specifically in the identification (ii)↔(iii) under the LHAW
Petz-recovery reading.

**Proposed edit.** Abstract; §1 first quoted statement; Remark~4.

---

**R1.7 [MINOR / suggestion] — §3.5 algorithmic CMI remark.**

> "I would, however, suggest the author *consider* removing this paragraph entirely from the Quantum-journal submission […]. This is the author's call."

**Classification:** framing (author's discretion).

**Response.** Declined for round 2; logged for author override. The
algorithmic-CMI remark is hedged appropriately ("heuristic; not proved
here"; "outside the scope of the present paper") and the author has
elsewhere signalled that the MDL/AIT/coding-cost framing is part of the
paper's intended cross-disciplinary reading. We respect R1's
acknowledgment that the existing hedge is sufficient and that removal
is the author's call. If the author chooses to remove it in a future
round, it is a one-paragraph deletion.

**Proposed edit.** None this round; flagged as an author decision.

---

**R1.8 [NEUTRAL] — Bosonic-strengthening scope note (§5).**

> "I would suggest one additional sentence: what conditions on $(A, \Sigma_\varepsilon)$ would guarantee Heisenberg positivity for the two-time covariance $V_\text{cov} + (i/2)\Omega \succeq 0$?"

**Classification:** framing.

**Response.** Accepted. §5's "Bosonic strengthening" paragraph now
includes: "No simple class of $(\mathbf{A}, \Sigmaeps)$ guarantees this
constraint at the chosen scale: low-variance instances […] and
near-degenerate high-$\rho$ instances tend to pass; generic stable
VAR(1) at moderate variance fails. The constraint is not invariant
under uniform rescaling $\Vcov \to s\,\Vcov$, which trivially achieves
positivity for $s \gg 1$, so the $\sim 30\%$ pass rate is a property of
the chosen scale family rather than an intrinsic obstruction."

**Proposed edit.** §5 "Bosonic strengthening" paragraph.

---

**R1.9 [MINOR citation] — Recoverability literature: JRSTW 2018, Carlen 2010.**

> "Junge, Renner, Sutter, Tomamichel, Wilde, 'Universal recovery maps and approximate sufficiency of quantum relative entropy', Annales Henri Poincaré 19 (2018) 2955–2978. […]
> Carlen, 'Trace inequalities and quantum entropy: an introductory course' (Contemporary Mathematics 529, 2010, AMS). Useful for the classical-Gaussian / positive-matrix specialisations of recoverability bounds, and for log-det inequalities."

**Classification:** citation.

**Response.** Accepted. New bib entries `junge2018universal` and
`carlen2010trace` added. Cited in the relative-novelty paragraph (§1)
and in §5's sharper-bounds discussion.

**Proposed edit.** `references.bib`; §1 relative-novelty paragraph; §5
sharper-bounds paragraph.

---

**R1.10 [MINOR citation] — Information geometry: Amari precursor or absence note.**

> "If the identity (12) — in its general SPD-displacement form, separated from the σ²_C interpretation — is in the information-geometric literature, cite it. If not, a one-line remark stating 'we are unaware of a prior statement of (12) in the information-geometric literature' would suffice."

**Classification:** citation.

**Response.** Accepted. New bib entry `amari2016infogeom` added.
Remark~4 (`rem:three_names`) now cites Amari for the Bregman /
Pythagorean exponential-family structure; the relative-novelty
paragraph in §1 states "to our knowledge no prior statement of
$\mathrm{KL}(\mathcal{R}(V_B)\,\|\,V_{ABC}) - \mathrm{KL}(V_{ABC}\,\|\,\mathcal{R}(V_B)) = \Dld(\beta_0 \,\|\, \alpha_0)$
appears in the LHAW / LDW literature or in the matrix
information-geometric tradition [\cite{amari2016infogeom,
carlen2010trace}]."

**Proposed edit.** `references.bib`; §1 relative-novelty paragraph;
Remark~4.

---

**R1 SUGGESTIONS (author's discretion).**

**Suggestion 1 — Figure 0 schematic for $(A, B, C)$ labels.** Adopted in
the form R3 also requested: we added a side-by-side block-correspondence
table (`tab:block_correspondence`) in §2 immediately after the $(A, B, C)$
labels paragraph. The table lists each LHAW block / object with its
VAR(1) interpretation and block-matrix expression, and explicitly marks
the typographic distinction between italic $A$ (block label) and
boldface $\mathbf{A}$ (autoregressive coefficient). A figure was not
added because the table conveys the same orientation more compactly.

**Suggestion 2 — T2 non-cancellation conditions for Theorem 12.**
Adopted. Theorem~12's converse-direction caveat now reads: "the
non-cancellation conditions implicit there --- essentially, that the
contractions $\mathbf{A}_{\REM, \LOC_j}\,M(\LOC_j, \LOC_k)\,
\mathbf{A}_{\REM, \LOC_k}^\top$ of \eqref{eq:sigCcross} are individually
non-negative on a basis adapted to the cluster sub-partition --- […]
The non-cancellation condition is satisfied whenever the past-LOC
clusters are pairwise orthogonal under the relevant
$\mathbf{A}_{\REM, \cdot}$ contraction."

**Suggestion 3 — $B \to C$ block of $H_{\rm VAR(1)}$ deserves emphasis.**
Adopted. Lemma~9's post-equation prose now reads: "The $B \to C$ block
of $H_{\rm VAR(1)}$ is the \emph{restricted-observer one-step forecast
operator} $V_{CB}V_B^{-1} = (\mathbf{A}\Sigmaf)_\REM(\Sigmaf)_\REM^{-1}$
(Remark~\ref{rem:three_names}); this identification is what materially
anchors the 'three names' bridge, because it makes the channel's mean /
gain operator the empirically-computable BLP regression matrix on the
restricted information set."

**Suggestion 4 — IB chain rule, simpler cite.** Adopted. §3.5 IB
paragraph now reads: "the identity is the standard chain rule for
mutual information \cite[Thm.~2.5.2]{coverthomas2006}; in the Gaussian
case it is equivalently a one-line Schur-determinant calculation."

---

## Response to Referee R2 (statistics / econometrics)

**R2's overall recommendation:** minor revision.

**R2's main concerns:**
- MAJOR — §3.2 / §5 — Population vs. sample boundary and empirical substitution.
- MINOR — §3.3 / Theorem 10 — Operational utility for classical forecasting.
- MINOR — §2 — Notation overloading $A$.
- Citation suggestion — structural VAR testing alongside MDL/BIC.
- Suggestion — reference incremental-forecast decomposition earlier.

We thank R2 for confirming the round-1 statistics-side fixes are clean and for the targeted feedback on what remains.

### Point-by-point

**R2.1 [MAJOR] — Population vs. sample boundary and empirical substitution.**

> "The 'Empirical check on the HARP panel' paragraph freely substitutes sample estimators $\widehat{I_M}$ and $\widehat{\sigma^2_C}$ into these population identities. […] applying population bounds to sample data invites finite-sample drift. Section 5 rightly notes that finite-sample propagation is open, but Section 3.2 needs to explicitly temper the empirical findings by acknowledging that this is a direct plug-in substitution lacking finite-sample bias corrections for the trace functionals.
>
> *Resolution:* Add a sentence in §3.2 clarifying that the HARP evaluation acts as a direct plug-in heuristic and formally reference the limitation regarding empirical covariance noise discussed in §5."

**Classification:** framing.

**Response.** Accepted, in R2's preferred form. The HARP empirical
paragraph closes with: "This empirical evaluation is a direct plug-in
heuristic: the bridge identity \eqref{eq:bridge} and the threshold
\eqref{eq:mdl_threshold} are population statements on the stationary
covariance, while the HARP application substitutes the sample covariance
$\widehat\Sigmaf$ in their place. The BIC threshold is asymptotic in
$N$; the agreement at $N = 61$ paired observations is heuristic rather
than guaranteed by an asymptotic argument at this sample size, and
finite-sample bias corrections for the trace functional $\sigma^2_C$ and
for the $\chi^2_{n_A n_C}$ deviance under \eqref{eq:mdl_threshold} are
not pursued here. We log this limitation under 'Finite-sample
propagation' in \S\ref{sec:scope}." This same edit simultaneously
discharges R1.5 (BIC asymptotic note).

**Proposed edit.** §3.2/§3.5 HARP empirical paragraph closing.

---

**R2.2 [MINOR] — Theorem 10 operational utility for classical forecasting.**

> "While structurally sound, bounding the operator norm of a $(A, C)$ block discrepancy ($\|\Gamma\|_{\text{op}}$) is not a standard optimization target in classical time series, where mean-squared forecast error reigns.
>
> *Resolution:* Provide brief commentary connecting why bounding this specific operator norm matters for downstream statistical inference or estimation tasks."

**Classification:** framing.

**Response.** Accepted. A new commentary paragraph follows Theorem~10:
"For a statistical reader, the operator-norm reading of
\eqref{eq:opbound} is a \emph{uniform} control:
$\|V_{ABC} - \mathcal{R}(V_B)\|_{\rm op}$ bounds
$|x^\top (V_{ABC} - \mathcal{R}(V_B)) y|$ over all unit $(x, y)$ pairs,
which in turn bounds the recovery error of any linear functional
(one-step forecast, hedge ratio, exposure measurement, beta) constructed
from the recovered tripartite covariance --- not only the mean-squared
forecast error. The mean-squared forecast error of the restricted
observer is itself bounded by $\Ntot\,\sigma^2_C$, the trace-normalised
version of the same quantity, by
Proposition~\ref{prop:incremental}: bounding the operator norm in
addition controls all linear-functional discrepancies at the same order
of $\sqrt{\sigma^2_C}$ up to the conditioning constant."

**Proposed edit.** §3.3 post-Theorem-10 commentary.

---

**R2.3 [MINOR] — Notation overloading.**

> "While largely true, [the $A$ overloading] introduces friction during matrix derivations, particularly in equations like (13) and (14) where block matrices like $V_{AB}$ mix with conditioning vectors.
>
> *Resolution:* Adopt a standard typographic distinction, such as boldface $\mathbf{A}$ for the autoregressive matrix, to eliminate parsing friction."

**Classification:** clarity.

**Response.** Accepted in R2's exact proposed form. We adopted boldface
$\mathbf{A}$ for the autoregressive coefficient matrix throughout, with
italic $A$ retained as the LHAW block label. Specifically:
- VAR(1) recursion $f_t = \mathbf{A} f_{t-1} + \varepsilon_t$ now uses $\mathbf{A}$;
- Lyapunov $\Sigmaf = \mathbf{A}\Sigmaf\mathbf{A}^\top + \Sigmaeps$;
- $V_{BC} = (\Sigmaf\,\mathbf{A}^\top)_\REM$, $V_{AC} = (\Sigmaf\,\mathbf{A}^\top)_{\LOC, \REM}$;
- $V_{CB} V_B^{-1} = (\mathbf{A}\Sigmaf)_\REM (\Sigmaf)_\REM^{-1}$ in Remark~\ref{rem:three_names};
- $\rho(\mathbf{A})$ in the numerical-assessment paragraph and figure caption;
- "$\mathbf{A}$-matrix structure (dense, symmetric, sparse)" in the ablations report;
- Lemma~13 (Appendix~A) uses $\mathbf{A}$;
- Theorem~12 / `eq:sigCcross` uses $\mathbf{A}_{\REM, \LOC_j}$, $\mathbf{A}_{\REM, \LOC_k}^\top$;
- §5 "Bosonic strengthening" paragraph uses $(\mathbf{A}, \Sigmaeps)$.

The §2 setup paragraph now explicitly states the typographic convention
("the block label $A$ (italic) is typographically distinct from the
autoregressive coefficient $\mathbf{A}$ (boldface)") and points to the
new block-correspondence table~\ref{tab:block_correspondence}.

**Proposed edit.** §2 setup paragraph; throughout the paper; new
Table~\ref{tab:block_correspondence}.

---

**R2.4 [Suggestion citation] — Structural VAR testing for MDL/BIC.**

> "Consider referencing standard literature on structural VAR testing alongside the MDL/BIC derivation to ground the nested likelihood-ratio analogy firmly in econometrics."

**Classification:** citation.

**Response.** Accepted. The §3.5 MDL/BIC equivalent-form sentence now
cites Lütkepohl Ch.~5 for the deviance / likelihood-ratio
chi-squared structural-VAR testing reading:
"the standard BIC criterion for the deviance statistic of a
$\chi^2_{n_A n_C}$ likelihood-ratio test
\cite[Ch.~5]{lutkepohl2005}, here applied to a nested-Gaussian
structural test in a partitioned VAR(1)".

**Proposed edit.** §3.5 MDL paragraph (existing `lutkepohl2005`
citation extended).

---

**R2.5 [Suggestion] — Reference incremental-forecast decomposition earlier.**

> "The incremental-forecast decomposition (Proposition 6) is the strongest conceptual anchor for an econometrics audience. Consider referencing this regression-theory decomposition earlier in the introduction to ground the matrix identities before advancing to the quantum-information specific definitions of Petz recovery channels."

**Classification:** framing / discretionary.

**Response.** Partially accepted. The abstract already includes the
incremental-forecast reading: "equivalently, $\sigC$ is the per-actor
variance of the joint observer's incremental forecast over the
restricted observer (Proposition~\ref{prop:incremental})". We considered
re-ordering the in-body presentation so that Proposition~6 (incremental
decomposition) precedes the Bregman / KL identities, but the current
ordering — Lemma~2 (Schur-of-Schur), Theorem~3 (bridge), Theorem~5
(Bregman), then §3.1.1 with Prop~6 + KL identities — keeps the proof
chain readable: Theorem~5 needs $\alpha_0$, $\beta_0$, $M$, which are
introduced cleanly via Lemma~2. We respect R2's suggestion by
strengthening the abstract pointer to Prop~6 (already present) and by
mentioning the incremental-forecast reading in the "Relative novelty"
paragraph. A full re-ordering is deferred to a future round if R2
insists.

**Proposed edit.** None additional this round.

---

## Response to Referee R3 (matrix / convex)

**R3's overall recommendation:** major revision (single MAJOR concern; every other finding MINOR).

**R3's main concerns:**
- MAJOR — Lemma 9 / `eq:channel_VAR1` / page 9 — $K$-block of $K_{\rm VAR(1)}$ is wrong: replaces $\Cov(C\mid B)$ with $(\Sigma_\varepsilon)_\REM$.
- MAJOR — Lemma 9 proof / page 9 — "reproduces conditional law $\mathcal{L}(A, C|B)$" wording is wrong.
- MINOR — Lemma 2 statement / page 4 — $V_{AB}$ notation ambiguity (cross block vs principal sub-block).
- MINOR — `eq:IM_def` / page 3 — same notation collision in the log-det CMI formula.
- MINOR — §3.3 numerical assessment — reproduction code / data not in upload.
- MINOR (framing) — abstract / introduction and Lemma 9 — distinguish Petz channel as Markovising approximation from exact recovery.
- MINOR (framing) — Theorem 5 — anchor "Bregman displacement" terminology.
- MINOR (framing) — §5 Hölder bound / page 12 — spell out the $\log(1+\lambda) \le \lambda$ step.
- Citation — Horn–Johnson or Bhatia as general matrix-analysis reference near block-inverse / Schur complement identities.
- Suggestions — block correspondence table; explicit $(C,C)$ verification in Lemma 9.

We thank R3 for verifying every algebraic identity by hand and for locating the precise Lemma~9 bug. The MAJOR issue is unambiguous and the fix is mechanical.

### Point-by-point

**R3.1 [MAJOR] — Lemma 9 / `eq:channel_VAR1`: $C$-block.**

> "[The VAR(1) specialisation] replaces the $C$-noise block $\Cov(C\mid B)$ by $(\Sigma_\varepsilon)_\REM = \Cov(C\mid A, B)$. This loses the marginal-preserving $(C, C)$ property unless $\Gamma = 0$. Replace the final block in `eq:channel_VAR1` by $\Cov(C\mid B)$, and then say separately that $\Cov(C\mid A, B) = (\Sigma_\varepsilon)_\REM$ enters $\alpha_0$, not the Petz channel noise block."

**Classification:** substantive (genuine bug — the equation as written was incorrect).

**Response.** Accepted in R3's exact proposed form, with full
discussion. The $C$-block of $K_{\rm VAR(1)}$ in \eqref{eq:channel_VAR1}
now reads $\Cov(C\mid B)$, matching the abstract channel of
\eqref{eq:channel_explicit}. The post-equation prose now explicitly
distinguishes the two:
> "the $C$-block of $K_{\rm VAR(1)}$ is the \emph{restricted}
> conditional covariance $\Cov(C\mid B)$, which by the Lyapunov identity
> decomposes as $\Cov(C\mid B) = (\Sigmaeps)_\REM + \DV$
> (Lemma~\ref{lem:joint_cond_lyapunov} for the innovation summand and
> Theorem~\ref{thm:bridge} for $\DV$). The full-past residual
> $\alpha_0 = (\Sigmaeps)_\REM = \Cov(C\mid A, B)$ enters the Bregman /
> KL identities (Theorems~\ref{thm:bregman} and~\ref{thm:KL},
> Corollary~\ref{cor:KL_asym}) as $\alpha_0$, but \emph{not} as the Petz
> channel noise block: that role belongs to the larger
> $\beta_0 = \Cov(C\mid B)$. The two coincide iff $\DV = 0$, i.e.\ iff
> $\Gamma = 0$ (saturation)."

This is the direct fix; nothing downstream changes (Theorem 10
operator-norm bound was already proved using the abstract channel, not
the VAR(1) specialisation).

**Proposed edit.** §3.3 Lemma~9 / `eq:channel_VAR1`, both the equation
and the surrounding prose.

---

**R3.2 [MAJOR] — Lemma 9 proof: "reproduces the conditional law".**

> "Off saturation, the true conditional covariance of $(A, C)|B$ has off-diagonal block $\Gamma$, so the full conditional law is not reproduced. What is reproduced are the conditional marginals $\mathcal{L}(A|B)$ and $\mathcal{L}(C|B)$, with the joint conditional replaced by the product/Markov conditional. Rewrite this sentence; otherwise it contradicts the very definition of the recovery error."

**Classification:** substantive (proof wording, but correctness-critical).

**Response.** Accepted in R3's exact proposed form. The Lemma~9 proof's
opening sentence now reads:
> "By construction the Gaussian Petz channel reproduces the
> \emph{conditional marginals} $\mathcal{L}(A\mid B)$ and
> $\mathcal{L}(C\mid B)$ at the reference and \emph{imposes conditional
> independence} $A\perp C\mid B$ on the joint
> $\mathcal{L}(A, C\mid B)$: […] Off saturation, the true conditional
> covariance of $(A, C)\mid B$ has off-diagonal block $\Gamma$
> (Lemma~\ref{lem:bridge}(b)), so the channel does \emph{not} reproduce
> the full conditional law unless $\Gamma = 0$; what it preserves are
> the two conditional marginals and the $B$-block, with all $(A, C)$
> cross discrepancy collected in $\Gamma$."

**Proposed edit.** §3.3 Lemma~9 proof, opening paragraph.

---

**R3.3 [MINOR] — Lemma 2 statement: $V_{AB}$ ambiguity.**

> "'Positivity of the principal sub-blocks $V_B, V_{AB}, V_{BC}, V_{ABC}$' is ambiguous because elsewhere $V_{AB}$ and $V_{BC}$ denote both cross-covariance blocks and joint principal blocks depending on context. Cross blocks are not positive definite objects. Use a distinct notation such as $V_{A\cup B, A\cup B}$ or $V_{AB}^{\rm joint}$ for principal submatrices, and reserve $V_{AB}$ for the rectangular cross block only if that convention is intended."

**Classification:** clarity.

**Response.** Accepted. Lemma~2 (formerly Lemma~4 of round-1, now
relabelled Lemma~`lem:bridge` after the round-1 restructure) now reads:
> "positivity of the principal sub-blocks $V_A$, $V_B$, $V_C$ and of
> the principal two-party sub-matrices $V_{A\cup B}$, $V_{B\cup C}$,
> $V_{A\cup C}$ follows from $V_{ABC} \succ 0$. The rectangular cross
> blocks $V_{AB}, V_{BC}, V_{AC}$ (and their transposes
> $V_{YX} = V_{XY}^\top$) of \eqref{eq:VABC_block} are not in general
> positive matrices."

**Proposed edit.** §3 Lemma~`lem:bridge` opening sentence.

---

**R3.4 [MINOR] — `eq:IM_def`: same notation collision in determinants.**

> "A matrix analyst will parse $V_{AB}$ as the cross block already defined later as $X$, which is not square in general. State explicitly that these determinants are of the two-party principal covariance matrices, not of the rectangular cross blocks."

**Classification:** clarity.

**Response.** Accepted. Immediately after \eqref{eq:IM_def}:
> "In \eqref{eq:IM_def}, $\det V_{AB}$ and $\det V_{BC}$ denote the
> determinants of the principal two-party sub-matrices of $V_{ABC}$ on
> the index sets $A\cup B$ and $B\cup C$ respectively (square objects);
> elsewhere in the paper $V_{AB}, V_{BC}, V_{AC}$ denote the rectangular
> cross blocks of \eqref{eq:VABC_block}, and the determinant usage in
> \eqref{eq:IM_def} is unambiguous because a determinant requires a
> square matrix."

**Proposed edit.** §2.5 paragraph after `eq:IM_def`.

---

**R3.5 [MINOR] — Numerical assessment: reproducibility.**

> "I did not verify the 3000-instance sweep, push tests, or HARP empirical numbers because the reproduction code and data are not included in the reviewed upload. The magnitudes reported are plausible relative to the proved bound, but the review record should mark them as unverified unless the submission bundle contains the scripts and CSV files named in the text."

**Classification:** clarity (file-pointer / arxiv-bundle question).

**Response.** Accepted with note. The reproduction artifacts (Python
scripts and CSV files) accompany the arXiv source — they live in the
same submission directory as `seamqi.tex`. The §3.3 reproducibility
sentence now reads:
> "Reproduction code, the 3000-row CSV, and the push-tests are at
> \texttt{b\_scout\_bound.py}, \texttt{b\_scout\_ablations.py},
> \texttt{b\_scout\_pushtest.py} in the submission directory; the HARP
> empirical and MDL-threshold exploration scripts are at
> \texttt{c\_harp\_empirical.py} and \texttt{c\_ait\_explore.py}. All
> scripts are Python 3.11 with NumPy 1.26 / SciPy 1.13 and accompany
> the arXiv source."

If R3 receives the round-2 PDF without the bundled scripts, the author
will re-upload with explicit ancillary files; the scripts have always
been intended to ship with the arXiv submission.

**Proposed edit.** §3.3 reproducibility sentence at end of numerical
assessment paragraph.

---

**R3.6 [MINOR framing] — Lemma 9 Markovising approximation vs exact recovery.**

> "Distinguish more sharply between the Petz / LHAW recovery channel as a Markovising approximation and exact recovery. […] Exact recovery of the full tripartite covariance occurs only at saturation; off saturation the channel preserves the $AB$, $B$, and $BC$ marginals but not the $AC$ cross block."

**Classification:** framing.

**Response.** Accepted; same fix as R3.2. The rewritten Lemma~9 proof
now explicitly states: "what it preserves are the two conditional
marginals and the $B$-block, with all $(A, C)$ cross discrepancy
collected in $\Gamma$. The $B$-marginal at every input equals the input
itself (the $B$-output is the identity action on $b$)." We also added
the explicit one-line $(C, C)$-block reconstruction verification per
R3's suggestion (see SUGGESTIONS below): $[\mathcal{R}(V_B)]_{CC}
= V_{CB} V_B^{-1} V_{BC} + \Cov(C\mid B) = V_C$.

**Proposed edit.** §3.3 Lemma~9 proof.

---

**R3.7 [MINOR framing] — Theorem 5 "Bregman displacement" terminology.**

> "'Bregman displacement' is acceptable prose, but it is not a standard single object unless one specifies the potential and orientation. Since the paper uses Burg entropy, say explicitly that $D_{\rm ld}(\beta\|\alpha)$ is the Bregman divergence generated by $-\log\det$ at base point $\alpha$. The identities are correct; the terminology should be anchored."

**Classification:** clarity / framing.

**Response.** Accepted. The first paragraph after Theorem~5 now reads:
> "Throughout this paper, 'Bregman divergence' refers to the Burg /
> log-determinant Bregman divergence on the SPD cone, the divergence
> generated by the potential $\phi(X) = -\log\det X$
> \cite{dhillontropp2007}, and the 'displacement' $\alpha_0 \to \beta_0$
> is the direction of the divergence (with base point $\alpha_0$)."

**Proposed edit.** §3 post-Theorem-5 paragraph opening.

---

**R3.8 [MINOR framing] — §5 Hölder bound: spell out $\log(1+\lambda) \le \lambda$ step.**

> "The bound $I_M \le (1/2) N_{\rm total} \sigma^2_C \|\alpha_0^{-1}\|_\infty$ is correct by $\log\det(I + M) \le \tr(M)$ plus Schatten Hölder $|\tr XY| \le \|X\|_1\|Y\|_\infty$. The paragraph should spell out the intermediate $\log(1+\lambda) \le \lambda$ step, since Hölder alone does not produce the log-det-to-trace comparison."

**Classification:** clarity.

**Response.** Accepted. §5 "Sharper recovery-error bounds" paragraph now
spells out the two-step chain:
> "Theorem~\ref{thm:bregman} plus the elementary scalar inequality
> $\log(1 + \lambda) \le \lambda$ for $\lambda \ge 0$, applied
> eigenvalue-wise to the symmetric PSD matrix $\widetilde M$, yields
> $\IM \le (1/2)\tr(\widetilde M) = (1/2)\tr[(\beta_0 - \alpha_0)\,\alpha_0^{-1}]$.
> The matrix Hölder inequality at the $(1, \infty)$ trace-norm /
> operator-norm pair then gives […], using the trace-norm equality
> $\|\beta_0 - \alpha_0\|_1 = \tr(\beta_0 - \alpha_0) = \Ntot\,\sigC$
> ($\beta_0 - \alpha_0 \succeq 0$). Hence
> $\IM(A:C\mid B) \le (1/2)\,\Ntot\,\sigC\,\|(\Sigmaeps)_\REM^{-1}\|_\infty$."

**Proposed edit.** §5 sharper-bounds paragraph.

---

**R3.9 [citation] — Horn–Johnson or Bhatia near block-inverse identities.**

> "If this is submitted to a matrix-analysis-adjacent audience, I would add Horn & Johnson or Bhatia as a general reference near the block inverse / Schur complement identities, not because Zhang is wrong but because these are the canonical matrix-analysis sources readers expect."

**Classification:** citation.

**Response.** Accepted. New bib entry `hornjohnson2012` (Horn–Johnson
2nd ed., Cambridge). Cited at the Corollary~8 proof's $2\times 2$
block-inverse formula \cite[Eq.~0.7.3]{hornjohnson2012} and at the
Theorem~10 Jordan–Wielandt step \cite[Thm.~7.3.7]{hornjohnson2012}.

**Proposed edit.** `references.bib`; §3.2 Cor~8 proof; §3.3 Thm~10 proof.

---

**R3 SUGGESTIONS.**

**Suggestion 1 — block table.** Adopted. Added
`tab:block_correspondence` in §2 (covered above under R1 suggestions and
R2.3).

**Suggestion 2 — Lemma 9 explicit $(C, C)$ verification.** Adopted.
\eqref{eq:CC_block_check} now appears in the Lemma~9 proof:
$$[\mathcal{R}(V_B)]_{CC} = V_{CB}\,V_B^{-1}\,V_{BC} + \Cov(C\mid B) = V_C,$$
with the last equality identified as the standard Schur-complement
decomposition of $V_C$ via $V_B$ (Lemma~2(a) read in reverse).

**Suggestion 3 — separate population identities from empirical demonstrations more visibly.** Adopted in part. The HARP-paragraph plug-in
qualification (R2.1) makes this distinction explicit; we did not
restructure the §3 architecture further because R3 also approved the
present matrix-bridge core, and over-restructuring would re-open
positioning questions answered in round~1.

**Suggestion 4 — BIC/MDL and algorithmic paragraphs.** Logged; same as R1.7 (author's call on length).

---

## Cross-cutting decisions

The single highest-leverage edit is **R3.1** (Lemma 9 / `eq:channel_VAR1`
$C$-block correction). This is the only genuine error in the round-1
manuscript identified by either of the three round-2 referees. It is
fixed by replacing one symbol in the equation, expanding the proof
sentence to explicitly state marginal-preservation rather than
"reproduces conditional law", and adding the one-line $(C, C)$
verification. Every downstream theorem is unaffected because the
operator-norm bound and the KL / Bregman identities all use the abstract
channel of `eq:channel_explicit`, which was correct as stated.

The second high-leverage edit is the new **"Relative novelty"** paragraph
in §1 (R1.1). This addresses simultaneously: R1.1 (positioning of
Theorems 5, 7 and Corollary 8), R1.9 / R1.10 (JRSTW, Carlen, Amari
citations), and the framing concerns about which contributions are new
versus expository.

The third cross-cutting edit is the **boldface $\mathbf{A}$ + block
correspondence table**. This addresses R2.3 (notation overloading
directly, in R2's preferred form), R3.3 / R3.4 (the $V_{AB}$ /
principal-vs-cross ambiguity, partly by removing the symbol
$V_{AB}^{\rm joint}$ collision from the proof flow), and R1 / R3
suggestion (block table as orienting device for readers from outside
econometrics).

No referee disagrees with another referee on any substantive point.
Where SUGGESTIONS partially overlap (R1 Figure 0 vs R3 block table), we
took the convergent reading: a single table fulfils both.

---

## Items declined (with justification)

**R1.7 [MINOR / suggestion] — Remove §3.5 algorithmic CMI remark.**
Declined for round 2; logged for author override. R1's own hedging
acknowledges the existing remark is appropriately qualified ("heuristic;
not proved here") and that removal is the author's call. We respect
both positions and keep the paragraph in. If the author chooses to drop
it in a future round, it is a one-paragraph deletion.

**R2.5 [Suggestion] — Re-order in-body presentation so Prop 6 precedes Bregman identities.**
Partially declined. The current ordering — Lemma 2 (Schur-of-Schur),
Theorem 3 (bridge), Theorem 5 (Bregman), then §3.1.1 with Prop 6 + KL
identities — keeps the proof chain readable and matches the
mathematical dependency graph. The abstract already names Prop~6
prominently. A full re-ordering is deferred to a future round if R2
insists.

**R3 Suggestion 3 — Further separate population identities from empirical demonstrations architecturally.** Declined for round 2 beyond the
HARP-paragraph plug-in qualification (R2.1). R3 explicitly approves the
present matrix-bridge core; restructuring §3 further would re-open
positioning questions that round-1 closed. The plug-in qualification is
the minimum sufficient fix.

---

## Summary of edits this round

Detailed list at the section level (all edits in
`seamqi_arxiv_submission/seamqi.tex` unless noted otherwise):

**Title.** Unchanged ("Forecast-variance differentials and the LHAW
Schur-saturation gap").

**Abstract.** "three names in three disconnected literatures" → "three
names in three traditions previously unconnected by this identification"
(R1.6).

**§1 Introduction.**
- §1 first quoted statement: "three names that have not previously been
  collected behind a single Schur-complement identification at the
  level of the Petz-recovery channel" (R1.6).
- New "Relative novelty" paragraph at end of §1, partitioning credit on
  Theorems 5, 7, Corollary 8 against Dhillon–Tropp, LHAW / LDW, FR /
  SBT / Wilde / JRSTW, and Amari / Carlen (R1.1, R1.9, R1.10). Cites
  `junge2018universal, carlen2010trace, amari2016infogeom`.

**§2 Setup.**
- VAR(1) recursion / Lyapunov / Vcov / block identifications now use
  $\mathbf{A}$ (R2.3).
- Notation paragraph now states the italic / boldface convention and
  points to `tab:block_correspondence`.
- New Table `tab:block_correspondence` (R1 suggestion / R2.3 / R3
  suggestion).

**§2.5 LHAW.**
- New "determinant notation" sentence immediately after
  \eqref{eq:IM_def} clarifying that $\det V_{AB}, \det V_{BC}$ are
  determinants of principal two-party sub-matrices, not of cross
  blocks (R3.4).

**§3 Bridge.**
- Lemma 2 statement (`lem:bridge`) now distinguishes principal
  sub-matrices from cross blocks explicitly (R3.3).
- Remark 4 (`rem:three_names`) softened: traditions studied in parallel
  rather than disconnected; Amari / information geometry acknowledged as
  precursor for (i)↔(ii); locates new content at (ii)↔(iii) under LHAW
  Petz reading (R1.6, R1.10).
- Post-Theorem 5 paragraph anchors "Bregman displacement" terminology
  with Burg / log-det potential generator and base point (R3.7).
- Corollary 8 proof: expanded $(P^{-1})_{CA}$ derivation to two
  intermediate Schur steps with `hornjohnson2012` citation (R1.2, R3.9).

**§3.3 Explicit channel + bound.**
- **Lemma 9 / `eq:channel_VAR1`: $C$-block of $K_{\rm VAR(1)}$ corrected
  from $(\Sigmaeps)_\REM$ to $\Cov(C\mid B)$** (R3.1). Post-equation
  prose rewritten to clarify the channel-noise vs $\alpha_0$ role split.
- Lemma 9 proof: opening sentence rewritten — channel reproduces
  *conditional marginals* and *imposes* conditional independence,
  rather than reproducing the full conditional law (R3.2). New
  one-line $(C, C)$-block verification \eqref{eq:CC_block_check}
  (R3 Suggestion 2 / R3.6).
- $B \to C$ block of $H_{\rm VAR(1)}$ emphasized in post-equation prose
  as the BLP regression matrix on the restricted information set
  (R1 Suggestion 3).
- Theorem 10 proof: Jordan–Wielandt explicit, with
  `hornjohnson2012` citation (R1.4, R3.9).
- Numerical-assessment paragraph: opening sentence now states
  $\Ntot = K_\REM$ explicitly (R1.3).
- New post-Theorem 10 commentary paragraph on operational utility for
  statistical readers (uniform vs MSE control) (R2.2).
- Reproducibility sentence expanded to list all scripts and note
  Python 3.11 / NumPy 1.26 / SciPy 1.13 with arXiv source bundle (R3.5).
- Remark 11 (`rem:diag_A`): bold $\mathbf{A}$ throughout; added
  intermediate algebraic line (self-review P1.6 + R2.3).

**§3.5 Coding / MDL / IB / AIT.**
- HARP empirical paragraph: closing qualification paragraph added —
  plug-in heuristic, BIC asymptotic, finite-sample bias corrections
  not pursued (R1.5, R2.1).
- MDL/BIC threshold sentence: cite Lütkepohl Ch.~5 for nested
  structural-VAR likelihood-ratio test (R2.4).
- IB paragraph: chain-rule identity cited to
  \cite[Thm.~2.5.2]{coverthomas2006} (R1 Suggestion 4).

**§4 Cluster decomposition.**
- Theorem 12 converse-direction caveat: non-cancellation conditions
  spelled out in two clauses, with `\mathbf{A}_{\REM, \LOC_j}` boldface
  (R1 Suggestion 2; R2.3).
- `eq:sigCcross` uses $\mathbf{A}_{\REM, \LOC_j}$ (R2.3).

**§5 Scope and limitations.**
- "Sharper recovery-error bounds" paragraph: the $\log(1+\lambda) \le
  \lambda$ + Hölder chain is spelled out as a two-step derivation
  (R3.8); JRSTW citation added (R1.9).
- "Bosonic strengthening" paragraph: new sentence on which sub-classes
  of $(\mathbf{A}, \Sigmaeps)$ satisfy or fail Heisenberg positivity, and
  on scale-rescaling sensitivity (R1.8).
- "Higher-order VAR" paragraph: bold $\mathbf{A}$ implicitly via the
  Lyapunov reference (R2.3).

**Appendix A.**
- Lemma 13 proof: bold $\mathbf{A}$ in $f_t = \mathbf{A} f_{t-1} +
  \varepsilon_t$ and $(\mathbf{A} f_{t-1})_\REM$ (R2.3).

**Figures.**
- Figure caption: $\rho(\mathbf{A})$ boldface (R2.3). No new figures
  added.

**Tables.**
- New `tab:block_correspondence` in §2 (R1 / R2.3 / R3 suggestions).

**Bibliography (`references.bib`).**
- New entries: `junge2018universal` (R1.9), `carlen2010trace` (R1.9),
  `amari2016infogeom` (R1.10), `hornjohnson2012` (R3.9).
- All new entries cited in body (verified via `bibcheck`-style read).
- No orphan entries; all 26 entries cited.

**Compile state.** Four-pass compile chain
(`pdflatex / bibtex / pdflatex / pdflatex / pdflatex`) inside
`seamqi_arxiv_submission/`. After all edits: 17 pages, 0 errors,
0 warnings, 0 overfull boxes, 0 underfull boxes. PDF output
`seamqi.pdf` (698 212 bytes).

---

# Round 2 re-review — response to second-pass referee reports

**Inputs:** `R1_quantum_info_review_r2.md`,
`R2_stats_econometrics_review_2.md`,
`R3_matrix_convex_review_2.md` (identical to `_KL.md` — same file
content, two filenames). All three referees re-read the manuscript
after the round-2 fixes + block-aware-KL strengthening were applied.

## Cross-referee summary (re-review)

- **R1 → accept with minor corrections** (was minor revision; first
  move to "accept" track).
- **R2 → minor revision** (held).
- **R3 → minor revision** (was major revision in first round-2 read).

Two of three referees endorse the block-aware KL strengthening (R1
calls Theorem 13(b) cluster bilinearity "the new headline result" and
"the most distinctive piece of QI content the paper now contains"; R3
calls it "the strongest conceptual addition in the revision"). R2 finds
the symmetric-KL framing "fundamentally elevates the statistical utility
of the manuscript".

However, **R3 caught three real mathematical bugs in the round-2-extension
text** itself --- not in the algebra of the new theorems (which R3
verifies), but in three sentences I wrote in the block-aware framing /
hierarchy paragraphs. These are unambiguous errors and have been fixed:
1. The wrong Shannon Markov factorisation `P_{A|B} P_B P_{B|C}` (should
   be `P_{A|B} P_B P_{C|B}`, equivalently `P_{AB} P_{BC}/P_B`);
2. The claim that all three hierarchy functionals agree to first order
   (false: only Jeffrey-KL and `2I_M` agree at first order; `σ²_C` does
   not, unless `α_0 ∝ I`);
3. The claim that the Jeffrey-KL is the *unique* invariant functional
   under (A, C) congruence (both R1 and R3 flag this: `I_M` is also
   invariant; only `σ²_C` is not).

R1 separately flagged item 3. R3 flagged all three plus a separate
"best block-aware surrogate" overclaim. All three are now corrected.

## Response to Referee R1 (re-review)

**R1.r2.1 [MINOR] — Jeffrey-KL "uniqueness" of invariance claim near `eq:hierarchy`.**

> "The Jeffrey KL is the unique functional of the three that is invariant under invertible block-diagonal rescalings of (A, C) … σ²_C chases the rescaling, and I_M is invariant only up to an additive determinant constant. This last clause is incorrect. … I_M is exactly invariant under (A, C)-block-diagonal congruence, not 'invariant only up to an additive determinant constant'. The Jeffrey-KL uniqueness claim is therefore overstated: both I_M and the Jeffrey-KL are invariant under this rescaling; only σ²_C is non-invariant."

**Classification:** substantive (mathematical correction).

**Response.** Accepted, with the corrected statement adopted in
R1's recommended form. The post-`eq:hierarchy` paragraph now states
explicitly: under `diag(S_A, I, S_C)` congruence, `M → S_C M S_C^{-1}`
(similarity), so both `KL_sym = tr M` and `2I_M = log det(I + M)` are
exactly invariant; `σ²_C = tr(β_0 - α_0)` is not. Among the three,
`σ²_C` is the non-invariant member. Jeffrey-KL is then distinguished
from `I_M` *not* by invariance, but by being trace-linear in the
displacement (matters for closed-form differentiation in ML loss
design). The downstream ML-reading paragraph is updated to reflect:
"it is invariant under invertible block-diagonal congruence
transformations of (A, C), while σ²_C alone is not (`I_M` shares this
invariance, but the Jeffrey-KL is trace-linear in the displacement and
cheaper to differentiate)."

**R1.r2.2 [MINOR] — Theorem 10 proof Jordan-Wielandt phrasing.**

> "Still phrased as 'the operator norm of such a block-off-diagonal symmetric matrix is the top singular value σ_max(Γ)'. One half-line invoking the Jordan-Wielandt embedding would tighten the argument."

**Classification:** clarity.

**Response.** Accepted. Proof of Theorem 10 now leads with Jordan-Wielandt:
"By the Jordan-Wielandt embedding [Thm 7.3.7 H-J], the spectrum of
`[[0, Γ]; [Γ^T, 0]]` is `{±σ_i(Γ)}`; the B-block contributes a zero
direct summand. Hence the spectrum of the full `V_{ABC} - R(V_B)` is
`{±σ_i(Γ)} ∪ {0}`, and the operator norm equals the top eigenvalue
magnitude `σ_max(Γ)`."

**R1.r2.3 [MINOR] — §3.5 algorithmic-CMI remark "consider trimming".**

**Classification:** author's discretion (R1 explicitly does not insist).

**Response.** Logged. R1's round-1 ask was removal; R1's round-2 read
acknowledges the hedging is sufficient and treats the remark as an
acceptable interpretive paragraph. We leave it in for round 2 (author's
prior preference was retention). If a length pressure arises in future
revisions, this is the easiest cut.

**R1.r2 NEUTRAL — Length budget.** Logged. Current PDF is 21 pages
(after re-review fixes), still well within Quantum journal's range. No
action required.

**R1.r2 NEUTRAL — SGD conditioning sentence in Remark 15.**

> "One sentence to consider adding: the bilinear coupling through A_{REM,LOC_·} means an SGD-based cluster-discovery objective will have a non-trivial conditioning structure inherited from the autoregressive matrix, which is a concrete optimisation observation rather than an open question."

**Classification:** suggestion.

**Response.** Accepted. Remark 15 now closes with: "A practical
observation: the bilinear coupling through `A_{REM,LOC_·}` means an
SGD-style cluster-discovery objective inherits a non-trivial conditioning
structure from the autoregressive matrix, which is an optimisation
observation (the loss landscape's curvature is governed by the spectrum
of `A_{REM,·} A_{REM,·}^T` on the support of M) rather than an open
question."

**R1.r2 Suggestions adopted:**
- *Name eq:hierarchy.* Done. The paragraph following `eq:hierarchy` now
  reads "We name `eq:hierarchy` the *LHAW Bregman hierarchy*;
  Theorem 13 below extends it to per-pair sub-partitions of the cluster
  decomposition."
- *Table 1 legend on boldface A row.* Already present from round-2
  (caption notes "The boldface A on the last row denotes the
  autoregressive coefficient matrix and is typographically distinct
  from the italic block label A"); no further action.
- *Make Remark 14 Jeffrey-KL cross-term decomposition explicit.* Done.
  Remark 14 now displays the full equation `eq:JKL_cluster_decomp`
  decomposing the global Jeffrey-KL into per-cluster diagonal +
  Mahalanobis cross-term (with `[Cov(A|B)^{-1}]_{jk}` block weighting),
  and explicitly contrasts this with the `σ²_C,cross` bilinear
  contraction (which uses `A_{REM, LOC_·}` instead of
  `[Cov(A|B)^{-1}]_{jk}`).

## Response to Referee R2 (re-review)

**R2.r2.1 [MINOR] — Population vs sample boundary.**

R2's resolution: "Add a brief disclaimer in §3.2 clarifying that the
HARP evaluation acts as a direct plug-in and reference the finite-sample
limitation discussed in §5."

**Classification:** clarity.

**Response.** This was already addressed in the first round-2 pass; the
HARP empirical paragraph closes with "This empirical evaluation is a
direct plug-in heuristic: the bridge identity and the threshold are
population statements on the stationary covariance, while the HARP
application substitutes the sample covariance Σ̂_f in their place. … We
log this limitation under 'Finite-sample propagation' in §5." It is
possible R2 read an older draft (the round-2-final manuscript was 17
pages on intake here; R2 says "~14 pages"). No further textual change
required; logged in case R2 re-flags after seeing the updated PDF.

**R2.r2.2 [MINOR] — Remark 15 ML objective coherence.**

> "The author proposes Σ KL_sym^(j,k) as a differentiable penalty for cluster discovery, but immediately notes in Theorem 12(b) that minimizing the per-pair sum does not minimize the global σ²_C due to the irreducible bilinear cross-term. If the ultimate goal is variance reduction, it is slightly contradictory to highlight a loss function that theoretically ignores the cross-coupling. Clarify whether the per-pair Jeffrey-KL is proposed as a structural regularization penalty (to force sparsity/d-separation) or if a hybrid loss incorporating the explicit σ²_{C,cross} trace is strictly necessary for practical representation learning."

**Classification:** framing.

**Response.** Accepted. Remark 15 is now restructured into two
explicitly separated applications:
- *(i) Structural regularisation (d-separation discovery)* — the
  unordered-pair sum Σ_{j<k} KL_sym^(j,k) recovers Lauritzen
  d-separation; this is its proper role.
- *(ii) Variance-reduction targeting (global σ²_C)* — requires either
  the global trace σ²_C itself or a hybrid loss
  `Σ_{j<k} KL_sym^(j,k) + λ σ²_C,cross` with explicit cross-term, since
  the per-pair sum alone does not control the bilinear floor.

The text now states the two purposes explicitly so the reader does not
parse the loss as targeting both simultaneously.

**R2.r2.3 [MINOR] — Proposition 6 notation of random variables vs block labels.**

> "While context makes it readable, standard econometric styling would prefer lowercase letters (e.g., $a, b, c$ or explicitly $f_{REM, t-1}$) when denoting the conditioning random vectors."

**Classification:** clarity.

**Response.** Accepted. Proposition 6 now uses lowercase `a, b` for
realised values (`E[C | A = a, B = b]`, the linear expression uses `a`
and `b`), with an opening sentence stating the convention: "with
lowercase `a, b` denoting realised values of the random vectors at the
LHAW block labels `A = f_{LOC, t-1}` and `B = f_{REM, t-1}`." Italic
`A, B, C` remain block labels in matrix subscripts; lowercase letters
are reserved for realised vectors. The (unconditional) covariance
equation reverts to uppercase `A`, `B` (treated as random vectors
rather than realised values) with an explicit parenthetical note.

**R2.r2 suggestion adopted.** "Consider referencing this hierarchy earlier
in the introduction." Already done in round 2: the §1 paragraph 4
restructure (threefold reading) introduces the hierarchy explicitly
with forward references to Theorems 3, 5, 7 and Corollary 8.

## Response to Referee R3 (re-review)

**R3.r2.1 [MAJOR] — Wrong Shannon Markov factorisation formula.**

> "§3.1, 'Block-aware reading', abstract/introduction formula for the generic Shannon identity — the displayed generic comparison uses `P_{A|B} P_B P_{B|C}`. This should be `P_{A|B} P_B P_{C|B}`, equivalently `P_{AB} P_{BC}/P_B`. As written, `P_{A|B} P_B P_{B|C}` is not the standard normalized Markov distribution over (A, B, C)."

**Classification:** substantive (math bug in my round-2-extension text).

**Response.** Accepted. Both occurrences (§1 paragraph 4 and §3.1
Block-aware reading) now use the correct form
`I(A:C|B) = KL(P_{ABC} ‖ P_{AB} P_{BC}/P_B)`. The §3.1 paragraph is
also restructured to follow R3's "sharpen what's stronger"
prescription: the classical Shannon identity already exhibits the
Markov-completion distribution behind the CMI; the new content is the
*identification* of that Markov completion at the covariance level
with the LHAW/Petz recovered covariance `R(V_B)`, and the *further*
identification of the seam coupling Γ with the VAR forecast-variance
displacement `Γ^T Cov(A|B)^{-1} Γ`.

**R3.r2.2 [MAJOR] — Hierarchy "all three agree to first order" is false.**

> "The Jeffrey KL and 2I_M agree to first order: `2I_M = tr[(β_0 - α_0)α_0^{-1}] + O(‖β_0 - α_0‖²)`. But `N σ²_C = tr(β_0 - α_0)`, which is not first-order equal to the Mahalanobis trace unless `α_0 = I` or a scalar multiple of identity. The fix is to say that σ²_C is the unweighted-trace sibling, while in `α_0^{-1/2}`-whitened C-coordinates the unweighted trace of the whitened displacement agrees with the Jeffrey trace."

**Classification:** substantive (math bug in my round-2-extension text).

**Response.** Accepted. Post-`eq:hierarchy` paragraph rewritten. Now
states that Jeffrey-KL and `2I_M` agree to first order in `β_0 - α_0`
(by the Mercator series), while `Nσ²_C = tr(β_0 - α_0)` differs from
the Mahalanobis trace by `tr[(β_0 - α_0)(I - α_0^{-1})]`, non-vanishing
when `α_0 ≠ I`. Adopts R3's whitening interpretation: in
`α_0^{-1/2}`-whitened C-coordinates, the unweighted trace of the
whitened displacement coincides with the Jeffrey trace and agrees with
`2I_M` to first order; in unwhitened coordinates only the latter two
agree at first order.

**R3.r2.3 [MAJOR] — Jeffrey-KL uniqueness claim incorrect.**

(Same finding as R1.r2.1, classified by R3 as MAJOR; resolution identical.)

**R3.r2.4 [MINOR] — "Best block-aware surrogate" wording.**

> "Calling it 'best' is acceptable only if the criterion is specified, e.g. maximum-entropy Markov completion or forward-KL projection onto the corresponding Markov family. Theorem 7 computes the KL cost; it does not by itself state an optimisation theorem."

**Classification:** clarity.

**Response.** Accepted. The §3.1 Block-aware-reading paragraph now
characterises `R(V_B)` as "the *unique* Gaussian covariance with the
prescribed two-party marginals `V_AB` and `V_BC` that imposes
conditional independence `A ⊥ C | B`", a uniqueness statement
provable by Gaussian conditioning. The "best" wording was dropped.

**R3.r2.5 [MINOR] — Compilation bundle missing references.bib, figure.**

**Response.** Logged. The submission upload to the referee did not
include `references.bib` or `b_scout_fig_ablations.pdf`. These files
exist in the arXiv submission directory and accompany the local
compile; the upload to the referee was incomplete. The author will
ensure the next round-3 upload includes the full ancillary bundle (TeX
+ bib + figure file + reproduction scripts) so R3 can compile
end-to-end.

**R3.r2.6 [MINOR framing] — abstract/intro "stronger than abstract graphical-model identity" wording.**

> "The block-aware KL addition is good, but the phrase 'stronger than the abstract graphical-model identity' should be softened or sharpened. The identity `I(A:C|B) = KL(P_{ABC} ‖ P_{AB} P_{BC}/P_B)` is classical and already block-aware in a probabilistic sense. What is stronger here is the identification of that Markovised distribution with the LHAW/Petz recovered covariance and with the VAR forecast-variance displacement `Γ^T S^{-1} Γ`."

**Classification:** framing.

**Response.** Accepted in R3's suggested form. Both §1 and §3.1
paragraphs now lead with "what is new here is the *identification* of
[the Markov completion] with the LHAW/Petz recovered covariance and
[further] with the VAR forecast-variance displacement
`Γ^T Cov(A|B)^{-1} Γ`", rather than "stronger than". The Shannon
identity is acknowledged as classical; the new content is the two
identifications.

**R3.r2.7 [MINOR framing] — Theorem 13 ordered vs unordered pairs.**

> "The pairwise KL identities are clean, but their ordered-pair notation may invite double counting because `M(LOC_j, LOC_k) = M(LOC_k, LOC_j)^T`. State whether the per-pair KL loss is meant over ordered or unordered pairs and adjust the factor of two accordingly in any proposed ML objective."

**Classification:** clarity.

**Response.** Accepted. Remark 15 now states the convention explicitly:
"the unordered-pair sum `Σ_{j<k} KL_sym^(j,k)` — where the convention
`j < k` avoids double-counting the symmetric identity `M(LOC_j, LOC_k)
= M(LOC_k, LOC_j)^T` that would otherwise inflate the loss by a factor
of two — recovers sub-partitions on which every `M(LOC_j, LOC_k) ≈ 0`."
The hybrid variance-reduction loss formula in the same remark uses
`j < k` for the per-pair sum.

**R3.r2.8 [MINOR] — "Closed-form gradients" overstated.**

> "Closed-form gradients with respect to H, K is plausible, but if this remains in the main paper it should be stated as a suggestion, not as an established theorem. The matrix identities establish differentiability; they do not analyze optimisation geometry, convergence, or statistical consistency."

**Classification:** framing.

**Response.** Accepted. Both the §3.1 ML reading paragraph and
Remark 15 now state "analytically differentiable" rather than
"closed-form gradients", and append "we do not analyse the
optimisation geometry, convergence, or statistical consistency, which
are open" to make the disclaimer explicit.

**R3.r2 Suggestions:**
- *Replace hierarchy paragraph with R3's cleaner chain.* Substantially
  adopted: the corrected hierarchy paragraph now reads almost exactly
  as R3 proposed, with `tr(β_0 - α_0)`, `tr((β_0 - α_0)α_0^{-1})`,
  `log det(I + (β_0 - α_0)α_0^{-1})` displayed side-by-side and the
  first-order-agreement clarification.
- *One-line statement in Theorem 13 that scalar pairwise KLs discard orientation.* Adopted in Remark 15 (the structural-regularisation
  paragraph) and in the bilinear-coupling discussion.
- *Foreground revised Lemma 9 (C, C)-block verification.* Already done
  in round 2: Lemma 9 proof contains the explicit
  `[R(V_B)]_CC = V_{CB} V_B^{-1} V_{BC} + Cov(C|B) = V_C` line as
  `eq:CC_block_check`.
- *Trim algorithmic-Kolmogorov before KL material if length pressure
  arises.* Logged for future rounds.

## Cross-cutting decisions (re-review pass)

- The three R3 MAJORs are unambiguous corrections to my own
  round-2-extension text. They have been fixed verbatim per R3's
  prescriptions, with adjustments to follow R1's parallel critique on
  the same Jeffrey-KL uniqueness item.
- R1 and R3 converge on the Jeffrey-KL uniqueness correction; resolved
  identically for both.
- R2's "per-pair KL loss role" clarification (R2.r2.2) and R3's
  ordered-vs-unordered correction (R3.r2.7) both touch Remark 15; the
  rewritten Remark 15 addresses both simultaneously with explicit
  (i) structural-regularisation / (ii) variance-reduction targeting
  subdivision and the `j < k` convention.

## Items declined (re-review pass)

None: every R1/R2/R3 finding above SUGGESTION is accepted and applied.
The only suggestion explicitly logged for author override is R1.r2.3
(algorithmic-CMI remark removal, R1's own round-1 ask, now downgraded
to discretion).

## Summary of re-review edits

**§1 paragraph 4 (threefold reading).**
- Shannon identity formula corrected: `P_{A|B} P_B P_{C|B}` (was
  `P_{B|C}`). Reworded per R3 to lead with the *identification* of the
  Markov completion with the LHAW recovered covariance and the VAR
  displacement, rather than "stronger than" framing (R3.r2.1, R3.r2.6).

**§3 Block-aware reading paragraph (post-Cor 8).**
- Same Shannon identity correction.
- Reworded to make the new content explicit (identification of Markov
  completion with R(V_B); identification of seam coupling with
  `Γ^T Cov(A|B)^{-1} Γ`).
- "Best block-aware surrogate" replaced with explicit uniqueness
  characterisation (R3.r2.4).

**§3 Hierarchy paragraph (post-`eq:hierarchy`).**
- First-order agreement claim corrected (R3.r2.2): Jeffrey-KL and
  `2I_M` agree at first order; `σ²_C` does not unless `α_0 ∝ I`. R3's
  whitening interpretation adopted.
- Jeffrey-KL "uniqueness" claim removed (R1.r2.1, R3.r2.3): both
  `KL_sym` and `I_M` are congruence-invariant; only `σ²_C` is not.
  Jeffrey-KL distinguished from `I_M` by trace-linearity (ML relevance).
- Hierarchy named "the LHAW Bregman hierarchy" (R1.r2 suggestion 1).

**§3 ML reading paragraph.**
- Reflects corrected invariance: "I_M shares this invariance, but the
  Jeffrey-KL is trace-linear in the displacement and cheaper to
  differentiate" (R1.r2.1, R3.r2.3).
- "Closed-form gradients" softened to "analytically differentiable …
  we do not analyse the optimisation geometry, convergence, or
  statistical consistency, which are open" (R3.r2.8).

**§3 Theorem 10 proof.**
- Leads with Jordan-Wielandt embedding; spectrum
  `{±σ_i(Γ)} ∪ {0}`; operator norm = `σ_max(Γ)` (R1.r2.2).

**§3 Proposition 6 statement and proof.**
- Lowercase `a, b` for realised vectors; explicit `f_{LOC, t-1}`,
  `f_{REM, t-1}` notation at first introduction; italic A, B, C remain
  block labels in matrix subscripts (R2.r2.3).

**§4 Remark 14 (non-additivity).**
- Explicit Jeffrey-KL Mahalanobis cluster decomposition added as
  `eq:JKL_cluster_decomp` showing the per-cluster diagonal + Mahalanobis
  cross-term, with explicit contrast to the `σ²_C,cross` bilinear
  contraction (R1.r2 suggestion 3).

**§4 Remark 15 (block-aware loss).**
- Restructured into (i) structural regularisation
  (Σ_{j<k} KL_sym, recovers d-separation) and (ii) variance-reduction
  targeting (needs hybrid `Σ_{j<k} KL_sym + λ σ²_C,cross`); explicit
  `j < k` convention to avoid double-counting (R2.r2.2, R3.r2.7).
- Closing sentence on SGD conditioning structure inherited from the
  autoregressive matrix (R1.r2 NEUTRAL).
- "Closed-form gradients" softened to "analytically differentiable
  …" with optimisation-open disclaimer (R3.r2.8).

**Compile state.** 21 pages, 0 errors, 0 warnings, 0 overfull boxes,
0 underfull boxes. PDF output `seamqi.pdf` (752 613 bytes).
