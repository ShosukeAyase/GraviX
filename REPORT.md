# 0 of 137 with Higgsinos, 2 of 1,507 without: Full Anomaly Cancellation and $m_b/m_t$, and Other Preregistered Audits of the Three-Generation Problem


## 0. What this report is, and what it is not

This report does **not** present a theory of everything, and it does not explain why
there are three fermion generations or why the mass hierarchy has the form it does. Both
problems remain open, and §13 states exactly how far the work below got on each of them.
Nothing in this report should be read as a claim to have solved either problem, and no
section below claims a derivation of the Standard Model (SM), of its gauge group, or of
its parameter values from first principles.

The report has two parts with different epistemic status, and the distinction is load-
bearing.

**Part I (§§2–7) is an audit.** It takes explanation candidates that already exist in the
literature — statistical selection of the generation number in flux or bundle ensembles,
structural forcing by discrete gauge anomalies, Higgs-vacuum survival selection,
Froggatt–Nielsen (FN) charge assignments forced by unification plus anomaly cancellation,
an anomalous FN $U(1)$ whose Green–Schwarz (GS) budget might force heavy extra
generations, and a mixing-ratio no-go for local F-theory flavour models — and subjects
each candidate to a computation whose pass/fail criteria were fixed in writing before the
computation was run (§1). The outcomes are mostly negative: the candidates fail their
preregistered tests, and the failures are quantitative (a count of 0 out of 137 in the supersymmetric
variant of §3 — and 2 out of 1,507 in its non-supersymmetric counterpart,
see the correction in §0.2 — a
probability of $0.00095$, exceedance fractions of $0.052$ and $0.0522$ against a
threshold of $0.5$). A negative audit result is not a proof that the underlying problem
is unsolvable; it is a record that a specific candidate, in a specific formulation, does
not do what it was proposed to do. §13 states precisely which debts these failures leave
standing, and under what conditions the closed lines of investigation would reopen.

**Part II is positive construction.** Three routes are developed as explicit models with
input/output accounting: route A, a non-supersymmetric six-dimensional SM with GS
anomaly cancellation, in which $3 \mid N_{\rm gen}$, right-handed neutrinos, an axion
solving the strong CP problem, and a companion massless axion-like particle (ALP) are
outputs of a fixed field content; route B, the Dark Dimension scenario, in which a
single micron-scale radius $R$ correlates short-distance gravity deviations, a decaying
Kaluza–Klein graviton tower, and a meV axion; and route C, asymptotic safety plus the SM,
in which the fixed-point structure sorts the 19 SM parameters into 9 predictions and 10
inputs (the cited accounting, retained with the CKM-identity qualification of §10.2). The three routes are then connected, and the connection is found to contain a
genuine premise conflict in the neutrino sector (Majorana seesaw with top-like
$y_\nu \sim O(1)$ in route A versus Dirac neutrinos with dynamically suppressed
$y_\nu$ and no neutrinoless double beta decay, $0\nu\beta\beta$, in route C). Three
resolutions of that conflict are formulated and costed. As of 2026-12-24,
form 2 (C priority, Dirac neutrinos) is adopted as the main form of the
joined model, under decision authority delegated by the project owner and
reversible by them (§12.5); forms 1 and 3 remain costed alternatives.
On top of the main accounting, $\mu$–$\tau$ reflection symmetry is adopted
as a conditional layer (one discrete structural input buying the
conditional predictions $\theta_{23}=45^\circ$, $\delta=\pm90^\circ$;
§12.3), likewise reversible; the main totals are unchanged by it.
None of the three routes, and no
combination of them, is a theory of everything; each carries named debts (§13.3), and the
accounting in Part II is designed so that a reader can see exactly which quantities are
inputs, which are outputs, and which are merely assumed.

### 0.1 What is claimed, and what is cited

Most of the physics background — divisibility of the generation number from Dai–Freed
anomalies, the 331 model, the absence of global symmetries in quantum gravity, Higgs
vacuum destabilization by heavy extra generations, classifications of FN charges,
flavour-statistics tests, spectral-cover bundle tables, GS anomaly conditions, the Dark
Dimension scaling relations, and the asymptotically safe fixed-point literature — is
established work by others. We do not restate those results as our claims. Where they
are needed, they appear as cited premises, each with a reference whose existence
(authors, title, arXiv identifier) was verified against the arXiv record on 2026-12-14
(see References). A cited premise is not endorsed beyond the use made of it: where a
premise is a conjecture (no global symmetries, swampland distance and de Sitter
conjectures, existence of the asymptotically safe fixed point), it is labelled as such
at the point of use, and conclusions depending on it are graded conditional.

What we claim is only the following: computations, enumerations, Monte Carlo tests, a
formalization, model constructions, and connections between existing results, each
carried out under the method of §1. Concretely, Part I claims:

  1. A constant-term inconsistency in eq. (10) of Braun–Watari (arXiv:1408.6156),
  identified by an integrality check: the printed constant term differs from the value
  implied by their own table by $-25n/2$, i.e. a term $(25/2)n$ is missing;
  only the $\chi/24$ form makes the tadpole bound $L_*$ integral at every point of the
  support (§2).
  2. A complete enumeration of SU(5) relations plus full anomaly cancellation, in two
  variants that differ by a premise the original text left unstated. In the
  **supersymmetric** variant (Higgsinos contribute to the chiral anomalies) it admits
  **0 of 137** charge assignments reproducing the observed orders of magnitude, with an
  analytic obstruction $e_b \le 0$ for the $m_b/m_t$ exponent. In the
  **non-supersymmetric** variant (Higgs doublets are scalars and do not contribute) the
  same enumeration space admits **2 of 1,507**, best RMS $0.432$ dex, and the obstruction
  does not apply. The GS-ratio-only variant (supersymmetric) admits 34 assignments
  (14 distinct exponent patterns) and fails the preregistered weak-pass criterion for
  lack of a common prediction for unused observables (§3). The headline therefore
  depends on the supersymmetry premise, which is now stated wherever the result is used.
  3. The number $P(N'=3) = 0.00095$ ($4/4228$ in the SU(5) sub-ensemble; modes at
  $N'=155$ and $245$, median $230$) for equal-weight counting in the heterotic
  spectral-cover ensemble of Gabella–He–Lukas (arXiv:0808.2142). This is arithmetic on
  their classification, not a new concept, and it is a statement about bundle counting,
  not about a vacuum measure (§4).
  4. A connection, with a quantitative test, between Higgs-vacuum survival selection
  and hierarchy-generation mechanisms: in a six-generation Monte Carlo with threshold
  $S_6 = \sum N_c y^4 > 3.50$, the mechanism class that reproduces the observed
  hierarchy (FN-type) never crosses the survival threshold (exceedance fraction
  $f = 0.00000$ in $2\times10^5$ samples), the stochastic-hierarchy class crosses it
  rarely ($f = 0.0731$, with a sensitivity flip, hence inconclusive, and $f \le 0.124$
  under all preregistered distributions), and the only class that crosses it reliably
  (anarchy, $f = 0.99985$) cannot reproduce the observed hierarchy (§5).
  5. Two preregistered tests, in the supersymmetric FN frame of the cited literature
  (Higgsino contributions included in the anomaly conditions; §6), of the one candidate
  mechanism that could rescue that
  connection — an anomalous FN $U(1)$ whose GS anomaly budget is independent of the
  generation number. Both fail: $f = 0.052$ with $\epsilon$ fixed, and $f = 0.0522$
  with the $\epsilon(C_2)$ relation included, against a pass threshold of $f \ge 0.5$
  (§6). The reason is analytic, not numerical: the literature conditions are four
  relations among sector sums, and the universal quantity $C_2$ itself remains free, so
  no absolute charge budget is fixed.
  6. A Lean 4 formalization of the mathematical core of a mixing-ratio no-go for local
  F-theory flavour models ($V_{us}/V_{cb} = \sqrt{2}$ for Gaussian profiles, $\le 2$ for
  rotationally symmetric profiles, against the observed $\approx 5.5$), with the caveat
  that the definition of the Gram determinants $D_k$ is our reconstruction and the
  physical assumptions are outside the formalization (§7).

Part II claims the three model constructions and their accounting, the radion
fine-tuning quantification for route B (82–101 orders of magnitude of cancellation at
natural ultraviolet scales; 2–3 orders only if the tension and bulk cosmological
constant are assumed to sit at the Casimir scale), the stability-matrix eigenvalue
count for route C (of the 12 diagonal Yukawa directions, 5 relevant and 7 irrelevant;
the hierarchy is "half prediction, half input"), the axion coupling derivation for
route A (which kills the $\Delta_{L,c} \sim M_f$ branch by 6–8 orders of magnitude
against the CAST bound and leaves $\Delta_L\sim(1.7$–$5.5)/R$, $\Delta_c\sim(6.9$–$295)/R$ at $M_f=10^{14}$ GeV,
$f_a$ up to $\sim2.8\times10^9$ GeV in the §8.4 table, $m_a$ of a few meV in the
signature region), and the three costed resolutions of
the A$\times$C neutrino conflict, including the finite-interval trajectory integral
showing that the fixed-point suppression of $y_\nu$ between the Planck scale and
$M_f$ is a factor $0.997$ — too weak either to forbid a top-like boundary value
(form 1) or to generate the observed smallness from nothing (form 2).
Subsequent preregistered tests (2026-12-24, D21–D26) close the obvious
escape routes: ten rescue mechanisms for the $y_\nu$ suppression shortfall
all fail (§12.3); twelve existing candidates for fixing the four PMNS
parameters leave the accounting unchanged, with $\mu$–$\tau$ reflection
shown not to follow from route A's geometry and priced at one discrete
structural input (§12.3); no coupling-suppression or screening mechanism
meets the radion criterion C2(b) within route B as formulated (§9.3); and
form 2's axion + ALP + cosmic-string package passes existing cosmological
bounds simultaneously only with a condition on the string sector (§12.3).
These six results were independently verified (script re-execution and
hand recomputation, zero numerical discrepancies; adversarial review found
no overturning counterargument, only the four scope caveats recorded where
they apply). A subsequent inventory audit of silent choices (D29,
2026-12-24) found no double counting, but two discrete choices
($\tau=i$ and the fixed-point branch) missing from the structural-input
ledger and two continuous parameters absorbed without explicit note;
the ledger, absorption assumptions, and domain limitation are now stated
in §12.5, with the main totals unchanged under those stated assumptions.
Two further audits (D31, D32, 2026-12-24) close the remaining
accounting questions: no additional
structure presently reduces the six relevant inputs $y_e,y_\mu,y_\tau,
y_u,y_c$ and the Cabibbo angle on a net basis (the Koide and GST
relations, substituted explicitly, are transfers, §13.2); and a
falsification grading of form 2's fourteen stated predictions finds
its falsifiability concentrated in the strong conditions —
$0\nu\beta\beta$ absence and, for the conditional layer,
$\theta_{23}=45^\circ$ ($\delta=\pm90^\circ$ is disjunctive and graded
medium, D38) — with the meV axion + ALP decidable at
IAXO-class sensitivity but escapable by raising $M_f$, and the rest
weak (already bounded more strongly, disjunctive, or reproducing
known facts). The eight scope inconsistencies that audit recorded in
this text are corrected where they occur (§§8.5, 10.2, 12.3, 12.5,
13.4). A subsequent adversarial review of Part II (D38, 2026-12-24)
found twelve further items — three accounting inconsistencies
(including the three forms' totals not sharing a denominator: forms
1/3 are now booked $9+14+4=27$ on the common denominator, the two
neutrino mass ratios counted as flavour-structure inputs), four
numerical/conditionality slips, five presentation overstatements —
all corrected in place; no headline verdict changed.

### 0.2 Corrections and self-reported errors

Three errors in earlier versions of this project's reports are corrected in the present
text and flagged where they occur. First, an earlier estimate of the route-A axion mass
was wrong because the coupling matrix had not been derived exactly; the corrected
derivation (Part II (§§8–12)) reverses the conclusion about which branch of the model survives.
Second, the route-A bound $m_D \le v/\sqrt{2} \simeq 123$ GeV was an arithmetic error:
$v/\sqrt{2} = 174$ GeV, and with $y_\nu \le 1$ the upper end of the fundamental-scale
window widens from $3\times10^{14}$ GeV to about $6\times10^{14}$ GeV.
Third, an error found by adversarial review on 2026-12-24 (D40) is corrected
throughout: §3 (and §6) counted the Higgs doublets as Weyl fermions in the chiral
anomaly coefficients without stating that this is the supersymmetric case
(Higgsinos). The non-supersymmetric enumeration reverses the §3 headline
(2 of 1,507, §3.4), and the title, §0, §0.1, §1.1, §3, §6, §13.2, and the README
now carry the premise explicitly. We list these
because a report that asks to be checked claim by claim should model the behaviour it
requests: if a number here disagrees with your reproduction, that is exactly the kind
of error we want reported, via GitHub Issues.

### 0.3 Provenance and AI assistance

This is AI-assisted exploratory research. The computations, enumerations, and drafts
were produced with a large language model system operating under human direction; the
human author set the questions, the preregistration discipline, and the stop
conditions, and approved each stage. AI assistance is disclosed here rather than
minimized, because it bears on how the report should be read: every quantitative claim
is therefore accompanied by the script that reproduces it (§1.4), and no claim rests on
the authority of the text. The correct way to use this report is to rerun the scripts
and check the derivations, not to trust the prose. Criticism, including of the method,
is explicitly invited.

## 1. Method: preregistered audit

The computations in Part I were run as an audit, not as a search for a favourable
framing. The same discipline was applied, in adapted form, to the model constructions
of Part II: inputs and outputs were accounted before conclusions were drawn, and
assumptions introduced to make a model work were recorded as debts rather than absorbed
into the model's claimed outputs. This section states the rules once, so that each
subsequent section can cite the rule it is applying instead of re-arguing it.

### 1.1 Preregistration: what was fixed, where, and when

Before each computation, the following were fixed in writing: the question; the
ensemble, family, or mechanism class to be tested, with its inclusion criteria; the
definitions of all quantities entering the verdict (generation number, exponent,
observable vector, test statistic); the denominator of every fraction; the pass, fail,
and intermediate thresholds; the sensitivity analyses to be run; the stop conditions;
and the handling of a failure (what would be recorded, and what would not be tried
next). Two preregistrations exist as standalone documents with recorded SHA-256 hashes:

  - `PREREG_vacuum_distribution_v1.md` (SHA-256
  `0e3120aef600e146ea837259005c25afe0da8b48734ffd2e1b942ef8061b33d0`): the original
  design for a generation-number distribution test, including the warning — derived
  from reading Braun–Watari before computing anything — that in their family
  $N_{\rm gen} = 3$ is not on the support at all, so a Gaussian envelope read off at
  $N_{\rm gen}=3$ would be meaningless. It also fixed the rule that probabilities are
  defined only on the explicit support of attainable values.
  - `PREREG_stageB_v2.md` (SHA-256
  `753cea360bc525c4b18f5f994ac28628661560109579857d6c081d8a2f2403cf`), fixed before
  the distribution was computed: the replacement of the F-theory family by the
  completely enumerable heterotic spectral-cover ensemble (Hirzebruch bases $F_r$,
  $r = 0..12$; SU($n$) bundles, $n = 3,4,5$; equal-weight counting), the primary
  statistic $P_3 := P(N'=3)$ in the SU(5) sub-ensemble, the controls (uniform
  distribution on the support; per-$r$ normalization and leave-one-$r$-out;
  minimal-$|\lambda|$ sub-ensemble), and the thresholds: strong pass $P_3 \ge 0.5$ with
  $N'=3$ the mode and a factor $\ge 10$ over the uniform control; weak pass
  $P_3 \ge 0.2$; fail $P_3 < 0.05$. The outcome, $P_3 = 0.00095$, fails by a factor of
  more than 50 below the fail threshold, and the sensitivity analyses (blow-up bases
  included, per-$r$ normalization, leave-one-$r$-out) move it to at most $0.018$.

The remaining tests carry preregistration drafts embedded in the source report that
proposed them, written before the corresponding computation and quoted in the report
that executed it: the charge enumeration (§3) from the charge-origin assessment; the
Higgs-lifetime scenarios (§5) from the monotone-preference assessment, including the
stop condition that scenarios with non-perturbative Yukawas ($y > \sqrt{4\pi}$) are
excluded from the evidence — a condition that did trigger and did remove two scenarios
that would otherwise have counted as support; the six-generation Yukawa Monte Carlo
(§5) with its threshold $S_6 > 3.50$, sample size $2\times10^5$ per mechanism, and
$O(1)$-coefficient distributions; the mass-hierarchy Monte Carlo and neutrino-sector
test with their 12-dimensional observable vector; and the two GS-budget enumerations
(§6) with pass threshold $f \ge 0.5$ and the kill criterion that if fixing the anomaly
conditions from the literature makes the sum-of-squares or sum-of-cubes conditions
disappear, the candidate is rejected on that ground alone. That criterion partially
triggered: the cubic and gravitational conditions do disappear as constraints (the
contributions $C'_X$, $C'_g$ and the level $k_X$ remain free), which is reported in §6
rather than argued away.

We state the limitation of this preregistration plainly: it is internal. The documents
were fixed before the computations and their hashes recorded, and the repository
history makes post-hoc editing visible, but there was no external registry and no
independent party held the documents. A reader who does not trust the timestamps should
therefore treat the thresholds as stated criteria rather than as proven pre-commitments,
and judge the results by the margins: the headline failures are not borderline
($0$ of $137$ in the supersymmetric variant of §3, reversing to $2$ of $1{,}507$
without Higgsinos — a premise error, not a threshold effect, corrected in §3;
$0.00095$ against $0.05$; $0.052$ against $0.5$), so no plausible
threshold adjustment after the fact would have changed the verdicts. The one verdict
that is threshold-sensitive is recorded as inconclusive (§1.2), which is the opposite
of the adjustment a favourable framing would have made.

### 1.2 No post-hoc repair, and the sensitivity-flip rule

After a result was seen, the family, denominator, threshold, charge range, or
observable vector was not changed, and no favourable subset was carved out. Three
consequences of this rule are visible in the results and are worth naming, because each
was a point where a more favourable report was available and was not written.

First, when the F-theory family turned out not to contain $N_{\rm gen}=3$ on its
support, the response fixed in the preregistration was to change the ensemble once, for
stated reasons (complete enumerability, inclusion criteria independent of the observed
generation number), and to record the original family as a calibration result (§2) —
not to search families until one with a large $P_3$ appeared. After the heterotic
ensemble also failed, the statistical-selection line was closed rather than extended
to del Pezzo bases or other ensembles in search of a favourable $P_3$; the exclusion of
del Pezzo bases is recorded as a limitation of §4, not repaired.

Second, when the GS-budget enumeration failed with $\epsilon$ fixed, the
$\epsilon(C_2)$ relation — which exists in the literature (hep-ph/0501071, eq. (8)) and
could in principle have fixed the budget — was not added retroactively to the same
test. It was instead formulated as a new preregistered test, run once, and it also
failed ($f = 0.0522$), for an identifiable reason: the relation is self-cancelling,
because fixing $\epsilon$ through $C_2$ reintroduces through the dilaton the freedom
it removes from the charges. Only after that second failure was the survival-selection
line closed and ED-03 recorded as a confirmed debt (§13.1).

Third, the **sensitivity-flip rule**: if a verdict flipped under a preregistered
sensitivity analysis — a different $O(1)$-coefficient distribution, a different
$\alpha_2^{-1}$, inclusion of blow-up bases, a different fixed-point branch — the
result was recorded as "no conclusion", not as the more favourable branch. This rule
fired three times. The FN/clockwork hierarchy mechanism has main-analysis
$p = 0.0030$ but flips under sensitivity variation, so its typicality verdict is
inconclusive (median $V_{us}/V_{cb} = 5.04$ against the observed $5.5$ is reported as a
descriptive statistic, not as a pass). The stochastic-hierarchy six-generation
exceedance $f = 0.0731$ flips its classification across $O(1)$ distributions, hence
inconclusive, with the bound $f \le 0.124$ under all distributions reported instead.
And in route C, the $y_b^* = 0$ fixed-point branch, which coexists with the physical
branch for $r > 1/12$, changes the relevant/irrelevant counts; branch selection is
therefore carried as the route's largest explicit condition rather than resolved by
fiat. Conversely, where sensitivity analyses did not flip a verdict, the range is
reported with the verdict: the $y_\nu$ suppression factor $0.997$ comes with 26
sensitivity cases spanning $0.90$–$1.00$, and the GS-budget failure is stable across
charge cap, $\epsilon$, top normalization, and $O(1)$ coefficients.

### 1.3 Accounting, sign discipline, and circularity checks

Three further checks were applied to every candidate, in Part I and Part II alike.

**Parameter accounting.** Inputs were counted against observables, with the counting
convention stated each time. In Part II this becomes the explicit tables: route C alone
is 9 predictions and 10 inputs among the 19 SM parameters, and 12 predictions, 10
inputs, 4 unresolved (the PMNS parameters) among 26 including the neutrino sector; the
three A$\times$C resolutions move these counts, on the common denominator 27 of
§12.5, to 9/14/4 (form 1), 12/11/4 with the
three neutrino masses conditional (form 2; 11 under the absorption
assumptions of §12.5, strictly 13–14), and 9/14/4 with the $M_N$ flavour structure
counted among the 14 inputs
(form 3). In all three forms the axion removes $\theta_{\rm QCD}$ from the input list
and $f_a$ enters in its place: the count is unchanged, but an unmeasurable small number
is exchanged for a measurable scale, which is an improvement in falsifiability rather
than in count. A quantity counted as an input in one section is not counted as a
prediction in another; the integration audit (§1.4) checks exactly this.

**Sign and assignment discipline.** A candidate whose sign, branch, or assignment is
assumed rather than derived was graded as having no predictive power for that quantity.
This is why route A's $3 \mid N_{\rm gen}$ is reported together with its price: the
selection is done by the inputs "same 6D chirality for all generations" and "minimal
field content", and dropping them makes $N_{\rm gen} = 2, 4, 5$ consistent. It is also
why the bundle-moduli volume weighting was rejected as a measure candidate: the
per-dimension volume factor $c$ is normalization-dependent rather than a universal
constant, and even optimized it gives $P_3 \le 0.083$ with mode at $N' = 15$.

**Circularity checks.** Any step that used the observed generation number or hierarchy
to select the structure that then "explains" it was flagged and downgraded. The
heterotic ensemble's inclusion criteria were fixed without reference to which bases
admit three-generation models; known three-generation constructions were not used as
samples of a distribution, since they were built by requiring three generations. The
331 model is graded the same way: it forces $N_f = N_c$, but $SU(3)_L$ is chosen by
hand, so the 3 is input at the point of selection. The minimal 331 variant is
effectively closed experimentally; the right-handed-neutrino and economical variants
survive only by giving up TeV-scale predictivity, and are shelved rather than counted
as explanations.

### 1.4 Reproducibility and integration audit

Every quantitative claim in this report is reproduced by a script in `code/`. Most
scripts write their output to a JSON file of the corresponding name in `code/`; seven
(`ed03_premises_calc.py`, `verify1_calc.py`, `mixed_torsion_ahss.py`,
`gamma3_eta.py`, `equivariant_eta.py`, `mutau_geometry_check.py`, and
`radion_coupling_suppression.py`) print to standard output only and write no JSON.
Scripts should be run from inside the `code/` directory (e.g. `cd code && python
charge_enumeration.py`): several write their JSON relative to the working directory,
and `ed03_premises_calc.py` imports a sibling module. The scripts are: `stage_a_braun_watari.py` (§2),
`charge_enumeration.py` (§3), `stage_b_enumerate.py` (§4),
`higgs_lifetime_ratio.py`, `six_gen_yukawa_mc.py`, `mass_hierarchy_mc.py`, and
`neutrino_sector_mc.py` (§5 and the hierarchy assessment),
`gs_budget_enumeration.py` and `epsilon_c2_enumeration.py` with its C helper
`epsilon_c2_enumeration.c` (§6),
`route_a_axion_couplings.py`, `route_b_radion_calc.py`,
`route_c_stability_matrix.py`, and `ac_form1_trajectory.py` (Part II), together with
premise-check scripts (`ed03_premises_calc.py`, `verify1_calc.py`,
`verify2_moduli_volume.py`, `direction_b_sensitivity.py`) and the D-series
decisive-calculation scripts (`critical_surface_trajectory.py`,
`mh_threshold_axion.py`, `z4_anomaly_check.py`, `mixed_torsion_ahss.py`,
`gamma3_eta.py`, `equivariant_eta.py`, `mutau_geometry_check.py`,
`radion_coupling_suppression.py`). The Lean formalization of §7
is in `lean/NoGoCore.lean` (Lean 4.36.0 with Mathlib; compiles without warnings, no
`sorry`, standard axioms only). Recompiling from a bare checkout requires fetching
the Mathlib cache first (`lake exe cache get`, network required); without it,
`lake env lean NoGoCore.lean` fails with `unknown module prefix 'Mathlib'`. The Japanese source reports in `reports/` contain the
full preregistration drafts, the rejected routes with reasons, and the intermediate
assessments; this English report is self-contained for its claims and does not ask the
reader to consult them, but they are the record against which the preregistration
claims of §1.1 can be checked.

Because parts of this work were carried out in parallel lanes and then combined, the
integration step included a seam audit: shared premises, definitions, and accounting
conventions were fixed before the lanes ran, inherited numerical premises were
re-verified rather than copied, and at integration the combined text was checked for
premise conflicts, double counting of inputs and predictions, incompatible assumptions
between sections, and transcription errors in shared quantities. The A$\times$C
neutrino conflict is itself a product of that audit: routes A and C are each internally
consistent, and only the integration step forced the observation that their neutrino
predictions cannot both be counted in a combined model. The first two corrections in §0.2
were likewise caught by re-derivation during integration, not by external review; the
third (the unstated Higgsino premise) was caught only by the later adversarial review
(D40), which is itself evidence that the integration audit was incomplete. We
do not claim the audit is complete, only that it was performed and that its findings
are reported rather than smoothed over.

Challenges to preregistration integrity, to the accounting conventions, and to any
individual derivation are as welcome as physics challenges. The falsification condition
for the method itself is simple: a demonstration that a threshold, denominator, or
family was in fact changed after its result was seen, or that a script does not produce
the number attributed to it.


# Part I. Preregistered audits: negative results

## 2. A missing $(25/2)n$ term in Braun–Watari eq. (10), and what the
Gaussian envelope does and does not say

**Premise (cited).** Braun & Watari (arXiv:1408.6156; companion
arXiv:1408.6167) estimate the distribution of the generation number
$N_{\rm gen}$ in F-theory flux vacua on the base
$B_3 = \mathbb{P}[\mathcal{O}_{\mathbb{P}^2} \oplus
\mathcal{O}_{\mathbb{P}^2}(n)]$, $n = -3, \dots, 3$, finding an
approximately Gaussian envelope $\exp(-5c\,N_{\rm gen}^2)$ for the vacuum
index. That construction and that result are theirs. What we claim here
is only (i) an internal arithmetic inconsistency in their eq. (10),
identified by an integrality check, and (ii) a recomputation of what
the envelope implies on the actual support of $N_{\rm gen}$ in this
family. This section is a calibration of method, preregistered as such
(`reports/PREREG_vacuum_distribution_v1.md` §3.1); it is not evidence
for or against any selection mechanism for three generations.

### 2.1 Definitions and inputs

The inputs are only the equations and tables as printed. The quantities
we use are:

- $K$, the dimension of the flux lattice entering the index estimate,
  computed in the paper from Hodge numbers as
  $$K = 2 + 2m + h^{2,2}_{H*}, \qquad m = h^{3,1}_* .$$
- $\chi/24$, with $\chi$ the Euler number of the fourfold, tabulated in
  Table 6 of the companion paper.
- A flux parameter $\lambda \in \tfrac12 + \mathbb{Z}$ (the quantization
  is the paper's), related to the generation number by
  $$N_{\rm gen} = -(18-n)(3-n)\,\lambda .$$
- The D3-charge bound remaining for mobile D3-branes,
  $$L_* = \frac{\chi}{24} - \frac{(G_{\rm fix})^2}{2}
        = \frac{\chi}{24} - c_L N_{\rm gen}^2,
        \qquad c_L = \frac{5}{2(18-n)(3-n)},$$
  where the second equality follows by substituting
  $N_{\rm gen} = -(18-n)(3-n)\lambda$ into
  $(G_{\rm fix})^2/2 = \tfrac52 (18-n)(3-n)\lambda^2$. Physical vacua
  require $L_* \ge 0$, and $L_*$ is a D3 charge, hence an integer.
  $L_*^{\max}$ is the value at the smallest $|\lambda| = 1/2$:
  $$L_*^{\max} = \frac{\chi}{24} - \frac{5(18-n)(3-n)}{8}.$$
- The index weight, in the saddle-point (replacement) approximation
  used in the paper,
  $$W = \exp\!\big(f(L_*)\big), \qquad
    f(L) = L \ln\frac{\sqrt{2\pi}\,K}{L},$$
  and its Gaussian approximation, eq. (11) of the paper,
  $$\ln W \;\approx\; \frac{K}{6} - 5c_L N_{\rm gen}^2 .$$

To avoid using a table to "reproduce" itself, the cross-checks were
kept independent: $K$ was recomputed from the tabulated Hodge numbers
$h^{3,1}_*$ and $h^{2,2}_{H*}$; $L_*^{\max}$ was recomputed from the
companion paper's $\chi/24$ and $(G_{\rm fix})^2/2$; and the constant
term of eq. (10) was compared against $\chi/24$ separately
(`code/stage_a_braun_watari.py`, `code/stage_a_results.json`; source:
`reports/STAGE_A_REPORT.md`).

### 2.2 The tables are internally consistent; eq. (10) is not

Recomputing $K = 2 + 2h^{3,1}_* + h^{2,2}_{H*}$ reproduces Table 1 of
arXiv:1408.6156 for every $n = -3, \dots, 3$, and Table 2 ($n=0$; no
gauge group / SU(5) / SO(10)) as well. Recomputing
$L_*^{\max} = \chi/24 - 5(18-n)(3-n)/8$ from Table 6 of the companion
reproduces the tabulated $L_*^{\max}$ for every $n = -3, \dots, 2$.
(As a side check, the SU(5) statistical cost in Table 2 is
$\Delta K = 19716 - 12953 = 6763$, so
$\exp(-\Delta K/6) = 10^{-489.5}$; the paper's "of order $e^{-1000}$"
is correct as an order of magnitude in the exponent.)

Eq. (10) as printed reads
$$L_* = \frac{2163}{4} + \frac{125}{8}n(n+7)
        - \frac{5N_{\rm gen}^2}{2(18-n)(3-n)} .$$
Its constant term must equal $\chi/24$ if it is to agree with the
definition $L_* = \chi/24 - c_L N_{\rm gen}^2$ and with Table 6. It
does not. The six tabulated values of $\chi/24$ are reproduced exactly
by the quadratic
$$\frac{\chi}{24} = \frac{2163}{4} + \frac{125}{8}n^2 + \frac{975}{8}n
\qquad (n = -3, \dots, 2),$$
and subtracting,
$$\underbrace{\frac{2163}{4} + \frac{125}{8}n(n+7)}_{\text{eq.~(10) constant}}
\;-\; \frac{\chi}{24}
= \frac{125n(n+7) - 125n^2 - 975n}{8}
= -\frac{25}{2}n .$$
The two agree only at $n = 0$:

| $n$ | $h^{3,1}_*$ | $h^{2,2}_{H*}$ | $K$ | $\chi/24$ (Table 6) | eq. (10) constant | difference | $L_*^{\max}$ |
|---|---|---|---|---|---|---|---|
| $-3$ | 1249 | 5057 | 7557 | $1263/4$ | $1413/4$ | $+75/2$ | 237 |
| $-2$ | 1423 | 5755 | 8603 | $719/2$ | $769/2$ | $+25$ | 297 |
| $-1$ | 1723 | 6955 | 10403 | $869/2$ | $447$ | $+25/2$ | 387 |
| $0$ | 2148 | 8655 | 12953 | $2163/4$ | $2163/4$ | $0$ | 507 |
| $1$ | 2698 | 10855 | 16253 | $2713/4$ | $2663/4$ | $-25/2$ | 657 |
| $2$ | 3373 | 13555 | 20303 | $847$ | $822$ | $-25$ | 837 |
| $3$ | 4173 | 16756 | 25104 | — | — | — | $[1047]$ |

($n = 3$ is degenerate: $3 - n = 0$, eq. (10) is singular, and only
$N_{\rm gen} = 0$ occurs.)

Which side is correct is decided by integrality. On the support,
$|N_{\rm gen}| = (18-n)(3-n)(2k+1)/2$ for integer $k \ge 0$, so with
the $\chi/24$ side,
$$8L_* = 4326 + 125n^2 + 975n - 5(18-n)(3-n)(2k+1)^2 .$$
Since $(2k+1)^2 \equiv 1 \pmod 8$ and
$5(18-n)(3-n) = 270 - 105n + 5n^2$,
$$8L_* \equiv 4326 + 125n^2 + 975n - (270 - 105n + 5n^2)
       = 4056 + 120n^2 + 1080n \equiv 0 \pmod 8,$$
so $L_*$ is an integer at every point of the support, as a D3 charge
must be. With eq. (10) as printed, every value is shifted by
$-25n/2$: for odd $n \ne 0$ ($n = -3, -1, 1$) $L_*$ is then
half-integral on the whole support, which is impossible; for even
$n \ne 0$ ($n = \pm2$) $L_*$ remains integral but is shifted by
$\mp 25$ relative to Table 6, contradicting the tabulated
$L_*^{\max}$ (e.g. $812$ instead of $837$ at $n = 2$). Either way,
eq. (10) as printed cannot be reconciled with the tables. We therefore
judge that **eq. (10) (and eqs. (278)–(279) of the companion paper) is
missing a $+(25/2)n$ term** in its constant. The support itself — the
set of reachable $|N_{\rm gen}|$ — is the same under either version,
because the shift does not move any point across the $L_* \ge 0$
boundary in this family. Whether an author correction or erratum
exists is unverified; we found none, which is not proof of absence.

### 2.3 The support: $|N_{\rm gen}| = 3$ does not occur

The reachable values are fixed by two conditions only:
$\lambda \in \tfrac12 + \mathbb{Z}$ and $L_* \ge 0$, i.e.
$$|N_{\rm gen}| = \frac{(18-n)(3-n)}{2}\,(2k+1), \quad k = 0, 1, 2, \dots,
\qquad c_L N_{\rm gen}^2 \le \frac{\chi}{24}.$$
Enumerating (with the $\chi/24$ side, per §2.2):

| $n$ | $c_L$ | reachable $|N_{\rm gen}|$ | $L_*$ on the support | $\log_{10}$ of next/minimum weight ratio |
|---|---|---|---|---|
| $-3$ | $5/252 \approx 0.0198$ | $\{63\}$ | $\{237\}$ | — (one point) |
| $-2$ | $1/40 = 0.025$ | $\{50\}$ | $\{297\}$ | — (one point) |
| $-1$ | $5/152 \approx 0.0329$ | $\{38, 114\}$ | $\{387, 7\}$ | $-682.6$ |
| $0$ | $5/108 \approx 0.0463$ | $\{27, 81\}$ | $\{507, 237\}$ | $-409.5$ |
| $1$ | $5/68 \approx 0.0735$ | $\{17, 51, 85\}$ | $\{657, 487, 147\}$ | $-241.4$ |
| $2$ | $5/32 = 0.156$ | $\{8, 24, 40, 56, 72\}$ | $\{837, 757, 597, 357, 37\}$ | $-109.7$ |
| $3$ | — | $\{0\}$ | — | — |

Three consequences. First, the minimum reachable $|N_{\rm gen}|$ is
already $\ge 8$ for $n \le 2$, so $|N_{\rm gen}| = 3$ is unreachable in
this family, and $0$ is unreachable except at $n = 3$. Hence
$P(|N_{\rm gen}| = 3) = 0$ here by support: this family neither
explains three generations nor counts against them, and it cannot be
used as a sample for statistical selection of $N_{\rm gen} = 3$.
Second, the only support point inside the paper's stated range
$|N_{\rm gen}| \lesssim 10$ is $|N_{\rm gen}| = 8$ at $n = 2$. Third,
normalizing the index weight $W = \exp(f(L_*))$ on the support — the ratios in the
table are $\log_{10} W$ differences computed from the tabulated $L_*$ values and
$K$ via $f(L)=L\ln(\sqrt{2\pi}K/L)$; they are hand-derived from
`code/stage_a_results.json` quantities rather than stored under a dedicated JSON
key, and were recomputed by hand in review (D40) — (the
$\pm$ signs contribute a common factor 2, which cancels), the
distribution is degenerate at the minimum reachable $|N_{\rm gen}|$:
the next point is suppressed by $10^{-109.7}$ or more. The "Gaussian
distribution" is thus an envelope describing astronomically large
weight ratios between widely separated allowed values; it is not a
probability distribution over generation numbers in any usable sense.
If statistical selection is to mean anything in such a family, the
question is not the shape of the envelope but why the minimum
reachable $|N_{\rm gen}|$ — a quantization and geometry datum — takes
the value it does.

### 2.4 Eq. (11) is quantitatively crude

Expanding $f(L) = L\ln(\sqrt{2\pi}K/L)$ about $L_0 = \chi/24$ with
$L = L_0 - c_L N^2$,
$$f(L_0 - c_L N^2) = f(L_0) - c_L f'(L_0)\,N^2 + O(N^4),
\qquad f'(L) = \ln\frac{\sqrt{2\pi}K}{L} - 1 .$$
For this family $f'(L_0) = 3.094$–$3.096$ for all $n = -3, \dots, 2$
(the ratio $K/L_0$ is nearly constant), so the effective suppression
coefficient is $\approx 3.09\,c_L$, whereas eq. (11) uses $5c_L$:
the Gaussian form overestimates the suppression by a factor
$5/3.09 \approx 1.6$ in the coefficient. It also underestimates the
prefactor: $f(L_0) - K/6$ ranges from $33$ to $85$ in log-weight. The
total error, $f(L_*(N)) - (K/6 - 5c_L N^2)$, computed from the same $K$ and
$\chi/24$ values (likewise not stored under a dedicated JSON key; hand-recomputed
in review, D40), is:

| $n$ | $N = 0$ | $N = 10$ | $N = $ minimum reachable $|N_{\rm gen}|$ |
|---|---|---|---|
| $-3$ | $+33.2$ | $+37.0$ | $+172.6$ |
| $-2$ | $+38.0$ | $+42.7$ | $+151.3$ |
| $-1$ | $+45.3$ | $+51.5$ | $+133.1$ |
| $0$ | $+55.6$ | $+64.4$ | $+118.8$ |
| $1$ | $+68.9$ | $+82.9$ | $+109.0$ |
| $2$ | $+85.3$ | $+114.9$ | $+104.3$ |

Even for relative weights the error at $N = 10$ is $4$–$30$ in
log-weight. Eq. (11) is an order-of-magnitude device, not a formula
for numerical distribution work; the support must be exhibited and
$f(L_*)$ evaluated directly. Note also that $c_L$ itself is
$0.020$–$0.156$ in this family (and $5c_L$ is $0.099$–$0.78$), so the
paper's description of $c$ as order unity does not hold for its own
examples.

The cost of misreading the envelope as a distribution is concrete.
Normalizing $\exp(-5c_L N^2)$ over all integers $N$ — values that
mostly do not occur — assigns $P(|N| = 3) = 0.0009$–$0.146$ and
$P(N = 0) = 0.18$–$0.50$ depending on $n$, where the correct values on
the support are both $0$ (except $P(0) = 1$ at $n = 3$). A reader who
quotes a probability for three generations from this envelope is
assigning up to $\sim$15% probability to vacua that do not exist in
the family.

**Limits.** Hodge numbers and intersection forms were not
independently recomputed; the arithmetic above starts from the printed
tables. The weight is a vacuum-index estimate, not a vacuum count; the
$\int \rho_I \approx 1$ assumption and the continuum/saddle-point
errors are the paper's and were not assessed. The missing-term
judgment rests on integrality plus consistency with Table 6; an
unpublished correction would supersede it.

**Falsification.** Exhibit an erratum, or a reading of eq. (10) under
which $L_*$ is integral on the support for odd $n$ and agrees with
Table 6 for even $n \ne 0$; or show that the Table 6 values, not
eq. (10), are the erroneous side.

## 3. 0 of 137 with Higgsinos, 2 of 1,507 without: SU(5) relations plus
full anomaly cancellation and $m_b/m_t$

**Premise made explicit (correction, D40).** The anomaly coefficients below count
the Higgs doublets $H_u, H_d$ as Weyl fermions. That is the **supersymmetric**
case: only Higgsinos contribute to chiral anomalies; scalar Higgs doublets do
not. The original text did not state this premise, and the headline result
depends on it entirely. This section therefore reports both variants:
supersymmetric (Higgsino contributions included; the preregistered enumeration
as run) and non-supersymmetric (Higgs contributions removed; same enumeration
space, same RMS criterion, recomputed in review). The analytic obstruction of
§3.5 holds only in the supersymmetric variant.

**Premises (cited).** Froggatt–Nielsen (FN) charges with
$\epsilon \approx 0.22$ reproduce mass and mixing orders of magnitude
for suitable assignments, and anomaly cancellation constrains but does
not uniquely fix such assignments — classifications in the literature
leave many viable assignments. Green–Schwarz (GS) cancellation of an
anomalous $U(1)$ is classical string phenomenology
(arXiv:hep-ph/9403338, arXiv:hep-ph/0501071). None of that is claimed
here. Our question was narrower and was fixed in advance
(preregistration: `reports/CHARGE_ORIGIN.md` §3): if SU(5) relations
are imposed — reducing the charges to 8 integers, 9 inputs with
$\epsilon$, against 11 observables (8 distinct exponent predictions; §3.6
on why this is not an accounting advantage) — does anomaly cancellation then
*force* the assignment? In the supersymmetric variant, no, in both
directions: full cancellation admits no assignment reproducing the orders,
and the GS-ratio condition admits too many without a common prediction for
unused observables. In the non-supersymmetric variant full cancellation
admits exactly two order-reproducing assignments, so the forcing question
has the opposite answer at the level of counts, subject to the accounting
caveats of §3.6. The enumeration is complete in both variants, and the
supersymmetric result has a one-line analytic proof.

### 3.1 Setup: charges, exponents, observables

Matter of generation $i = 1, 2, 3$ sits in SU(5) multiplets
$\mathbf{10}_i = (Q, u^c, e^c)_i$ and
$\bar{\mathbf{5}}_i = (d^c, L)_i$ with $U(1)_F$ charges $x_i$ and
$y_i$; the Higgs doublets $H_u, H_d$ carry charges $h_u, h_d$. All
charges are integers with $|q| \le 5$. Generations are labelled by
mass, imposed as monotonicity
$$x_1 \ge x_2 \ge x_3, \qquad y_1 \ge y_2 \ge y_3,$$
and the top Yukawa is unsuppressed, imposed as the normalization
$2x_3 + h_u = 0$, i.e. $h_u = -2x_3$. Right-handed neutrinos
$\nu^c$ with integer charges $z_i$, $|z_i| \le 5$, $0$ to $3$ of them,
are allowed where stated below; their charges count as extra inputs
in the accounting (§3.5).

Yukawa entries scale as
$$Y^u_{ij} \sim \epsilon^{\,x_i + x_j + h_u}, \qquad
  Y^d_{ij} \sim \epsilon^{\,x_i + y_j + h_d}, \qquad
  Y^e = (Y^d)^{\mathsf T}\ \text{in exponents (SU(5) relation)},$$
with $\epsilon = 0.22$ fixed (sensitivity: $0.15$, $0.30$). For such
factorized textures the singular-value exponents are, in generation
order, $2x_i + h_u$ (up sector) and $x_i + y_i + h_d$ (down and
charged-lepton sectors, identical by the SU(5) relation), and
$\sin\theta_{ij} \sim \epsilon^{\,x_i - x_j}$ for $i < j$. These
implementation choices, where the preregistration was silent, were
fixed to the standard forms before computing. The 11 observables are
8 mass ratios and 3 CKM sines ($\cos\delta$ is not fixed by exponents
and was excluded in advance). Writing each observable as
$\epsilon^{e_k}$, the predicted exponents are

$$\begin{aligned}
e(m_u/m_t) &= 2(x_1 - x_3), &
e(m_c/m_t) &= 2(x_2 - x_3),\\
e(m_d/m_b) = e(m_e/m_\tau) &= (x_1 + y_1) - (x_3 + y_3),\\
e(m_s/m_b) = e(m_\mu/m_\tau) &= (x_2 + y_2) - (x_3 + y_3),\\
e(m_b/m_t) = e(m_\tau/m_t) &= (x_3 + y_3 + h_d) - (2x_3 + h_u),\\
e(\sin\theta_{12}) &= x_1 - x_2, &
e(\sin\theta_{23}) &= x_2 - x_3, &
e(\sin\theta_{13}) &= x_1 - x_3 .
\end{aligned}$$

Note the SU(5) identifications: 11 observables but only 8 distinct
predicted exponents. The observed values (PDG round numbers, as in
`reports/MASS_HIERARCHY_MC.md`: $m_u = 0.0022$, $m_c = 1.27$,
$m_t = 172.7$, $m_d = 0.0047$, $m_s = 0.093$, $m_b = 4.18$,
$m_e = 0.000511$, $m_\mu = 0.10566$, $m_\tau = 1.777$ GeV;
$\sin\theta_{12} = 0.225$, $\sin\theta_{23} = 0.041$,
$\sin\theta_{13} = 0.0037$) give observed exponents
$e_k^{\rm obs} = \ln(\text{observable})/\ln\epsilon$ at
$\epsilon = 0.22$:

| observable | $m_u/m_t$ | $m_c/m_t$ | $m_d/m_b$ | $m_s/m_b$ | $m_e/m_\tau$ | $m_\mu/m_\tau$ | $m_b/m_t$ | $m_\tau/m_t$ | $\sin\theta_{12}$ | $\sin\theta_{23}$ | $\sin\theta_{13}$ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $e^{\rm obs}$ | 7.44 | 3.24 | 4.48 | 2.51 | 5.39 | 1.86 | 2.46 | 3.02 | 0.99 | 2.11 | 3.70 |

"Reproduces the orders" was defined in advance as RMS error below
$0.5$ dex,
$$\mathrm{RMS} = \sqrt{\frac{1}{11}\sum_{k=1}^{11}
\big(e_k \log_{10}\epsilon - \log_{10} \text{obs}_k\big)^2}\;<\;0.5,$$
the $0.5$ dex being the allowance for unknown $O(1)$ coefficients.
Verdict criteria, also fixed in advance: strong pass, $\le 3$
order-reproducing assignments up to symmetry (in the minimal-maximum-charge class);
weak pass, $\le 20$ with a common prediction for unused observables;
fail, $0$ assignments (SU(5) relations too strong) or $\ge 21$
(degeneracy too large to be a prediction). Changing the charge range,
$\epsilon$, or the RMS threshold after seeing results, adding exotic
fields to manufacture solutions, and sector-dependent $\epsilon$ were
prohibited in advance.

### 3.2 Anomaly coefficients and their exact reduction

All fermions are left-handed Weyl fields. The Higgs rows are Higgsinos and
are present only in the supersymmetric variant; in the non-supersymmetric
variant $H_u, H_d$ are scalars, carry the same $U(1)_F$ charges $h_u, h_d$
for the Yukawa exponents, and contribute nothing to any coefficient below:

| field | SU(3)$\times$SU(2) | $Y$ | $U(1)_F$ charge | components |
|---|---|---|---|---|
| $Q_i$ | $(\mathbf 3, \mathbf 2)$ | $+1/6$ | $x_i$ | 6 |
| $u^c_i$ | $(\bar{\mathbf 3}, \mathbf 1)$ | $-2/3$ | $x_i$ | 3 |
| $e^c_i$ | $(\mathbf 1, \mathbf 1)$ | $+1$ | $x_i$ | 1 |
| $d^c_i$ | $(\bar{\mathbf 3}, \mathbf 1)$ | $+1/3$ | $y_i$ | 3 |
| $L_i$ | $(\mathbf 1, \mathbf 2)$ | $-1/2$ | $y_i$ | 2 |
| $\tilde H_u$ (Higgsino; SUSY variant only) | $(\mathbf 1, \mathbf 2)$ | $+1/2$ | $h_u$ | 2 |
| $\tilde H_d$ (Higgsino; SUSY variant only) | $(\mathbf 1, \mathbf 2)$ | $-1/2$ | $h_d$ | 2 |
| $\nu^c$ (if present) | $(\mathbf 1, \mathbf 1)$ | $0$ | $z$ | 1 each |

With the conventions
$A_{SU(3)^2U(1)_F} = \sum_{\text{colour triplets}} \tfrac12 q$
(counting weak components),
$A_{SU(2)^2U(1)_F} = \sum_{\text{weak doublets}} \tfrac12 q$
(counting colour components),
$A_{U(1)_Y^2U(1)_F} = \sum (\text{components})\, Y^2 q$,
$A_{U(1)_YU(1)_F^2} = \sum (\text{components})\, Y q^2$,
$A_{U(1)_F^3} = \sum (\text{components})\, q^3$,
$A_{\rm grav} = \sum (\text{components})\, q$,
direct substitution from the table gives, with
$S = \sum_i (3x_i + y_i)$ and $H = h_u + h_d$:

- $A_{SU(3)^2U(1)_F} = \sum_i \big(x_i + \tfrac12 x_i + \tfrac12 y_i\big)
  = S/2$, since $Q_i$ contributes two weak components at $\tfrac12 x_i$
  each, $u^c_i$ contributes $\tfrac12 x_i$, $d^c_i$ contributes
  $\tfrac12 y_i$.
- $A_{SU(2)^2U(1)_F} = \sum_i \big(\tfrac32 x_i + \tfrac12 y_i\big)
  + \tfrac12(h_u + h_d) = (S + H)/2$, since $Q_i$ contributes three
  colour components at $\tfrac12 x_i$ each.
- $A_{U(1)_Y^2U(1)_F} = (5S + 3H)/6$: per generation the $x_i$
  coefficient is $6\cdot\tfrac1{36} + 3\cdot\tfrac49 + 1 = \tfrac52
  = 5\cdot 3/6$, the $y_i$ coefficient is
  $3\cdot\tfrac19 + 2\cdot\tfrac14 = \tfrac56$, and the Higgs
  coefficient is $2\cdot\tfrac14 = \tfrac12 = 3/6$ per unit of $H$.
- $A_{U(1)_YU(1)_F^2} = h_u^2 - h_d^2$: the matter contributions cancel
  generation by generation, since for $x_i$,
  $6\cdot\tfrac16 - 3\cdot\tfrac23 + 1 = 0$, and for $y_i$,
  $3\cdot\tfrac13 - 2\cdot\tfrac12 = 0$; only the Higgs terms
  $2\cdot\tfrac12 h_u^2 - 2\cdot\tfrac12 h_d^2$ survive.
- $A_{U(1)_F^3} = 10\sum_i x_i^3 + 5\sum_i y_i^3 + 2h_u^3 + 2h_d^3
  + \sum z^3$ and
  $A_{\rm grav} = 10\sum_i x_i + 5\sum_i y_i + 2h_u + 2h_d + \sum z$,
  by component counting ($10$ components carry $x_i$, $5$ carry $y_i$).

The script computes the coefficients from the field table in exact
rational arithmetic; the reductions above are the check, and they
agree. The consequences are exact:

- **Full cancellation** of the four mixed anomalies is equivalent to
  $S = 0$ and $H = 0$: $A_{SU(3)} = 0$ gives $S = 0$, then
  $A_{SU(2)} = 0$ gives $H = 0$, whereupon $A_{U(1)_Y^2U(1)_F} = 0$
  automatically and $h_u^2 = h_d^2$ makes
  $A_{U(1)_YU(1)_F^2} = 0$ automatically. With the top normalization,
  $h_u = -2x_3$ and $h_d = 2x_3$.
- **GS-ratio condition** $A_{SU(3)} = A_{SU(2)} = A_{U(1)_Y^2U(1)_F}/(5/3)$
  is equivalent to $H = 0$ alone: $A_{SU(3)} = A_{SU(2)}$ is
  $S/2 = (S+H)/2$, i.e. $H = 0$; and
  $A_{U(1)_Y^2U(1)_F} = \tfrac53 A_{SU(3)}$ is $(5S + 3H)/6 = 5S/6$,
  i.e. $H = 0$ again. The GS condition therefore imposes exactly one
  linear constraint in this charge parametrization, and $S$ — the
  combination that will matter below — is left completely free.

In the **non-supersymmetric variant** the Higgs terms drop out:
$A_{SU(3)^2U(1)_F} = S/2$, $A_{SU(2)^2U(1)_F} = S/2$,
$A_{U(1)_Y^2U(1)_F} = 5S/6$, and $A_{U(1)_YU(1)_F^2} = 0$ identically
(matter cancels generation by generation). Full cancellation of the four
mixed anomalies is then equivalent to $S = 0$ alone; $H = h_u + h_d$ is
unconstrained, so with the top normalization $h_u = -2x_3$ while $h_d$
remains a free integer in range. This single unconstrained charge is what
reverses the headline: $e_b = x_3 + y_3 + h_d$ can be made positive.

Four variants were enumerated in the supersymmetric case, plus the
non-supersymmetric full-cancellation variant (a$'$) in review: (a) full cancellation, the primary
analysis — mixed anomalies zero and $0$–$3$ right-handed neutrinos
(with $|z| \le 5$) chosen to cancel $A_{U(1)_F^3}$ and $A_{\rm grav}$,
an assignment counting once if any such $z$ exists, with the minimal
number recorded; (b) GS-ratio only, the preregistered sensitivity
analysis; (b2) GS-ratio plus $A_{U(1)_YU(1)_F^2} = 0$ plus
right-handed-neutrino cancellation of the cubic and gravitational
anomalies, as a reference variant (note $A_{U(1)_YU(1)_F^2} = 0$ is
automatic once $H = 0$, so (b2) is $H = 0$ plus cubic/gravitational
cancellability); and a no-anomaly-condition control.

### 3.3 Enumeration space and completeness

Monotonicity removes generation permutations. A monotonic triple with
values in $\{-5, \dots, 5\}$ is a combination with repetition:
$\binom{11 + 3 - 1}{3} = \binom{13}{3} = 286$ triples, for $x$ and for
$y$ alike. The normalization $h_u = -2x_3$ with $|h_u| \le 5$ forces
$x_3 \in \{-2, -1, 0, 1, 2\}$; counting monotonic triples by their
smallest entry, $\sum_{x_3=-2}^{2} \binom{7 - x_3}{2}
= 36 + 28 + 21 + 15 + 10 = 110$ admissible $x$ triples. With $286$
$y$ triples and $11$ values of $h_d$, the space is
$$110 \times 286 \times 11 = 346{,}060$$
assignments, matching the script's enumeration count exactly. Charge
sign reversal is not a symmetry under monotonicity plus normalization,
so no further quotient was taken. The enumeration is exhaustive over
the preregistered space; there is no sampling error
(`code/charge_enumeration.py`, `code/charge_enumeration_results.json`;
source: `reports/CHARGE_ENUMERATION.md`).

### 3.4 Results

| Variant | Assignments satisfying conditions | Reproducing orders (RMS $< 0.5$ dex) | Best RMS |
|---|---|---|---|
| (a) Full cancellation, SUSY (primary as run) | 137 | **0** | 2.00 dex |
| (a$'$) Full cancellation, non-SUSY (review recomputation) | 1,507 | **2** | 0.432 dex |
| (b) GS-ratio only (sensitivity) | 31,460 | **34** | 0.34 dex |
| (b2) GS-ratio + remaining cancellation (reference) | 569 | **0** | 1.57 dex |
| No anomaly condition (control) | 346,060 | 411 | 0.34 dex |

In the supersymmetric variant the primary analysis has *none*. For the
GS sensitivity analysis the preregistered criteria must be applied as
written — up to symmetry, with a common prediction for unused observables
required for a weak pass. The 34 assignments collapse to 14 exponent
patterns: above the strong-pass bound ($14 > 3$), below the weak-pass count
bound ($14 \le 20$), so the weak-pass verdict turns on the common-prediction
condition. It is not met: the exponents common to all 14 patterns
($e_c = 4$, $e(\sin\theta_{23}) = 2$) are among the fitted observables,
while the unused observables (lepton mixing angles and phase) are not
determined by the exponent patterns under the SU(5) relations. The GS
variant therefore fails the weak-pass criterion explicitly, not merely by
raw count; the earlier phrasing "both fail conditions trigger ($34 \ge 21$)"
applied the count bound to the wrong quantity and is withdrawn.

In the non-supersymmetric variant (a$'$), full cancellation admits 1,507
assignments, of which exactly **2** reproduce the orders: both have
$x = (2, 0, -2)$, $y = (0, 0, 0)$, $h_u = 4$, no right-handed neutrinos
needed, and $h_d = 5$ (RMS $0.432$ dex, exponents
$8,4,4,2,4,2,3,3,2,2,4$) or $h_d = 4$ (RMS $0.474$ dex, $e_b = 2$ in place
of $3$). The count 2 is within the preregistered strong-pass bound
($\le 3$ up to symmetry) as a count; whether it is a pass in substance is
the accounting question of §3.6, and the $\epsilon$ sensitivity is not
stable (0, 2, 1 order-reproducing assignments at
$\epsilon = 0.15/0.22/0.30$). The recomputation was performed independently
of the original script's field table (matter-only coefficients, $S=0$
reduction) and cross-checked by brute-force substitution; the two
assignments and the total 1,507 agree.
Sensitivity in $\epsilon$: the counts of order-reproducing assignments
at $\epsilon = 0.15 / 0.22 / 0.30$ are $0/0/0$ for (a), $0/2/1$ for
(a$'$), $9/34/49$ for (b), and $0/0/0$ for (b2). The supersymmetric
conclusion is $\epsilon$-independent (and §3.5 shows why it must be); the GS count
moves by a factor of five across the sensitivity range and is not a
stable prediction. The control shows the RMS criterion is not
unattainable in this space — 411 assignments pass with no anomaly
condition, best RMS $0.34$ dex, the same best value as variant (b) —
so the zeros in (a) and (b2) are caused by the anomaly conditions — in
(a), specifically by the Higgsino contribution forcing $H = 0$ — not
by the scoring.

The 34 assignments in (b) overstate the degeneracy in one way and
understate it in another. They include duplicates under the shift
$$(x_i, y_i, h_u, h_d) \to (x_i + t,\; y_i - 3t,\; h_u - 2t,\; h_d + 2t),
\qquad t \in \mathbb{Z},$$
which preserves every exponent in §3.1 (each $x_i - x_j$ is unchanged,
$(x_i + y_i) - (x_3 + y_3)$ changes by $(t - 3t) - (t - 3t) = 0$, and
$e(m_b/m_t)$ changes by $(t - 3t + 2t) - (2t - 2t) = 0$), preserves
$H$, and preserves $S$; distinct exponent patterns among the 34 number
14. Even after this quotient the count is far above the $\le 3$ strong
pass threshold, the minimal maximum charge among the 34 is $4$ (no
unique minimal class), the count's $\epsilon$-instability above
remains, and no common prediction for unused observables exists, so the
weak-pass criterion fails as recorded above. Variant (b2) is instructive: restoring cubic and
gravitational cancellability on top of $H = 0$ already removes all 34,
leaving 569 assignments with best RMS $1.57$ dex. The GS condition is
too weak by itself, and every strengthening we tested in the
supersymmetric frame is too strong; the non-supersymmetric full-cancellation
variant (a$'$) is the intermediate case the original text missed, and it
admits two assignments.

### 3.5 The analytic obstruction (supersymmetric variant only): $e_b \le 0$

The zero in variant (a) is not a numerical accident of the charge
bound. Under full cancellation, $S = 0$, i.e.
$\sum_i y_i = -3\sum_i x_i$, and $H = 0$ with the normalization gives
$h_u = -2x_3$, $h_d = 2x_3$. The $m_b/m_t$ exponent is then
$$e_b \;=\; (x_3 + y_3 + h_d) - (2x_3 + h_u) \;=\; y_3 + 3x_3 .$$
Monotonicity $y_1 \ge y_2 \ge y_3$ gives $y_3 \le \tfrac13\sum_i y_i$,
and $S = 0$ gives $\tfrac13 \sum_i y_i = -\sum_i x_i$. Hence
$$e_b \;\le\; 3x_3 - \sum_i x_i
\;=\; -\big[(x_1 - x_3) + (x_2 - x_3)\big] \;\le\; 0,$$
the last step by monotonicity of $x$. Full cancellation pushes $b$
(and, by the SU(5) relation, $\tau$) to the heavy side of the top:
$e_b \le 0$ means $m_b \gtrsim m_t$ at the level of exponents, against
the observed $e^{\rm obs}(m_b/m_t) = 2.46$ and
$e^{\rm obs}(m_\tau/m_t) = 3.02$, with both observables forced to the
same exponent $e_b$. The two errors alone bound the RMS from below:
for $e_b \le 0$ the dex errors are at least
$|\log_{10}(m_b/m_t)| = 1.62$ and $|\log_{10}(m_\tau/m_t)| = 1.99$
(attained at $e_b = 0$, and independent of $\epsilon$, since at
$e_b = 0$ the prediction is $1$ regardless of $\epsilon$), so
$$\mathrm{RMS} \;\ge\; \sqrt{\frac{1.62^2 + 1.99^2}{11}} \;\approx\; 0.77\ \text{dex}
\;>\; 0.5\ \text{dex},$$
for every assignment satisfying full cancellation. (Both observables
are needed for this bound: $m_b/m_t$ alone gives only
$\sqrt{1.62^2/11} \approx 0.49$ dex. It is the SU(5) identification
$e(m_b/m_t) = e(m_\tau/m_t)$ combined with $S = 0$ that closes the
trap.) The enumeration's best RMS in variant (a), $2.00$ dex, is well
above this floor; the best assignment found,
$x = (1, -1, -1)$, $y = (2, 1, 0)$, $h_u = 2$, $h_d = -2$, has
$e_b = -3$, illustrating the overshoot.

The proof uses only $S = 0$, $H = 0$, the normalization, and
monotonicity. The hypothesis $H = 0$ is exactly the Higgsino contribution:
without it $h_d$ is free, $e_b = x_3 + y_3 + h_d$ is unconstrained by the
argument, and the two assignments of variant (a$'$) have $e_b = 3$ and $2$. It is therefore independent of the charge bound
$|q| \le 5$, of integrality (it holds for real charges), of
$\epsilon$, and of the right-handed-neutrino charges — allowing them
without bound does not change the conclusion, since they enter only
the cubic and gravitational conditions. Its scope is exactly its
hypotheses: it does not apply if $y_3$ is not the smallest $y_i$
(generation labelling not aligned between the $\mathbf{10}$ and
$\bar{\mathbf 5}$ sectors), if unification-breaking insertions split
$e(m_b/m_t)$ from $e(m_\tau/m_t)$, or if exotic chiral fields
contribute to $S$. Each of those escapes is an extra input, which is
the accounting point of the next subsection.

### 3.6 Accounting, limits, falsification

The accounting offers no advantage to cash. 8 charges plus $\epsilon$ is
9 inputs against 8 *distinct* exponent predictions (the 11 observables
include 3 SU(5)-identified pairs, counted twice if quoted against 11);
the charges are discrete selections (11 values each), and monotonicity,
the top normalization, and the charge bound are structural choices not in
the count. Inputs therefore already exceed independent predictions before
anomaly conditions are imposed. What the enumeration shows is narrower:
in the supersymmetric variant full cancellation has no order-reproducing
solution at all and the GS condition leaves 14 exponent patterns,
$\epsilon$-unstable, with no common prediction for unused observables; in
the non-supersymmetric variant full cancellation leaves exactly two
assignments, both with $y = (0,0,0)$ and no right-handed neutrinos, whose
existence is a count statement, not an accounting surplus. The escapes
from the supersymmetric obstruction each cost inputs that were not in the
count — right-handed-neutrino charges are *not* among them, since variant
(a) already allowed 0–3 of them and still admitted none — namely:
unification-breaking insertions (e.g. adjoint
Higgs) to correct the systematic down/lepton exponent offsets —
observed $e(m_e/m_\tau) = 5.39$ vs $e(m_d/m_b) = 4.48$,
$e(m_\mu/m_\tau) = 1.86$ vs $e(m_s/m_b) = 2.51$,
$e(m_\tau/m_t) = 3.02$ vs $e(m_b/m_t) = 2.46$, all forced equal in
pairs by the SU(5) relation; or exotic fields to modify $S$. Even a
pass would have explained orders, not values. We record, per the
preregistered fail handling as corrected: in the supersymmetric form,
charge assignments are not forced by SU(5) relations plus anomaly
cancellation — full cancellation admits no order-reproducing solution and
the GS condition fails the weak-pass criterion. In the non-supersymmetric
form the same conditions admit two assignments; calling that a forcing
would require the accounting surplus that does not exist, and the
$\epsilon$-instability (0/2/1) further weakens it. The original
unconditional recording is withdrawn.

**Limits.** Both variants are conditional on the preregistered frame, and
the supersymmetric/non-supersymmetric distinction is now part of that
frame:
integer charges with $|q| \le 5$ for the enumeration counts (the
obstruction itself needs neither), monotonicity aligned between
sectors, factorized-texture singular-value exponents with $O(1)$
coefficients absorbed into the $0.5$ dex threshold, no exotic chiral
fields, no unification-breaking insertions, and a single $\epsilon$.
Models outside this frame — non-monotonic sector labelling, textured
$O(1)$ coefficients doing real work, additional flavons with different
$\epsilon$ — are not addressed.

**Falsification.** For the supersymmetric variant: produce one assignment
within the stated ranges and conditions with RMS $< 0.5$ dex under full
cancellation, or find an error in the anomaly reduction of §3.2, the
counting of §3.3, or the obstruction proof of §3.5. For the
non-supersymmetric variant: exhibit a third order-reproducing assignment,
or an error in the $S = 0$ reduction. For the GS variant, exhibit a common
prediction for unused observables across the 14 exponent patterns, or show
that they collapse to $\le 3$ under a symmetry quotient fixed independently
of the result.

## 4. $P(N'=3) = 0.00095$ in the heterotic spectral-cover ensemble

### 4.1 Question and preregistered criterion

The question is narrow: in a completely enumerable ensemble of heterotic
vacua, does equal-weight counting of bundles select three generations? This
is a test of one specific form of statistical selection, not of vacuum
selection in general. The ensemble, the statistic, and the verdict criteria
were fixed before the distribution was computed
(`reports/PREREG_stageB_v2.md`, SHA-256 `753cea36...`; the hash is recorded in
the source report). The criteria were:

- **Strong pass:** $P_3 := P(N'=3) \ge 0.5$ in the SU(5) sub-ensemble, $N'=3$
  the mode, $P_3$ at least $10\times$ the uniform-over-support control C1,
  and stability under the preregistered sensitivity analyses.
- **Weak pass:** $P_3 \ge 0.2$, $N'=3$ the mode, $P_3 \ge 3\times$ C1.
- **Fail:** $P_3 < 0.05$, or the mode in $\{1,2\}$, or $P_3$
  indistinguishable from C1.
- Intermediate values are recorded as "no preference". The preregistration
  forbids changing the family, the denominator, or the thresholds after
  seeing the result, forbids reporting a high-$P_3$ subset in isolation, and
  forbids post-hoc observer selection. A pass would not by itself have
  resolved the generation-number debt, because the measure question would
  remain.

### 4.2 The ensemble: definition and counting

**Premise (cited).** Gabella, He & Lukas (arXiv:0808.2142) classified
spectral-cover SU($n$) bundles ($n=3,4,5$, leaving E6, SO(10), SU(5)
unification groups respectively) over elliptic Calabi–Yau threefolds whose
base is a Hirzebruch surface $F_r$ or a blow-up $\hat F_r$, subject to
stability and anomaly constraints, and tabulated the resulting generation
numbers. The classification and its constraints are theirs; the enumeration
of the full distribution below is ours.

**Definition.** A bundle is specified by $(r, n, a, b, \lambda)$, where
$\eta = aS + bE$ is the spectral-cover class ($S$, $E$ the standard basis of
$H^2(F_r)$; $a, b \ge 0$ integers) and $\lambda$ is half-integral for odd $n$
and a nonzero integer for even $n$. Both signs of $\lambda$ are counted as
distinct bundles (the factor of two cancels in every fraction below). The
generation number is

$$N' = \bigl|\lambda \cdot \eta \cdot (\eta - n c_1(F_r))\bigr|
     = |\lambda| \cdot I, \qquad
  I := \eta\cdot(\eta - n c_1) = 2ab - 2na - 2nb + nra - ra^2,$$

where the second equality is the intersection form on $F_r$ as implemented
in `code/stage_b_enumerate.py`. The constraints imposed are exactly
Gabella–He–Lukas conditions 1.)–4.) (stability: $|\eta|$ base-point free and
$\eta - nc_1$ effective; anomaly cancellation: $12c_1 - \eta$ effective and
the $a_f$ condition, including the $r \ge 3$ exception conditions) plus
condition (29), $\lambda \ne 0$ and $I \ne 0$. In the code these are:

1. $b \ge ra$;
2. $a \ge 2n$ and $b \ge n(r+2)$;
3. $I > 0$ (condition (29) removes $I = 0$);
4. the $a_f$ bound on $|\lambda|$: $\lambda$ is admissible iff
   $$92 + \frac{n^3-n}{3} - \frac{n}{2}\Bigl(\lambda^2 - \frac14\Bigr) I
     \;\ge\; \begin{cases} 0, & r < 3,\\ 96 + ar - 2a - 2b, & r \ge 3,
     \end{cases}$$
   with $|\lambda|$ ranging over $\tfrac12, \tfrac32, \tfrac52, \dots$ for
   odd $n$ and $1, 2, 3, \dots$ for even $n$.

Crucially, the generation-number conditions 5.) and 6.) of the classification
are **not** imposed: the denominator contains every bundle satisfying
1.)–4.) and (29), with no generation-number constraint. The primary ensemble
is $F_r$, $r = 0..12$; the blow-ups $\hat F_r$, $r = 0..3$ (with
$\eta = aS + bE - cF$, $I = -ra^2 + 2ab - b^2 + 2bc - c^2 + (r-2)na - nb - nc$,
and $a_f$ constant $82 + 7(n^3-n)/24$) enter only as a sensitivity analysis.
Del Pezzo bases are excluded; see §4.5. The statistic is

$$P(N'=3) = \frac{\#\{\text{bundles with } N' = 3\}}
                 {\#\{\text{bundles satisfying 1.)--4.) and (29)}\}},$$

evaluated primarily in the SU(5) ($n=5$) sub-ensemble, with equal weight per
bundle. Equal-weight counting is a counting convention, not a vacuum
measure; this distinction is load-bearing in §4.5.

**Validation.** Before the distribution was examined, the enumeration was
checked cell-by-cell against the published tables (counts under 1.)–4.),
under 1.)–6.), with $k \le 10$, and with exactly three generations, for each
$(r, n)$). The blow-up ensemble matches every cell of their Table 3. The
Hirzebruch ensemble matches their Table 2 except for four cells:
$(r,n) = (3,3)$ (660 vs. 666 bundles), $(3,4)$ (2 vs. 16), $(4,4)$ (0 vs. 4),
and $(5,5)$ (12 vs. 2 in the "$N'$ a multiple of 3 with $k = N'/3 \mid
\chi$" column; the total, 280, matches). The first three are consistent with
a differing reading of the $r \ge 3$ exception conditions. The discrepancies
total 24 bundles, 0.17% of the Hirzebruch ensemble, and neither the SU(5)
denominator (4,228) nor the SU(5) numerator (4 bundles at $N'=3$) is
affected: the SU(5) cells of Table 2 sum to $458+602+454+352+306+280+266+
258+252+250+250+250+250 = 4{,}228$, and the exactly-three column sums to 4
(all at $r=1$). The published tables were used only for validation, never as
input to the distribution.

### 4.3 Result

Primary result (SU(5) sub-ensemble, $F_r$):

| Quantity | Value |
|---|---|
| Total bundles | 4,228 |
| Bundles with $N' = 3$ | 4 |
| $P(N'=3)$ | $4/4228 = 0.00095$ |
| Modes | $N' = 155$ and $245$ (42 bundles each counting both signs of $\lambda$, $\approx 1.0\%$ each; 21 each with signs identified) |
| Median / mean | 230 / 242 |
| $P(N' \le 3)$ | 0.19% |
| $P(N'$ a multiple of 3$)$ | 24.0% |
| Support | 414 values, $2 \le N' \le 686$ |
| C1 (uniform over support) | $1/414 = 0.0024$ |

Three is not merely unselected: $P(N'=3) = 0.00095$ is *below* the
uniform-over-support control $0.0024$, i.e. $N'=3$ sits in the tail of a
distribution centred at $N' = O(100)$. Small generation numbers are uniformly
rare: the counts at $N' \le 12$ (with the $\lambda$-sign factor included) are
$N' = 2,3,6,8,9$: 4 each; $5$: 8; $10$: 16; $11$: 8; $1,4,7,12$: 0. Allowing
discrete quotients does not rescue the count: bundles with $N'$ a multiple of
3, $k = N'/3 \mid \chi = -480$, and $k \le 10$ number 68 of 4,228 (1.6%) in
our enumeration (the published table's corresponding column sums to 58; the
difference is the $(5,5)$ cell noted above, whose cause is unidentified, so
neither 68 nor 58 is established as correct — we quote ours as our
enumeration's value, and neither approaches the fail threshold).

**Sensitivity** (all preregistered; $P(N'=3)$ in the SU(5) sub-ensemble
unless stated):

| Ensemble / variation | $P(N'=3)$ | Median $N'$ |
|---|---|---|
| $F_r$ only (primary) | 0.00095 | 230 |
| $F_r$ + blow-ups | 0.0021 (44/20,738) | 119 |
| Blow-ups only | 0.0024 (40/16,510) | 106 |
| Per-$r$ normalized average | 0.00051 | — |
| Leave-one-$r$-out | 0–0.0011 | — |
| C8: $|\lambda|$ minimal only | 0.00096 (4/4,176) | — |
| All $n$ combined ($F_r$) | 0.0014 (20/14,240) | 237 |
| E6 ($n=3$) | 0.0012 (12/9,788) | 246 |
| SO(10) ($n=4$), the highest | 0.018 (4/224; see caveat) | 40 |

Caveat on the SO(10) row and the quotient count: two of the four
validation-discrepant cells, $(3,4)$ and $(4,4)$, belong to the SO(10)
sub-ensemble, whose denominator is only 224; the 18 discrepant bundles are
8% of it, so if the published table is right there, both numerator and
denominator of $0.018$ could move. The SU(5) primary result is unaffected
(§4.2), and no plausible correction of 18 bundles brings SO(10) near the
fail threshold, but the SO(10) value itself is not established to the
precision quoted. Likewise the quotient-rescue count depends on the
discrepant $(5,5)$ cell (68 ours, 58 published, cause unidentified).

Every value is far below the preregistered fail threshold $0.05$; no
sensitivity analysis flips the verdict, so the "inconclusive on sensitivity
flip" rule is not triggered. The verdict is **fail** on all three fail
conditions simultaneously ($P_3 < 0.05$; $P_3$ below C1; mode at $O(100)$).

### 4.4 What this does and does not show

Within this ensemble and this counting, statistical selection does not pick
three generations; the typical generation number is $O(100)$ and three is a
tail event. This is consistent with the independent flux-counting result of
§2, where the reachable $|N_{\rm gen}|$ values are bounded away from 3 from
below: under two different weightings (exponential flux weight there,
equal-weight bundle counting here), "statistics selects 3" does not occur.

### 4.5 Limits

- **Equal-weight counting is not a vacuum measure.** Moduli-volume, index, or
  cosmological weightings are not evaluated here and could in principle
  overturn the conclusion. Quantitatively, overturning requires a weighting
  that raises $P_3$ by a factor $\gtrsim 50$ toward small $N'$ (from 0.00095
  to above the 0.05 fail threshold). A measure *chosen* to favour small $N'$
  is the thing to be explained, not an explanation; the burden is to derive
  such a weighting.
- **$N' = 0$ is excluded by construction.** Condition (29) removes $I = 0$
  bundles, so $P(N'=0)$ is undefined in this ensemble and the mode statement
  is among positive generation numbers only.
- **Del Pezzo bases are out of scope.** Bundle counts there (notably $dP_3$)
  are orders of magnitude larger. The claim covers Hirzebruch bases and
  their blow-ups only, not heterotic vacua in general.
- **SU(5) breaking is not assessed.** The conclusion concerns vacua with
  unbroken unification group; hypercharge-flux or Wilson-line breaking is
  not included.
- Per the preregistration, we did not shop for a different ensemble with
  higher $P_3$ after the fact.

**Falsification.** Exhibit an enumeration error affecting the SU(5) counts
(the code is `code/stage_b_enumerate.py`, results
`code/stage_b_results.json`), or exhibit a derived — not assumed — measure
on this ensemble under which $P(N'=3)$ is large.

## 5. Survival selection needs a second top Yukawa; the hierarchy mechanism forbids it

### 5.1 The conditional explanation and its two premises

**Premises (cited).** (i) *Divisibility.* Dai–Freed anomalies of baryon
triality force the generation number to be a multiple of three *if* the
discrete symmetry is gauged (García-Etxebarria & Montero, arXiv:1808.00009;
Wang, arXiv:2312.14928). The absence of exact global symmetries in quantum
gravity is a strongly supported conjecture (Harlow & Ooguri,
arXiv:1810.05337/1810.05338; McNamara & Vafa, arXiv:1909.10355), but it yields
"gauge or break": unbroken exact discrete gauge baryon triality is a further,
model-dependent assumption, and anomaly cancellation by additional chiral
matter, a topological sector, or generation-dependent embeddings would also
void the forcing. Perturbativity of the gauge couplings to the Planck scale
then leaves $N_f \in \{3, 6\}$; no theory-only condition we checked excludes
6 (`reports/VERIFY1_exclude_six.md`). (ii) *Survival selection.* Heavy extra
generations destabilize the Higgs vacuum through the $-y^4$ term in
$\beta_\lambda$, known since the fourth-generation literature (e.g.
arXiv:1109.5140). If the $N_f = 6$ vacuum decays within a Hubble time while
the $N_f = 3$ vacuum does not, survival weights $w_3 \simeq 1$, $w_6 \simeq
0$ decide the $\{3,6\}$ alternative.

Both premises are debt. This section quantifies premise (ii): first the size
of the effect as a function of the counterfactual six-generation spectrum
(§5.2), then whether hierarchy-generation mechanisms supply a spectrum heavy
enough for the effect to act (§5.3). The connection between the two — which
is our claim — is §5.4.

### 5.2 Lifetime calculation: equations, scenarios, threshold

**Setup** (`code/higgs_lifetime_ratio.py`; scenarios and verdict criteria
fixed in advance in `reports/MONOTONE_PREFERENCE.md`). The model is the SM
plus three extra sequential generations with one Higgs doublet,
$m_H = 125.25$ GeV fixed as an observed input, extra neutrinos with zero
Yukawa coupling. The potential convention is $V = -m^2 H^\dagger H +
\lambda (H^\dagger H)^2$, $m_H^2 = 2\lambda v^2$, fermion masses $m = yv/
\sqrt2$, $v = 246.22$ GeV. One-loop RG equations with threshold decoupling
(extra generations active only above their mass threshold), integrated in
$t = \ln\mu$ with RK4 steps $\Delta t = 0.02$ from $\mu_0 = m_t$ to the
Planck scale:

$$\frac{dg_i}{dt} = \frac{b_i\, g_i^3}{16\pi^2},\qquad
  b_{g'} = \tfrac{20}{9}N_f + \tfrac16,\quad
  b_{g_2} = -\tfrac{43}{6} + \tfrac43 N_f,\quad
  b_{g_3} = -11 + \tfrac43 N_f,$$

$$\frac{d\lambda}{dt} = \frac{1}{16\pi^2}\Bigl[\,24\lambda^2 + 4\lambda T
  - 2\sum_f N_c y_f^4 - 3\lambda\,(3g_2^2 + g'^2)
  + \tfrac34\bigl(2g_2^4 + (g_2^2+g'^2)^2\bigr)\Bigr],$$

where $T = \sum_f N_c y_f^2$ ($N_c = 3$ for quarks, 1 for leptons), and the
Yukawa beta functions are the standard one-loop SM forms,
$dy_u/dt = y_u\bigl[\tfrac32(y_u^2-y_d^2) + T - 8g_3^2 - \tfrac94 g_2^2 -
\tfrac{17}{12}g'^2\bigr]/(16\pi^2)$ and analogously for $y_d$ ($-\tfrac{5}{12}
g'^2$, $y_u \leftrightarrow y_d$) and $y_\ell$ ($\tfrac32 y_\ell^2 + T -
\tfrac94 g_2^2 - \tfrac{15}{4} g'^2$), with $(y_u, y_d)$ paired within each
generation. Initial values are $\overline{\rm MS}$ matching values at
$\mu_0 = m_t$ ($\lambda = 0.1260$, $y_t = 0.9369$, $g_3 = 1.1666$,
$g_2 = 0.6483$, $g' = 0.3587$; remaining SM Yukawas at their running
values). Matching is essential: tree-level values at $M_Z$ give
$\lambda_{\min} = +0.032$ at one loop and fail to reproduce the known
metastability structure. The vacuum decay rate is estimated by the
flat-space bounce, $S \simeq 8\pi^2/(3|\lambda_{\min}|)$,
$\Gamma/V \sim \mu_b^4 e^{-S}$ with $\mu_b$ the scale of $\lambda_{\min}$,
and the expected number of decays in the past light cone
$N_{\rm dec} \sim (\Gamma/V)\, t_U^4$. Prefactor uncertainties of a few
orders of magnitude are negligible against the exponents below.
**Stop conditions (preregistered):** integration halts, and the scenario is
excluded from the evidence, if any Yukawa or gauge coupling exceeds
$\sqrt{4\pi} \simeq 3.54$ or $|\lambda| > 1$.

**Control ($N_f = 3$).** One loop plus matching gives $\lambda_{\min} =
+0.0036$ at $\mu \simeq 3.9\times10^{14}$ GeV, versus the higher-loop result
$\lambda_{\min} \simeq -0.01$: a one-loop systematic of $\approx 0.015$ in
$\lambda_{\min}$, too large to decide the sign but ample for the lifetime.
At $\lambda_{\min} = -0.011$, $S \simeq 2393$ and $\log_{10} N_{\rm dec}
\simeq -804$: $\tau_3 \gg t_U$ regardless. Input variations ($m_t \pm 1$ GeV,
$m_H \pm 0.17$ GeV, $\alpha_s \pm 0.001$) move $\lambda_{\min}$ within
$[-0.004, +0.011]$ and do not change the lifetime conclusion. The systematic
0.015 is an order of magnitude below the $|\lambda_{\min}| \ge 0.21$ of the
six-generation scenarios that matter.

**Scenarios** (fixed in advance; A: three degenerate extra generations of
mass $M$; B: extra generations replicating the observed hierarchy, i.e. a
second top-like Yukawa $y \simeq 0.936$ with $b$-, $\tau$-like partners;
C: light control, all extra Yukawas $y = 0.01$):

| Scenario | $y$ at threshold | $\lambda$ zero crossing | $\lambda_{\min}$ | $S$ | $\log_{10} N_{\rm dec}$ |
|---|---|---|---|---|---|
| $N_f=3$ (SM) | — | none at 1 loop | $+0.0036$ | $\approx 2393$ (higher-loop) | $\approx -804$ (higher-loop) |
| A: $M = 0.5$ TeV | 2.87 | 518 GeV | excluded by stop condition ($|\lambda|>1$ at 539 GeV) | — | — |
| A: $M = 1$ TeV | 5.74 | — | — | — | excluded (non-perturbative) |
| A: $M = 2$ TeV | 11.5 | — | — | — | excluded (non-perturbative) |
| B: hierarchy replica | 0.936 | $5.8\times10^3$ GeV | $-0.214$ | 123 | $+152$ |
| C: light, $y=0.01$ | 0.01 | none | $+0.054$ | — | no decay |

Scenario B is fully perturbative and is the reliable case:
$\log_{10} N_{\rm dec} = +152$ (150–154 under the input variations above),
so $\tau_6 \ll t_U$ with survival probability effectively zero. Scenario A at
0.5 TeV is marginal ($y^2/4\pi \simeq 0.66$). The only evidence retained
from it is the zero crossing at 518 GeV, which precedes the
$|\lambda| > 1$ stop at 539 GeV; $\lambda_{\min}$, $S$, and
$\log_{10}N_{\rm dec}$ values obtained by integrating past the stop
condition are extrapolations into the non-perturbative regime, are excluded
from the evidence by the preregistered rule, and are no longer quoted.
$\Delta\beta_\lambda \simeq -18$ per e-fold at threshold makes the sign and
immediacy of the destabilization robust; no quantitative $\tau_6$ is claimed
for this scenario. The $M = 1, 2$ TeV cases breach the perturbativity stop
condition ($y = 5.7, 11.5 > \sqrt{4\pi}$; a sequential fermion above
$\approx 620$ GeV is non-perturbative by itself) and were excluded, not
counted as support. Scenario C shows no effect — indeed
$\lambda_{\min} = +0.054$ is *more* stable than the SM, because the enlarged
gauge couplings push $\lambda$ up faster than the tiny Yukawas pull it down.

**Threshold.** Scanning the extra spectrum with the same RG
(`code/ed03_premises_calc.py`) locates where survival selection switches on.
Writing $S_6 = \sum_{\rm sectors} N_c \sum_i y_i^4$ over all six generations
(SM value $S_{\rm SM} = 2.30$, top-dominated: $3 \times 0.936^4 = 2.30$ to
the accuracy needed), the switch occurs at an added $\sum N_c y^4 \approx
1.2$, i.e.

$$S_{\rm crit} = S_{\rm SM} + 1.2 \approx 3.50.$$

The threshold is sharp in spectrum space: hierarchy replication scaled by
0.8 gives $\lambda_{\min} = -0.033$, $\log_{10} N_{\rm dec} \approx -145$
(selection does not act); scaled by 0.85, $\lambda_{\min} = -0.064$,
$\log_{10} N_{\rm dec} \approx +27$ (acts); uniform extra Yukawa $y = 0.35$
does not act ($\lambda_{\min} = +0.021$), $y = 0.40$ does
($\lambda_{\min} = -0.124$). In words: survival selection needs a *second*
top-like Yukawa ($y \sim 0.9$, total two), or all extra fermions at
$y \gtrsim 0.39$. The observed hierarchy has exactly one $O(1)$ Yukawa; the
next largest are $y_b, y_\tau \sim 0.01$. Whether the counterfactual
six-generation spectrum is heavy is therefore a question about the hierarchy
mechanism, which is testable.

### 5.3 Six-generation Yukawa Monte Carlo: definitions and verdicts

**Preregistration** (fixed in the header of `code/six_gen_yukawa_mc.py`
before computing; seed 20261212, sensitivity seeds $+1, +2, +3$; 200,000
samples per mechanism in the main analysis, 100,000 per mechanism per
distribution in sensitivity analyses). The decision statistic is the
exceedance fraction $f = P(S_6 > S_{\rm crit} = 3.50)$, with $S_6$ computed
from the singular values $y_i$ of the three sector Yukawa matrices,
$S_6 = 3\sum_i y_{u,i}^4 + 3\sum_i y_{d,i}^4 + \sum_i y_{e,i}^4$ (neutrino
Yukawas neglected; their contribution to $S_6$ is negligible at any observed
scale). Per mechanism: $f \ge 0.5$ support, $f < 0.1$ reject, otherwise
intermediate. Overall: premise (ii) supported only if all mechanisms
support, rejected only if all reject, otherwise "mechanism-dependent". A
mechanism whose category flips under the sensitivity distributions is
recorded as **inconclusive**, per the standing rule.

**Mechanisms** (the three-generation formulations of
`reports/MASS_HIERARCHY_MC.md` extended to six generations; all matrices
$6\times6$):

- **M1, FN/clockwork type.** $Y_f = \mathrm{diag}(\epsilon^{q_L})\,
  \hat Y_f\, \mathrm{diag}(\epsilon^{q_R})$ with $\epsilon = 0.22$ and
  $\hat Y_f$ an $O(1)$ random matrix. Charges extend the three-generation
  assignment as a *single* hierarchy: the heavy three generations keep their
  charges and the light side is extended arithmetically by the last step
  $q_1 - q_2$. Explicitly (light to heavy): up $(q_L, q_R) = ((6,5,4,3,2,0),
  (14,11,8,5,2,0))$ from $((3,2,0),(5,2,0))$; down $((6,5,4,3,2,0),
  (6,5,4,3,2,2))$; lepton $((6,5,4,3,2,1), (10,8,6,4,2,1))$.
- **M2, stochastic hierarchy** (von Gersdorff type). $Y_u = (\text{common
  5-factor product})(\text{up-specific 5-factor product})$,
  $Y_d = \text{common 5-factor product}$,
  $Y_e = \text{independent 7-factor product}$, each factor an $O(1)$ random
  matrix.
- **M3, anarchy control.** One $O(1)$ random matrix per sector.

**$O(1)$ coefficients.** Main analysis: log-uniform modulus in $[1/3, 3]$,
uniform phase, rescaled so $E|z|^2 = 1/3$. Sensitivity: log-uniform
$[1/2, 2]$, $[1/5, 5]$, and complex Gaussian (same $E|z|^2$ normalization).

**Scale correspondence (stated in review, D40).** The threshold
$S_{\rm crit} = 3.50$ was derived from RG running with Yukawa initial values
at $\mu_0 = m_t$, while the Monte Carlo singular values are dimensionless
numbers normalized to a largest value of 0.936, with no intrinsic scale and
no decoupling thresholds for the extra generations. The comparison therefore
identifies the normalized singular values with Yukawas at $\mu_0$. The
identification is numerically reasonable — $y \sim 0.39$ corresponds to a
fermion mass of about 68 GeV, below $\mu_0$, and $y \sim 0.9$ to about
156 GeV, near $\mu_0$, so threshold placement does not obviously move the
verdict — but it is an assumption of the test, not a derived correspondence,
and is recorded as such.

**Normalization.** Each sample is rescaled by a common factor so the largest
up-sector singular value equals the observed top Yukawa 0.936. This
conditions on one top-like Yukawa existing — the mechanism is taken to
determine the *relative* hierarchy. The unnormalized variant is reported as
sensitivity only: there M2 and M3 exceed with $f = 1.0$, but only because
products of $6\times6$ matrices have largest singular values far above
$O(1)$ by convention, i.e. it measures the arbitrary absolute scale, not the
spectrum shape.

**Conditioning (secondary only).** Restricting to samples whose eight
heavy-three-generation ratios ($m_c/m_t$, $m_u/m_t$, $m_s/m_b$, $m_d/m_b$,
$m_\mu/m_\tau$, $m_e/m_\tau$, $m_b/m_t$, $m_\tau/m_t$) all lie within 1.0 dex
of observation. Because the heavy three are selected by ordering, the
remaining three are light by construction, so conditioning biases $f$
downward; it is not used for the main verdict, only as a compatibility check
with the observed hierarchy.

**Results** (main analysis):

| Mechanism | $f = P(S_6 > 3.50)$ | Category | Median $S_6$ | Median 2nd-largest $y$ | Conditioning acceptance | $f$ after conditioning |
|---|---|---|---|---|---|---|
| M1 FN-type | 0.00000 | rejected | 2.303 | 0.088 | 50.8% | 0 |
| M2 stochastic | $0.0731 \pm 0.0006$ | rejected → inconclusive (see below) | 2.353 | 0.393 | 0% | — |
| M3 anarchy | 0.99985 | supported | 8.271 | 0.936 | 0% | — |

In M1, 99.6% of samples have exactly one fermion with $y > 0.39$ — the top —
and median $S_6 = 2.303$ is the SM value: a single-hierarchy extension adds
essentially nothing to $\sum N_c y^4$. In M2 the second-largest Yukawa has
median 0.393, near the uniform-$y$ threshold, but $y^4$ weighting keeps
exceedance at 7.3%. Only anarchy crosses, because every sector carries
several $O(1)$ Yukawas; but its conditioning acceptance is 0% — it cannot
reproduce the observed hierarchy — and it was rejected independently in the
three-generation comparison (`reports/MASS_HIERARCHY_MC.md`: anarchy
$p \approx 0$; stochastic hierarchy rejected at $p = 5\times10^{-5}$;
FN-type inconclusive by sensitivity flip, $p = 0.0030$ main analysis,
0.00041–0.035 across distributions).

**Sensitivity** ($f$ by $O(1)$ distribution):

| Distribution | M1 | M2 | M3 |
|---|---|---|---|
| $[1/3,3]$ (main) | 0.000 | 0.073 | 0.9999 |
| $[1/2,2]$ | 0.000 | 0.045 | 1.000 |
| $[1/5,5]$ | 0.011 | 0.124 | 0.998 |
| Complex Gaussian | 0.004 | 0.060 | 0.9999 |

M1's rejection and M3's support are robust across distributions. M2 flips
category (rejected → intermediate) at $[1/5,5]$ and is therefore recorded
as **inconclusive** under the preregistered rule, although $f \le 0.124$ in
every distribution, far from the 0.5 support threshold. Monte Carlo errors
are $\le 0.001$ throughout and do not affect any category.

### 5.4 The connection, and grading

Survival selection excludes $N_f = 6$ only if the hierarchy mechanism is
anarchy-like. Under the mechanism class that actually reproduces the
hierarchy (M1, conditioning acceptance 50.8%, $f = 0$ before and after
conditioning), the six-generation spectrum stays light in the relevant sense
— exactly one $O(1)$ Yukawa — and survival selection does not act. The
observed hierarchy is itself the obstacle: the same steepness that makes
$y_t$ unique starves $\beta_\lambda$ of the $-y^4$ driving term in the
counterfactual vacuum. The preregistered overall verdict is
"mechanism-dependent"; substantively, premise (ii) is not supported as a
consequence of hierarchy generation. Grading: divisibility plus survival
selection is a *conditional explanation with strong conditions*, both
premises remaining debt (§13). We do not claim it as a resolution. §6 tests
the one candidate mechanism that might evade this conclusion.

### 5.5 Limits

- The FN charge extension rule (extending to lighter generations) is one
  formulation of a single-hierarchy extension. Extending to heavier
  generations (extra generations above the top) would change the conclusion,
  but collides with perturbativity ($y > \sqrt{4\pi}$ above $\approx 620$
  GeV) or with reproducing the observed hierarchy; the choice of extension
  rule is itself debt, recorded as such.
- Top normalization conditions on one top-like Yukawa existing. A mechanism
  fixing the absolute scale differently would shift $f$; the unnormalized
  sensitivity shows the size of that convention-dependence and why it is not
  the physical comparison.
- The 1.0 dex conditioning window is coarse. M2/M3 acceptance of 0% reflects
  structural sector-ratio mismatch, not window width.
- One-loop RG; bounce prefactor uncertainties are negligible against the
  exponents involved. $m_H$ and the initial couplings are observed inputs
  (the number 3 itself is not input).

**Falsification.** Exhibit a hierarchy mechanism, compatible with the
observed three-generation spectrum, whose six-generation extension produces
$S_6 > 3.50$ in a majority of samples without post-hoc tuning — §6 is our
one candidate — or find an error in the threshold scan or the Monte Carlo.

## 6. Candidate rescue tested and rejected: an anomaly-budget FN mechanism

### 6.1 The candidate

**Premise (cited).** If the FN symmetry is an anomalous $U(1)_X$ cancelled by
the Green–Schwarz mechanism, the mixed anomaly coefficients must be
proportional to Kac–Moody levels with a universal ratio (Ibáñez & Ross,
arXiv:hep-ph/9403338; Chankowski, Kowalska, Lavignac & Pokorski,
arXiv:hep-ph/0501071). The condition equations are established; the
six-generation consequence below is our observation, and it is a candidate,
not a result (`reports/TWO_TOP_MECHANISM.md`).

The right-hand sides of the GS conditions contain no generation number. If
matter charges are non-negative integers, one might hope the charge-sum and
sum-of-squares budgets cannot grow when $N_f$ doubles, pressuring the
six-generation assignment toward duplicated low charges — duplicated
top-like Yukawas, exactly what §5.2 requires. Illustrative arithmetic:
imposing the three-generation standard assignment's sums and sums of squares
($Q$: sum 5, squares 13; $U$: sum 7, squares 29) on six non-negative integer
charges leaves the unique sorted solutions $Q = (0,0,0,0,2,3)$,
$U = (0,0,0,0,2,5)$, with several top-like Yukawas. But the actual GS
conditions mix sectors in a few weighted equations rather than fixing each
sector's budget separately, so whether dispersed assignments survive is a
question for enumeration, not for the illustrative arithmetic. Other rescue
routes fail on circularity (block replication assumes block size 3),
quantitative shortfall (geometric density of charges: $y_2/y_t \sim 0.06$;
$N_f$-dependent $\epsilon$: $y_2 \approx 0.096$, both below the 0.39 scale of
§5.2), or post-hoc distribution choice (random-charge collisions tuned to
produce a second zero charge).

Note this does not conflict with §3: that enumeration imposed SU(5)
relations; this candidate imposes GS conditions without SU(5) relations and
asks about forced duplication at $N_f = 6$, not uniqueness at $N_f = 3$.
Both sections, however, are in the **supersymmetric** FN frame: the
literature conditions below include Higgsino contributions ($h_u, h_d$
terms), as in §3's supersymmetric variant. §5, by contrast, is
non-supersymmetric (one Higgs doublet). The frame switch between §5 and
§6 was previously unstated and is now explicit; the §6 verdict is a verdict
about supersymmetric FN models, and no non-supersymmetric version of the
test has been run.

### 6.2 Preregistered test

Fixed in `reports/TWO_TOP_MECHANISM.md` before any enumeration:

- Fix the GS universality conditions from the literature, including the
  treatment of $U(1)_X^2 U(1)_Y$ and $U(1)_X^3$, *before* enumerating.
- Field content: $N_f$ generations of $Q, U, D, L, E$, two Higgs doublets
  with their Higgsinos (supersymmetric frame; the $h_u, h_d$ terms in §6.3
  are Higgsino contributions),
  one flavon (charge $-1$), no exotic chiral fields, no right-handed
  neutrinos.
- Non-negative integer charges $\le 5$ (sensitivity $\le 6$);
  $\epsilon = 0.22$ (sensitivity 0.15, 0.30).
- Enumerate $N_f = 3$ assignments; require some to reproduce the orders
  (RMS error $< 0.5$ dex over 8 mass ratios + 3 CKM angles, as in §3).
  Enumerate $N_f = 6$ under identical conditions; compute the fraction $f$
  with $S_6 > 3.50$.
- **Strong pass:** $f \ge 90\%$. **Weak pass:** $50\% \le f < 90\%$ with
  measure dependence stated. **Fail:** $f < 50\%$, or no order-reproducing
  $N_f = 3$ assignment, or the sum-of-squares/cubic conditions dissolving
  into free parameters when fixed from the literature. Sensitivity flips are
  recorded as inconclusive. Adding exotic fields or changing conditions
  after seeing results is prohibited.
- **Fail handling:** if the test fails, survival selection is recorded as
  unrescuable as an explanation of three generations, and the remaining debt
  is the selection of the minimal nonzero solution.

### 6.3 Conditions as fixed from the literature

With $q, \bar u, \bar d, l, \bar e$ the $U(1)_X$ charges of
$Q, U^c, D^c, L, E^c$ and $h_u, h_d$ the Higgs charges (sums over
generations), the mixed anomaly coefficients are
(arXiv:hep-ph/0501071, eqs. (5), (9)–(16))

$$\begin{aligned}
C_3 &= \sum (2q + \bar u + \bar d), &
C_2 &= \sum (3q + l) + h_u + h_d,\\
C_1 &= \tfrac13 \sum (q + 8\bar u + 2\bar d + 3l + 6\bar e) + h_u + h_d,\\
C_{XXY} &= \sum (q^2 - 2\bar u^2 + \bar d^2 - l^2 + \bar e^2) + h_u^2 - h_d^2,\\
\mathrm{Tr}(XY) &= 2\sum (q - 2\bar u + \bar d - l + \bar e) + 2(h_u - h_d),
\end{aligned}$$

and GS universality requires $C_1/k_1 = C_2/k_2 = C_3/k_3 = C_X/k_X =
\mathrm{Tr}X/12$ with $k_3 = k_2 = 1$, $k_1 = 5/3$, together with
$C_{XXY} = 0$. As actually imposed in the literature, this reduces to four
conditions — $C_2 = C_3$, $\tfrac35 C_1 = C_2$, $C_{XXY} = 0$,
$\mathrm{Tr}(XY) = 0$ — equivalently (verified by random check in the code)

$$\sum(\bar u - q) = h_u,\qquad \sum(\bar d - l) = h_u + h_d,\qquad
  \sum(\bar u - \bar e) = h_u,$$
$$\sum\bigl(q^2 - 2\bar u^2 + \bar d^2 - l^2 + \bar e^2\bigr)
  + h_u^2 - h_d^2 = 0.$$

The cubic condition $C_X/k_X = C_2$ and the gravitational condition
$\mathrm{Tr}X/12 = C_2$ do not constrain: contributions $C'_X$, $C'_g$ from
additional singlets and the level $k_X$ remain free parameters in the
literature treatment (their footnote 5). This is a partial hit on the
preregistered kill criterion — the sum-of-squares condition $C_{XXY} = 0$
survives, but the cubic and gravitational (absolute linear-sum) conditions
dissolve. Imposing the gravitational condition strictly ($C'_g = 0$;
sensitivity S-grav) leaves **zero** assignments at both $N_f = 3$ and
$N_f = 6$. Either interpretation kills the candidate.

**Why the budget is not fixed.** The four conditions are relations among
sector sums; the universal quantity $\delta_{\rm GS} = C_2$ itself is free.
The absolute charge budget is therefore never fixed, and doubling $N_f$
creates no pressure to lower the mean charge. Dispersed assignments (no
duplicated low charges) are free to dominate the assignment set, and §6.4
shows they do.

### 6.4 Enumeration: method, completeness, result

**Counting.** Assignments are counted as sector multisets (generation
permutations identified), as the preregistration specified, which suffices
because Yukawa singular-value exponents are determined by sorted charges
paired in ascending order. The resulting $f$ is therefore a fraction of
sector-multiset assignments, not of labelled assignments, and the sorted
pairing is the pairing that maximizes $S_6$ for given multisets; both
choices are part of the measure. The sorted-pairing choice acts in the
direction of larger $f$, so the fail verdict is conservative with respect
to it, but $f = 0.052$ is a product of this measure choice and should not
be quoted without it. The
number of sector multisets is $\binom{8}{3} = 56$ at $N_f = 3$ and
$\binom{11}{6} = 462$ at $N_f = 6$ (charges $0..5$), matching the code.
At $N_f = 3$ all assignments satisfying the four conditions are enumerated
directly; the total, 356,485, agrees with an independent generating-function
DP count. At $N_f = 6$ assignments are grouped by (sum, sum of squares,
zero-charge count) per sector and counted completely by hash join; the
total 2,970,680,629 agrees with an independent count under a different
grouping order.

**The $S_6$ criterion is exact.** In the main analysis singular values are
$\epsilon^n$ with $O(1)$ coefficients set to 1 (absolute normalization).
The preregistration did not specify the $S_6$ normalization — §5 uses
top-Yukawa normalization (largest singular value 0.936), §6.4 main analysis
absolute normalization, under which most assignments have top Yukawa below
1 — so the main-analysis normalization is a post-hoc choice, recorded as
such. The top-normalized sensitivity ($f = 0.038$, table below) shows the
verdict does not depend on it. With absolute normalization,
$S_6 = \sum N_c \epsilon^{4n}$ over the 18 charged-fermion singular values.
Nonzero exponents contribute at most $3\epsilon^4$ per coloured and
$\epsilon^4$ per lepton singular value; even at $\epsilon = 0.30$ their
total is $< 0.32$. Hence $S_6 > 3.50$ is equivalent to
$3z_c + z_\ell \ge 4$, where $z_c$, $z_\ell$ count zero-exponent coloured and
lepton singular values (e.g. for $h_u = 0$, the up-sector zero count is
$\min(\#\{q=0\}, \#\{\bar u = 0\})$). The exceedance count is therefore an
exact integer count, not a Monte Carlo estimate, in the main analysis.

**Result** (`code/gs_budget_enumeration.py`,
`code/gs_budget_enumeration_results.json`):

| Analysis | $N_f=3$ assignments | Order-reproducing | $N_f=6$ assignments | $f = P(S_6 > 3.50)$ |
|---|---|---|---|---|
| Main | 356,485 | 327 (best RMS 0.29 dex) | 2,970,680,629 | $154{,}954{,}582 / 2{,}970{,}680{,}629 = 0.052$ |
| Charge cap 6 | 1,670,678 | 639 | 63,141,256,688 | 0.032 |
| $\epsilon = 0.15$ / $0.30$ | 356,485 | 94 / 711 | — | 0.052 (unchanged) |
| Top normalization 0.936 (conservative) | — | — | 2,970,680,629 | 0.038 |
| $O(1)$-coefficient MC (log-uniform $[1/3,3]$, zero-exponent terms) | — | — | — | 0.093 |
| S-grav ($\mathrm{Tr}X = 12C_2$ strict) | 0 | 0 | 0 | — |

$f = 0.052$ is far inside the fail region ($f < 0.5$), and no sensitivity
analysis flips the category ($f \le 0.093$ throughout), so the verdict is
**fail**, not inconclusive. The zero-exponent distribution shows why:
$z_c = 0$ in 87.5% of assignments and $z_c \ge 2$ in only 3.3% — duplicated
low charges are not forced; they are a small minority. (An earlier draft of
the source report quoted "$z_c = 0$ in about 83%"; recomputation from the
results JSON gives 87.5%, and the corrected value is used here. No verdict
depends on it.) The 327 order-reproducing $N_f = 3$ assignments (including
known literature solutions) confirm the conditions are compatible with the
hierarchy; they do not rescue the candidate, whose claim was forced
duplication at $N_f = 6$.

**Accounting.** 17 charges ($5 \times 3 + 2$) plus $\epsilon$, four
conditions, against 11 observables. Quoting this as "effective freedom
$\approx 13$" treats discrete charge selections as continuous degrees of
freedom and overstates the comparison, as in §3.6; no accounting advantage
is claimed. Even had
the test passed, it would not have explained the values (MH-7), and $O(1)$
coefficient freedom would remain.

Per the preregistered fail handling, survival selection is recorded as
unrescuable as an explanation of three generations. Reopening requires an
independent derivation of block size 3, a model deriving a bimodal charge
distribution, or a re-preregistered test including an $\epsilon$–$C_2$
relation. The last of these was subsequently run; §6.5.

### 6.5 The $\epsilon(C_2)$ variant: self-cancellation

The literature contains one further relation: the Fayet–Iliopoulos term
fixes the FN suppression parameter through
$\epsilon = \sqrt{g_{\rm string}^2\,\mathrm{Tr}X/(192\pi^2)}
= \sqrt{\alpha_2 C_2/(4\pi)}$ (arXiv:hep-ph/0501071, eqs. (7)–(8), using
$\mathrm{Tr}X = 12C_2$ and $k_2 g_2^2 = g_{\rm string}^2$), where $\alpha_2$
is the gauge coupling at the unification scale. Fixing $\epsilon = 0.22$
would fix $C_2 \simeq 14.6$ (at $\alpha_2^{-1} \simeq 24$) and restore an
absolute budget — but only by assuming $\alpha_2$ (the dilaton vev) is the
same in the counterfactual vacuum, for which no principle is known; the
relation then trades $C_2$ freedom for $\alpha_{\rm string}$ freedom. The
honest formulation fixes $\alpha_2$ and lets $\epsilon$ vary per assignment,
$\epsilon(C_2) = \sqrt{\alpha_2 C_2/(4\pi)}$. Dispersed assignments then have
large $C_2$ and large $\epsilon$, but also large charge exponents; whether
the two effects cancel is a computation. This was preregistered as the final
reopening test (`reports/MINIMAL_SOLUTION.md`) with the same conditions,
field content, charge range, and verdict thresholds as §6.2, the single
change being $\epsilon(C_2)$ with $\alpha_2^{-1} = 24$ main, 20 and 30
sensitivity, plus an $N_f = 3$ consistency requirement (order-reproducing
assignments with predicted $\epsilon \in [0.15, 0.30]$ must exist). $S_6$ is
evaluated exactly at all exponents (no zero-exponent shortcut, since
$\epsilon$ can reach $\approx 0.66$ at $C_2 \le 120$); completeness is
cross-checked by reproducing both the $N_f = 6$ total (2,970,680,629) and,
with $\epsilon$ frozen at 0.22 in the same code, the §6.4 exceedance count
(154,954,582) exactly.

**Result** (`code/epsilon_c2_enumeration.py` with C helper,
`code/epsilon_c2_enumeration_results.json`):

| Analysis | $N_f=3$ order-reproducing | of which $\epsilon \in [0.15,0.30]$ | $N_f=6$ exceedance | $f$ |
|---|---|---|---|---|
| Main, $\alpha_2^{-1} = 24$ | 698 (best RMS 0.28 dex) | 124 | 155,008,044 / 2,970,680,629 | 0.0522 |
| $\alpha_2^{-1} = 20$ | 524 | 3 | 156,195,272 | 0.0526 |
| $\alpha_2^{-1} = 30$ | 720 | 530 | 154,954,582 | 0.0522 |
| $O(1)$-coefficient MC ($\alpha_2^{-1}=24$) | — | — | — | $0.127 \pm 0.001$ |
| Reference: $\epsilon = 0.22$ fixed (§6.4) | 327 | — | 154,954,582 | 0.0522 |

The $N_f = 3$ consistency condition is met (predicted $\epsilon$ for
order-reproducing assignments spans 0.244–0.360 at $\alpha_2^{-1} = 24$, with
124 in $[0.15, 0.30]$): the model class is compatible with the hierarchy.
But $f = 0.0522$ is essentially identical to the fixed-$\epsilon$ value.
The mechanism is the predicted self-cancellation: the assignment-average is
$C_2 = 60.1$, $\epsilon = 0.445$, and dispersed assignments gain in
$\epsilon$ exactly what they lose in exponents. Assignments with small
budget do show duplication pressure — $C_2 \le 20$ assignments exceed at
$\approx 38\%$ — but they number 270,518, i.e. 0.009% of the assignment set,
and in the $\alpha_2$-fixed formulation nothing selects small-$C_2$ vacua.
No sensitivity analysis flips the category ($f \le 0.143$ including $O(1)$
coefficients at all three $\alpha_2$ values). **Fail.**

Per the preregistered fail handling, the generation-number debt ED-03 is
recorded as *no resolution available at present, confirmed as debt*, and the
search for a minimal-nonzero-solution selection principle is closed.
Reopening requires new theoretical evidence on vacuum selection or
minimality (e.g. a dilaton-fixing principle or a geometry-selection
calculation). This is an audit result — the proposed explanations did not
meet preregistered criteria — not a claim that three generations cannot be
explained.

**Falsification (§6 as a whole).** An enumeration error in either count
(both totals and the frozen-$\epsilon$ exceedance are independently
cross-checked, so the error would have to be in the condition equations
themselves — e.g. a literature condition we omitted that fixes $C_2$
absolutely without new free parameters), or a model deriving the required
charge structure (block size 3, bimodality, small-$C_2$ selection) from
independent principles, tested under a new preregistration.

## 7. Lean formalization of a mixing-ratio no-go core

### 7.1 Statement, reconstruction caveat, and scope

**Premise (reconstructed, caveated).** In local F-theory flavour models of a
certain form — shared kinetic Gram matrix for the left-handed $\mathbf{10}$
zero modes, vanishing orders 0, 1, 2 at the up-type Yukawa point, mixing
only from displacement within one local coordinate, perturbative corrections
— the mixing ratio takes the form

$$R \;:=\; \left|\frac{V_{us}}{V_{cb}}\right|
  \;=\; \frac{2 D_2^{3/2}}{D_1^{3/2} D_3^{1/2}},$$

where $D_k$ are Gram determinants of the monomials $1, z, z^2$ ($k = 1, 2,
3$). This definition of $D_k$ is our reconstruction from summary material,
consistent with the claimed Gaussian value $\sqrt2$ and rotationally
symmetric bound 2, but it may differ from the original definition. The
derivation of the ratio formula from the physical assumptions, and the
measured value $R \approx 5.5$, are **not** formalized. What is formalized
is the mathematical core: under rotational symmetry of the zero-mode
distribution, the Gram matrix diagonalizes with moments
$m_k = \int |z|^{2k}\,d\mu$, giving

$$D_1 = m_0, \qquad D_2 = m_0 m_1, \qquad D_3 = m_0 m_1 m_2,$$

and the claim is $R \le 2$, with $R = \sqrt2$ for Gaussian moments
$(m_0, m_1, m_2) = (1, 1, 2)$.

### 7.2 Proof

The proof is short enough to give in full; the Lean file
(`lean/NoGoCore.lean`, Lean 4.36.0 + Mathlib; from a bare checkout run
`lake exe cache get` first to fetch the Mathlib cache, network required,
then compile — without the cache the import fails) formalizes exactly these steps
for discrete measures and compiles with no `sorry`, using only the standard
axioms `propext`, `Classical.choice`, `Quot.sound`.

1. **Moment inequality.** For a discrete measure with weights $w_i \ge 0$ and
   $x_i = |z_i|^2$, $m_k = \sum_i w_i x_i^k$, Cauchy–Schwarz applied to
   $f_i = \sqrt{w_i}$, $g_i = \sqrt{w_i}\,x_i$ gives
   $$m_1^2 = \Bigl(\sum_i f_i g_i\Bigr)^2
     \le \Bigl(\sum_i f_i^2\Bigr)\Bigl(\sum_i g_i^2\Bigr) = m_0 m_2.$$
   (Lean: `moment_sq_le`, via `Finset.sum_mul_sq_le_sq_mul_sq`.)
2. **Determinant inequality.** $D_1^3 D_3 - D_2^3
   = m_0^3 m_1\,(m_0 m_2 - m_1^2) \ge 0$ by step 1 and $m_0, m_1 \ge 0$,
   i.e. $D_2^3 \le D_1^3 D_3$. (Lean: `D2_cube_le`; the identity is by `ring`,
   the sign by non-negativity of each factor.)
3. **Ratio bound.** Writing $D^{3/2} = D\sqrt D$,
   $R^2 = 4 D_2^3/(D_1^3 D_3) \le 4$ by step 2, and $R \ge 0$, so $R \le 2$.
   (Lean: `ratio_sq`, `ratio_nonneg`, `ratio_le_two`, and the discrete-
   measure corollary `ratio_le_two_of_discrete`.)
4. **Gaussian case.** $(m_0, m_1, m_2) = (1, 1, 2)$ gives
   $R^2 = 4 \cdot 1^3/(1^3 \cdot 2) = 2$, i.e. $R = \sqrt2$.
   (Lean: `gaussian_ratio_sq`.)
5. **Symmetry is essential.** For arbitrary positive $D_1, D_2, D_3$ the
   bound fails: $D_1 = D_3 = 1$, $D_2 = 2$ gives $R = 4\sqrt2 > 2$.
   (Lean: `bound_fails_without_symmetry`.) The moment-product structure
   $D_2 = m_0m_1$, $D_3 = m_0m_1m_2$ — i.e. rotational symmetry — is what
   forces the bound; the ratio formula alone does not.

### 7.3 Consequence and limits

Symmetric localization therefore cannot reach the observed $R \approx 5.5$;
any localization explanation of the mixing ratio must explicitly break the
symmetry premises. This is a constraint on model building, not a no-go for
localization in general: non-rotationally-symmetric distributions,
non-shared Gram matrices, higher vanishing-order structures, or
non-perturbative corrections are outside the statement. The formalization
certifies the implication "reconstructed definitions + rotational symmetry
$\Rightarrow R \le 2$"; it certifies nothing about whether the reconstructed
$D_k$ match the original model, whether the ratio formula follows from the
four physical assumptions, or whether those assumptions hold in any given
compactification.

**Falsification.** A counterexample to any proved statement (the Lean kernel
is the arbiter), or a demonstration that the original $D_k$ definition
differs in a way that voids the bound — which would reduce this section to a
formalization of the wrong statement, a possibility we flag rather than hide.

# Part II. Positive construction: three routes and their interface

Part I audited candidate explanations of the three-generation problem and
found them wanting. This part changes direction: instead of testing
explanations of $N_{\rm gen}=3$, we fix three concrete models ("routes"),
state exactly what each takes as input, derive what each outputs, and list
the observations that would kill each. Established results from the
literature are cited as such; our contribution is limited to the fixing of
model choices, the input–output accounting, the combinations of bounds, and
the calculations identified as ours. No route below is a theory of
everything, and none is claimed to be. The ranking that emerges is
C $>$ B $>$ A as a skeleton, with B an orthogonal cosmology/dark-sector
module and A a candidate source of discrete structure; §12 then examines
whether A and C can be joined at all, which turns on a single quantitative
fact about the neutrino Yukawa coupling.

## 8. Route A: a six-dimensional Standard Model with Green–Schwarz cancellation

### 8.1 Model definition

We fix the non-supersymmetric six-dimensional Standard Model of
Dobrescu–Poppitz [DP01] and Fabbrichesi–Piai–Tasinato [FPT01] to one
explicit model, GraviX-6D v1. The gauge group is
$SU(3)_c\times SU(2)_L\times U(1)_Y$. Each generation consists of 6D Weyl
fermions with the following representations and 6D chiralities (sign of the
$\Gamma_7$ eigenvalue):

| field | representation | 6D chirality |
|---|---|---|
| $Q$ | $(3,2)_{1/6}$ | $+$ |
| $U$ | $(\bar 3,1)_{-2/3}$ | $-$ |
| $D$ | $(\bar 3,1)_{1/3}$ | $-$ |
| $L$ | $(1,2)_{-1/2}$ | $+$ |
| $E$ | $(1,1)_{1}$ | $-$ |
| $N$ | $(1,1)_{0}$ | $-$ |

This assignment is one of four chirality assignments (up to overall sign
flip) compatible with cancellation of the irreducible anomalies
${\rm tr}\,R^4$ and $F_Y\,{\rm tr}\,F_3^3$ [DP01, FPT01]. The singlet $N$ —
a right-handed neutrino — is not optional: it is required by gravitational
anomaly cancellation. In addition the model contains one bulk Higgs doublet
$h$ and two antisymmetric tensors $B^L_{MN}$, $B^c_{MN}$ implementing
Green–Schwarz (GS) cancellation of the remaining reducible anomalies, with
mass parameters $\Delta_L$, $\Delta_c$. Supersymmetry is not imposed: in
6D $(1,0)$ supersymmetry the mixed-chirality structure above cannot be
realized. This is a definitional choice of the model and, as §8.5 states,
its largest weakness.

Compactification is on $M_4\times(T^2/\mathbb{Z}_2)$ with equal radii $R$
— i.e. the complex-structure modulus is fixed to $\tau=i$, a discrete
structural choice counted in the ledger of §12.5, not a consequence of
the topology $T^2/\mathbb{Z}_2$ — and no flux. The model's definition is
claimed on this orbifold background only; no definition on arbitrary
spin 7-manifolds or arbitrary gauge bundles is claimed (§12.5). The orbifold projection leaves exactly one 4D chiral zero mode
per 6D Weyl field, so $N_{\rm gen}^{\rm 4D}=N_{\rm gen}^{\rm 6D}$ [DP01].
Flux is excluded by definition: with flux, the generation number is set
freely by flux quanta and the mechanism below is disconnected. The
low-energy effective theory is the Standard Model plus right-handed
neutrinos with Majorana masses $M_N$ (seesaw) plus four pseudoscalars: the
duals of the $\{0123\}$ components and the $\{56\}$ components of
$B^L,B^c$. Three linear combinations couple to gauge fields and one
decouples as a free massless field; of the coupled combinations, one couples
to both gluons and photons and is the QCD axion solving the strong CP
problem, and one couples only to photons and remains as an axion-like
particle (ALP) [FPT01, §§III–IV]. Fixed-point-localized pseudoscalar mass
terms are not included. Including them would remove the axion lower bound
below and permit $1/R\sim$ TeV, at the cost of the strong-CP solution and
the neutrino-mass predictivity [FPT01, §VII]. This "minimal branch" choice
is the source of the model's predictions, and we flag it as a choice.
Spelled out, the bundle is: minimal field content (one bulk Higgs
doublet, two GS tensors, no extra charged 6D fermions), no flux, no
fixed-point-localized pseudoscalar mass terms, no fixed-point-localized
kinetic or Yukawa terms, no fixed-point-localized matter, no discrete
torsion, and the standard orbifold parity assignment (§8.5). Removing
any one element breaks at least one of $3\mid N_{\rm gen}$, the axion
window, or the massless ALP; the bundle is counted as one structural
input (§12.5), with its contents listed here rather than hidden by the
bundling.

### 8.2 Where $3\mid N_{\rm gen}$ comes from, and what it does not do

Integrality of the $SU(2)$ GS inner product requires
$N_{\rm gen}\,n_2\equiv0\pmod 6$ with $n_2=2$ or $4$, hence
$3\mid N_{\rm gen}$. This is not a true global anomaly; it is the
quantization condition on the required GS terms [LT20, DL20]. Combined
with 4D QCD asymptotic freedom, $N_{\rm gen}\le8$, the candidates are
$\{3,6\}$. The model does not distinguish 3 from 6; observation does.

The accounting must be stated plainly. The inputs are: (1) the framework
itself (six dimensions, no supersymmetry, SM gauge group); (2) the same 6D
chirality assignment for every generation and minimal field content (no
extra charged 6D fermions); (3) the geometry $T^2/\mathbb{Z}_2$ and radius
$R$, with no stabilization mechanism specified; (4) $\Delta_L,\Delta_c$;
(5) Yukawa matrices, the Higgs potential, and the flavor structure of
$M_N$; (6) a UV completion, i.e. the existence of a non-supersymmetric 6D
quantum-gravity vacuum, which is unconstructed. Input (2) is where the
selection actually happens: dropping identical chirality or minimality,
enumerations of anomaly-consistent assignments admit $N_{\rm gen}=2,4,5$.
The outputs, conditional on those inputs, are: $3\mid N_{\rm gen}$; the
existence of right-handed neutrinos; an axion solving strong CP, as a
necessary consequence of the GS mechanism rather than an added field; an
accompanying photon-only ALP. Not outputs, despite earlier listing: the
seesaw scale of neutrino masses, which follows only under the added
assumption $M_N\sim M_f$, and the relation $M_{\rm Pl}=RM_f^2$, which is
the dimensional-reduction definition of $M_f$ given $R$, not a derived
result. Not output: mass hierarchies,
mixing angles and CP phases (bulk Yukawas give uniform zero-mode overlaps;
fixed-point-localized kinetic terms could manufacture hierarchies only by
adding per-generation inputs, a transfer of debt we do not count as
progress); gauge coupling values or unification ($g_4^2=g_6^2/(2\pi R)^2$
relates 4D to 6D couplings but their ratios are free); the Higgs hierarchy
($M_f\sim10^{14}$ GeV requires fine-tuning, with no supersymmetric
protection available); radius stabilization, vacuum selection, and the
cosmological constant.

### 8.3 A narrow window for the fundamental scale

Our combination of two bounds gives a quantitative, falsifiable window.

*Lower bound (cited).* Astrophysical limits on axion couplings to photons
and nucleons (red giants, SN 1987A), minimized over $\Delta_L,\Delta_c$,
give $1/R>10^6$ TeV, i.e. $M_f>10^{11}$ TeV $=10^{14}$ GeV
[FPT01, eqs. (32), (33)].

*Upper bound (our combination).* In the seesaw,
$m_\nu\sim m_D^2/M_N$. Taking $M_N\sim M_f$ (the natural size of a Majorana
mass protected by no symmetry), the heaviest neutrino
$m_\nu\simeq0.05$ eV, and $y_\nu\le1$ so that the Dirac mass obeys
$m_D=y_\nu v/\sqrt2\le v/\sqrt2=174$ GeV, gives

$$M_f\;\lesssim\;\frac{(174\ {\rm GeV})^2}{0.05\ {\rm eV}}
\;\simeq\;6\times10^{14}\ {\rm GeV}.$$

(An earlier version of this estimate used $m_D\le123$ GeV, which
corresponds to $v=174$ GeV rather than $v/\sqrt2$; the corrected bound is
the one above.) The window is therefore
$M_f\in[10^{14},\,6\times10^{14}]$ GeV, with
$1/R=M_f^2/M_{\rm Pl}\in[8\times10^8,\,3\times10^{10}]$ GeV and required
Dirac mass $m_D\in[71,\,174]$ GeV: the neutrino Yukawa must be top-like,
$y_\nu\sim O(1)$, opposite to the usual picture of a tiny $y_\nu$. This is
a falsifiable prediction of the minimal branch. Kaluza–Klein modes at
$1/R\gtrsim8\times10^8$ GeV are beyond colliders; the number of KK species,
$(M_fR)^2=(M_{\rm Pl}/M_f)^2\sim10^{10}$, gives a species scale
$M_{\rm Pl}/\sqrt{N_{\rm species}}\sim M_f$, self-consistent with no margin.

### 8.4 Axion couplings: $\Delta_{L,c}\sim M_f$ is excluded; $\Delta_{L,c}\sim1/R$ survives

The window above assumed nothing about $\Delta_{L,c}$ beyond the cited
minimization. We computed the pseudoscalar coupling matrix explicitly
(script `route_a_axion_couplings.py`), taking the 6D GS term and its
dimensional reduction from [FPT01, eqs. (4), (14)] — including the orbifold
factor $1/2$ — canonical kinetic terms $\frac12\sum(\partial\varphi)^2$,
no fixed-point mass terms, gauge couplings at their low-energy values
($\alpha_s=0.118$, $g=0.652$, $g'=0.358$, $\sin^2\theta_W=0.231$; running
to $1/R$ changes coefficients by $O(1)$, not the conclusions), and
$M_{\rm Pl}=RM_f^2$ with $M_{\rm Pl}=1.22\times10^{19}$ GeV.

Writing
${\cal L}\supset\sum_i\varphi_i\,[C^G_i\,{\rm Tr}\,V\tilde V
+C^W_i\,{\rm Tr}\,L\tilde L+C^Y_i\,F\tilde F]$ for
$\boldsymbol\varphi=(b^L,b^c,c^L,c^c)$ and
$A\equiv R^3/(\sqrt3\,\pi^3)$, the coupling matrix (rows $G,W,Y$) is

$$
C=\begin{pmatrix}
A\,\dfrac{g_s^2g^2\Delta_L^2}{48} & 0 & 0 & -\dfrac{1}{3\Delta_c^2R}\\[6pt]
A\,\dfrac{g^4\Delta_L^2}{6} & A\,\dfrac{g_s^2g^2\Delta_c^2}{48} &
-\dfrac{1}{3\Delta_L^2R} & 0\\[6pt]
A\,\dfrac{g^2g'^2\Delta_L^2}{144} & -A\,\dfrac{g_s^2g'^2\Delta_c^2}{96} & 0 & 0
\end{pmatrix}.
$$

The structure decides the physics. The $b$-field couplings scale as
$\Delta^2R^3$ and the $c$-field couplings as $1/(\Delta^2R)$; minimizing
the total coupling balances them at $\Delta^4\sim R^{-4}$, i.e.
$\Delta\sim1/R$. The "natural" choice $\Delta_{L,c}\sim M_f$ is off this
balance by $(M_fR)^2=M_{\rm Pl}/M_f\sim10^5$. The photon coupling vector is
$\mathbf v_\gamma=\frac12\sin^2\theta_W\,\mathbf C^W
+\cos^2\theta_W\,\mathbf C^Y$ and the gluon vector is
$\mathbf v_G=\mathbf C^G$ [FPT01, eq. (21)]; with canonical kinetic terms
the rotation to physical fields is orthogonal. The physical axion is
$a=\hat{\mathbf v}_G\cdot\boldsymbol\varphi$ with decay constant defined by
${\cal L}\supset\frac{\alpha_s}{8\pi}\frac{a}{f_a}G^a\tilde G^a$, giving
$f_a=g_s^2/(16\pi^2|\mathbf v_G|)$ and
$m_a\simeq5.7\,\mu{\rm eV}\,(10^{12}\,{\rm GeV}/f_a)$. The companion ALP
$a'$ lies along the component of $\mathbf v_\gamma$ orthogonal to
$\mathbf v_G$; having no gluon coupling it receives no QCD potential and is
massless ($SU(2)$ instanton contributions are exponentially small). Direct
photon couplings in the convention
${\cal L}=-\frac14g_{\varphi\gamma}\varphi F_{\rm em}\tilde F_{\rm em}$ are
$g_{a\gamma}^{\rm dir}=4|\mathbf v_\gamma\cdot\hat{\mathbf v}_G|$ and
$g_{a'\gamma}=4|\mathbf v_\gamma^\perp|$, with rotation-invariant total
$\sqrt{(g_{a\gamma}^{\rm dir})^2+g_{a'\gamma}^2}=4|\mathbf v_\gamma|$,
which is what stellar-cooling limits constrain. The $\pi^0$-mixing
contribution $|g_{a\gamma}^{\rm mix}|\simeq\frac{\alpha}{\pi f_a}\times0.96$
is evaluated separately; sign interference is an $O(1)$ uncertainty.

Numerically, at $\Delta_{L,c}=M_f$ one finds $f_a\sim2$–$170$ GeV and
$4|\mathbf v_\gamma|\sim10^{-4}$–$10^{-2}$ GeV$^{-1}$ across the window,
exceeding the CAST bound $g_{a\gamma}<0.66\times10^{-10}$ GeV$^{-1}$
($m_a\lesssim0.02$ eV) [CAST17] by six to eight orders of magnitude.
$\Delta_{L,c}\sim M_f$ is dead, and with it an earlier order-of-magnitude
estimate $m_a\sim10^{-8}$ eV, which we retract. The model survives only
with $\Delta_{L,c}$ of order $1/R$, in regions that differ by sector:
at $M_f=10^{14}$ GeV the scan below gives $\xi_L\equiv\Delta_LR\in[1.7,5.5]$
and $\xi_c\equiv\Delta_cR\in[6.9,295]$ (the "$(1$–$30)/R$" shorthand in
earlier versions described neither). Representative values
at $\Delta_L=\Delta_c=\xi/R$:

| $M_f$ [GeV] | $\xi$ | $f_a$ [GeV] | $m_a$ | $g_{a\gamma}^{\rm dir}$ | $g_{a\gamma}^{\rm mix}$ | $g_{a'\gamma}$ | $4|\mathbf v_\gamma|$ |
|---|---|---|---|---|---|---|---|
| $10^{14}$ | 3 | $2.1\times10^{8}$ | 27 meV | $1.8\times10^{-13}$ | $1.1\times10^{-11}$ | $2.1\times10^{-11}$ | $2.1\times10^{-11}$ |
| $10^{14}$ | 10 | $3.1\times10^{8}$ | 18 meV | $3.4\times10^{-11}$ | $7.1\times10^{-12}$ | $5.0\times10^{-12}$ | $3.4\times10^{-11}$ |
| $2\times10^{14}$ | 3 | $8.3\times10^{8}$ | 6.9 meV | $4.6\times10^{-14}$ | $2.7\times10^{-12}$ | $5.3\times10^{-12}$ | $5.3\times10^{-12}$ |
| $2\times10^{14}$ | 10 | $1.2\times10^{9}$ | 4.6 meV | $8.5\times10^{-12}$ | $1.8\times10^{-12}$ | $1.2\times10^{-12}$ | $8.6\times10^{-12}$ |
| $3\times10^{14}$ | 3 | $1.9\times10^{9}$ | 3.1 meV | $2.0\times10^{-14}$ | $1.2\times10^{-12}$ | $2.3\times10^{-12}$ | $2.3\times10^{-12}$ |
| $3\times10^{14}$ | 10 | $2.8\times10^{9}$ | 2.0 meV | $3.8\times10^{-12}$ | $7.9\times10^{-13}$ | $5.5\times10^{-13}$ | $3.8\times10^{-12}$ |

(couplings in GeV$^{-1}$; the first row, $m_a=27$ meV, lies outside the
$m_a\lesssim0.02$ eV range of the quoted CAST bound, so stellar-cooling
limits are the applicable comparison there). Scanning for
$4|\mathbf v_\gamma|<0.66\times10^{-10}$ GeV$^{-1}$ and
$f_a>10^9$ GeV (an SN 1987A-scale nucleon-coupling criterion) restricts
$\Delta_L$ to within a few times $1/R$ — the balance between the $b^L$ and
$c^L$ photon couplings — while $\Delta_c$ ranges wider. The surviving
signature is a meV-scale axion ($f_a$ up to $\sim2.8\times10^9$ GeV in
the table; the lower part of that range sits below the $f_a>10^9$ GeV SN
criterion just used, so survival there rests on that criterion's
accuracy, cf. §12.3),
$g_{a\gamma}\sim10^{-12}$–$10^{-11}$ GeV$^{-1}$, in dielectric-haloscope
target range) accompanied by a massless ALP with comparable or larger
photon coupling, just below CAST and stellar limits and within reach of
next-generation helioscopes. The ratio $g_{a'\gamma}/g_{a\gamma}$ is not a
fixed number: for direct couplings alone it depends strongly on $\xi$;
including mixing it is $O(0.1$–$10)$ in the surviving region. We record it
as parameter-dependent, not as a prediction.

**Origin of $\Delta_{L,c}\sim1/R$: no input-reducing mechanism (D8, D9).**
We enumerated nine candidate mechanisms against a criterion fixed in
advance: the mechanism must fix the ratio $\xi_L/\xi_c$ or the absolute
values $\xi_{L,c}\equiv\Delta_{L,c}R$ from geometry, quantization, or a
fixed point, actually reducing the input count by at least one; exchanging
$\Delta$ for a new continuous parameter (modulus vev, warp factor,
localization coefficient) counts as zero reduction. The surviving region
at $M_f=10^{14}$ GeV is $\xi_L\in[1.7,5.5]$, $\xi_c\in[6.9,295]$. String
canonical normalization fixes $\Delta\sim M_f$, outside the surviving
region — already excluded above. Tensor-branch scalar vevs, localized
kinetic terms, and warped geometry exchange $\Delta$ for a new input. An
asymptotic-safety attractor for $\xi$ is speculative and faces the same
finite-interval problem as $y_\nu$ suppression (§12.3): lowering $\Delta$
by $10^5$ over $\ln(M_fR)\approx11.5$ e-folds needs anomalous dimension
$\sim-1$ per e-fold, and a fixed point at $\delta^*=\Delta/k=O(1)$ gives
$\Delta(M_f)\sim M_f$, not $1/R$. A composite $B$ field adds more debt than
it removes. The one calculable candidate, flux quantization on
$T^2/\mathbb Z_2$, was tested against preregistered criteria and rejected
(D9): SM gauge flux makes zero-mode counts field-dependent
($|nq_Y|$) and destroys the uniform three-generation structure (and
non-abelian flux breaks the SM group); an added $U(1)_X$ flux redefines
the model and gives the pseudoscalars $m\sim1/R$ masses, killing the
massless ALP and the axion; $H=dB$ flux has no 3-cycle to wrap. Flux that
couples destroys the spectrum or the masslessness; flux that does not
couple cannot fix $\Delta$. Even the coefficient is unfixed: the closest
Stückelberg estimate gives $\xi_L=2g\approx1.30$, below the surviving
region, and no estimate puts $\xi_L$ and $\xi_c$ in their regions at the
same flux quantum. Conclusion: $\Delta_{L,c}\sim1/R$ is confirmed as a
mandatory input of unconstructed origin. Counting $f_a$ as the input in
forms 1 and 3 (§12) is therefore legitimate bookkeeping, $\Delta$ and
$f_a$ must not be counted simultaneously, and the meV axion signature
remains conditional. Input reduction, if it comes, must come from the
ultraviolet completion itself. Reopening condition: a concrete UV
structure fixing $\Delta$ while preserving the spectrum and pseudoscalar
masslessness.


### 8.5 Debts and falsification

The largest debt is UV completion: controllable 6D quantum gravity
(F-theory, heterotic) is supersymmetric and cannot house this model;
non-supersymmetric chiral 6D string vacua exist [2406.00185] but none with
the Dobrescu–Poppitz spectrum is known. We checked the existing
classifications explicitly (2026-12-24): the one known non-supersymmetric
tachyon-free 6D string vacuum has gauge group $SU(5)^4\times U(1)^4$
(rank 20), 460 charged fermions paired with 460 complex scalars, and a
single Green–Schwarz tensor with $I_8=\frac{1}{12}X_4Y_4$; the
non-supersymmetric heterotic models are 10-dimensional compactifications
with large gauge groups and hidden sectors; and the 6D supergravity
classification (19,847 theories at $T=0$) covers only
$\mathcal N=(1,0)$ multiplets, which this model excludes by definition.
The mismatch is structural, in four parts: classification scope (no
complete classification of non-supersymmetric 6D vacua exists), rank and
spectrum size (Narain-lattice rank $\sim20$ and hundreds of charged fields
versus rank 4 and minimal content; breaking down to the SM would leave
thresholds and a hidden sector that break the minimality input), tensor
number (heterotic Green–Schwarz cancellation uses one universal $B$ field,
whereas this model needs two tensors with independent mass parameters
$\Delta_L,\Delta_c$; no known string vacuum has that structure), and
stability (known non-supersymmetric vacua carry a positive one-loop
cosmological constant and a dilaton potential, not the static
Minkowski$_6\times T^2/\mathbb Z_2$ background assumed here). This is not a
non-existence proof: an unknown vacuum, or a non-string ultraviolet
completion such as route C, is not excluded. The debt is thereby located
precisely — not a blank in the classification, but a structural
incompatibility with every known vacuum. Second, $\Delta_{L,c}\sim1/R$ is
now a required input whose origin — why the GS tensor mass parameters are
set by the compactification scale — is unconstructed. Third, radius
stabilization and the Higgs fine-tuning are unaddressed. The minimal
branch of route A alone — i.e. with the seesaw retained, as in forms 1
and 3 — dies if (i) a neutrino model requiring $y_\nu\ll1$ is
established, (ii) axion/ALP couplings are measured incompatibly with
the surviving region above, or (iii) extra dimensions are found at
$1/R\ll10^8$ GeV. Condition (i) does not apply to form 2, where
$y_\nu\sim10^{-13}$ is the prediction itself and the same observation
is consistency, not falsification; "minimal branch" in this section
means route A's branch, not form 2's. Route A is not a skeleton for a theory of everything; its
value is that three discrete problems — generation divisibility, strong CP,
right-handed neutrinos — are tied together in one model with a quantitative
window, at the price of the inputs listed.

**Global form, tensor quantization, and orbifold data (D7, D10, D12).**
The model definition is now completed in three respects that were
previously implicit. First, the tensors $B^L,B^c$ are non-chiral 2-forms
carrying the mass parameters $\Delta_{L,c}$ (option B2). The chiral
alternative (self-dual/anti-self-dual pair, B1) is excluded within this
model: a chiral 2-form cannot carry $\Delta$, contributes to the
gravitational anomaly and changes the field-content balance, and would
invalidate the coupling matrix and surviving region of §8.4. A
consequence is that the Monnier–Moore global-anomaly theorems, proved for
6D $(1,0)$ supergravity with a unimodular string-charge lattice, do not
apply to this non-supersymmetric model; the global definition of the GS
term must instead be given as a Stückelberg-type term in differential
cohomology, which is unformulated — an unfinished calculation, not a
contradiction. Second, the orbifold parity assignment is the standard one
($A_\mu$, Higgs, and $\Phi$ even; $A_{5,6}$ odd; one chiral zero mode per
fermion; both tensor components retaining zero modes, giving four
pseudoscalars). Alternatives are excluded by the zero-mode spectrum, the
strong-CP solution, or form 2's requirements, or else abandon the minimal
branch; the standard assignment is part of the already-counted geometry
input and adds nothing. Third, the global form of the gauge group
$\Gamma_n$ ($n=1,2,3,6$) and the $B$-period lattice $\Lambda^{(m)}$
($B$ period $2\pi m\mathbb Z$) form a single discrete choice — two faces
of one GS quantization condition — counted as one structural input.
With $I_8=X_4\wedge Y_4$ as factorized in §12.3, the period condition
$m\int X_4,\,m\int Y_4\in\mathbb Z$ was evaluated for all pairs (D12):
the unit lattice $\Lambda^{(1)}$ fails for every $\Gamma_n$ (e.g.
$\Gamma_1$ with one $SU(3)$ instanton gives $\int Y_4=-3/2$, a genuine
half-integer, not a basis artifact), but admissible pairs exist —
$(\Gamma_1,\Lambda^{(2)})$, $(\Gamma_3,\Lambda^{(2)})$,
$(\Gamma_2,\Lambda^{(8)})$, $(\Gamma_6,\Lambda^{(8)})$ — so route A and
form 2 do not die by GS period quantization. The pair is not uniquely
determined, so the structural input does not convert to an output; the
model selects a $B$ sector without unit-charge strings, and $m$ survives
as a global-sector prediction difference (domain-wall number
$N_{\rm DW}$, $\theta_{\rm QCD}$ periodicity) without changing
low-energy predictions. The period condition is necessary, not
sufficient: the remaining global-anomaly components are listed in §12.3.


## 9. Route B: the Dark Dimension as a correlated dark-sector module

### 9.1 Model definition

We fix the Dark Dimension scenario of Montero–Vafa–Valenzuela [MVV22] to a
concrete benchmark. The geometry is $M_4\times S^1/\mathbb{Z}_2$ with
micron-scale radius; we take $R=5\,\mu$m as benchmark, in the middle of the
allowed window $R\sim1$–$30\,\mu$m. Standard Model fields live on a
codimension-1 brane and have no KK excitations. The bulk contains 5D
gravity (non-supersymmetric), a bulk $U(1)_{B-L}$ gauge field, three bulk
right-handed neutrinos (that anomaly cancellation requires three is a claim
of [MVV25], cited), and the radion. The QCD axion is brane-localized, the
natural case of [GV24]; this is a choice against bulk localization,
recorded as part of route B's own ledger (not in the main accounting,
§12.5). Dark matter is produced gravitationally as the
brane cools from $T\sim4$ GeV: bulk KK gravitons are thermally produced and
cascade-decay from heavy to light modes, leaving a present-day mean mass in
the keV range [GMOV22]. Radion stabilization is not part of the definition;
it is the model's largest unconstructed piece and is treated in §9.3.

### 9.2 Accounting and correlated predictions

The inputs are $\Lambda$ ($\Lambda^{1/4}\simeq2.3$ meV) and $M_{\rm Pl}$ as
observed quantities, the swampland conjectures (distance, de Sitter, weak
gravity) as unproven theoretical premises, the radion stabilization
potential as an assumption, cosmological initial conditions (brane initial
temperature, de Sitter lifetime of order the Hubble time), and the $B-L$
breaking scale and Yukawa matrices for the neutrino sector. "The only input
is $\Lambda$" is not accurate, and we do not claim it.

From these, scaling relations cited from the literature give, at the
benchmark $R=5\,\mu$m: KK spacing $m_{\rm KK}=\hbar c/R\simeq0.039$ eV
($0.007$–$0.2$ eV over the window; note $\Lambda^{-1/4}$ corresponds to
$\approx86\,\mu$m, so $R$ being an order of magnitude smaller is a
coefficient-level residue); five-dimensional Planck scale
$M_5=(M_{\rm Pl}^2m_{\rm KK})^{1/3}\simeq6\times10^8$ GeV
($3\times10^8$–$10^9$ GeV over the window), below the Higgs-potential
instability scale $\sim10^{11}$ GeV; dark-matter mean mass today
$1$–$100$ keV [GMOV22], with astrophysical constraints favoring at most a
few hundred keV and $R\sim1$–$30\,\mu$m [LS23]; neutrino mass scale
$m_\nu\sim m_{\rm KK}\sim\Lambda^{1/4}$ with a keV sterile tower and a
$B-L$ gauge boson at $m_{B-L}\sim100$ GeV, $g_{B-L}\sim10^{-10}$ [MVV25];
and axion decay constant $f_a\sim M_5$; over the $M_5$ window just
stated that gives $f_a\sim3\times10^8$–$10^9$ GeV and
$m_a\sim6$–$19$ meV, whereas the cited range $f_a\sim10^9$–$10^{10}$ GeV,
$m_a\sim0.6$–$6$ meV [GV24] implicitly carries an unstated $O(10)$
coefficient in $f_a\sim M_5$. The A/B overlap statements below are
therefore coefficient-dependent, not fixed by the scaling alone. Two debts are transferred, not paid: the DM
abundance matches only under the initial-condition and lifetime
assumptions, and neutrino mixing angles and the detailed hierarchy remain
Yukawa inputs — the model gives the scale, not the flavor structure.

Three predictions follow, and their correlation is the model's testable
core (our formulation). (1) *Short-distance gravity.* The Newtonian
potential becomes $V(r)=-(Gm_1m_2/r)[1+2e^{-r/R}+\cdots]$: a Yukawa term
of strength $\alpha\simeq2$ and range $\lambda=R$, i.e. $\alpha=2$,
$\lambda=5\,\mu$m at benchmark. Eöt-Wash bounds gravity-strength Yukawa
terms to $\lambda<38.6\,\mu$m at 95% CL [Lee20], so the window sits just
below current limits. Excluding $\alpha=1$ down to $\lambda=1\,\mu$m closes
the window and kills the model. (2) *Decaying dark matter.* KK gravitons of
mean mass $\bar m_{\rm DM}$ decay with rate of order
$\Gamma\sim\bar m^3/M_{\rm Pl}^2$; the observable signal is photon and
$e^+e^-$ injection at the end of the cascade, constrained by CMB
distortions, the extragalactic background, the 511 keV line and Ly$\alpha$
[LS23]. The signature is a broad tower spectrum, not a monochromatic line —
the discriminant against ordinary sterile-neutrino dark matter. (3) *meV
axion and weak $B-L$*, in dielectric-haloscope and beam-dump reach
respectively; the axion is not the main DM component, so its signal is set
by couplings, not abundance. All three are tied to the single parameter
$R$: $\lambda_{\rm Yukawa}=R$, $M_5\propto R^{-1/3}$, $f_a\sim M_5$,
$m_a\propto R^{1/3}$, $m_{\rm KK}=\hbar c/R$. Measuring $R$ in short-distance
gravity fixes the axion mass and the DM tower spacing simultaneously; any
one observable landing outside its window collapses the whole structure.

Route B does not touch the generation number, charged-fermion hierarchy and
mixing, the origin of the gauge group, coupling values, baryogenesis, or
inflation. Because the SM brane's internal structure is outside the model,
it is in principle compatible with brane flavor mechanisms and with routes
A and C; it is an orthogonal module. Its meV axion overlaps in mass with
route A's, and the decay constants partially overlap
(A: $f_a$ up to $\sim2.8\times10^9$ GeV; B: $3\times10^8$–$10^9$ GeV from
$f_a\sim M_5$ over its window, or $10^9$–$10^{10}$ GeV in the cited
normalization), so identifying the
two axions is a question worth posing but not one we resolve.

### 9.3 Radion stabilization and the fine-tuning measure

We constructed the minimal stabilization potential and quantified its tuning
(script `route_b_radion_calc.py`). In the Einstein frame, with
$x\equiv R/R_0$, the contributions scale as: bulk cosmological constant
$\Lambda_5$, Jordan-frame density $\Lambda_5R$, Einstein-frame $x^{-1}$;
brane tension $T$, density $T$, scaling $x^{-2}$; bulk-field Casimir
energy, density $c/R^4$, scaling $x^{-6}$ (conformal factor $x^{-2}$
included). The three-term potential

$$V(x)=\rho_\Lambda\left[a\,x^{-1}+b\,x^{-2}+t\,x^{-6}\right],
\qquad \rho_\Lambda=(2.3\,{\rm meV})^4=2.80\times10^{-47}\,{\rm GeV}^4,$$

with $t$ the Casimir term in units of $\rho_\Lambda$, is fixed uniquely by
requiring a minimum at $x=1$ with $V=\rho_\Lambda$
($a+b+t=1$, $-a-2b-6t=0$):

$$a=2+4t,\qquad b=-1-5t,\qquad V_{,\ln x\ln x}/\rho_\Lambda=-2+20t,$$

so a minimum requires $t>0.1$: positive Casimir energy (boson-dominated
bulk content) balanced against a larger negative brane-tension term and a
positive bulk cosmological constant. Goldberger–Wise-type terms add
logarithmic freedom but their overall scale is set by boundary potentials,
so the tuning discussion is unchanged.

Define the tuning $D\equiv\log_{10}(\max_i|V_i|/\rho_\Lambda)$, the number
of decades of cancellation required. The Casimir coefficient per degree of
freedom is $|c|\sim5\times10^{-4}$ (sign depending on boundary conditions
and statistics; for gravity plus three right-handed neutrinos the minimal
model gives a negative potential [Cas26]). At $R=5\,\mu$m the Casimir term
is $t=41$ (43 in round numbers), i.e. about $40\,\rho_\Lambda$; the largest term in the
balance is $|b|\rho_\Lambda\simeq206\,\rho_\Lambda$ and $D\simeq2.3$. At
$R=13\,\mu$m the Casimir term itself equals $\rho_\Lambda$. This proximity
is the premise $R\sim\Lambda^{-1/4}$ at work, and it is the quantitative
content of claims that Casimir energy sets the dark-energy scale
[AA23, Cas26]: *if* the other terms are held at this scale, tuning is two
to three decades. But at natural UV size they are not ($R=5\,\mu$m,
$M_5\simeq6\times10^8$ GeV):

| term | natural size | $D$ (decades) |
|---|---|---|
| brane tension $T\sim M_5^4$ | $1.4\times10^{35}$ GeV$^4$ | 81.7 |
| bulk CC $\Lambda_5R\sim M_5^2M_{\rm Pl}^2$ | $\sim10^{54}$ GeV$^4$ | 100.9 |
| SM vacuum energy (electroweak$^4$) | $10^{8}$ GeV$^4$ | 54.6 |
| Casimir ($c\sim5\times10^{-4}$) | $43\,\rho_\Lambda$ | 1.6 |

Cancelling tension and bulk cosmological constant down to the Casimir scale
requires 82–101 decades of tuning. That is 20–40 decades better than the
4D cosmological-constant problem (122 decades), purely because $M_5$ is
low; no cancellation mechanism is provided. A sequestering, supersymmetry,
or symmetry mechanism is additionally required, and without one the debt is
transferred, not paid.

There is a further trade-off. With canonical radion $\phi$,
$d\ln R=d\phi/(\sqrt6M_{\rm Pl})$ up to $O(1)$ model-dependent factors, the
radion mass is $m_\phi^2=V_{,\ln x\ln x}/(6M_{\rm Pl}^2)
=\frac{-2+20t}{2}H_0^2$. At the natural balance $t\simeq43$,
$m_\phi\simeq20H_0\sim3\times10^{-32}$ eV: a cosmological-range scalar with
generically gravitational-strength coupling ($\alpha_\phi\sim0.1$–$1$) to
brane matter, in conflict with fifth-force and scalar–tensor limits.
Avoidance requires either a coupling-suppression/screening mechanism (not
in the model; rolling-radion quintessence variants [Cas26] still assume the
suppression) or a heavy radion: range below the $38\,\mu$m experimental
limit needs $m_\phi\gtrsim5\times10^{-3}$ eV, i.e. $t\gtrsim10^{60}$,
about 61 decades of cancellation. The KK Yukawa prediction
($\alpha\simeq2$, $\lambda=R$) itself is independent of stabilization
details, but a light radion would add a long-range scalar force on top of
it. Fine-tuning and fifth-force avoidance trade against each other.

**Preregistered pass criteria and verdict (D11).** To make "cancellation
mechanism supplied" checkable, we fixed three criteria that any proposed
mechanism must meet simultaneously; an unquantified mechanism counts as
failing until quantified. C1 (fine-tuning): $D\le3$, the level the
Casimir-only balance itself reaches ($D\simeq2.3$ at $t=41$); $3<D\le10$
is partial improvement, not a pass. C2 (fifth-force avoidance): either
(a) a heavy radion, $m_\phi\ge5\times10^{-3}$ eV (range
$\le38\,\mu$m), or (b) numerically demonstrated coupling
suppression/screening at solar-system scales
($\alpha_\phi\lesssim10^{-5}$). C3 ($R$ window and sign): minimum at
$R\in[1,30]\,\mu$m with $V_{\min}=\rho_\Lambda$ and the required sign
($t>0.1$) following from the field content, with any extension counted as
input. Substituting existing numbers: the Casimir balance passes C1 only
under the assumption that other terms are already suppressed, fails C2
($m_\phi\sim3\times10^{-32}$ eV at generic coupling), and fails C3 in
the minimal content, whose Casimir sign is negative [Cas26]; natural UV
values fail C1 at $D=81.7$–$100.9$; Goldberger–Wise, sequestering,
supersymmetry, and chameleon screening are unquantified for this model
and fail as stated. Within the three-term model C1 and C2(a) are
provably incompatible: C1 requires $t\le200$, hence
$m_\phi\lesssim45H_0\sim7\times10^{-32}$ eV, about 61 orders below
C2(a), which conversely requires $t\ge1.3\times10^{60}$ and $D\gtrsim60$.
The heavy-radion escape is therefore closed within this potential. The
remaining C2(b) route was then tested directly (D25): the radion coupling
is geometrically fixed, $A(x)=x^{-1/2}$,
$\alpha=d\ln A/d(\phi/M_{\rm Pl})=-1/(2\sqrt6)\simeq-0.20$, so C2(b)
needs a suppression factor $\simeq2\times10^4$ in amplitude. Every known
mechanism fails within the model as formulated, for structural reasons:
chameleon screening has no equilibrium point in matter density, because
matter drives decompactification ($A$ decreases with $R$) and the
three-term potential has no wall at large $x$ — adding one sharp enough
for thin-shell suppression requires a feature width
$\Delta\ln R\lesssim10^{-27}$ under C1; symmetron and minimum-coupling
(Damour–Polyakov) mechanisms presuppose a point with $\alpha=0$, which the
monotone $A(x)$ does not have (symmetron parameters can be fitted only by
replacing the coupling function and potential, at three inputs including
$\lambda\sim10^{-122}$; a minimum-coupling attractor needs its extremum
to coincide with the potential minimum to $10^{-5}M_{\rm Pl}$, against
C3); Vainshtein/K-mouflage screening needs a strong-coupling scale
$\Lambda\lesssim10^{-5}$ eV, below $1/R\simeq40$ meV, i.e. breakdown of
the dimensional-reduction EFT (operator enhancement $\sim10^{68}$);
brane-localized kinetic terms with $Z\gtrsim4\times10^8$ would dilute
the correlated KK Yukawa prediction $\alpha_{\rm KK}\simeq2$ to
$\sim10^{-8}$, deleting the model's testable core; warped geometry is a
model replacement requiring C3 to be rebuilt. Reading
$\alpha_\phi\lesssim10^{-5}$ as a force ratio (suppression $\sim90$)
does not change any verdict. C2(b) is therefore closed within the
present model, not merely unquantified; reopening requires a potential
with a density equilibrium point that does not break the monotonicity of
$A(x)$, or a structure producing $Z$ while preserving
$\alpha_{\rm KK}$, stated quantitatively. Verdict: the potential's shape is
constructed and the Casimir–$\rho_\Lambda$ proximity is a genuine
positive element, but no existing mechanism passes C1–C3, and the
remaining debts are precisely (i) a mechanism cancelling tension and
bulk cosmological constant to $D\le3$, (ii) quantified radion coupling
suppression/screening, and (iii) positive Casimir sign without added
input. Until all three are supplied together, no naturalness claim can
be made, and re-examining mechanisms that do not meet the criteria is
recorded as re-investigation, not progress.

## 10. Route C: asymptotic safety and the fixed-point cascade

### 10.1 Framework

Asymptotic safety plus the Standard Model is, in our survey, the only route
with a held-out prediction carrying no free parameter beyond measured SM
inputs ($m_t$ and the gauge couplings), conditional on $A_\lambda>0$ and
the desert, that subsequently matched:
Shaposhnikov–Wetterich predicted in 2009 that, if no new scale intervenes
below the Planck scale and the gravity-induced anomalous dimension obeys
$A_\lambda>0$, then $m_H=126$ GeV within a few GeV [SW09]; the measured
value is $\approx125$ GeV. Our construction generalizes this single success
into a *fixed-point cascade*. At a UV fixed point the dimensionless
couplings obey $\beta_i(g^*)=0$ and the theory is scale invariant. Of the
directions away from the fixed point, only the relevant (IR-repulsive) ones
remain free parameters; irrelevant (IR-attractive) couplings are predicted
as functions of the relevant ones. "How many of the 19 SM parameters are
inputs and how many predictions" thereby becomes a question about the signs
of the eigenvalues of the stability matrix
$M_{ij}=\partial\beta_i/\partial g_j|_*$. This framing avoids the vacuum
selection and measure problems that burden landscape routes: predictivity
is the finiteness of the relevant directions, and selection is replaced by
measurement of their values. The weakness is equally clear: existence of
the fixed point and the count of relevant directions depend on
non-perturbative approximations (FRG truncations, regulators), and the
literature disagrees on whether matter content is bounded above (no bound:
[MPW15]; regulator-dependent bound: [2005.12356]).

Predictivity decomposes into three conditions: (1) a fixed point of the full
gravity-plus-matter system exists, in particular the Landau poles of the
hypercharge coupling $g_Y$ and Higgs quartic $\lambda$ being replaced by
fixed points through gravitational antiscreening; (2) the number of
relevant directions is finite and well below the SM parameter count;
(3) an IR trajectory from the fixed point reaches the measured SM values
with no new particles or scales below the Planck scale (the desert
assumption) — any intervening new physics weakens the predictions
accordingly.

The flavor mechanism, due to Eichhorn–Held and collaborators, is "mass from
charge" [EH17, EH18, EGH25]. Gravitational fluctuations contribute a term
$-f_y\,y$ to Yukawa beta functions ($f_y$ a function of the gravitational
couplings), while gauge fluctuations contribute hypercharge-dependent terms.
Top and bottom Yukawa fixed-point values therefore split by their charges,
generating $m_t-m_b\approx170$ GeV dynamically, with a retrodiction
$M_{t,\rm pole}\approx171$ GeV against the measured $\approx172.5$ GeV
[EH17]. Right-handed neutrinos carry no hypercharge, so $y_\nu$ is driven
to zero at the fixed point and Dirac neutrino masses are dynamically small
without a seesaw scale [EH22]. Eichhorn–Gyftopoulos–Held further argue that
the near-diagonality of CKM versus the large PMNS mixing follows from the
same structure: CKM relations $|V_{ud}|^2+|V_{us}|^2\approx1$ and
$|V_{cd}|^2+|V_{cs}|^2\approx1$ are claimed as properties of an
IR-attractive fixed line, satisfied by data at $10^{-5}$ and $10^{-3}$
precision respectively. As stated these two relations are unitarity
identities — the deviations are $-|V_{ub}|^2\approx-1.4\times10^{-5}$ and
$-|V_{cb}|^2\approx-1.7\times10^{-3}$ for any unitary CKM matrix, with no
asymptotic-safety input — so whatever non-trivial content the cited claim
has (presumably a relation among the small elements themselves) is not
distinguished from unitarity in this formulation, and we do not count
these two relations as evidence;
while the smallness of $y_\nu$ switches off the attraction in the lepton
sector, tying large PMNS mixing to $\sum m_\nu\lesssim O(1)$ eV [EGH25].
Our integration reads these as stages of one cascade — UV fixed point
(gravity plus gauge), Yukawa fixed point (charge splitting), mixing fixed
line (IR attraction), neutrino exception (no charge, no attraction) —
answering "why is only the top heavy, why are neutrinos light, why is CKM
diagonal and PMNS not" with one mechanism. The literature's fixed-point
analyses, however, treat mainly the third generation. Whether the
accounting survives for all generations is a calculation, done in §11.

### 10.2 Predictions and limits of route C alone

Four falsifiable predictions: (1) neutrinos are Dirac, hence
neutrinoless double beta decay ($0\nu\beta\beta$) is not observed;
discovery by LEGEND-1000, nEXO or successors rejects this sector
(current strongest limit KamLAND-Zen $T_{1/2}>3.8\times10^{26}$ yr
[KZ24]; non-observation is consistent but, asymmetrically, not
confirmation). The accompanying bound $\sum m_\nu\lesssim O(1)$ eV
stated in earlier versions no longer functions as a falsification
condition: cosmological limits already reach
$\sum m_\nu<0.064$–$0.12$ eV (95%, $\Lambda$CDM, DESI+CMB, as
reported in search summaries, original not read here), an order of
magnitude stronger, and form 2 predicts no mass ordering, so the
inverted-ordering floor $\approx0.10$ eV does not engage it. The
$\sum m_\nu$ claim is therefore absorbed into the conditionality of
the suppression generation (§12.3) and not counted separately.
($\sum m_\nu=1$ eV corresponds to $y_\nu\sim5.7\times10^{-12}$; the
claim is generation of smallness, not a precision value. That generation claim is quantitatively conditional, as
§12.3 now states precisely: over the finite Planck-to-electroweak interval
the suppression is a factor $0.991$, against the required
$\ln(1/y_\nu)\simeq28.9$; generation needs a scaling regime of
$\sim1.2\times10^5$ e-folds, or an already-small boundary value.) (2) No new particles or scales below the Planck scale:
discovery of superpartners, extra dimensions, or a TeV $Z'$ breaks the
premise of the $m_H$ prediction and demotes its success to coincidence. The
asymmetry — null results accumulate credit, one discovery collapses it —
is intrinsic. (3) The CKM relations above are, as formulated, unitarity identities
(deviations $-|V_{ub}|^2$ and $-|V_{cb}|^2$); the cited claim that their
precision measures the length of the asymptotic-safety scaling regime is
therefore not a test of the mechanism in this form, and is downgraded to
a cited claim pending a formulation with non-trivial content beyond
unitarity. This also qualifies §11's counting of "3 CKM combinations"
among the predictions: if two of the combinations are these, they are
not predictions, and the prediction count would fall accordingly; the
count is retained below only as the cited accounting, flagged here. (4) Near-criticality
of the Higgs vacuum, $\lambda(M_{\rm Pl})\approx0$, testable through
precision $m_t$ measurements fixing the sign-change scale of $\lambda$.

Route C does not explain the generation number: matter bounds exist in
some truncations and not others, and no bound is known to select $N_f=3$.
For the A$\times$C join the relevant check has been done against the
existing bounds (§12.1): A's 4D matter content
$(N_S,N_D,N_V)=(8,24,12)$ lies inside the benchmark allowed region, so
matter multiplicity alone does not destroy the fixed point at current
approximation level. It does not
predict the cosmological constant, which is a relevant direction whose
$10^{-122}$ smallness remains unexplained (the $\Lambda=0$ variant
[1408.0276] rests on quantizing only conformal fluctuations and is not
mainstream). Gauge group, CP phase and $\theta_{\rm QCD}$ are inputs. What
it uniquely offers is the structure of predictivity itself plus the one
held-out success; what it lacks is discrete structure. That is the gap
route A might fill, and §12 examines the price.

## 11. The full-generation stability matrix: hierarchy is half prediction, half input

We computed the stability-matrix spectrum for the full Yukawa system — all
generations, mixing included (script `route_c_stability_matrix.py`). Setup,
fixed from the literature: gauge beta functions
$\beta_{g_i}=b_{0,i}g_i^3/(16\pi^2)-f_g g_i$ with $b_{0,3}=-7$,
$b_{0,2}=-19/6$, $b_{0,Y}=41/6$ (three generations plus right-handed
neutrinos) [EH18, eq. (1)]; Yukawa beta functions of one-loop SM matrix form
(Machacek–Vaughn) plus a universal gravitational term $-f_yY$, e.g.

$$\beta_{Y_u}=Y_u\Big[\tfrac32\big(Y_u^\dagger Y_u-Y_d^\dagger Y_d\big)+T
-\tfrac{17}{12}g_Y^2-8g_3^2-\tfrac94g_2^2\Big]/(16\pi^2)-f_yY_u,$$

with $T={\rm Tr}(3Y_u^\dagger Y_u+3Y_d^\dagger Y_d+Y_e^\dagger Y_e
+Y_\nu^\dagger Y_\nu)$ and hypercharge coefficients $5/12$, $15/4$, $3/4$
for $Y_d$, $Y_e$, $Y_\nu$ respectively, from $3(Y_L^2+Y_R^2)$, agreeing with
[EH18, eq. (3)] for top and bottom. For $f_g>0$ the gauge fixed point is
$g_{3*}=g_{2*}=0$, $g_{Y*}^2=16\pi^2f_g/b_{0,Y}$ [EH18, eq. (2)]. We
nondimensionalize with $G=g_{Y*}^2$, $\hat Y=Y/\sqrt G$,
$r=16\pi^2f_y/G=41f_y/(6f_g)$, and report eigenvalues in units of
$G/(16\pi^2)$. Sign convention: $\beta=k\partial_kg$; stability eigenvalue
$\lambda<0$ is relevant (free parameter), $\lambda>0$ irrelevant
(prediction), $\lambda=0$ marginal. Assumptions: $f_g>0$; $f_y$ universal
across sectors; one-loop plus linear gravitational term; and a choice of
fixed-point branch, whose sensitivity is assessed below.

Under a diagonal ansatz the fixed-point equations for nonzero entries are
linear in $x_i=y_i^2/G$. The physical branch (third-generation up-type, and
conditionally down-type, nonzero) is: for $r\le1/12$ only
$\hat y_{t*}^2=(r+17/12)/4.5$ is nonzero; for $r>1/12$,
$\hat y_{b*}^2=(r-1/12)/6$ and $\hat y_{t*}^2=\hat y_{b*}^2+1/3$, all else
zero. The relation $\hat y_{t*}^2-\hat y_{b*}^2=1/3$ reproduces
$y_{t*}^2-y_{b*}^2=g_{Y*}^2/3$ [EH18, eq. (5)] and is cited as a check, not
claimed. At benchmark $f_g=9.7\times10^{-3}$ [EH18], $r=0.2$:
$g_{Y*}=0.473$, $y_{t*}=0.281$, $y_{b*}=0.066$, $f_y=2.84\times10^{-4}$.
Other branches exist (lepton-dominated, etc.); which is realized is not
decided by the fixed point but selected by IR data — that the top is
heaviest. This branch selection is a transferred debt, stated as such.

The twelve diagonal (mass) eigenvalues on this branch, in dimensionless
units, are $r$-independent constants for the vanishing entries:

| direction | eigenvalue | verdict |
|---|---|---|
| $y_u,y_c$ | $-1/2$ | relevant (input) |
| $y_t$ | $+3.20$ at $r=0.2$, growing with $r$ | irrelevant (prediction) |
| $y_d,y_s$ | $+1/2$ | irrelevant (prediction) |
| $y_b$ | $+0.155$ at $r=0.2$ | irrelevant (prediction) |
| $y_e,y_\mu,y_\tau$ | $-17/6\approx-2.83$ | relevant (input) |
| $y_{\nu1},y_{\nu2},y_{\nu3}$ | $+1/6$ | irrelevant (prediction) |

The sign pattern is identical for $r\le1/12$ ($y_b$ then a vanishing entry
with eigenvalue $+0.53$ to $+0.69$). Hence: the smallness of the down-type
and neutrino sectors is predicted — zero at the fixed point and irrelevant,
so Planck-scale values are fixed by the relevant couplings and strongly
suppressed over a finite scaling interval — extending to all generations
and to charged leptons and neutrinos the third/second-generation statements
of [EH18]. But the up-type light generations and all charged leptons are
relevant: $m_u:m_c$ and $m_e:m_\mu:m_\tau$ hierarchies are inputs, not
generated. An earlier worry — if light generations were irrelevant their
values would be fixed by charge alone and no intergenerational hierarchy
could arise — is resolved in the opposite direction for half the sectors.

For the full matrix system (four complex Yukawa matrices plus three gauge
couplings, 75 real dimensions; the 39-dimensional real restriction has the
same sign pattern) the spectrum at $r=0.2$ is:

| eigenvalue | multiplicity (complex) | directions |
|---|---|---|
| $-41/6\approx-6.83$ | 2 | $g_3,g_2$ (relevant) |
| $-17/6\approx-2.83$ | 18 | all of $Y_e$ (relevant) |
| $-1/2$ | 8 | $Y_u$ light $2\times2$ block (relevant) |
| $0$ | 14 | flavor-rotation zero modes (marginal) |
| $+0.155$ | 1 | $y_b$ |
| $+1/6$ | 18 | all of $Y_\nu$ (irrelevant) |
| $+1/2$ | 8 | $Y_d$ light $2\times2$ block (irrelevant) |
| $+0.558$ | 4 | third-generation mixing combinations |
| $+3.20$ | 1 | $y_t$ |
| $+41/3\approx13.67$ | 1 | $g_Y$ (irrelevant) |

Totals: 28 relevant, 33 irrelevant, 14 marginal, the marginal modes being
exact flavor-rotation redundancies. Projecting the relevant directions onto
physical parameters (twelve masses plus $|V_{\rm CKM}|$; numerical rank,
seed 0, linear flow over one e-fold) gives rank 6: five masses
($y_u,y_c,y_e,y_\mu,y_\tau$) plus one CKM parameter, the Cabibbo angle.
With the two relevant gauge couplings, the charged-plus-gauge sector has 8
physical relevant directions and 8 predictions ($g_Y$, $y_t$, $y_b$, $y_d$,
$y_s$, and three CKM combinations — $\theta_{23}$, $\theta_{13}$ and the
phase being suppression/relation predictions, consistent with [EGH25] but
counted here independently as eigenvalue signs). PMNS is undefined at the
fixed point ($Y_\nu=0$) and excluded from the projection; its angles depend
on finite-interval boundary data and remain unresolved.

The accounting for the 19 SM parameters (3 gauge, 2 Higgs, 9 charged-fermion
masses, 4 CKM, $\theta_{\rm QCD}$), with the irrelevance of $\lambda$ cited
from [SW09, 1811.11706] and not computed here, is:

| class | quantities | count |
|---|---|---|
| predictions (irrelevant) | $g_Y$, $y_t$, $y_b$, $y_d$, $y_s$, 3 CKM combinations, $\lambda$ | 9 |
| inputs (relevant) | $g_3$, $g_2$, $y_u$, $y_c$, $y_e$, $y_\mu$, $y_\tau$, Cabibbo angle, Higgs mass, $\theta_{\rm QCD}$ | 10 |

Including the neutrino sector (3 Dirac masses, 4 PMNS), masses count as
predictions (suppression to zero) and PMNS as unresolved: **12 predictions,
10 inputs, 4 unresolved** out of 26. Caveats: $y_d$, $y_s$ and the neutrino
masses have fixed-point value zero, so these are suppression predictions,
not precision values, and the finite scaling-interval length remains an
effective parameter; $y_t$, $y_b$, $g_Y$ values depend on the gravitational
parameters $f_g,f_y$, so the prediction claim is complete only if those are
fixed independently.

Sensitivity: scanning $r\in[-0.5,2]$ on the physical branch leaves all
counts (28/33/14) and diagonal signs unchanged, including for negative
$f_y$. The coexisting $y_{b*}=0$ branch at $r>1/12$ has different counts (34
relevant at $r=0.2$, 52 at $r=1$); data ($y_b\ne0$) select the branch used,
but the theory does not — this is the calculation's largest condition. For
$f_g<0$ the $g_Y$ fixed point is not real and the framework collapses;
$f_g>0$ remains a premise. Sector-dependent $f_y$ shifts $r$ per sector;
sign flips require $O(1)$ inter-sector differences, so small non-universality
does not change conclusions. Most eigenvalues are $O(0.1$–$1)$
dimensionless, but the gauge entries are not: $-41/6\approx-6.83$
(relevant, $g_3,g_2$) and $+41/3\approx13.67$ ($g_Y$). With
$G/(16\pi^2)\approx1.42\times10^{-3}$ per e-fold physically, the fastest
relevant growth is $6.83\times1.42\times10^{-3}\approx9.7\times10^{-3}$
per e-fold, i.e. at most $e^{0.0097}$ per e-fold (an earlier version
stated $e^{0.004}$, inconsistent with the table above), and two-loop
corrections cannot flip signs; marginal zero modes are exact by flavor
symmetry.

Conclusion: the hierarchy is half prediction, half input. Route C alone does
not complete the flavor structure; it does, however, specify exactly what
additional structure must determine: the whole of $Y_e$, the light block of
$Y_u$, and the Cabibbo angle. That specification is what makes joining
route A's discrete structure a well-posed question — and the neutrino
sector is where the join first breaks.

## 12. Joining A and C: the neutrino conflict and its three resolutions

### 12.1 The conflict

The natural integration — C as skeleton, B as cosmology/dark-matter module,
A's discrete structure as a matter-content selection principle for C —
contains a direct premise conflict in the neutrino sector, found by
comparing the route reports before any new calculation:

| quantity | route A | route C |
|---|---|---|
| neutrino type | Majorana, $M_N\sim M_f$, seesaw | Dirac; no Majorana term in the premises |
| $y_\nu$ | must be top-like $O(1)$, $m_D\in[71,174]$ GeV | uncharged, hence crushed at the fixed point; all of $Y_\nu$ irrelevant, eigenvalue $+1/6$ |
| $0\nu\beta\beta$ | may be observed | not observed, as an explicit prediction |
| $M_f$ window | $[10^{14},6\times10^{14}]$ GeV, upper edge from the seesaw | desert: no new scale below $M_{\rm Pl}$ |

Both cannot be counted as predictions of one integrated model. Three
resolutions are possible, each changing the accounting. Two side effects
apply to all: if A's axion solves strong CP, $\theta_{\rm QCD}$ leaves the
input list ($-1$) and $f_a$ — the combination of $\Delta_{L,c}$ that sets
the axion scale, whose origin is unconstructed — enters ($+1$); and A's 4D
effective theory contains four pseudoscalars, which, scalars being
disfavored at the fixed point, were the first thing to check. That check
is now done by substitution into the existing matter bounds
(Donà–Eichhorn–Percacci, arXiv:1311.2898): counting Higgs 4 + pseudoscalars
4 real scalars, 48 Weyl fermions $=24$ Dirac, and 12 vectors gives
$(N_S,N_D,N_V)=(8,24,12)$. The benchmark (type II) perturbative boundary
$N_D<\frac{31}{2}+2N_V-\frac12N_S=35.5$ is satisfied with margin 11.5, and
the $\tilde G_*>0$ boundary (43) with margin 19; the nearest tabulated model,
SM + $3\nu_R$ + axion + dark matter at $(6,24,12)$, has
$\tilde G_*=2.50$, $\theta_{1,2}\approx3.96,1.63$. The margin is
scheme-dependent, however: with a type Ia cutoff the boundary constant
$31/2\to7/2$ gives $N_D<23.5$, and $(8,24,12)$ lies 0.5 outside. A dynamical
truncation (arXiv:1510.07018) finds no matter bound within its validity
range $N_S\lesssim20$. Form 2's own added fields must be counted
separately: gauging $U(1)_X$ adds one vector and the complex scalar
$\Phi$ two real scalars, giving $(N_S,N_D,N_V)=(10,24,13)$ before any
$\Phi$-potential sector. The conclusion survives and in fact strengthens:
the benchmark boundary becomes $N_D<15.5+26-5=36.5$ (margin 12.5) and
the type-Ia boundary $N_D<3.5+26-5=24.5$, so form 2 lies 0.5 *inside*
where route A alone lies 0.5 outside. The $(8,24,12)$ line is exact for
forms 1 and 3; form 2 is $(10,24,13)$. So at current approximation level matter
multiplicity is not an obstruction to the join, but fixed-point existence
remains truncation evidence, not proof; the check is 4-dimensional and says
nothing about the KK tower or 6D gravity above $M_f$, and the values of
$f_g,f_y$ (hence quantitative predictions such as $y_{t*}$) would shift at
$N_S=8$ even though the sign pattern of §11 does not. Also common to all
forms: joining A at all abandons C's desert prediction, since A places a KK
tower at $1/R\gtrsim8\times10^8$ GeV and a fundamental scale
$M_f\sim10^{14}$ GeV. The threshold correction to the $m_H$ prediction has
been estimated at order-of-magnitude level (§12.2): the logarithmic
interval shortening alone shifts $|\delta m_H|\sim1$–$3$ GeV, but in forms
1 and 3 an $O(1)$ $y_\nu$ active above $M_N$ contributes
$|\delta m_H|\gtrsim10$ GeV, downgrading $m_H$ to a conditional prediction
there.

### 12.2 Form 1 (A priority): numerically compatible, at the price of the neutrino predictions

Keep Majorana masses and the seesaw; drop C's neutrino sector. The question
is quantitative: $Y_\nu$ is irrelevant with physical eigenvalue
$\frac{G}{16\pi^2}\cdot\frac16\simeq2.4\times10^{-4}$ per e-fold at
benchmark, so over the finite interval from $M_{\rm Pl}$ to $M_f$
($\approx11.7$ e-folds for $M_f=10^{14}$ GeV) the suppression may simply be
too weak to crush an $O(1)$ boundary value. We integrated the trajectory
(script `ac_form1_trajectory.py`): same framework as §11 (one-loop SM Yukawa
beta functions plus universal $-f_yY$; gauge beta functions as in [EH18]),
diagonal approximation for the third generation
($\tau=3(y_t^2+y_b^2)+y_\tau^2+y_\nu^2$, light generations neglected in
$\tau$), initial conditions at $\mu=M_{\rm Pl}=1.22\times10^{19}$ GeV with
gauge couplings and $y_t,y_b$ at fixed-point values, $y_\tau=0$, and
$y_\nu=y_{\nu0}$ scanned; $m_D$ is evaluated from $y_\nu(M_f)$ since the
right-handed neutrinos decouple at $M_f$. Two treatments of the
gravitational terms: constant $f_g,f_y$ over the interval (an upper bound
on suppression) and decoupling $f(\mu)=f(\mu/M_{\rm Pl})^2$. Sensitivity
over $f_g\in\{10^{-3},9.7\times10^{-3},5\times10^{-2},0.1\}$,
$r\in\{-0.5,0,0.2,0.5,1,2\}$, branch, and $M_f\in\{10^{14},3\times10^{14}\}$
GeV, 26 cases in all.

At benchmark (constant $f$, $f_g=9.7\times10^{-3}$, $r=0.2$, down-type
branch) the linear suppression factor is $0.997$ for $M_f=10^{14}$ GeV and
$0.998$ for $3\times10^{14}$ GeV, matching the eigenvalue estimate
$2.4\times10^{-4}\times11.7$. Reaching $m_D\in[71,123]$ GeV at $M_f$
($y_\nu\in[0.41,0.71]$ with $v/\sqrt2=174$ GeV) requires boundary values
$y_\nu(M_{\rm Pl})\in[0.42,0.78]$: a top-like $O(1)$ boundary value suffices,
with no fine-tuning. (The $m_D$ target interval is the one from §8.3 before
the $v/\sqrt2$ correction; with $y_\nu\le1$ the window extends to
$m_D=174$ GeV and $M_f\approx6\times10^{14}$ GeV, which only eases the
compatibility.) Across all 26 sensitivity cases the suppression factor is
$0.90$–$1.00$ — the minimum at ten times the benchmark $f_g$ with
decoupling — and required $y_{\nu0}$ is $0.42$–$0.47$ ($m_D=71$ GeV) or
$0.77$–$0.87$ ($m_D=123$ GeV), with branch and $r$ dependence at the third
decimal. Suppression by orders of magnitude would need $f_g\sim O(1)$, far
outside the benchmark range. The reduction from $y_{\nu0}=1$ to
$y_\nu(M_f)\approx0.85$ is SM self-running, not gravity.

The structural caveat is decisive, however. $\beta_{Y_\nu}$ is multiplicative
in $Y_\nu$ and $Y_\nu^*=0$ at the fixed point, so starting exactly at the
fixed point gives $y_\nu\equiv0$ and no seesaw. Form 1's compatibility means
"suppression is weak, so an $O(1)$ boundary value survives" — and that
boundary value is not derived from the fixed point. C's generation of
$y_\nu$ smallness is not merely dropped; it is replaced by an input.

Accounting: drop the 3 neutrino-mass predictions ($12\to9$); $y_\nu$
boundary value becomes an input ($+1$); the scale $M_N\sim M_f$ is an input
($+1$), the window being a combination of bounds, not a derived value;
$\theta_{\rm QCD}$ out, $f_a$ in (net zero, but the input changes from an
unmeasurable angle to a quantity axion searches measure — a genuine gain in
testability); PMNS 4 unresolved; and the two neutrino mass ratios,
which neither the $y_\nu$ boundary value nor the $M_N\sim M_f$ scale
fixes (they fix only the heaviest mass), booked here as inputs via the
$M_N$/$y_\nu$ flavour structure ($+2$, a minimal booking: the full
structure carries more). Total, on the common denominator of 27
quantities (SM19 + axion sector + 7 neutrino quantities, §12.5):
**9 predictions, 14 inputs, 4 unresolved**. Remaining predictions: $0\nu\beta\beta$ may be observed
(C's non-observation prediction is retracted; exclusion of the inverted
hierarchy region by next-generation experiments would pressure form 1); the
$M_f$ window and $y_\nu\sim O(1)$; the meV axion plus massless ALP; and C's
predictions, with one downgrade. Moving the $\lambda\approx0$ boundary
from $M_{\rm Pl}$ to $M_f$ removes $\ln(M_{\rm Pl}/M_f)=9.9$–$11.7$ e-folds
of $\beta_\lambda$ running; at benchmark
($\beta_\lambda\simeq-1.9\times10^{-4}$/e-fold from the near-cancellation
of $-6y_t^4$ against gauge terms) that is $|\delta m_H|\approx1$ GeV,
$2$–$9$ GeV across $y_t=0.3$–$0.5$ — the prediction survives at
order-of-magnitude level. But form 1 has $y_\nu\sim O(1)$ active above
$M_N\sim M_f$, contributing $-O(1)\sum y_\nu^4/(16\pi^2)$ to
$\beta_\lambda$: $|\delta m_H|\sim12$–$14$ GeV at $y_\nu=0.5$ and
$44$–$52$ GeV at $y_\nu=0.7$ in the coefficient-2 estimate, beyond the
prediction's nominal uncertainty even allowing $O(1)$ coefficient error.
Pseudoscalar portal couplings are subdominant for perturbative $\kappa$
($\lesssim3$ GeV at $\kappa=1$); KK-tower modification of the beta
functions above $M_f$ is unestimated and is the estimate's largest limit.
By the criterion fixed before the estimate ($\gtrsim10$ GeV = prediction
effectively lost in the join), $m_H$ in form 1 is a conditional prediction:
it is retained only if the $y_\nu$ trajectory is small above $M_f$, which
form 1's own $O(1)$ boundary value contradicts. The accounting total is
unchanged (9 predictions) but one of the nine is now conditional. Lost:
$0\nu\beta\beta$ non-observation and the desert.

### 12.3 Form 2 (C priority): Dirac neutrinos via a discrete gauge symmetry

Keep C's skeleton and Dirac neutrinos; borrow A's discrete structure but
forbid Majorana masses by an exact discrete gauge symmetry
$\mathbb{Z}_4^{3(B-L)}$, charges $3(B-L)\bmod4$:

| field | $Q$ | $U$ | $D$ | $L$ | $E$ | $N$ | $h$ |
|---|---|---|---|---|---|---|---|
| $3(B-L)\bmod4$ | 1 | 3 | 3 | 1 | 3 | 3 | 0 |

($U,D,E,N$ as left-handed conjugate fields.) The Dirac Yukawa $LNh$ has
charge $1+3+0\equiv0$ and is allowed, as are the ordinary Yukawas; the
Majorana mass $NN$ has charge $6\equiv2$ and is forbidden; the Weinberg
operator $(Lh)^2$ has charge $2$ and is forbidden, so no $\Delta L=2$
operator is generated at any order while the symmetry is exact and
$0\nu\beta\beta$ non-observation is an all-orders prediction. $\mathbb{Z}_2$
would allow $NN$ and is useless; $\mathbb{Z}_4$ is the minimal discrete
choice allowing Dirac Yukawas while forbidding both Majorana mass and
Weinberg operator. The existence condition — whether the 6D anomaly cancels for A's field
content — has now been checked by direct substitution into the anomaly
polynomial (exact rational arithmetic; script `z4_anomaly_check.py`).
Gauging $U(1)_X$, $X=3(B-L)$, in the bulk, the $X$-dependent terms are only
four: $t_2f_X^2$, $t_2f_Yf_X$, $f_Y^3f_X$, $f_Y^2f_X^2$ with coefficients
$3,1,-1/2,-3/2$ per generation, while $f_X^4$, $f_Yf_X^3$, $p_1f_X^2$,
$p_1f_Yf_X$, $t_3f_X^2$, $t_3f_Yf_X$, $u_3f_X$ all vanish identically per
generation. The full polynomial factorizes exactly,
$I_8=X_4\wedge Y_4$ with $X_4=t_2-\frac12f_Y^2$ unchanged and
$Y_4=N_{\rm gen}[t_3/4+t_2/12+f_Y^2/8-p_1/12+f_Yf_X+3f_X^2]$, i.e. the
$X$-dependent part is $N_{\rm gen}f_X(f_Y+3f_X)X_4$, absorbed by the
existing two-tensor Green–Schwarz structure. The $SU(2)$ coefficients that
force $3\mid N_{\rm gen}$ are untouched, and in terms of
$f_{B-L}=3f_X$ the added terms carry coefficient $N_{\rm gen}/3$, integral
exactly when $3\mid N_{\rm gen}$: the divisibility condition doubles as
the quantization condition. This also supplies an origin candidate:
gauge $U(1)_{3(B-L)}$ in the bulk and break it to
$\mathbb{Z}_4^{3(B-L)}$ by the vacuum expectation value of a singlet
scalar $\Phi$ of charge $q=4$; $NN$ and $(Lh)^2$ (charge 2) remain
forbidden to all orders including $\Phi$ insertions, and a breaking scale
at $M_f$ makes the $X$ boson heavy, so no fifth force. The price is
explicit: $U(1)_X$ gauge field plus $\Phi$ are additions to the minimal
field content, replacing the structural input "$\mathbb{Z}_4$ choice" by
"$U(1)_X$ gauging + $\Phi$"; the breaking scale is absorbed into the
already-counted $M_f$ input only under the assumption $v_\Phi\sim M_f$,
and counts $+1$ if independent. $\Phi$ dynamics (potential, origin of the
vev, interference with radius stabilization) is unconstructed. The check
is at anomaly-polynomial (local) level; the Dai–Freed global anomaly is
treated component by component below (§12.3, global-anomaly status):
every decidable component passes (including the D15–D18 evaluations of
components (8), (10), (11)), and the undecided remainder — phase-level
local cancellation depending on the unformulated B2 definition, and
$\Phi$ dynamics — is inherited from route A itself rather than added by
form 2. The $\mathbb{Z}_4$ choice remains reverse-engineered from wanting
Dirac neutrinos.

With the seesaw gone, the $M_f$ window loses its upper edge:
$M_f>10^{14}$ GeV, $1/R>8\times10^8$ GeV, from the axion bound alone. The
$y_\nu\sim O(1)$ prediction disappears — now $m_D=m_\nu$ and
$y_\nu\simeq2.9\times10^{-13}$ for $m_\nu\simeq0.05$ eV,
$\ln(1/y_\nu)\simeq28.9$ of exponential suppression required. The axion
sector becomes easier (larger $M_f$ raises $1/R$ and $f_a$ in the surviving
region $\xi_L\equiv\Delta_LR\in[1.7,5.5]$,
$\xi_c\equiv\Delta_cR\in[6.9,295]$), but the meV signature then requires
$M_f$ within a factor of a few of the lower edge — the simultaneous
cosmology substitution below puts the signature region at
$M_f\in[2,3]\times10^{14}$ GeV, i.e. two to three times the bound,
not at the bound itself ($M_f=10^{14}$ GeV gives $m_a\simeq18$–$27$
meV, off the meV centre) — as a choice rather than a derivation; $M_f$ itself becomes a continuous input ($+1$), effectively
bounded by $10^{14}\,{\rm GeV}<M_f\ll M_{\rm Pl}$ since $M_f\to M_{\rm Pl}$
erases the extra dimension and A's structure with it.

The suppression arithmetic is the mirror image of form 1, and is now
quantified by trajectory integration on the critical surface (script
`critical_surface_trajectory.py`). Exactly on the critical surface
$y_\nu\equiv0$ at every scale, since $\beta_{Y_\nu}$ is multiplicative;
the observed $2.9\times10^{-13}$ is a deviation from that surface, and the
question is its decay rate. The physical eigenvalue is
$\lambda=f_g/41\simeq2.37\times10^{-4}$ per e-fold at benchmark, giving
$\ln$ suppression $0.0028$ (Planck to $M_f=10^{14}$ GeV, factor $0.997$) and
$0.0091$ (Planck to electroweak, 38.4 e-folds, factor $0.991$), against the
required $28.9$ — short by a factor $3178$ in the logarithm. Starting from
$y_\nu(M_{\rm Pl})=1$ leaves $y_\nu\simeq0.67$ at the electroweak scale.
Sensitivity does not flip the verdict: $f_g$ ten times benchmark gives
$\ln$ suppression $0.094$, $f_g=1$ gives $0.94$; reaching $28.9$ by the
electroweak scale would need $f_g\simeq30.8$, i.e. $G=g_{Y*}^2\simeq712$,
where the perturbative truncation itself breaks down, so the
"$f_g$ three orders larger" rescue is not self-consistent inside this
framework. Branch, $r\in[-0.5,2]$, and gravitational decoupling variants
give $\ln$ suppression $0.007$–$0.029$. At benchmark decay rate the required
interval is $\sim122{,}000$ e-folds ($\sim53{,}000$ decades of scale).
Structurally $y_\nu$ is on the predicted side (irrelevant, fixed-point
value zero); quantitatively its smallness is generated only if (a) the
scaling regime extends $\sim10^5$ e-folds into the trans-Planckian, the
implicit premise of the literature claim, or (b) the boundary value is
itself small, a return to input. We keep the three neutrino masses in the
prediction column as conditional predictions, with the condition now
quantified as (a). The weak suppression that makes form 1 compatible is
exactly what makes form 2's generation insufficient, and this is no longer
a matter of undetermined gravitational parameters within the truncation's
validity. Rescue mechanisms for the shortfall were tested against criteria fixed
beforehand (finite-interval $\ln$ suppression $\ge28.9$, i.e. mean rate
$\ge0.752$/e-fold; perturbativity retained; no new continuous input;
suppression rate derived quantitatively from existing parameters), and
all ten fail (D21): large $f_g$ ($f_g\simeq30.8$, $G\simeq712$,
non-perturbative); branch/$r$/decoupling variants ($\ln$ suppression
$0.007$–$0.029$); extra Yukawa trace terms, which would need coefficient
sum $S\gtrsim119$, i.e. tens to a hundred $O(1)$-Yukawa species,
destroying the matter bounds and accounting (the top trace alone gives
$\ln$ suppression $\approx0.12$); nonlinear focusing, which saturates at
$y_{\rm IR}\lesssim1.2$ regardless of initial value; gauge enhancement,
which has the wrong sign in the IR; threshold/wave-function jumps,
needing a $Z$ product $\sim10^{25}$ (a sustained anomalous dimension
$\gamma\sim0.75$ returns to the same wall; a six-dimensional KK-tower
threshold computation is unconstructed and is a reopening condition, not
a mechanism); non-perturbative fixed points, which abandon the framework
whose predictions are being rescued; trans-Planckian scaling, which is
condition (a) itself, not a rescue; localization/clockwork/FN overlap
suppression and small boundary values or seesaw admixture, which move
the neutrino masses from prediction to input. The scope of "no rescue"
must be stated exactly: it is *no rescue without adding inputs*. As an
accounting trade, one added input (e.g. a localization separation) that
made three conditional predictions unconditional could still be a net
reduction; that trade belongs to form-3-style accounting and is not
counted here. Within form 2's accounting, generation of $y_\nu$
smallness over the finite interval is closed, with reopening only on a
constructed 6D threshold calculation or non-perturbative fixed point.
A second tension is scale structure: C's desert versus A's KK
tower. We provisionally read C's fixed-point analysis as a property of the
effective theory below $1/R$; the matter-content check of §12.1 shows A's
4D content does not by itself destroy the fixed point, but the KK tower
above $M_f$ remains outside that check.

Accounting: $\theta_{\rm QCD}$ out ($-1$), $f_a$ in ($+1$), $M_f$ in ($+1$),
$\mathbb{Z}_4^{3(B-L)}$ a structural input; neutrino masses predictions but
conditional. SM19 plus axion sector: 9 predictions, 11 inputs. With
neutrinos: **12 predictions (3 conditional), 11 inputs, 4 unresolved**
(PMNS), plus the discrete structural inputs itemized in the ledger of §12.5
(seven items, effectively six to seven after correlations, plus the
$\mu$–$\tau$ conditional layer), which are not in the 11. The 11 itself
rests on the absorption assumptions stated in §12.5; counted strictly
it is 13, or 14 if $v_\Phi$ is also decoupled from $M_f$. Surviving A structure: $3\mid N_{\rm gen}$,
right-handed neutrinos, strong-CP solution, companion ALP. Lost: seesaw
explanation of the mass scale, the narrow window, $y_\nu\sim O(1)$.
Predictions: $0\nu\beta\beta$ not observed (discovery kills form 2);
meV axion plus massless ALP conditional on $M_f$ in the signature
region $[2,3]\times10^{14}$ GeV above,
$g_{a\gamma},g_{a'\gamma}\sim10^{-12}$–$10^{-11}$ GeV$^{-1}$ (the
$f_a,m_a$ ranges differ by section only through the $M_f$ placement:
§8.4 at $M_f\sim10^{14}$ GeV, the overlap window of §12.5, and the
D26 signature region below); C's package with the desert weakened to
the following explicit statement, which replaces route C alone's
desert-to-Planck (§10.2): below $1/R\gtrsim8\times10^8$ GeV there are
no new particles or scales other than the axion, the companion ALP,
and the $\Phi$-breaking strings. Discovery of TeV-scale particles
(superpartners, a $Z'$, extra dimensions) therefore kills form 2 as
formulated, not merely the $m_H$ premise, since the fixed-point
analysis is read as a property of the effective theory below $1/R$
with SM matter content. Falsification also by a Dai–Freed
global-anomaly obstruction in the remaining B2-dependent local phase
cancellation. Form 2 is the most falsifiable of the three — a claim
the grading at the end of §12.5 makes precise — and preserves C's
value maximally. Its local-anomaly existence
condition is now satisfied and an origin candidate exists (bulk
$U(1)_{3(B-L)}$ Higgsed to $\mathbb{Z}_4$).

**Global anomaly: what is decided and what is not (D7, D10, D12, D15–D18).**
The Dai–Freed anomaly decomposes into eleven components; those decidable by
substitution into existing classifications and formulas were executed.
Passing: (1) local factorization $I_8=X_4\wedge Y_4$ exactly, with
$X$-dependent part $N_{\rm gen}f_X(f_Y+3f_X)X_4$; (2) pure-gravity
torsion, absent since $\Omega_7^{\rm Spin}({\rm pt})=0$; (3) pure
$SU(2)$/$SU(3)$ global gauge anomalies, absent since
$\Omega_7^{\rm Spin}(BSU(2))=\Omega_7^{\rm Spin}(BSU(3))=0$
[DL20, LT20] for any fermion content; (4) the old $\pi_6(SU(2))$
condition read as GS quantization, $4N_{\rm gen}\equiv0\pmod6$, i.e.
equivalent to $3\mid N_{\rm gen}$ — the generation condition is thereby
reclassified as a quantization condition, not a global anomaly;
(5) 4D zero-mode $\mathbb{Z}_4^{3(B-L)}$ anomaly sums, all six vanishing
exactly per generation (with the caveat that under a quotient global
form the $\mathbb{Z}_4$ background can correlate with the
$SU(3)\times SU(2)$ bundle and spin structure, so "subgroup of an
anomaly-free $U(1)$" needs the global form fixed, §8.5);
(6) baryon-triality $\mathbb{Z}_9$ Dai–Freed phase, trivial at
$N_{\rm gen}=3,6$. Component (7), GS coefficient denominators, is
resolved at period level in §8.5: admissible
$(\Gamma_n,\Lambda^{(m)})$ pairs exist, at the price of one discrete
structural input and no unit-charge strings. The three components left
undecided at that stage have since been decomposed and evaluated in every
part decidable by substitution (2026-12-24). Component (9), the B2
tensor-quantization item (charge lattice and differential-cohomology
definition of the non-chiral 2-form GS term), is not separately
decidable: it is the unformulated remainder into which the undecided
parts of (10) and (11) below both fall, and is recorded as depending on
external mathematical formulation, not as a pass. (8) Mixed torsion: for
$\Gamma_1,\Gamma_2$, $\Omega_7^{\rm Spin}(BG)=0$ and the component
passes outright. For $\Gamma_3,\Gamma_6$, the 3-primary part was
evaluated explicitly: $\int_W I_8$ has vanishing fractional part by index
integrality, so no mismatch with GS quantization units exists, and on
representatives of both AHSS types ($L^3(3;w)\times K3$ and
$L^7(3;w)$, all weights and $U(1)_X$ holonomies, exact rational
arithmetic) the fermion $\eta$ invariant is integral, so the Dai–Freed
phase is trivial and there is nothing for GS inflow to cancel. Notably
the $L^7$ representatives carry $\eta=\pm2/3$ per generation, integralized
exactly by $3\mid N_{\rm gen}$: the divisibility condition does work for
the global phase as well as for the local anomaly and GS integrality.
The grading is conditional pass, the condition being that the
representatives generate the 3-primary part of
$\Omega_7^{\rm Spin}(BG)$ (AHSS $d_5$ differentials and the 3-torsion
rank of $H_7(BG)$ not computed; that is mathematical completeness, not a
model input, and no phase excluding $\Gamma_3,\Gamma_6$ exists at
present). (10) Orbifold fixed-point inflow: under the standard parity
assignment (fixed essentially uniquely by form-2 requirements), the local
anomaly at each of the four $T^2/\mathbb{Z}_2$ fixed points is
$\kappa I_6^{\rm zero}$ with $I_6^{\rm zero}=0$ monomial by monomial,
including all $X$-dependent terms, so perturbative local anomalies
vanish at every fixed point with no localized matter and no discrete GS
counterterms; the minimal branch survives. The equivariant $\eta$
evaluation gives a fractional phase $-1$ per fixed point in the $SU(2)$
mod-2 sector ($\eta^{\rm fp}\equiv1/2\bmod1$ at $N_{\rm gen}=3$), whose
product over the four fixed points is $+1$: the global phase on the
closed orbifold background is trivial, and the per-fixed-point $-1$ is a
local quantity whose cancellation depends on the phase-level distribution
of the GS term, i.e. on the differential-cohomology definition of the
non-chiral 2-form (B2), which is unformulated in the existing literature
and is recorded as a debt not closable within this project alone.
(11) $\Phi$-breaking defects: the vacuum manifold is $S^1$ with
$\pi_1=\mathbb{Z}$, so cosmic strings exist and domain walls do not (the
four phases are gauge-equivalent; the residual $\mathbb{Z}_4$ is a
discrete gauge symmetry, not a broken global one). Aharonov–Bohm phases
around a unit string are $e^{2\pi i q/4}$ ($+i$ for $Q,L$; $-i$ for
$U,D,E,N$; $1$ for Higgs and $\Phi$). The $\mathbb{Z}_4$ forbiddance is
not broken through defects: $NN$ and the Weinberg operator (charge
$\equiv2$) remain forbidden including $\Phi$ insertions, and symmetry
restoration in the string core only strengthens the forbiddance, so the
$0\nu\beta\beta$ absence prediction survives the defect sector.
Renormalizable $\Phi$–fermion Yukawa couplings are absent by charge
counting (no bilinear carries charge $\mp4$), so no Jackiw–Rossi zero
modes arise. The bulk GS inflow coefficient onto the string worldvolume
is $N_{\rm gen}/4=3/4$, fractional consistently with the AB phases; its
cancellation requires string-localized degrees of freedom or a coupling
of the GS tensors to the string, which belongs to the same unformulated
B2 quantization. String tension at $v_\Phi\sim M_f$ gives
$G\mu\sim2\times10^{-10}$–$8\times10^{-9}$, within CMB bounds at order
of magnitude; precise cosmological verdicts need $v_\Phi$, $g_X$, the
$\Phi$ potential, and the cosmological history, none specified.
Form 2's status is therefore: local anomaly passed; every decidable
global component passed, with (8) conditional on representative
generation; the undecided remainder is the phase-level local cancellation
at fixed points and on strings, both depending on the B2 formulation,
plus $\Phi$ dynamics — no new debt specific to form 2 was found, and the
falsification condition by global anomaly has not fired. Undecided is
not counted as a pass.

**PMNS: the unresolved four, and a conditional layer (D22–D24).** The
four PMNS parameters are unresolved for a structural reason, not for lack
of candidates: $Y_\nu$ is entirely irrelevant (fixed-point value 0, so
$U_\nu$ is undefined there) and $Y_e$ entirely relevant, so neither
factor of $U_{\rm PMNS}=U_e^\dagger U_\nu$ is fixed at the fixed point;
the cited literature result [EGH25] is a permissive condition (large
mixing allowed, tied to $\sum m_\nu\lesssim O(1)$ eV), not values, and
A's discrete structure is flavour-blind. Twelve existing candidates were
priced under the rule that accounting changes only on a net reduction
after subtracting added inputs, typicality not counting as prediction:
the fixed point itself and anarchy leave the count unchanged; discrete
flavour symmetries with breaking corrections (exact TBM already excluded
by $\theta_{13}$), FN charges (already tested), quark–lepton
complementarity (a relation to the input Cabibbo angle), charged-lepton
corrections (rearrangement of the relevant sector), and texture zeros
are transfers; stochastic hierarchy is rejected by our Monte Carlo and
RG enhancement presupposes quasi-degenerate masses with MSSM running,
incompatible with this non-supersymmetric model. Two candidates could
reduce the count conditionally: constrained sequential dominance
CSD($n$) (one continuous input plus one discrete choice correlating all
four parameters, but Majorana-only, hence forms 1/3) and $\mu$–$\tau$
reflection symmetry (generalized CP), one discrete selection giving
$\theta_{23}=45^\circ$ and $\delta=\pm90^\circ$ with
$\theta_{12},\theta_{13}$ free [Zhou14], applicable to all forms.
Whether the reflection follows from route A was checked by symmetry-group
matching (D23): every piece of A's defining data — gauge charges,
$\mathbb{Z}_4$ phases, orbifold parities, GS coefficients and
quantization conditions, $T^2/\mathbb{Z}_2$ isometries — acts on
generation space as a scalar times the identity, so no element exchanges
generations 2 and 3 with an antilinear part; explicitly, generic $Y_\nu$
satisfies every defining condition while violating the reflection
(violation norm $6.71$ in the accompanying check), since the conditions
are invariant under generation rotations $U(3)$ whose generic element
breaks it. Loopholes close: assigning generations to fixed points
abandons the minimal branch and the $3\mid N_{\rm gen}$ premise and
yields exchange, not reflection; modular residual symmetries need
weight/representation assignments that are added structure; antiholomorphic
involutions act identically on all generations; GS quantization is a
scalar condition. The reflection is therefore priced, not derived: one
discrete structural input (including alignment of its basis with the
$Y_e$-diagonal basis), in exchange for two conditional predictions and
unresolved $4\to2$ in the conditional layer. Decision (2026-12-24,
delegated authority, reversible): the reflection is **adopted as a
conditional layer** on form 2, on price–performance grounds — one
discrete input for two falsifiable predictions is the best trade in the
present accounting — while the main totals (12 predictions, 11 inputs,
4 unresolved) are unchanged and the layer is reported separately. One
caveat strengthens rather than weakens this: in non-supersymmetric Dirac
form 2, SM radiative corrections to the reflection are
$\sim y_\tau^2/(16\pi^2)\times\ln$, small, so unlike the MSSM setting
of [Zhou14] there is essentially no deviation escape hatch — the
prediction is $45^\circ$ itself, and a significant measured deviation
would force a correction input and erode the net reduction. The layer
is already under ordering-dependent pressure from current data, which
must be stated with the adoption: in the NuFIT-6.0 global fit
(September 2024 data) [NuFIT6], $\theta_{23}$'s octant is unresolved
(local minima $\sin^2\theta_{23}\approx0.47$ and $0.56$, both
compatible with $45^\circ$ at present precision), while $\delta$ is
consistent with CP conservation at $1\sigma$ in normal ordering —
in tension with $\pm90^\circ$ — and supports $\delta\approx270^\circ$
at more than $3.6\sigma$ in inverted ordering, i.e. the $-90^\circ$
branch. Since form 2 predicts no ordering, the layer's test sharpens
only once the ordering is settled; a significant deviation in either
angle, once measured, kills the layer (form 2 survives by dropping
it). Modular
flavour symmetry, the one candidate with a possible internal connection
(the $T^2$ modulus $\tau$), does not connect at present (D24): the
model's equal radii fix $\tau=i$, now counted explicitly in the
structural-input ledger of §12.5 (D29 inventory); shape-
potential extrema sit at $\tau=i$ and $\tau=e^{2\pi i/3}$ by symmetry,
but volume stabilization and localized terms are unspecified, and
decisively, generations are identical bulk copies with uniform zero-mode
overlaps, so Yukawas carry no $\tau$ dependence and fixing $\tau$ would
fix no mixing angle; without supersymmetry there is no holomorphy to
identify Yukawas with modular forms. Accounting would change only under
four simultaneous conditions (input-free moduli stabilization,
geometry-derived representations/weights, derived non-supersymmetric
$\tau$ dependence with net coefficient reduction, preservation of the
minimal branch's other consequences), of which none is currently met and
two require redefining the model. The $\tau=i$ fixing prompted a full inventory of silent choices
(D29): no double counting was found, the ledger of §12.5 now carries
$\tau=i$ and the fixed-point branch selection, and the remaining
absorptions are stated there as assumptions with their strict-count
prices.

**Cosmology and astrophysics, simultaneously (D26).** Form 2's signature
package — meV axion, massless ALP, and the $\Phi$-breaking cosmic
strings of component (11) — was substituted into existing bounds
simultaneously, not one at a time. Axion + ALP pass together: for
$M_f\in[2,3]\times10^{14}$ GeV, $\xi=\Delta R\in[3,10]$,
$f_a\simeq0.83$–$2.8\times10^9$ GeV, $m_a\simeq2$–$7$ meV, the
quadrature-summed photon coupling satisfies stellar-cooling and CAST
bounds at one-third of the limit or below, the SN1987A guideline
$f_a\gtrsim10^9$ GeV guideline (nucleon coupling uncomputed in this
model) is met only above $f_a=10^9$ GeV; the stated range's lower edge,
$0.83\times10^9$ GeV, does not meet it, so survival at the lower edge
rests on that guideline's accuracy. On the post-inflationary-breaking
branch, misalignment abundance is $10^{-3}$ of dark matter at most (no
overclosure; the axion is not the dark matter and form 2 does not claim
it), thermal production gives $\Delta N_{\rm eff}\approx0.027$, and
isocurvature is suppressed by the small dark-matter fraction. These
axion numbers do not carry over to the pre-inflationary-breaking branch
(i) below: there the axion is a light spectator during inflation,
isocurvature depends on $H_{\rm inf}/f_a$ and the initial angle
$\theta_i$, and the misalignment abundance is $\theta_i$-dependent
rather than the post-inflationary average — $H_{\rm inf}$ and
$\theta_i$ would be further inputs on that branch, and the package as
stated holds on one branch at a time, not simultaneously. The tension visible only in the
simultaneous substitution is the string sector: the same $M_f$ range,
under $v_\Phi\sim M_f$, gives $G\mu\simeq8\times10^{-10}$–$2\times10^{-9}$,
within CMB bounds but $8$–$19$ times the pulsar-timing-array bound
$G\mu\lesssim10^{-10}$ under Nambu–Goto loop modelling [KH24]; that bound
relaxes to CMB level if the long-lived loop fraction is small, so this
is not an unconditional exclusion. (The coefficient in
$\mu\sim\pi v_\Phi^2$ carries $O(1)$ uncertainty from the scalar/gauge
coupling ratio, moving the exceedance factor by a few but not removing
it under $v_\Phi\sim M_f$.) Resolution requires one of: (i)
$U(1)_X$ breaking before inflation, diluting the network (a
cosmological-history choice, no new continuous input — but a discrete
choice of the same kind route B counts among its inputs, §9.2; it is
recorded here as a branch choice outside the structural-input ledger
of §12.5, and adopting dilution as an assumption rather than a
branch would add one discrete choice to that ledger); (ii)
$v_\Phi\lesssim7\times10^{13}$ GeV decoupled from $M_f$, which counts
$v_\Phi$ as an independent input and takes form 2 to 12 inputs; or
(iii) a loop distribution with small long-lived fraction, which is a
property of field-theory simulations, not a model choice. Under (i) or
(iii) the accounting is unchanged, and the prediction package acquires
an explicit branch: either the strings are diluted, or form 2 predicts a
$G\mu\sim10^{-9}$-class signal in PTA reach.

### 12.4 Form 3 ($M_N$ as input): honest accounting of the same physics as form 1

Count the Majorana mass itself as a relevant direction, i.e. as an input.
This has an RG basis, not merely bookkeeping convenience. The operator
$\frac12M_N\overline{N^c}N$ has dimension 3, so $M_N$ has mass dimension 1
and the dimensionless coupling $\mu_N\equiv M_N/k$ obeys
$\beta_{\mu_N}=-(1-\eta_N)\mu_N+(\text{Yukawa/gauge corrections})$, with
$\eta_N$ the anomalous dimension of $N$. At $\mu_N^*=0$ the stability
eigenvalue is $\lambda_\mu\approx-1$: strongly relevant in the convention of
§11, and three orders of magnitude stronger than the Yukawa eigenvalues
($10^{-4}$–$10^{-3}$ per e-fold physically). Counting $M_N$ as an input is
the same accounting already applied to the Higgs mass parameter and
$\Lambda$, which are inputs precisely because they are dimensionful. The
premise must be explicit: no symmetry forbids $M_N$ — the exact negation of
form 2's assumption, equally underived at present.

The model: C's fixed point as skeleton, A's 4D effective theory (SM, three
right-handed neutrinos, four pseudoscalars) as matter content, A's discrete
outputs ($3\mid N_{\rm gen}$, $\nu_R$, GS axion, ALP) with the surviving
regions $\xi_L\in[1.7,5.5]$, $\xi_c\in[6.9,295]$ at $M_f=10^{14}$ GeV
(§8.4), $f_a$ up to $\sim2.8\times10^9$ GeV, meV axion.
$y_\nu$ remains irrelevant at the fixed point; exactly on the critical
surface $y_\nu\equiv0$, and a deviation decays by only a factor $0.997$
from Planck to $M_f$ (§12.3), so $y_\nu(M_f)$ is effectively the boundary
deviation itself — an input in all but name, which is precisely form 3's
bookkeeping stance. The
seesaw condition $m_\nu\sim m_D^2/M_N\simeq0.05$ eV then relates the input
$M_N$ to the computed $y_\nu(M_f)$. The $M_f$ window's upper edge, which came
from "$M_N\sim M_f$ and $y_\nu\le1$", becomes a relation between $M_N$ and
$y_\nu(M_f)$ once $M_N$ is an independent input; retaining the window as a
prediction requires adding the identification $M_N=cM_f$, $c=O(1)$, as a
model assumption, with $c$ effectively a further input or naturalness
assumption. We count both variants separately.

Accounting: SM19 goes from 9 predictions, 10 inputs to **9 predictions,
11 inputs** ($\theta_{\rm QCD}$ out, $f_a$ in, $M_N$ in; counting
$\Delta_L,\Delta_c$ separately would add one more input, and our $+1$ for
$f_a$ rests on the survival region pinning $\Delta_L$ near $1/R$, an
optimistic count we flag). With neutrinos, booking the two neutrino mass
ratios as inputs via the flavour structure of $M_N$ ($+2$, minimal, as in
form 1): **9 predictions, 14 inputs, 4 unresolved (PMNS)**, on the
common denominator of 27 (§12.5). The full flavour structure of $M_N$
carries more than these two minimal inputs. The last clause
matters: $M_N$ is generically a complex symmetric $3\times3$ matrix, and
"+1 input" holds only under a single-scale ansatz such as
$M_N\propto\mathbb{1}$, itself an assumption requiring justification. In
general $m_\nu=-m_DM_N^{-1}m_D^T$ takes the full structure of $M_N$ as
input, and neither mass ratios nor PMNS are then predictions. The strongest
claim available is: under the single-scale ansatz, the heaviest neutrino
mass is fitted by the $M_N$ input and mass ratios are conditional on the
computed $y_\nu(M_f)$.

Remaining predictions: $3\mid N_{\rm gen}$ and right-handed neutrinos; meV
axion plus massless ALP at $g_{a\gamma}\sim10^{-12}$–$10^{-11}$ GeV$^{-1}$;
C's predictions with $m_H$ conditional as in form 1 (the same
$|\delta m_H|\gtrsim10$ GeV threshold estimate applies when $y_\nu\sim O(1)$
is active above $M_N$); Majorana neutrinos, so $0\nu\beta\beta$ is possible in
principle — but $m_{\beta\beta}$ depends on $M_N$ structure and PMNS, and
non-discovery does not falsify form 3. This asymmetry is real: form 2 dies
by discovery, form 3 does not die by non-discovery, and is correspondingly
weaker as a prediction. The narrow window and $y_\nu\sim O(1)$ survive only
under the $M_N=cM_f$ identification. Falsification: axion/ALP couplings
measured or excluded incompatibly with the surviving region; a trajectory
computation showing $y_\nu(M_f)\ll O(1)$ so strongly that $M_N$ cannot sit
in an experimentally allowed range; or a fixed-point obstruction from A's matter content beyond the
truncation-level check of §12.1 (which currently passes).

Form 3 is a transfer of debt — from "why is $y_\nu$ small" to "why does
$M_N$ have this value ($10^{-5}M_{\rm Pl}$ scale) and structure" — but the
transfer target is explicit and the accounting convention is unified across
sectors. Forms 1 and 3 have nearly identical physics; they differ in that
form 1 counts $M_N\sim M_f$ as naturalness, i.e. as prediction-adjacent,
which is inconsistent with counting the Higgs fine-tuning as an input on the
C side. Form 3's value is not progress toward a theory of everything — more
inputs is a step back — but an exact price tag for the A×C join, against
which the surviving predictions can be judged.

### 12.5 Comparison and verdict

| | form 1 (A priority) | form 2 (C priority) | form 3 ($M_N$ input) |
|---|---|---|---|
| neutrino type | Majorana + seesaw | Dirac | Majorana |
| $M_N$ status | $\sim M_f$ by naturalness | forbidden by $\mathbb{Z}_4^{3(B-L)}$ | relevant input, explicit |
| $y_\nu$ | $O(1)$ boundary value (input) | $\sim10^{-13}$, conditional prediction | boundary deviation, decay factor 0.997 to $M_f$ |
| $0\nu\beta\beta$ | may be observed | **non-observation predicted** | may be observed; non-discovery does not kill |
| $M_f$ window | $[10^{14},6\times10^{14}]$ GeV | lower bound only | only under $M_N=cM_f$ |
| accounting ($\nu$ incl., bookkeeping total 27) | 9 pred., 14 in., 4 unres. | 12 pred. (3 cond.), 11 in., 4 unres. | 9 pred., 14 in., 4 unres. |
| main debt | neutrino predictions paid away; desert lost; $m_H$ conditional | $\Phi$ dynamics, global anomaly; suppression short by $\times3178$ in $\ln$ | $M_N$ value and flavor structure; $m_H$ conditional |

Accounting conventions for the comparison, stated once for all three forms.
The bookkeeping total 27 separates into 26 observables — SM19, the axion
sector ($f_a$ replacing $\theta_{\rm QCD}$), and 7 neutrino quantities
(3 masses, 4 PMNS) — plus input-only quantities such as $M_f$ with no
corresponding observable (D48; see §14.1). Trade judgements must use the
separated form. Form 2 totals $12+11+4=27$; forms 1 and 3 total $9+14+4=27$,
with the two neutrino mass ratios booked as inputs via the flavour
structure (minimal booking; the full $M_N$ structure carries more) —
earlier versions left those two quantities in no column and quoted
$9+12+4=25$ for forms 1/3 against form 2's 27. On this common
denominator forms 1 and 3 do converge to the same accounting, as claimed
below.
$M_f$ is counted as an input in form 2 (where only a lower bound survives)
and treated as fixed by the window or by $M_N=cM_f$ in forms 1 and 3, which
is why the input counts differ by construction rather than by physics;
counting $\Delta_L$ and $\Delta_c$ separately would add one input to every
form, but $\Delta$ and $f_a$ must not be counted simultaneously, and no
mechanism reducing the $\Delta$ input exists (§8.4); route B's accounting
is not included in any form.

Discrete structural inputs, not in the counts above (inventory audit
D29, 2026-12-24; bundles counted as one, contents spelled out):
(i) identical 6D chirality assignment for all generations;
(ii) the minimal branch as one bundle — minimal field content, no flux,
no fixed-point-localized mass, kinetic, or Yukawa terms, no localized
matter, no discrete torsion, standard orbifold parity assignment
(§8.1, §8.5); (iii) the geometry $T^2/\mathbb{Z}_2$; (iv) the
shape-modulus fixing $\tau=i$ (equal radii), independent of (iii) since
the topology does not fix $\tau$ and $\tau\neq i$ changes the KK spectrum
and axion-window numbers; (v) in form 2, the $\mathbb{Z}_4^{3(B-L)}$
choice, replaceable by its origin candidate ($U(1)_X$ gauging plus the
charge-4 scalar $\Phi$) but not counted in addition to it — in forms 1
and 3 the corresponding entry is the assumed absence of a symmetry
forbidding $M_N$; (vi) the (global form, $B$-lattice) pair as one input
(§8.5), which may correlate with (v) so the net addition of (v)+(vi) is
at most one beyond either alone; (vii) the fixed-point branch selection
(top-heaviest, down-type-nonzero branch), which observation selects and
the theory does not. That is seven items, effectively six to seven
after the (v)–(vi) correlation. On top of form 2 sits the $\mu$–$\tau$
reflection conditional layer (§12.3) — one further discrete structural
input, $\theta_{23}$ and $\delta$ conditional predictions, unresolved
$4\to2$ within the layer — not folded into the table. Likewise
$N_{\rm gen}=3$ rather than 6 is a selection by observation; only
$3\mid N_{\rm gen}$ is an output. No double counting was found in the
audit: $\mathbb{Z}_4$ versus $U(1)_X$+$\Phi$ is a replacement, $\Delta$
versus $f_a$ is exclusive, $R$ is dependent via $M_{\rm Pl}=RM_f^2$, and
route A's standalone inputs are replaced, not supplemented, by the
joined accounting.

Form 2's 11 continuous inputs are the count under three stated
absorption assumptions: only one combination of $\Delta_L,\Delta_c$
(the $f_a$ combination) is counted and their ratio, which fixes the ALP
coupling ratio, is not (strictly $+1$); $v_\Phi\sim M_f$, so the breaking
scale is not counted separately (decoupling it, as the cosmic-string
tension may force, §12.3, is $+1$, taking 11 to 12 on that item alone);
and $g_X=O(1)$, so the $U(1)_X$ gauge coupling is not counted — note
$v_\Phi\sim M_f$ fixes a scale, not the dimensionless $g_X$, on which
$m_X\sim g_Xv_\Phi$ and the string core depend (strictly $+1$). Counted
with no absorptions, form 2 has 14 continuous inputs (13 if the
$v_\Phi$ absorption alone is retained); that spread, 11–14, is the
precision of the headline "11 inputs", and the table above uses the
absorbed count throughout. The three neutrino masses are conditional
predictions whose condition is a $\sim10^5$ e-fold scaling regime;
making them unconditional is a trade against an added input (§12.3),
not a free upgrade. The value predictions among route C's nine
($y_t$, $y_b$, $g_Y$) are likewise conditional on $f_g,f_y$ being
determined independently by the gravity sector (§11, §13.3).

Domain limitation (decision, 2026-12-24, delegated authority,
reversible): the joined model is claimed to be defined on the
$T^2/\mathbb{Z}_2$ orbifold background and its defect sector only. No
definition on arbitrary spin 7-manifolds or arbitrary gauge bundles is
claimed, so the mandatory scope of global-anomaly checking is the
orbifold background; the mixed-torsion and related evaluations of
§12.3 are additional consistency checks outside the claimed domain,
not obligations of the claim. Claiming the strongest form instead
would reinstate the full Dai–Freed determination, including the
unformulated B2 differential-cohomology definition, as a mandatory
debt. Whether A's and B's meV
axions are the same field has been checked at coupling level: at equal
$f_a$, A's mixing contribution alone is $\sim1.9$ times B's
($|C_{a\gamma}|\sim1$) photon coupling, with direct terms of either sign,
so the coupling ratio is $O(1)$-compatible, and both obey the QCD relation
$m_a\simeq5.7\,{\rm meV}\,(10^9\,{\rm GeV}/f_a)$, so the overlap window
$f_a\sim10^9$–$2.8\times10^9$ GeV, $m_a\sim2$–$6$ meV is a common
experimental window (MADMAX/IAXO class) — coefficient-dependent on the
B side, since $f_a\sim M_5$ over B's own window gives
$3\times10^8$–$10^9$ GeV and the cited B range carries an unstated
$O(10)$ coefficient (§9.2); with the scaling value the overlap widens
downward rather than vanishing. But identification requires
unifying A's 6D compactification ($1/R_A\sim10^9$–$3\times10^{10}$ GeV)
with B's 5D radius ($R_B\sim5\,\mu$m), which is unconstructed, and A's
massless companion ALP has no B counterpart — its presence or absence is
the discriminator. Identification would save one $f_a$ input but add a
geometry-unification debt, so by the criterion fixed before the check it
is recorded as a coincidence window, not an accounting change; attaching B
as an orthogonal module still does not fix the axion-sector input count.
And $m_H$ is a conditional prediction in forms 1 and 3 (§12.2),
retained in form 2 and route C alone — "retained" meaning below the
$\gtrsim10$ GeV demotion criterion fixed in §12.2, not correction-free:
the logarithmic-interval shortening alone gives
$|\delta m_H|\sim1$–$3$ GeV in form 2 as well, and the KK-tower
modification of the beta functions above $M_f$ is unestimated, the
largest stated limit of that estimate.

The single number organizing the choice is the suppression factor $0.997$
over the finite interval: weak enough that form 1 is numerically
comfortable, far too weak for form 2's generation claim at benchmark
parameters. Forms 1 and 3 converge to the same accounting once form 1's
boundary value and $M_N$ scale are counted honestly; form 1's compatibility
is the numerical underpinning of form 3's input-counting. Decision (2026-12-24, under
decision authority delegated by the project owner, reversible by them, to
be revisited if premises collapse): **form 2 is adopted as the main form**
of the joined model. Grounds: its $\mathbb{Z}_4$ existence condition is
met at anomaly-polynomial level and every decidable Dai–Freed component
has passed, including components (8), (10), (11) as evaluated in
§12.3 (D15–D18); it carries the falsifiable all-orders prediction of
$0\nu\beta\beta$ absence, which survives the defect sector; and the
alternative's advantage narrowed when the $m_H$ threshold estimate
downgraded $m_H$ to conditional in forms 1 and 3, leaving their nine
predictions effectively eight plus one conditional. Form 2's weakness is
unchanged and quantified: the $y_\nu$ suppression falls short by a factor
$3178$ in the logarithm over the finite interval, so the three neutrino
masses remain conditional predictions whose condition is a
$\sim10^5$ e-fold scaling regime. The rejected alternative was form 3's
accounting for the join — honest, but weaker in predictive content.
Forms 1 and 3 remain in this report as costed alternatives; adopting
form 2 does not change any accounting total above. The next construction
tasks under the main form are $\Phi$ dynamics (origin of $v_\Phi$, the
potential) and the B2-dependent local phase cancellation at fixed points
and on strings, the latter recorded as depending on external mathematical
formulation. The three calculations previously listed as decisive and
common have been carried out (2026-12-24): the critical-surface trajectory
gives $y_\nu\equiv0$ exactly and a deviation decay of $0.997$ to $M_f$
($\ln$ suppression $0.0091$ to the electroweak scale against $28.9$
required, short by $\times3178$, with the large-$f_g$ rescue
self-inconsistent); A's matter content $(8,24,12)$ — form 2's $(10,24,13)$ with its added
$U(1)_X$ and $\Phi$ — passes the existing fixed-point matter bounds in
the benchmark scheme (margin scheme-dependent; $0.5$ outside in type Ia
for $(8,24,12)$, $0.5$ inside for form 2's $(10,24,13)$); and the $m_H$ threshold correction downgrades
$m_H$ to conditional in forms 1 and 3. None of the three flipped a form's
accounting total; together they convert three open quantitative debts into
stated conditions. The integrated model remains C's skeleton with A's
discrete structure attached at a stated price, B attached as an orthogonal
module, and the generation number, mass hierarchy, and cosmological
constant still owed.

**Falsification grading of the adopted form (D32).** Fourteen stated
predictions of form 2 (with the $\mu$–$\tau$ layer) were graded by
whether a single observation kills the form, forces a layer/branch/
input change, or is already bounded more strongly, disjunctive, or a
reproduction of known facts. Strong: $0\nu\beta\beta$ absence
(all-orders; discovery kills form 2, non-discovery does not confirm
it). Against the conditional layer only, $\mu$–$\tau$ reflection
$\theta_{23}=45^\circ$ is strong (essentially no radiative-correction
escape hatch), but $\delta=\pm90^\circ$ is a disjunction — the sign
branch is not fixed by the layer, and its test sharpens only once the
mass ordering, itself not predicted by form 2, is settled — so by the
same standard that grades the cosmic-string disjunction weak below,
the $\delta$ prediction carries a disjunctive discount and is graded
medium, not strong; neither the sign branch nor the ordering is in the
structural ledger. The layer is already under ordering-dependent
pressure (§12.3). Medium: the meV axion + massless ALP package,
decidable at IAXO-class sensitivity (target a few
$\times10^{-12}$ GeV$^{-1}$ [IAXO12], against the CAST bound
$g_{a\gamma}<0.66\times10^{-10}$ GeV$^{-1}$, extended run
$5.8\times10^{-11}$ [CAST24]) but escapable by raising $M_f$ out of
the signature region; the weakened desert stated in §12.3; route C's
value package; the theoretical falsification by a B2-dependent
global-anomaly obstruction, on external mathematical formulation;
and the strong-CP solution, subordinate to the axion package. Weak:
the three neutrino masses (conditional, no values), $3\mid N_{\rm
gen}$ (known fact, 6 not excluded), right-handed-neutrino existence
(no experimental reach at $y_\nu\sim10^{-13}$), the $M_f$ lower bound
(five orders above collider reach), the cosmic-string branch
(disjunctive: diluted, or a $G\mu\sim10^{-9}$ PTA signal), and
$\Delta N_{\rm eff}\approx0.027$ with axion dark-matter fraction
$\sim10^{-3}$. Route B's correlated predictions are not part of this
package: B's accounting is in no form and its radion debts are
unresolved (§9.3). "Most falsifiable of the three forms" is thus
accurate exactly insofar as it rests on the strong conditions above ($0\nu\beta\beta$ absence, and $\theta_{23}=45^\circ$ against the conditional layer).


## 13. Remaining debts, stated precisely

This section is the report's balance sheet. A "debt" here means a quantity or structure
that the work above uses, assumes, or was supposed to explain, and does not explain.
Debts are stated with their exact logical shape — what would have to be supplied to
discharge them — because a vague debt ("the generation problem is open") cannot be
worked on, while a precise one ("selection of the minimal nonzero solution, given
$N_f \in \{3,6\}$ conditional on baryon triality being an exact discrete gauge
symmetry") can. Where a line of investigation was closed under its preregistered stop
condition, the reopening condition is stated; closed does not mean impossible, it means
no further work is justified without new theoretical input of the named kind.

### 13.1 Generation number (ED-03): confirmed debt, search closed

The accurate statement of where things stand is as follows. Divisibility plus
perturbativity narrow the candidates to $N_f \in \{3, 6\}$, conditional on (i) baryon
triality being an exact discrete gauge symmetry in the ultraviolet completion. That
condition is an assumption beyond the no-global-symmetries conjecture: the conjecture
(arXiv:1810.05337, arXiv:1810.05338, arXiv:1011.5120) says a global symmetry must be
gauged or broken; it does not say that this particular $\mathbb{Z}_3$ survives as an
exact discrete gauge symmetry, and accidental symmetries generically break, with extra
matter and topological sectors as escape routes. The divisibility itself
($3 \mid N_{\rm gen}$ from Dai–Freed anomaly considerations,
arXiv:1808.00009) does not distinguish 3 from 6, and its premises are unproven.
Perturbativity up to the Planck scale excludes 9 and 12; 6 survives every independent
condition we tested.

Excluding 6 by Higgs-vacuum survival selection additionally requires (ii) a
six-generation spectrum with a second top-like Yukawa — quantitatively, either two
top-like Yukawas in total or all additional fermions with $y \gtrsim 0.39$. Under that
condition the effect is real and strong: for the top-like-replication scenario the
quartic coupling crosses zero at $5.8\times10^3$ GeV, reaches
$\lambda_{\min} = -0.214$, and $\log_{10} N_{\rm dec} \simeq +152$, i.e.
$\tau_6 \ll t_U$. But §5 shows the hierarchy-reproducing mechanism class does not
supply condition (ii): FN-type exceedance $f = 0.00000$, stochastic hierarchy
inconclusive with $f \le 0.124$, anarchy $f = 0.99985$ but incompatible with the
observed hierarchy. The observed hierarchy has exactly one $O(1)$ Yukawa, the top;
survival selection needs two. The one candidate rescue — an anomalous FN $U(1)$ whose
GS budget is generation-number independent, forcing duplicated low charges at
$N_f = 6$ — failed both preregistered enumerations ($f = 0.052$; $f = 0.0522$ with
$\epsilon(C_2)$), because the anomaly conditions fix relations among sector sums while
the universal quantity $C_2$ remains free, so the absolute budget that the mechanism
needs does not exist in the literature conditions. Statistical selection does not
select three in the one completely enumerable ensemble tested ($P(N'=3) = 0.00095$,
§4), bundle-moduli volume weighting is rejected (normalization-dependent factor;
optimized $P_3 \le 0.083$, mode at $N' = 15$), no vacuum measure candidate survives
audit — selecting 3 would require a lower-bound condition and a small-$N$ preference
in combination, and no candidate supplies both — and the 331 route inputs the 3 at
the point of choosing $SU(3)_L$.

The remaining debt is therefore exactly **selection of the minimal nonzero solution**:
a minimality principle or monotone preference with an independent derivation, which we
do not have. A dedicated search found none: the $\epsilon$–$C_2$ relation trades $C_2$
freedom for dilaton freedom; block size 3 from $\mathbb{Z}_3$ orbifolds relocates
vacuum selection rather than performing it; bimodal charge distributions have no
deriving model; new measure angles fail; and universal minimality has counterexamples
($\theta_{\rm QCD}$, the cosmological constant, gauge-group rank are all minimal or
near-minimal in senses that explain nothing). Under the preregistered failure handling
of the $\epsilon(C_2)$ enumeration, ED-03 is recorded as **"no known resolution route
at present; confirmed as a debt"**, and the search for a minimal-solution selection
principle is closed. It reopens only if new theoretical evidence is presented — a
dilaton-fixing principle, a geometry-selection computation, or a derived vacuum
measure that selects small $N'$ without assuming it. This is not a claim that three
generations cannot be explained; it is the audit result that every explanation
candidate presented so far failed its preregistered test.

### 13.2 Mass hierarchy (MH-1 to MH-7): unresolved

The hierarchy debt decomposes as MH-1 (orders of magnitude of charged-fermion masses),
MH-2 (sector differences), MH-3 (small quark mixing, including
$V_{us}/V_{cb} \approx 5.5$), MH-4 (large lepton mixing), MH-5 (neutrino mass scale and
mild hierarchy), MH-6 (CP phases), and MH-7 (the values themselves). No candidate we
assessed predicts values; orders of magnitude, correlations, and typicality are the
ceiling so far, and MH-7 is untouched by every mechanism in this report.

The mechanism comparison (12-dimensional observable vector, $2\times10^5$ samples per
model) gives: FN/clockwork-type, main analysis $p = 0.0030$ but a sensitivity flip,
hence **inconclusive** by the rule of §1.2 (median $V_{us}/V_{cb} = 5.04$ against the
observed $5.5$); stochastic hierarchy rejected ($p = 5\times10^{-5}$); anarchy
rejected ($p \approx 0$). The charge assignments that FN-type mechanisms need are not forced in any
accounting sense (§3.6: 9 inputs against 8 distinct exponent predictions).
In the supersymmetric frame, SU(5) relations plus full anomaly cancellation
admit 0 of 137 assignments with the observed orders (best RMS $2.00$ dex;
the analytic obstruction is that $S = 0$, $H = 0$ suppresses the $m_b/m_t$
exponent, $e_b \le 0$), and the GS-ratio condition alone admits 34
assignments in 14 exponent patterns, $\epsilon$-unstable and failing the
weak-pass criterion for lack of a common prediction for unused observables.
In the non-supersymmetric frame full cancellation admits 2 of 1,507
(best RMS $0.432$ dex, $\epsilon$-unstable), so the earlier unconditional
"full cancellation is too strong to exist" is withdrawn; what survives is
that neither frame yields an accounting surplus. Exotic fields or sector-dependent $\epsilon$ would change the enumeration, but
adding them after the failure is exactly the post-hoc repair §1.2 forbids; they would
require a new preregistration and a reason independent of the failure.

The neutrino sector (MH-4, MH-5) was tested separately under type-I seesaw with the
same three mechanisms and criteria. FN-type fails (mixing too small, hierarchy too
strong; the seesaw squares the hierarchy). Stochastic hierarchy fails on the
mass-squared ratio (median $\approx 1/300$ of observed) despite producing the
quark/lepton mixing contrast in 20.7% of samples — the only mechanism that produces
the contrast at all. Anarchy passes for the neutrino sector alone, which is a
reconfirmation of known results and explains the contrast at the 0.05% level, i.e. not
at all. Without the seesaw, FN-type and stochastic hierarchy pass, but the smallness of
the absolute mass scale then returns as an unexplained input. No tested mechanism
reproduces the mixing contrast and the mild hierarchy simultaneously, and MH-4/MH-5
remain open; pricing twelve existing PMNS-fixing candidates against the
joined model leaves the unresolved four unchanged in the main accounting,
with $\mu$–$\tau$ reflection adopted only as a priced conditional layer
and modular flavour symmetry shown not to connect through the $T^2$
modulus in the present model (§12.3). The local F-theory mixing-ratio no-go (§7) constrains one model class
from the other side: Gaussian or rotationally symmetric profiles cap
$V_{us}/V_{cb}$ at $\sqrt{2}$ or $2$ respectively, against $\approx 5.5$ observed, so
that class needs additional structure regardless of the mechanism comparison.

What would change these gradings: a structure forcing charge assignments with input
count below the observable count; a hierarchy mechanism whose typicality verdict
survives its sensitivity analyses; or a demonstration that any computation above is
wrong.

### 13.3 Route-by-route debts (Part II)

**Route A (6D SM + GS cancellation).** Largest debt: ultraviolet completion. A
non-supersymmetric six-dimensional quantum-gravity vacuum with this field content is
assumed, not constructed, and there is no supersymmetric version to protect it.
Checked against existing classifications, no known vacuum contains this
spectrum, for structural reasons (§8.5): classification scope, rank and
spectrum size, two independent Green–Schwarz tensors versus the universal
heterotic $B$ field, and stability of the static background. Not a
non-existence proof.
Second: the selection $3 \mid N_{\rm gen}$ is purchased by the inputs "same chirality
for all generations" and "minimal field content"; without them $N_{\rm gen} = 2,4,5$
are consistent, so route A relocates ED-03 into a field-content choice rather than
discharging it. Third: the surviving axion branch requires
$\xi_L\equiv\Delta_LR\in[1.7,5.5]$ and $\xi_c\equiv\Delta_cR\in[6.9,295]$; nine origin mechanisms were tested
against a fixed input-reduction criterion and all fail, including flux
quantization, so $\Delta\sim1/R$ is a confirmed mandatory input (§8.4),
and the (global form, $B$-lattice) pair is one further discrete
structural input, the unit lattice being excluded (§8.5); the $\Delta_{L,c} \sim M_f$ branch is dead (CAST bound exceeded by 6–8
orders of magnitude). Fourth: compactification geometry $T^2/\mathbb{Z}_2$ and radius
stabilization are unspecified — including the equal-radii fixing
$\tau=i$, now counted in the structural-input ledger (§12.5) after the
D29 inventory of silent choices, whose stabilization would justify
rather than reduce the accounting; the Higgs hierarchy problem against
$M_f \sim 10^{14}$ GeV needs fine-tuning with no protection mechanism; gauge coupling
values and unification are not predicted ($g_6$ ratios are free inputs); bulk Yukawas
produce no hierarchy, so MH-1 to MH-7 are untouched, and fixed-point-localized terms
would be debt transfer, not explanation. Residual uncertainties in the axion couplings
are $O(1)$ (coupling evaluation scale, $\pi^0$–$\eta$ mixing coefficients), which does
not affect the branch verdict but limits the precision of $f_a \sim 10^8$–$10^9$ GeV
and $m_a$ of a few meV; the corrected signature domain is
$M_f\in[2,3]\times10^{14}$ GeV, $f_a\simeq1.0$–$5.4\times10^9$ GeV,
$m_a\simeq1.05$–$5.70$ meV under the equal-$\xi$ absorption assumption
(D57, §14.1).

**Route B (Dark Dimension).** The input list is $\Lambda$ and $M_{\rm Pl}$ as observed
inputs, the swampland conjectures (distance, de Sitter, weak gravity) as unproven
premises, the radion stabilization potential as a construction of this report, and
cosmological initial conditions. "The only input is $\Lambda$" is not an accurate
description and is not claimed. The radion potential now has an explicit three-term
form with a minimum at $R \sim \mu$m and $V_{\min} = \rho_\Lambda$, and the Casimir
scale's proximity to $\rho_\Lambda$ (a factor of about 40 at $R = 5\,\mu$m) is the
route's positive core. But the fine-tuning is 82–101 orders of magnitude of
cancellation if the brane tension and bulk cosmological constant take natural
ultraviolet values; the often-quoted 2–3 orders holds only under the assumption that
a mechanism already suppresses them to the Casimir scale. Against the preregistered criteria C1–C3 of §9.3 no existing mechanism
passes; the remaining debts are (i) cancellation to $D\le3$, (ii)
radion coupling suppression/screening — a heavy radion is
incompatible with C1 within the three-term model by $\sim$61 orders, and
every known screening mechanism is now shown to fail C2(b) within the
model as formulated, for structural reasons (monotone coupling function,
no density equilibrium point, EFT-breaking strong-coupling scale, or
dilution of the KK prediction; §9.3) —
and (iii) positive Casimir sign without added input. Route B does not touch ED-03, MH-1 to MH-3, MH-6,
MH-7, the gauge group, coupling values, baryogenesis, or inflation; it is an
orthogonal cosmology/dark-matter module, and its value is the correlated prediction
(short-distance gravity with $\alpha \simeq 2$, $\lambda = R$; X-ray tower spectrum;
meV axion) tied to the single parameter $R$.

**Route C (asymptotic safety + SM).** Largest debt: existence of the fixed point is
supported by truncation approximations, not proven, and the relevant-direction count
is not final. Second: branch selection. For $r > 1/12$ the $y_b^* = 0$ branch coexists
with the physical branch and changes the counts; observation selects the branch, the
theory does not. Third: the accounting 9 predictions / 10 inputs is conditional on
$f_g > 0$ (for $f_g < 0$ the $g_Y$ fixed point is not real and the framework collapses)
and on the gravity parameters $f_g, f_y$ being independently determined; the predicted
values of $y_t$, $y_b$, $g_Y$ depend on them. Fourth: several "predictions" are
suppression predictions ($y_d$, $y_s$, neutrino masses have fixed-point value zero),
so the finite length of the asymptotically safe interval remains as an effective
parameter, and the critical-surface trajectory integral quantifies how weak the
suppression is over a finite interval (factor $0.997$ from the Planck scale to
$M_f$; $\ln$ suppression $0.0091$ against $28.9$ required by the electroweak
scale, short by $\times3178$; generation would need $\sim1.2\times10^5$ e-folds
of scaling regime, and the large-$f_g$ rescue breaks the truncation).
Fifth: route C does not explain the generation number (matter bounds on the fixed
point are approximation-dependent in the literature), the gauge group, or the
cosmological constant, which is a relevant direction and remains an input with its
$10^{-122}$ unexplained. What route C does supply is the skeleton: the retained Higgs
mass prediction, a falsifiable package (Dirac neutrinos and no $0\nu\beta\beta$ in the
unconnected route, desert to the Planck scale, CKM relations), and a precise
specification of what additional structure must decide — the whole of $Y_e$, the light
block of $Y_u$, and the Cabibbo angle. Whether any existing additional
structure decides them was audited under the accounting rule that only
a net reduction after subtracting added inputs changes the count,
typicality not counting as prediction (D31, 2026-12-24): thirteen
previously judged candidates (FN, SU(5) with anomaly conditions,
clockwork, localization, stochastic hierarchy, $SU(3)_F$, modular,
route A's flavour-blind discrete structure, the fixed point alone,
and others) remain transfers, rejections, or non-engagements, and
re-running them without new input would be circular. The two
previously unjudged relations were substituted explicitly. The Koide
relation $Q=(m_e+m_\mu+m_\tau)/(\sqrt{m_e}+\sqrt{m_\mu}+
\sqrt{m_\tau})^2=2/3$ holds to $Q=0.6666605$, relative deviation
$-9.2\times10^{-6}$ (PDG round numbers; radiative corrections
unevaluated), but one relation adopted without a symmetry origin is
one discrete selection deciding one quantity — a transfer, unlike
$\mu$–$\tau$ reflection's one-for-two, and not even a conditional
layer. The GST relation $\sin\theta_{12}\simeq\sqrt{m_d/m_s}=0.2236$
is a double transfer: the texture zero is a discrete selection, and
$m_d/m_s$ is finite-interval boundary data ($y_d,y_s$ suppression is
predicted, their ratio is not), so the Cabibbo angle is exchanged for
a boundary ratio plus a selection; no analogue holds on the $Y_u$
side ($\sqrt{m_u/m_c}=0.041$). No structure presently reduces the six
relevant inputs $y_e,y_\mu,y_\tau,y_u,y_c$ and the Cabibbo angle on a
net basis; the main accounting is unchanged. Reopening conditions: a
symmetry origin for the Koide relation (converting it to a net
reduction of one), a finite-interval computation making $y_d/y_s$ a
prediction rather than boundary data, or a new structure deciding
two or more of the six for at most one discrete selection.

**The A$\times$C connection.** The three resolutions and their costs are: form 1
(A priority, Majorana seesaw retained) is numerically compatible — a boundary value
$y_\nu(M_{\rm Pl}) \in [0.42, 0.78]$ survives to $M_f$ essentially unsuppressed — but
$y_\nu$ is then an input, not a prediction, since $\beta_{Y_\nu}$ is multiplicative
with $Y_\nu^* = 0$ and an exact fixed-point start gives $y_\nu \equiv 0$; accounting
9/14/4 on the common denominator 27, with $m_H$ downgraded to conditional (threshold estimate
$|\delta m_H|\gtrsim10$ GeV when $y_\nu\sim O(1)$ is active above $M_N$),
desert prediction lost to the new scale $M_f$. Form 2 (C priority, Dirac
retained) has the highest falsifiability ($0\nu\beta\beta$ absent to all
orders, via an exact discrete gauge symmetry $\mathbb{Z}_4^{3(B-L)}$); its
6D anomaly polynomial factorizes exactly with the existing two tensors and
an origin candidate exists (bulk $U(1)_{3(B-L)}$ Higgsed by a charge-4
singlet); Dai–Freed components (8) mixed torsion, (10) fixed-point
inflow, and (11) defect consistency were decomposed and evaluated in
every decidable part (D15–D18, §12.3): $\Gamma_1,\Gamma_2$ pass
outright, $\Gamma_3,\Gamma_6$ are conditional passes with
$3\mid N_{\rm gen}$ integralizing the $L^7$ $\eta=\pm2/3$ per
generation, fixed-point perturbative inflow vanishes at all four fixed
points with global phase trivial (per-fixed-point $-1$ in the $SU(2)$
mod-2 sector, product $+1$), and the defect sector passes in every
decidable part (no domain walls, $\mathbb{Z}_4$ forbiddance unbroken
through strings, no $\Phi$ Yukawa; defect coupling
$\frac34\int b^L\wedge(f_Y+6f_X)$ as derived in C13/D63, correcting the
$(f_Y+3f_X)$ form and removing the $4\mid m$ condition, §14.2), leaving
$\Phi$ dynamics and the B2-formulation-dependent local phase
cancellation undecided, the $y_\nu$ suppression quantitatively insufficient
($\ln$ suppression $0.0091$ against $28.9$, with all ten input-free
rescue mechanisms failing preregistered criteria, §12.3), the PMNS four
unresolved in the main accounting ($\mu$–$\tau$ reflection adopted as a
priced conditional layer only), a cosmic-string/PTA condition requiring
pre-inflationary breaking, a decoupled $v_\Phi$ (inputs $11\to12$), or a
small long-lived loop fraction, and the compactification scale
tensioning the desert prediction; accounting 12/11/4 under the absorption assumptions of §12.5 (strictly
12/13/4, or 12/14/4 with $v_\Phi$ decoupled) plus the seven-item
structural-input ledger and the $\mu$–$\tau$ conditional layer there,
with the three neutrino masses conditional on a $\sim10^5$ e-fold scaling regime, and the claim
limited to the orbifold background (§12.5). A's
matter content $(8,24,12)$ — form 2's $(10,24,13)$ with its added fields,
$d=6$ bulk counting $(6,24,13)$ plus two tensors (§14.1) — passes existing
fixed-point matter bounds in the benchmark scheme, so multiplicity is not
currently an obstruction to any form. Form 3 ($M_N$ counted as an input) is debt
transfer, but honest transfer: $\mu_N = M_N/k$ has stability eigenvalue
$\lambda_\mu \approx -1$, three orders more relevant than the Yukawa directions, so
counting it as an input is a scaling consequence unified with the Higgs mass and
cosmological constant accounting; accounting 9/14/4 on the common denominator 27, the $M_N$ flavour structure
counted among the inputs (the minimal count holds only under a single-scale
ansatz, since $M_N$ is generically a
$3\times3$ symmetric matrix), and it is the weakest of the three as a prediction
because non-observation of $0\nu\beta\beta$ does not kill it. Forms 1 and 3 converge
to the same accounting; form 1's numerical compatibility is the quantitative backing
for form 3's bookkeeping. The decision between honest accounting (form 3) and maximal
falsifiability (form 2) was taken on 2026-12-24 under delegated authority:
form 2 is the main form (§12.5), reversible by the project owner and to be
revisited if premises collapse. It remains a choice about what the
combined model is for, not a computation, and the accounting of all three
forms above is unchanged by it. The
decisive computations that did not depend on that choice — critical-surface
trajectory, matter-content bounds, $m_H$ threshold estimate,
$\mathbb{Z}_4$ anomaly factorization, ultraviolet-completion matching —
have been carried out and are integrated above; none changed an accounting
total, and each converted an open debt into a stated condition or a located
structural mismatch.

### 13.4 Distance to a theory of everything

Against the four conditions this project adopted for a completed theory of everything —
(1) a consistent formulation of quantum gravity, (2) derivation of the SM with input
count far below observable count, (3) experimental confirmation of a new prediction,
(4) mathematical consistency and uniqueness — the present position is: condition (1)
has a candidate in route C, unproven; condition (2) is partial — for the
adopted joined model, 12 predictions (up to 7 conditional, §14.1) against 11–14
continuous inputs depending on absorption assumptions, plus a seven-item
structural-input ledger and the $\mu$–$\tau$ conditional layer (§12.5),
with gauge group and generation number not derived (route C alone is
9 predictions, 10 inputs among SM19, §11, but that is not the adopted
model's accounting); condition (3) has predictions
stated and one retained prediction matched ($m_H$, conditional on $A_\lambda>0$, the desert, and measured SM inputs, §10.1), with the discriminating tests all in the future and premise-dependent:
$0\nu\beta\beta$ absence is a prediction of the adopted main form 2 only
(forms 1 and 3, retained as alternatives, allow observation), the desert prediction of route C alone is abandoned in the A×C
join in favour of the weakened desert stated in §12.3, and the meV
axion is common to routes A and B only as a coefficient-dependent overlap window
($f_a\sim10^9$–$2.8\times10^9$ GeV in the cited B normalization, §9.2), not as an identified field: the
massless companion ALP is route A's alone, its presence or absence
being the A/B discriminator (§12.5), and short-distance gravity at
$\lambda=R$ is route B's prediction, whose accounting is included in
no form and whose radion debts are unresolved (§9.3) — neither is a
prediction of the joined model as adopted; condition (4) is unresolved, with vacuum
selection and measure open and ED-03 confirmed as a debt. The distance to completion
has not materially shortened. What the work supplies is narrower and, we argue, still
worth recording: specific explanation candidates excluded under stated criteria, the
remaining debts formulated precisely enough to work on, three explicit models with
honest accounting, and a method — preregistered audit with sensitivity-flip and
no-post-hoc-repair rules — whose application to this problem is itself part of the
record. The honest summary remains the title of this report: the specific, checkable
claims are negative or conditional, and the problems that motivated the project are
still open.


## 14. Final integration (2026-12-24): decisive calculations D47–D63 and construction attempts C1–C14

This section integrates the work done after §13 was frozen: decisive
calculations and audits D47–D63 and fourteen preregistered construction
attempts C1–C14 aimed at the named core debts ($\Delta$ origin, B2
formulation, UV completion, radion stabilisation, forcing three
generations). Source reports are in `reports/` (`AUDIT_FEEDBACK_D*.md`,
`CONSTRUCT_*.md`, and the D47–D57 reports named below); check scripts are
in `code/`. Nothing in this section overturns the headline verdicts of
§§2–13. Where a later result corrects an earlier statement in this
report, the correction is stated here and, where the earlier text is a
single sentence, also fixed in place.

### 14.1 Accounting, restated with the denominator separated

The bookkeeping total 27 used in §12.5 is not a count of observables. It
separates into **26 observables** (SM19, the axion sector with $f_a$
replacing $\theta_{\rm QCD}$, and 7 neutrino quantities) **plus
input-only quantities** such as $M_f$, which have no corresponding
observable. Trade judgements ("spend one input, gain $k$ predictions")
must be made in the separated form, since a trade that adds an
input-only quantity also inflates the denominator and can preserve a
ratio while buying nothing.

With that convention, and after D47–D58:

- **Form 2 (main form): 12 predictions, 11 inputs, 4 unresolved.**
  The 11 inputs hold only under the absorption assumptions of §12.5;
  releasing them (the $\Delta_L/\Delta_c$ ratio, $g_X$, $v_\Phi$) gives
  **13–14 inputs**. Of the 12 predictions, up to **7 are conditional**:
  the three neutrino masses (conditioned on a $\sim10^5$ e-fold scaling
  regime; D47 showed that spending one extra input does *not* make them
  unconditional, so the trade recorded as possible in the falsification
  table's P3 is rejected), $m_H$ (downgraded to conditional in form 2
  as well by the KK-threshold estimate D51, as it already was in forms
  1/3), and $y_t$, $y_b$, $g_Y$ (conditional on the strong-coupling
  boundary $\Lambda_s\simeq9.5/R$ of D53; D55 found no candidate that
  restores any of them to unconditional). Strictly, the unconditional
  remainder is **4 predictions, plus 1 strong topologically conditioned
  prediction (absence of $0\nu\beta\beta$) and 1 definitional
  quantity** (D58). Form 2 and forms 1/3 have the *same* unconditional
  count, 8 against 8 in the pre-D51 counting (D54); form 2's advantage
  is its conditional predictions and its falsifiability, and it is
  retained as main form on that repriced basis.
- **Forms 1 and 3: 9 predictions, 14 inputs, 4 unresolved**, $m_H$
  conditional.
- **The $\mu$–$\tau$ reflection layer** costs one discrete structural
  input and buys conditional predictions graded **strong 1 + medium 1**,
  not 2: $\theta_{23}=45^\circ$ is strong, while $\delta=\pm90^\circ$ is
  a disjunction over sign and mass ordering and is graded medium. This
  repricing applies to falsification condition P10; the layer is
  retained because the strong condition alone is worth the price.
- The structural-input ledger remains seven bundled items plus the
  $\mu$–$\tau$ layer (§12.5). Matter content with form 2's added fields
  is $(N_S,N_D,N_V)=(10,24,13)$ in four dimensions; route A alone is
  $(8,24,12)$, and the $d=6$ bulk counting is $(6,24,13)$ plus two
  tensors, pseudoscalar double counting resolved (C11, D61).
- The signature domain, correcting earlier $f_a$ ranges in §§0, 8.4 and
  13.3, is $M_f\in[2,3]\times10^{14}$ GeV,
  $f_a\simeq1.0$–$5.4\times10^9$ GeV, $m_a\simeq1.05$–$5.70$ meV (D57),
  under the equal-$\xi$ absorption assumption; $\xi_L\in[1.7,5.5]$ and
  $\xi_c\in[6.9,295]$ are to be quoted separately, not as the old
  "$(1$–$30)/R$" shorthand. The effective upper bound is
  $\xi_c\sim10$–$17$ and the perturbative ceiling is
  $\Lambda_s\simeq9.5/R$ (D53).

D49 (non-supersymmetric FN assignments reproduce the orders as a
magnitude assignment only; not a prediction, accounting unchanged) and
the audit feedbacks D48, D52, D54, D56, D58–D62 changed no headline
verdict; their role was to attach the conditions above to numbers that
had been quoted without them.

### 14.2 The B2 defect coefficient, and a corrected factor of two

The most consequential construction result is in the B2 (two-form)
sector, and it includes a correction to §12.3/§13.3 and to D18.

C1 showed $\Delta$ is a normalisation, not a mass term, narrowing the
debt to the definition of the twisted equivariant gerbe; C6 then
refuted C1's lemma 2 by counterexample ($\theta=1/2$ is not forced) and
withdrew that frame; C7 computed the inflow allocation
$\kappa_{\rm GS}=1/4$, matching the fermion side, closing the local
cancellation question (an audit noted this match is close to vacuous as
evidence, since both sides are fixed by the same factorisation). C12
eliminated defining $\sigma$ as an independent periodic scalar — it is
not globally definable in the unbroken phase — and reduced the $U(1)$
cocycle problem to large-gauge/fractional-flux period arithmetic, with
$X_4$ treated as a differential character of the whole $\Gamma_n$
bundle and $\Phi$ as a trivialisation of $L_X^{\otimes4}$.

C13 derived the defect coupling coefficient from the bulk action. Two
versions of C13 were produced in parallel lanes and disagreed; audit
D63 adjudicated by independent derivation. The correct statement is:
writing the $U(1)_X$ field strength on the string background as
$f_X=f_0+\eta/4$, where $\eta$ is the localised flux with
$\int_{D_2}\eta=1$, the quadratic terms of
$Y_4\supset3f_Yf_X+9f_X^2$ ($N_{\rm gen}=3$) expand with **two** cross
terms between background and bulk field, giving the defect coupling
$\frac34\int b^L\wedge(f_Y+6f_X)$. The form
$\frac34\int b^L\wedge(f_Y+3f_X)$ quoted in D18 (item 11e), C1 §4 and
§13.3 above drops the symmetrisation factor 2 and is **corrected**.
Consequently the condition $4\mid m$ on the $B$-lattice is **not**
imposed by the defect sector; the earlier statement that the defect
sector passes with "inflow coefficient $3/4$" survives only with the
corrected polynomial. The $\theta$ Wess–Zumino term
$\frac34\hat\theta(f_Y+3f_X)X_4$ (C12) is nevertheless correct and needs
no correction: descent (gauge variation) and background-flux
substitution (field derivative) differ by exactly this factor on
quadratic terms, so the two polynomials differing is not a
contradiction. The error in the rejected C13 version was treating the
$\theta$-term derivation as an independent confirmation of the defect
coupling. Three caveats from D63 attach to the adopted version: its
reservation about the $\theta$ term is withdrawn; the logic of its
well-definedness table must be read as bulk-period-dominated (the
defect part alone is half-integral at $m=2$ for $\Gamma_2,\Gamma_6$,
but the bulk period condition governs, so no extra condition arises);
and all-channel cancellation, including possible string zero-mode
anomaly contributions (D18 item 11g), remains open — if those do not
vanish, a defect counterterm would be a new input.

C14 settled the correlated period arithmetic left by C12. The
correlation is an exact identity via the adjoint bundle $E$ of the $L$
doublet: $t_2=\frac12f_Y^2-2c_2(E)$ and $X_4=-2c_2(E)$, common to
$\Gamma_2$ and $\Gamma_6$, reducing the $Y_4$ gauge-part denominator
from the uncorrelated 8 to 2 and excluding uncorrelated tuples
explicitly. The minimal lattice parameter from period conditions alone
(all $\Gamma_n$) is: **(A)** $m=2$ for cycles in a smooth spin
background (the gravity term integralises by van der Blij,
$\int p_1(TX)|_\Sigma\equiv0\pmod4$, stronger than C12's denominator 2;
sharpness by the $S^4$ instanton value $-3/2$); **(B)** $m=4$ for
abstract orientable non-spin cycles ($\mathbb{CP}^2$ trivial bundle,
$-3/4$); **(C)** $m=4$ as an upper bound for stacky spin cycles
($[S^4/\mathbb{Z}_2]$, $-3/4$; whether $m=2$ is attainable depends on
a pairing-reachability question that remains open); **(D)** $m=8$ only
for stacky non-spin cycles, outside the claimed domain
($[\mathbb{CP}^2/\mathbb{Z}_2]$, $-3/8$). C14's intermediate conclusion
that a defect condition unifies the minimum at $m=4$ is withdrawn with
the $4\mid m$ correction above. "Correlations only lower denominators"
is true within a fixed cycle class (set inclusion) and false across
classes, where enlarging the class raises the denominator, as (B)–(D)
show. Accounting price: none; the structural input "(global form,
$B$-lattice) pair $+1$" loses its $4\mid m$ narrowing and stands as in
D12. Uniqueness is not obtained: several admissible pairs remain, and
the flat-gerbe/discrete choice in the differential-character lift is
unpriced (D62).

### 14.3 The other core debts: narrowing and class elimination, no construction

- **$\Delta$ origin (C2, C10).** Input count unchanged; candidate
  classes eliminated; the debt narrowed to the kinetic-term matrix $K$
  at the $\Lambda_s$ boundary, $\Delta_i=\Lambda_s/\sqrt{K_i}$. The
  requirement $K_L/K_c>1$ dissolved as projection-dependent. Two audit
  conditions apply: $K$ identities are meaningless without fixing the
  $\Lambda_s$ convention ($K_i=(9.5/\xi_i)^2$ rescales quadratically),
  so identity searches must use convention-invariant quantities; and
  the specification a UV construction must meet is asymmetric —
  $K_c=O(1$–$10)$ but $K_L$ is only loosely bounded above (126–282
  over the signature domain). The normalisations of $\Delta$ in C10,
  C11 and C12 were never connected; only the ratio of kinetic to
  Green–Schwarz coefficients is physical, and fixing that ratio's
  definition is a precondition for further FRG or $K$ work (D62).
- **UV completion (C3, C11).** No partial construction. C3 eliminated
  the type-0$'$ reduction and concretised the debt. C11 formulated a
  $d=6$ FRG ansatz for the bulk content $(6,24,13)$ plus two tensors
  and computed the Einstein–Hilbert plus minimal-matter case
  ($\eta=0$): no matter-inclusive fixed point exists in the scanned
  domain, the formal perturbative fixed point
  $(\tilde G_*,\tilde\Lambda_*)\approx(111,-14.7)$ lying far outside
  the self-consistent region, matter nearly cancelling gravity and
  pushing the fixed point to strong coupling. This eliminates the
  class "construct a $d=6$ fixed point with EH plus minimal matter"
  only: the tensor-as-scalars variant $(18,24,13)$ does not extend the
  elimination, since two-form heat-kernel coefficients differ from
  scalars, and the scan range excludes the tensor variant's formal
  fixed point. In $d=6$ gauge, Yukawa and quartic couplings are all
  relevant by power counting, so the critical-surface price could
  differ by orders from $d=4$ — but that price must be quoted net of
  directions forbidden by the orbifold projection or fixed by
  anomaly/GS relations (D62). The debt is now one concrete computation:
  all-components dynamical truncation, critical-surface dimension, and
  boundary-value precision.
- **Radion stabilisation (C5).** No partial construction; a
  general power-sum lemma eliminates a class of potentials. Criteria
  C1–C3 of §9.3 still all fail.
- **Forcing three generations (C4, C8, C9).** C4 produced a conditional
  selector; C8 rejected its window 1 as a selector, retracting that
  partial progress; C9 did not achieve exclusion and narrowed the debt
  to an all-components simultaneous dynamical truncation. Net: the
  number of generation selectors is **zero** and $N_{\rm gen}=3$
  remains an input, selected by observation; only $3\mid N_{\rm gen}$
  is an output.

### 14.4 Distance to a theory of everything, updated

Against the four conditions of §13.4: (1) a consistent quantum-gravity
formulation — **not approached**; C11 eliminated one truncation class
and specified the computation that would be needed, which is debt
narrowing, not a formulation. (2) Derivation of the SM with far fewer
inputs than observables — accounting precision improved (denominator
separation, conditional grading, repriced $\mu$–$\tau$ layer), but the
input count did not fall and no core quantity was derived.
(3) Confirmation of a new prediction — **not approached**; the
discriminating tests ($0\nu\beta\beta$ absence, $\theta_{23}=45^\circ$,
the meV axion signature domain above) are stated more sharply and
remain in the future. (4) Mathematical consistency and uniqueness —
advanced slightly: the B2 defect coefficient is derived rather than
fitted, a factor-of-two error was found and corrected, period
arithmetic is settled per cycle class, and several debts were narrowed
to single named computations; uniqueness is still not obtained and
vacuum selection is untouched.

The honest summary is unchanged from §13.4 and is stated plainly so
that the volume of D47–D63/C1–C14 is not mistaken for progress toward
completion: **there is still no completed construction of any core
debt.** What the cycle produced is partial objects, lemmas, class
eliminations and narrower debts, under preregistered success/rejection
criteria, with audit feedback applied between cycles. The specific,
checkable claims remain negative or conditional, and the problems that
motivated the project — why three generations, what generates the
hierarchy, and whether the joined model has a UV completion — are
still open.


### 14.5 Addendum: zero modes on the string (C15), tensor heat kernel in the d=6 FRG (C16), audit D64

Two further construction chunks and their audit were completed after the
integration above was first pushed; this addendum records them with the
audit's qualifications, which are part of the claims.

**Zero modes (C15, audit D64).** Under the standard assignment, the
$\Phi$ string carries no $L^2$ fermion zero modes: every fermion has odd
$X$ charge, so the transverse flux is fractional, $\alpha=q/4$ with
$\alpha\bmod 1\in\{1/4,3/4\}$, and regularity at the origin is
incompatible with the $L^2$ condition at infinity in every angular
channel. The conclusion is independent of the core profile, $v_\Phi$ and
$g_X$, and of the self-adjoint extension at the core. Winding mass terms
are absent to all orders in perturbation theory, because gauge-singlet
bilinears carry charges $0,\pm6$ only, never a nonzero multiple of 4;
there is no superconductivity. Hence no defect counterterm is needed as
a new input and the accounting price is zero, closing the residual
premise of §14.2. Two qualifications from the audit bound this claim:
it is proved for the unit-winding string only (a double-winding string
does carry zero modes, e.g. the $q=3$ species at $\alpha=3/2$), and
"price zero" holds within the standard assignment; under the alternative
fixed-point-localised matter assignment the zero-mode price is
undetermined. The only remaining B2 debt is the localisation of the
$U(1)_Y$/$U(1)_X$ Wess–Zumino terms.

**Tensor heat kernel (C16, audit D64).** The normalisation-invariant
ratio $\Theta_i:=a_i/b_i^2$ (kinetic coefficient over GS coefficient
squared) was defined and connected across C2/C10/C12/C13; in particular
the dimensionless $\Delta_i$ of the C11 ansatz scales as $\xi_i^2$ and
must not be identified with the mass-dimension $\Delta_i$ of C10, which
removes the double-counting risk flagged in D62. Only the proportionality
relations are quoted here: the audit found a factor-of-two inconsistency
in the constants of the correspondence table ($\Theta_i=1/\Delta_{\mathrm{C11}}^2$,
with $c$ and $1/c$ mixed), which must be resolved before the convention
constant $c$ is fixed. The two-form heat-kernel coefficient, ghost tower
included, is $B_{\mathrm m}=+72$ for a non-chiral two-form — opposite in
sign to the scalar-equivalent estimate $-72$ — so tensors help the fixed
point (the formal fixed point moves from $(111,-14.7)$ to $(65,-7.8)$
with two non-chiral tensors) but do not create one: at $\eta=0$ there is
still no fixed point with $\tilde G>0$, now over the enlarged scan range
$\tilde\Lambda\in[-100,100]$. The eliminated class is therefore
"Einstein–Hilbert plus minimal matter plus tensor heat kernel
($\eta=0$, DEP truncation)", quoted with that qualification. The
self-dual coefficient $+36$ is an assumption, not a derivation, and the
quantitative statements above are the non-chiral numbers. Remaining
debt: the $\eta$-inclusive dynamical truncation (including
$\eta_{B_i}$, definable only on the non-chiral side), fixing $c$ after
resolving the table constants, and determining from the model side
whether $B^{L,c}$ are self-dual or non-chiral; the no-fixed-point
conclusion is unchanged either way.

Neither chunk changes the accounting of §14.1 or the distance assessment
of §14.4: condition 4 advances slightly, conditions 1–3 are unchanged,
and there is still no completed construction of any core debt.

### 14.6 Addendum: WZ localisation (C17), constants and non-chiral tensors (C18), audit D65

**WZ localisation (C17, audit D65).** The $\sigma$ Wess–Zumino term
localises on the string as
$\int_{\Sigma_4}\hat\sigma\bigl(\frac38 f_Y^2+\frac94 f_Y f_X\bigr)$,
a broken-phase effective term under the standard assignment (essentially
because $\delta b^L$ has no $U(1)_Y$ component); it should not be
presented as an unbroken-phase defect coupling. For the $\theta$ term
the naive substitution coefficient is not a coupling, since $\hat\theta$
is undefined at the core; the well-defined object is the localised
variation $\delta_X\Gamma_{\mathrm{WZ}}^\theta|_{\mathrm{defect}}
=-\frac94\int_{\Sigma_4}\alpha_X X_4$. At the level of variations all
channels cancel: $SU(2)$ by the defect coupling of §14.2, $U(1)_Y$ by
the $\sigma$ localisation, $U(1)_X$ by the $\theta$ variation, and
$SU(3)$ and gravity have no inflow. A polynomial audit found an
overcounting: adding the GS term, $\sigma$ and $\theta$ WZ terms as
independent terms leaves a residual
$R_8=3f_X(f_Y+3f_X)X_4+at_2X_4+bt_3X_4$ whose localisation is the inflow
polynomial itself; the $\theta$ cancellation is a recounting of the same
inflow on the descent side. The price is therefore not a dichotomy but,
per the audit, a conditional $0$ to $+1$: zero if the $\theta$ WZ term
is read as a replacement description in the broken phase (the adopted
reading, consistent with the rejection of an independent scalar in C12),
up to one structural input (a Stückelberg sector, not removable by
coefficient tuning) if it is fixed as an independent additional term,
with intermediate readings possibly absorbed in already-counted items.
Independent verification of eq. (7) of the original source remains open
and conditions not only the price but possibly a rescaling of the
coefficients $3/8$ and $9/4$ themselves. The remaining B2 debt is the
identification of $\theta$ in the tensor basis and broken-phase
effective action, plus that source check.

**Constants and tensor chirality (C18, audit D65).** The correspondence
table of §14.5 is corrected uniquely:
$\Theta_i=1/\Delta_{i,\mathrm{C11}}^2$,
$\Delta_{i,\mathrm{C11}}=\xi_i^2/\sqrt c$, and
$\Theta_i=c\,(K_i/90.25)^2$ exactly, conditional on the identification
of GS coefficients, with the concrete GS vertex form (the mixing
parameter $a$ in $Z_L'$ and the constant multiple in $Z_c'$) still to be
stated as an ansatz. The constant $c$ itself cannot be fixed from the
present documents — the kinetic term in the $\beta$ variable is absent
from the model documents and FPT-suppressed factors enter $c$ — though
it could be fixed by restoring the original source; declaring $c=1$ is
price-free but is a declaration, not a derivation, and any input-reduction
claim from comparing $\Theta_i^*$ with the survival domain is conditional
on fixing $c$ from the source. Within the present model's definitions,
$B^L$ and $B^c$ are non-chiral two-forms: self-duality is incompatible
with $\Delta$, changes the gravitational anomaly balance, and contradicts
the pseudoscalar count and coupling matrix under the standard assignment.
The tensor heat-kernel contribution $B_{\mathrm m}=+72\times2=+144$ and
the definability of $\eta_{B_i}$ are therefore legitimate, and the
$\eta$-inclusive FRG truncation can now be attempted, with the GS vertex
ansatz stated and the $c$ convention declared. The source verification
common to C13/C17/C18 is a single remaining item best handled at once.

The accounting of §14.1 is unchanged except that C17 narrows a possible
structural input to the conditional range $0$ to $+1$ rather than
eliminating it. The distance assessment of §14.4 stands: condition 4
advances slightly, conditions 1–3 are unchanged, and no core debt has a
completed construction.

### 14.7 Addendum: source normalisation check (C19) and audit D66

The original source hep-ph/0108039v2 was retrieved and eqs. (1), (4)–(8)
and (14) read directly, with all conversions carried out in full; the
audit independently retrieved the source, checked the transcription of
eq. (4) in full, and re-ran the formal conversions in rational
arithmetic. The outcome is not a removal of conditions but a precise
statement that the scheme identification is unfinished.

Only the $B^c$ sector is strictly proportional to the present $X_4$.
The $B^L$ polynomial is not proportional to $Y_4$: the ratio is
channel-dependent, so no single $\kappa_L$ exists and the defect
coefficient $3/4$ of §14.2 receives no support from the source, while
the derivation internal to the present scheme is unchanged. Absolute
coefficients from this conversion must not be quoted as they stand: the
audit found a uniform dropped factor of $1/\pi$ in the $B$ sector
(e.g. $P_c=-\frac{2}{3\pi}g_s^2R^2X_4$, channel ratios
$-8/(9\pi)$, $-64/(3\pi)$, $-16/(27\pi)$ in units of $g^2R^2$);
absorbing $1/\pi$ into a redefinition of $b$ would require stating the
rescaling of the period $m$. The channel dependence itself is unchanged
and the conclusion is strengthened. In the $\sigma$ sector $\pi^3$
cancels and the coefficients and ratios of §14.6 are confirmed; the
source has $h=\phi e^{i\sigma}$ with $\delta\sigma=\frac12 g'R\alpha$
and the $\sigma$ term added independently, but contains no
$\Phi/\theta$ term, so it supports neither side of the conditional
price $0$ to $+1$, which stands. For the convention constant,
$c_c=9\pi^2/(4g_s^4)$ with the $\pi^2$ convention stated — one step
weaker than "restored" — and $c_L$ is channel-dependent
($81\pi^2/(64g^4)$, $729\pi^2/(256g^4)$, $9\pi^2/(4096g^4)$ by
channel, correcting an internal inconsistency in C19) and cannot be
numericalised without specifying the coupling evaluation scale. The
gravitational coefficient of eq. (8) is not explicit in the source.

Basis mixing alone provably cannot close the identification: $Y_4$ is
not in the span of $P_L$ and $X_4$, and local counterterms are not a
freedom because they break the cancellation. The identification must
include the $\sigma$ sector and a redistribution of transformation
laws, and identity with the source model must not be claimed until it
closes. The next-cycle procedure is fixed: fix the correspondence of
transformation laws, channel-check all variations including $\sigma$,
check reference [4] for eq. (8), and numericalise only after specifying
the coupling scale.

Accounting and the distance assessment are unchanged. This closes the
autonomous cycle reported in §14: the accounting is precise, the B2
defect and period arithmetic are determined within the present scheme,
several candidate classes are eliminated, and no core debt — $\Delta$
origin, B2 formulation, UV completion, radion stabilisation, or forcing
three generations — has a completed construction.

## References

Premises cited above; the computations, enumerations, formalization, and model
constructions are ours and are reproduced by the scripts in `code/` and `lean/`. Every
entry below was verified against the arXiv record (identifier, authors, title) on
2026-12-14. Journal publication data were not independently verified and are therefore
not listed; the arXiv identifier is the citable handle. One correction to earlier
versions of this report: hep-ph/0501071 is by Chankowski, Kowalska, Lavignac, and
Pokorski, not by Ibáñez and Ross as previously listed. No entry below failed
verification; works cited in the source reports without an arXiv identifier (textbook
material, experimental bound compilations other than CAST) are not listed here and are
not load-bearing for any claim.

**Generation number, ensembles, and vacuum selection**

  - A. P. Braun, T. Watari, "Distribution of the Number of Generations in Flux
  Compactifications", arXiv:1408.6156.
  - A. P. Braun, T. Watari, "The Vertical, the Horizontal and the Rest: anatomy of the
  middle cohomology of Calabi-Yau fourfolds and F-theory applications",
  arXiv:1408.6167.
  - M. Gabella, Y.-H. He, A. Lukas, "An Abundance of Heterotic Vacua",
  arXiv:0808.2142.
  - I. García-Etxebarria, M. Montero, "Dai-Freed anomalies in particle physics",
  arXiv:1808.00009.
  - J. Wang, "Family Puzzle, Framing Topology, $c_-=24$ and 3(E8)$_1$ Conformal Field
  Theories: 48/16 = 45/15 = 24/8 = 3", arXiv:2312.14928.
  - S. Ashok, M. R. Douglas, "Counting Flux Vacua", hep-th/0307049.
  - F. Denef, M. R. Douglas, "Distributions of flux vacua", hep-th/0404116.
  - R. Bousso, J. Polchinski, "Quantization of Four-form Fluxes and Dynamical
  Neutralization of the Cosmological Constant", hep-th/0004134.
  - M. C. N. Cheng, G. W. Moore, N. M. Paquette, "Flux vacua: A voluminous recount",
  arXiv:1909.04666.
  - E. I. Buchbinder, L. Lin, B. A. Ovrut, "Non-vanishing Heterotic Superpotentials on
  Elliptic Fibrations", arXiv:1806.04669.
  - B. Andreas, D. Hernandez Ruiperez, "U(n) Vector Bundles on Calabi-Yau Threefolds
  for String Theory Compactifications", arXiv:hep-th/0410170.
  - K.-J. Takahashi, "Three-Family Models from a Heterotic Orbifold on the $E_6$ Root
  Lattice", arXiv:0707.3355.
  - A. E. Faraggi, "On the origin of three generation free fermionic superstring
  models", hep-th/9511093; "The $Z_2\times Z_2$ orbifold compactification -- the
  origin of realistic free fermionic models", hep-ph/9501288.
  - R. Donagi, A. E. Faraggi, "On the Number of Chiral Generations in $Z_2 \times
  Z_2$ Orbifolds", hep-th/0403272.
  - K.-S. Choi, J. E. Kim, "Three family $Z_3$ orbifold trinification, MSSM and
  doublet-triplet splitting problem", hep-ph/0305002.
  - M. Ibe, A. Kusenko, T. T. Yanagida, "Why three generations?", arXiv:1602.03003.
  - B. A. Dobrescu, E. Poppitz, "Number of Fermion Generations Derived from Anomaly
  Cancellation", hep-ph/0102010.
  - H. J. He, N. Polonsky, S. Su, "Extra Families, Higgs Spectrum and Oblique
  Corrections", hep-ph/0102144.
  - A. Vilenkin, "On cosmic natural selection", hep-th/0610051.
  - R. Bousso, "Complementarity in the Multiverse", arXiv:0901.4806; R. Bousso,
  B. Freivogel, I.-S. Yang, "Properties of the scale factor measure",
  arXiv:0808.3770.
  - J. B. Hartle, S. W. Hawking, T. Hertog, "The No-Boundary Measure of the Universe",
  arXiv:0711.4630.
  - B. Greene, D. Kagan, A. Masoumi, D. Mehta, E. J. Weinberg, X. Xiao, "Tumbling
  through a landscape: Evidence of instabilities in high-dimensional moduli spaces",
  arXiv:1303.4428.

**Symmetries, anomalies, and quantum gravity constraints**

  - D. Harlow, H. Ooguri, "Constraints on symmetry from holography",
  arXiv:1810.05337; "Symmetries in quantum field theory and quantum gravity",
  arXiv:1810.05338.
  - T. Banks, N. Seiberg, "Symmetries and Strings in Field Theory and Gravity",
  arXiv:1011.5120.
  - J. McNamara, C. Vafa, "Cobordism Classes and the Swampland", arXiv:1909.10355.
  - D. Harlow, E. Shaghoulian, "Global symmetry, Euclidean gravity, and the black hole
  information problem", arXiv:2010.10539.
  - H.-S. Lee, "Minimal gauge origin of baryon triality and flavorful signatures at
  the LHC", arXiv:1007.1040.
  - M. Berasaluce-González, L. E. Ibáñez, P. Soler, A. M. Uranga, "Discrete gauge
  symmetries in D-brane models", arXiv:1106.4169.
  - Y. Lee, Y. Tachikawa, "Some comments on 6d global gauge anomalies",
  arXiv:2012.11622.
  - J. Davighi, N. Lohitsiri, "Omega vs. pi, and 6d anomaly cancellation",
  arXiv:2012.11693.
  - G. Dvali, M. Redi, "Black Hole Bound on the Number of Species and Quantum Gravity
  at LHC", arXiv:0710.4344.
  - N. Cribiori, D. Lust, C. Montella, "Species Entropy and Thermodynamics",
  arXiv:2305.10489.
  - Z. K. Baykara, H.-C. Tarazi, C. Vafa, "New Non-Supersymmetric Tachyon-Free
  Strings", arXiv:2406.00185.
  - Z. Wan, J. Wang, S.-T. Yau, "Fermion Families and Pontryagin Class: Topological
  Field Theory via Colour Symmetry Extension", arXiv:2605.26202.

**Flavour, hierarchy mechanisms, and charge assignments**

  - L. E. Ibáñez, G. G. Ross, "Fermion masses and mixing angles from gauge
  symmetries", hep-ph/9403338.
  - P. H. Chankowski, K. Kowalska, S. Lavignac, S. Pokorski, "Update on Fermion Mass
  Models with an Anomalous Horizontal $U(1)$ Symmetry", hep-ph/0501071.
  - E. Dudas, S. Pokorski, C. A. Savoy, "Yukawa matrices from a spontaneously broken
  abelian symmetry", hep-ph/9504292.
  - P. Binetruy, P. Ramond, "Yukawa Textures and Anomalies", hep-ph/9412385.
  - P. Ramond, "Consequences of an Abelian Family Symmetry", hep-ph/9506319;
  F.-S. Ling, P. Ramond, "Family Hierarchy from Symmetry Breaking", hep-ph/0302264.
  - M. S. Berger, K. Siyeon, "Discrete Flavor Symmetries and Mass Matrix Textures",
  hep-ph/0005249.
  - V. Barger, M. S. Berger, P. Ohmann, "General Issues in the Evolution of Fermion
  Masses and Mixings", hep-ph/9305236.
  - H. Dreiner, C. Luhn, T. Opferkuch, "Froggatt-Nielsen models with a residual
  $Z_4^R$ symmetry", arXiv:1308.0332.
  - K. M. Patel, "Clockwork Mechanism for Flavour Hierarchies", arXiv:1711.05393.
  - R. Alonso, A. Carmona, B. M. Dillon, J. F. Kamenik, J. Martin Camalich, J. Zupan,
  "A clockwork solution to the flavor puzzle", arXiv:1807.09792.
  - K. S. Babu, S. Saad, "Flavor Hierarchies from Clockwork in SO(10) GUT",
  arXiv:2007.16085; K. S. Babu, A. Khanov, S. Saad, "Anarchy with Hierarchy: A
  Probabilistic Appraisal", arXiv:1612.07787.
  - A. de Gouvea, H. Murayama, "Statistical Test of Anarchy", hep-ph/0301050;
  H. N. Haba, H. Murayama, "Anarchy and Hierarchy", hep-ph/0009174.
  - A. E. Nelson, M. J. Strassler, "Suppressing Flavor Anarchy", hep-ph/0006251.
  - G. von Gersdorff, "Natural Fermion Hierarchies from Random Yukawa Couplings",
  arXiv:1705.05430.
  - E. Nardi, "Naturally large Yukawa hierarchies", arXiv:1105.1770.
  - B. A. Dobrescu, P. J. Fox, "Quark and lepton masses from top loops",
  arXiv:0805.0822.
  - A. E. Cárcamo Hernández, S. Kovalenko, I. Schmidt, "Radiatively generated
  hierarchy of lepton and quark masses", arXiv:1611.09797.
  - G. Mohanta, K. M. Patel, "Radiatively generated fermion mass hierarchy from
  flavour non-universal gauge symmetries", arXiv:2207.10407; "Gauged $SU(3)_F$ and
  loop induced quark and lepton masses", arXiv:2308.05642.
  - M. Bando, T. Kobayashi, T. Noguchi, K. Yoshioka, "Fermion Mass Hierarchies and
  Small Mixing Angles from Extra Dimensions", hep-ph/0008120.
  - N. Arkani-Hamed, M. Schmaltz, "Hierarchies without Symmetries from Extra
  Dimensions", hep-ph/9903417; E. A. Mirabelli, M. Schmaltz, "Yukawa Hierarchies
  from Split Fermions in Extra Dimensions", hep-ph/9912265.
  - F. Pisano, "A Simple Solution for the Flavor Question", hep-ph/9609358.
  - T. Kugo, "Impact and Implication of Bi-Large Neutrino Mixings on GUTs",
  hep-ph/0306035.
  - J. Jones-Perez, "Electric dipole moments from spontaneous CP violation in
  $SU(3)$-flavoured SUSY", arXiv:0902.1905.
  - J. Rathsman, F. Tellander, "Anomaly-free Model Building with Algebraic Geometry",
  arXiv:1902.08529.
  - F. de Anda, S. F. King, "$SU(3) \times SO(10)$ in 6d", arXiv:1807.07078.
  - M. Fabbrichesi, M. Piai, G. Tasinato, "Axion and neutrino physics from anomaly
  cancellation", hep-ph/0108039.
  - CAST Collaboration, V. Anastassopoulos et al., "New CAST Limit on the
  Axion-Photon Interaction", arXiv:1705.02290.

**331 models**

  - A. J. Buras, F. De Fazio, J. Girrbach, M. V. Carlucci, "The Anatomy of Quark
  Flavour Observables in 331 Models in the Flavour Precision Era", arXiv:1211.1237;
  A. J. Buras, F. De Fazio, J. Girrbach, "331 models facing new $b \to s \mu^+\mu^-$
  data", arXiv:1311.6729.
  - C. Kelso, H. N. Long, R. Martinez, F. S. Queiroz, "Connection of $g-2_\mu$,
  electroweak, dark matter, and collider constraints on 331 models",
  arXiv:1408.6203.
  - D. Cogollo, A. Vital de Andrade, F. S. Queiroz, P. R. Teles, "Novel sources of
  Flavor Changed Neutral Currents in the $331_{RHN}$ model", arXiv:1201.1268.
  - P. V. Dong, H. N. Long, D. T. Nhung, "Atomic parity violation in the economical
  3-3-1 model", hep-ph/0604199.
  - M. A. Perez, G. Tavares-Velasco, J. J. Toscano, "Two-body $Z'$ decays in the
  minimal 331 model", hep-ph/0402156.
  - A. Flores-Tlalpa, J. Montano, F. Ramirez-Zavaleta, J. J. Toscano, "Decays
  $Z \to g g \gamma$ and $Z' \to g g \gamma$ in the minimal 331 model",
  arXiv:0908.3728.
  - H. N. Long, N. V. Hop, L. T. Hue, N. T. T. Van, "Constraining heavy neutral gauge
  boson $Z'$ in the 3-3-1 models by weak charge data of Cesium and proton",
  arXiv:1812.08669.
  - A. Nepomuceno, B. Meirose, "Limits on 331 vector bosons from LHC proton collision
  data", arXiv:1911.12783.
  - P. Escalona, J. P. Pinheiro, A. Doff, C. A. de S. Pires, "Meson Mixing Bounds on
  $Z'$ Mass in the Alignment Limit: Establishing the Phenomenological Viability of
  the 331 Model", arXiv:2503.14653; P. Escalona, J. P. Pinheiro, V. Oliveira, A. Doff,
  C. A. de S. Pires, "Three decades of FCNC studies in 3-3-1 model with right-handed
  neutrinos: from $Z'$-dominance to the alignment limit", arXiv:2510.17979.
  - A. Crivellin, P. H. Frampton, A. Hammad, "Predicting Three Generations of
  Fermions: Discovery Prospects of the Bilepton Model", arXiv:2605.15286.

**Higgs vacuum stability and extra generations**

  - A. Wingerter, "Implications of the Stability and Triviality Bounds on the Standard
  Model with Three and Four Chiral Generations", arXiv:1109.5140.
  - P. Q. Hung, C. Xiong, "Renormalization Group Fixed Point with a Fourth
  Generation: Higgs-induced Bound States and Condensates", arXiv:0911.3890;
  "Implication of a Quasi Fixed Point with a Heavy Fourth Generation: The emergence
  of a TeV-scale physical cutoff", arXiv:0911.3892.
  - J. R. Espinosa, "Vacuum Decay in the Standard Model: Analytical Results with
  Running and Gravity", arXiv:2003.06219.
  - T. Cohen, A. Hook, G. Torroba, "An Attractor for Natural Supersymmetry",
  arXiv:1204.1337.
  - P. W. Graham, D. E. Kaplan, S. Rajendran, "Cosmological Relaxation of the
  Electroweak Scale", arXiv:1504.07551.
  - D. Buarque Franzosi, G. Ferretti, "Anomalous dimensions of potential
  top-partners", arXiv:1905.08273.

**Dark Dimension and short-distance gravity (route B)**

  - M. Montero, C. Vafa, I. Valenzuela, "The Dark Dimension and the Swampland",
  arXiv:2205.12293; "Neutrinos, B-L Symmetry and the Dark Dimension",
  arXiv:2512.09052.
  - E. Gonzalo, M. Montero, G. Obied, C. Vafa, "Dark Dimension Gravitons as Dark
  Matter", arXiv:2209.09249.
  - J. A. P. Law-Smith, G. Obied, A. Prabhu, C. Vafa, "Astrophysical Constraints on
  Decaying Dark Gravitons", arXiv:2307.11048.
  - N. Gendler, C. Vafa, "Axions in the Dark Dimension", arXiv:2404.15414.
  - T. Katayama, H. Matsui, Y. Michinobu, F. Okamatsu, Y. Sakamura, T. Terada,
  "Casimir-Induced Quintessence in Dark Dimension", arXiv:2603.19819.
  - N. T. Duy, D. H. Nguyen, D. T. Ha, D. V. Loi, "Two-component dark matter from a
  flavor-dependent $U(1)$ gauge extension", arXiv:2603.24072.
  - L. A. Anchordoqui, I. Antoniadis, "Large extra dimensions from higher-dimensional
  inflation", arXiv:2310.20282.
  - J. G. Lee, E. G. Adelberger, T. S. Cook, S. M. Fleischer, B. R. Heckel, "New Test
  of the Gravitational $1/r^2$ Law at Separations down to 52 $\mu$m",
  arXiv:2002.11761.

**Asymptotic safety (route C)**

  - M. Shaposhnikov, C. Wetterich, "Asymptotic safety of gravity and the Higgs boson
  mass", arXiv:0912.0208.
  - D. Benedetti, P. F. Machado, F. Saueressig, "Asymptotic safety in
  higher-derivative gravity", arXiv:0901.2984.
  - D. Benedetti, "On the number of relevant operators in asymptotically safe
  gravity", arXiv:1301.4422.
  - J. Meibohm, J. M. Pawlowski, M. Reichert, "Asymptotic safety of gravity-matter
  systems", arXiv:1510.07018.
  - J. Daas, W. Oosters, F. Saueressig, J. Wang, "Asymptotically Safe Gravity with
  Fermions", arXiv:2005.12356.
  - A. Eichhorn, M. Schiffer, "Asymptotic safety of gravity with matter",
  arXiv:2212.07456.
  - K. Falls, "Asymptotic safety and the cosmological constant", arXiv:1408.0276.
  - A. Eichhorn, A. Held, "Top mass from asymptotic safety", arXiv:1707.01107; "Mass
  difference for charged quarks from asymptotically safe quantum gravity",
  arXiv:1803.04027; "Dynamically vanishing Dirac neutrino mass from quantum scale
  symmetry", arXiv:2204.09008.
  - A. Eichhorn, Z. Gyftopoulos, A. Held, "Quark and lepton mixing in the
  asymptotically safe Standard Model", arXiv:2507.18304.
  - J. M. Pawlowski, M. Reichert, C. Wetterich, M. Yamada, "Higgs scalar potential in
  asymptotically safe quantum gravity", arXiv:1811.11706.
  - F. Goertz, Á. Pastor-Gutiérrez, J. M. Pawlowski, "Flavor Hierarchies in
  Fundamental Partial Compositeness", arXiv:2310.20364.

Source reports (Japanese) for every section, including preregistrations and the full
list of rejected routes with reasons, are in `reports/`; scripts and result JSONs in
`code/`; the Lean formalization in `lean/`.

*Verification note.* All arXiv identifiers cited in the source reports (109 distinct
identifiers, plus arXiv:1810.05338 from the previous version of this report) were
checked against the arXiv API on 2026-12-14; every identifier resolved to a paper
whose authors and title match the entry above, with the single authorship correction
for hep-ph/0501071 noted in the text. Several 2026-dated identifiers
(arXiv:2603.19819, arXiv:2603.24072, arXiv:2605.15286, arXiv:2605.26202) resolved
successfully, consistent with the current date; their content was not independently
read for this reference check, only their existence, authors, and titles. Journal
publication data (volume, pages, DOI) were not verified for any entry and are omitted
rather than guessed.

Additional references for the 2026-12-24 decisive calculations:
Donà–Eichhorn–Percacci, arXiv:1311.2898 and arXiv:1410.4411;
Meibohm–Pawlowski–Reichert, arXiv:1510.07018;
Baykara–Tarazi–Vafa, arXiv:2406.00185;
Basile–Leone, arXiv:2310.20480; Hamada–Loges, arXiv:2311.00868;
Groot Nibbelink, arXiv:1502.03604. Source reports and scripts:
`CRITICAL_SURFACE_TRAJECTORY.md`, `FIXED_POINT_MATTER_CONTENT.md`,
`MH_THRESHOLD_AND_AXION_COUPLING.md`, `Z4_ANOMALY_CHECK.md`,
`UV_COMPLETION_MATCHING.md` in the repository reports.

### Part II citation keys

- [DP01] Dobrescu–Poppitz, arXiv:hep-ph/0102010.
- [FPT01] Fabbrichesi–Piai–Tasinato, arXiv:hep-ph/0108039.
- [LT20] Lee–Tachikawa, arXiv:2012.11622.
- [DL20] Davighi–Lohitsiri, arXiv:2012.11693.
- [CAST17] CAST Collaboration, arXiv:1705.02290.
- [MVV22] Montero–Vafa–Valenzuela, arXiv:2205.12293.
- [GMOV22] Gonzalo–Montero–Obied–Vafa, arXiv:2209.09249.
- [LS23] Law-Smith et al., arXiv:2307.11048.
- [GV24] Gendler–Vafa, arXiv:2404.15414.
- [MVV25] Montero–Vafa–Valenzuela, arXiv:2512.09052.
- [Lee20] Lee et al. (Eöt-Wash), arXiv:2002.11761.
- [AA23] Anchordoqui–Antoniadis, arXiv:2310.20282.
- [Cas26] "Casimir-Induced Quintessence in Dark Dimension", arXiv:2603.19819 (existence verified; content not read).
- [SW09] Shaposhnikov–Wetterich, arXiv:0912.0208.
- [EH17] Eichhorn–Held, arXiv:1707.01107.
- [EH18] Eichhorn–Held, arXiv:1803.04027.
- [EH22] Eichhorn–Held, arXiv:2204.09008.
- [EGH25] Eichhorn–Gyftopoulos–Held, arXiv:2507.18304.
- [Zhou14] Zhou, arXiv:1409.8600 ($\mu$–$\tau$ reflection).
- [KH24] Kume–Hindmarsh, arXiv:2404.02705 (cosmic-string PTA bound and loop-model dependence).
- [KZ24] KamLAND-Zen, arXiv:2406.11438 ($T_{1/2}^{0\nu}>3.8\times10^{26}$ yr).
- [CAST24] CAST extended run, arXiv:2406.16840 ($g_{a\gamma}<5.8\times10^{-11}$ GeV$^{-1}$).
- [IAXO12] IAXO, arXiv:1201.3849 (target sensitivity a few $\times10^{-12}$ GeV$^{-1}$).
- [NuFIT6] NuFIT-6.0, arXiv:2410.05380 (September 2024 global fit).
- The DESI+CMB $\sum m_\nu$ limit in §10.2 is as reported in search
  summaries (2026-12-24); the original was not read, no arXiv
  identifier is claimed for it, and the value remains unverified.
  [KZ24], [CAST24], [IAXO12], [NuFIT6] are cited from the D32
  falsification audit's search-backed values; their existence, authors,
  and titles were confirmed against the arXiv API in the D36 check
  (2026-12-24), but agreement of the numerical values quoted in the
  text with those papers was confirmed only at abstract level, without
  a close reading of the papers.
- The arXiv identifiers behind §§9.3 and 12.3 (screening mechanisms,
  modular flavour, stellar/CAST/misalignment bounds) appear in the
  D-series source reports rather than in the text above. In the D36
  check (2026-12-24), all 53 distinct arXiv identifiers appearing in
  the D-series source reports and this reference list (25 listed here,
  28 in the source reports only) were checked against the arXiv API;
  every identifier resolved to a paper whose authors and title match,
  with no unresolved identifiers. This check covers existence, authors,
  and titles only, not agreement of claims or numerical values with the
  papers' contents, except for [EGH25], [Zhou14], and [KH24], which
  were checked against the originals in the D27 verification.
- [MPW15] Meibohm–Pawlowski–Reichert, arXiv:1510.07018.
- [2406.00185], [2005.12356], [1811.11706], [1408.0276] are cited by arXiv identifier in the text.
