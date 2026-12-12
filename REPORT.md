# 0 of 137: Full Anomaly Cancellation Cannot Reproduce $m_b/m_t$, and Other Preregistered Audits of the Three-Generation Problem

*GraviX project report, 2026-12-12. AI-assisted exploratory research; criticism via
GitHub Issues is explicitly invited.*

## 0. What this report is, and what it is not

This report does **not** present a theory of everything, and it does not explain why
there are three fermion generations or why the mass hierarchy has the form it does. Both
problems remain open. Nothing below should be read as a claim to have solved them.

Most of the physics background — divisibility of the generation number, the 331 model,
the absence of global symmetries in quantum gravity, Higgs vacuum destabilization by
heavy extra generations, classifications of Froggatt–Nielsen (FN) charges, flavour-
statistics tests, spectral-cover bundle tables, Green–Schwarz (GS) anomaly conditions —
is established literature. We do not restate those results as our claims. Where they are
needed, they appear below as cited premises in one or two lines each.

What we actually did, and all that this report claims, is a set of computations,
enumerations, and connections carried out under preregistered criteria (§1):

  1. A constant-term inconsistency in eq. (10) of Braun–Watari (arXiv:1408.6156),
  identified by an integrality check (§2).
  2. A complete enumeration showing that SU(5) relations plus full anomaly cancellation
  admit **0 of 137** charge assignments reproducing the observed orders of magnitude,
  with an analytic obstruction $e_b \le 0$ for the $m_b/m_t$ exponent; the GS-ratio-only
  variant admits 34 assignments (14 distinct exponent patterns) and is degenerate (§3).
  3. The number $P(N'=3) = 0.00095$ for equal-weight counting in the heterotic spectral-
  cover ensemble of Gabella–He–Lukas (arXiv:0808.2142) — arithmetic on their tables, not
  a new concept (§4).
  4. A connection between Higgs-vacuum survival selection and hierarchy generation
  mechanisms: in a six-generation Monte Carlo, the mechanism that reproduces the
  observed hierarchy (FN-type) never crosses the survival-selection threshold
  (exceedance fraction 0), while the only mechanism that crosses it (anarchy) cannot
  reproduce the hierarchy (§5).
  5. One candidate mechanism that could rescue that connection — an anomalous FN $U(1)$
  whose GS anomaly budget is generation-number independent — stated as a testable
  candidate with a preregistered enumeration test, not as an established result (§6).
  6. A Lean 4 formalization of the mathematical core of a mixing-ratio no-go for local
  F-theory flavour models, with the caveat that the definition of the Gram determinants
  is our reconstruction and the physical assumptions are outside the formalization (§7).

Section 8 states the remaining debts precisely. Each claim below carries its
falsification condition and the script that reproduces it. If a number here disagrees
with your reproduction, that is exactly the kind of error we want reported.

## 1. Method: preregistered audit

The computations were run as an audit, not as a search for a favourable framing. The
rules, fixed before each computation and recorded in the source reports under
`reports/`, were:

  - **Criteria before numbers.** Pass/fail thresholds, denominators, ensembles, charge
  ranges, and observable vectors were fixed in writing before the corresponding
  computation (`reports/PREREG_*.md` and preregistration drafts embedded in individual
  reports).
  - **No post-hoc repair.** After seeing a result, the family, denominator, threshold,
  or charge range was not changed, and no favourable subset was carved out. Where a
  preregistered stop condition triggered (e.g. non-perturbative Yukawas in §5), the
  affected scenario was excluded from the evidence rather than reinterpreted.
  - **Sensitivity flips are inconclusive.** If a verdict flipped under the preregistered
  sensitivity analysis (e.g. a different $O(1)$-coefficient distribution), the result
  was recorded as "no conclusion", not as the more favourable branch.
  - **Parameter accounting, sign discipline, circularity checks.** Inputs were counted
  against observables; a candidate whose sign or assignment is assumed rather than
  derived was graded as having no predictive power; any step using the observed
  generation number or hierarchy to select the structure that then "explains" it was
  flagged and downgraded.

Challenges to preregistration integrity are as welcome as physics challenges.

## 2. A missing $(25/2)n$ term in Braun–Watari eq. (10)

**Premise (cited).** Braun & Watari (arXiv:1408.6156, companion arXiv:1408.6167)
estimate the distribution of the generation number $N_{\rm gen}$ in F-theory flux vacua
on $B_3 = \mathbb{P}[\mathcal{O}_{\mathbb{P}^2} \oplus \mathcal{O}_{\mathbb{P}^2}(n)]$,
$n = -3, \dots, 3$, finding an approximately Gaussian envelope $\exp(-5c\,N_{\rm
gen}^2)$ for the vacuum index. That result is theirs; we only recomputed its internal
arithmetic.

**Our computation** (`code/stage_a_braun_watari.py`, `code/stage_a_results.json`;
source: `reports/STAGE_A_REPORT.md`). Inputs were only the printed equations and tables,
with cross-checks kept independent: $K$ was recomputed from the Hodge numbers,
$L_*^{\max}$ from $\chi/24 - (G_{\rm fix})^2/2$ in the companion paper's Table 6, and
the constant term of eq. (10) was compared against $\chi/24$ separately. Tables
reproduce exactly. One item does not:

  - Eq. (10) as printed, $L_* = 2163/4 + (125/8)n(n+7) - 5N_{\rm gen}^2/[2(18-n)(3-n)]$,
  has a constant term differing from Table 6's $\chi/24$ by $-25n/2$ (agreeing only at
  $n=0$). The quadratic reproducing Table 6 is $\chi/24 = 2163/4 + (125/8)n^2 +
  (975/8)n$.
  - The two versions are distinguished by integrality: with the $\chi/24$ side, $L_*$ is
  integral at every point of the support ($\lambda \in \tfrac12 + \mathbb{Z}$, $N_{\rm
  gen} = -(18-n)(3-n)\lambda$); with eq. (10) as printed, $L_*$ is half-integral for $n
  \ne 0$. Since $L_*$ is a D3-charge bound and must be integral, we judge that **eq.
  (10) (and eqs. (278)–(279) of the companion) is missing a $(25/2)n$ term**. The
  support itself is the same either way. Whether an author correction or erratum exists
  is unverified; we found none, which is not proof of absence.

Two further arithmetic facts constrain how the envelope may be read:

  - Reachable $|N_{\rm gen}|$ values are $\{63\}, \{50\}, \{38,114\}, \{27,81\},
  \{17,51,85\}, \{8,24,40,56,72\}$ for $n=-3,\dots,2$ ($n=3$ gives only 0). In
  particular $|N_{\rm gen}|=3$ is unreachable in this family, so $P(|N_{\rm gen}|=3)$
  there is 0 by support, neither an explanation nor a refutation of three generations.
  - On the support, the index-weighted distribution is degenerate at the minimum
  reachable $|N_{\rm gen}|$ (next-point weight ratios $\le 10^{-109.7}$), and the
  Gaussian form of eq. (11) errs by 33–173 in log-weight against $f(L) =
  L\ln(\sqrt{2\pi}K/L)$, with an effective suppression coefficient $\approx 3.09\,c_L$
  rather than $5c_L$ and $c_L = 0.020$–$0.156$, not order unity. Misreading the envelope
  as a distribution over all integers would assign $P(|N|=3) = 0.0009$–$0.146$ to vacua
  that do not exist in the family.

**Limits.** Hodge numbers and intersection forms were not independently recomputed; the
weight is a vacuum-index estimate, not a vacuum count.

**Falsification.** Exhibit an erratum or a reading of eq. (10) under which $L_*$ is
integral on the support for $n \ne 0$, or show the Table 6 values are the erroneous
side.

## 3. 0 of 137: SU(5) relations plus full anomaly cancellation cannot reproduce $m_b/m_t$

**Premises (cited).** FN charges with $\epsilon \approx 0.22$ reproduce mass and mixing
orders for suitable assignments, and anomaly cancellation constrains but does not
uniquely fix such assignments — classifications in the literature leave many viable
assignments. GS cancellation of an anomalous $U(1)$ is classical string phenomenology
(arXiv:hep-ph/9403338, arXiv:hep-ph/0501071). None of that is claimed here.

**Our computation** (`code/charge_enumeration.py`,
`code/charge_enumeration_results.json`; source: `reports/CHARGE_ENUMERATION.md`,
preregistration in `reports/CHARGE_ORIGIN.md`). We asked whether imposing SU(5)
relations — which reduce the charges to $x_i$ ($\mathbf{10}_i$), $y_i$ ($\bar{\mathbf
5}_i$), $h_u$, $h_d$: 8 integer unknowns, 9 inputs with $\epsilon$, against 11
observables — plus anomaly cancellation forces the assignment. Fixed in advance: $|q|
\le 5$, monotonicity (generations labelled by mass), top normalization $h_u = -2x_3$,
$\epsilon = 0.22$, observables = 8 mass ratios + 3 CKM angles, "reproduces the orders"
defined as RMS error $< 0.5$ dex in the $\epsilon$-exponents. Strong pass: $\le 3$ such
assignments. Fail: $\ge 21$, or none.

Anomaly coefficients reduce exactly (rational arithmetic from the field table): with $S
= \sum_i (3x_i + y_i)$ and $H = h_u + h_d$, full cancellation of the mixed anomalies is
equivalent to $S = 0$ and $H = 0$; the GS-ratio condition $A_{SU(3)} = A_{SU(2)} =
A_{Y^2}/(5/3)$ is equivalent to $H = 0$ alone. Complete enumeration ($110 \times 286
\times 11 = 346{,}060$ assignments, matching the combinatorial count) gives:

| Variant | Assignments satisfying conditions | Reproducing orders (RMS $<0.5$ dex) | Best RMS |
|---|---|---|---|
| (a) Full cancellation (primary) | 137 | **0** | 2.00 dex |
| (b) GS-ratio only (sensitivity) | 31,460 | **34** | 0.34 dex |
| (b2) GS-ratio + remaining cancellation (reference) | 569 | **0** | 1.57 dex |
| No anomaly condition (control) | 346,060 | 411 | 0.34 dex |

Both preregistered fail conditions trigger: the primary analysis has *none*, the
sensitivity analysis is *degenerate* ($\ge 21$). The 34 in (b) include duplicates under
the exponent-preserving shift $(x_i, y_i, h_u, h_d) \to (x_i{+}t, y_i{-}3t, h_u{-}2t,
h_d{+}2t)$; distinct exponent patterns number 14, and the count moves 9–49 as $\epsilon$
varies over 0.15–0.30, so it is not a stable prediction. Variant (a) gives 0 for all
three $\epsilon$ values.

**Analytic obstruction.** Under full cancellation, $S = 0$, i.e. $\sum y_i = -3\sum
x_i$. The $m_b/m_t$ exponent is $e_b = y_3 + 3x_3$, and monotonicity gives $y_3 \le \sum
y_i / 3 = -\sum x_i$, hence

$$e_b \;\le\; 3x_3 - \sum x_i \;=\; -\big[(x_1-x_3) + (x_2-x_3)\big] \;\le\; 0,$$

while the observed exponent is 2.46 (and $m_\tau/m_t$, forced to the same exponent by
the SU(5) relation, is 3.02). Those two observables alone force RMS $\ge 0.69$ dex. The
argument is independent of right-handed neutrino charges, so allowing them without bound
does not change the conclusion. Full cancellation pushes $b$ and $\tau$ to the heavy
side of the top: it is too strong, and the GS condition alone is too weak. Charge
assignments are not forced by unification plus anomaly cancellation in this form.

**Accounting caveat.** 9 inputs against 11 observables was the attraction; but full
cancellation can require up to 3 right-handed-neutrino charges as extra inputs, and
correcting the systematic down/lepton exponent offsets (e.g. $m_e/m_\tau$ 5.39 vs
$m_d/m_b$ 4.48) needs unification-breaking insertions, also extra inputs, not included
here. Even a pass would not have explained the values themselves.

**Falsification.** Produce one assignment within the stated ranges and conditions with
RMS $< 0.5$ dex under full cancellation, or find an error in the anomaly reduction or
the obstruction.

## 4. $P(N'=3) = 0.00095$ in the heterotic spectral-cover ensemble

**Premise (cited).** Gabella, He & Lukas (arXiv:0808.2142) classified spectral-cover
SU($n$) bundles ($n = 3,4,5$, giving E6, SO(10), SU(5)) over elliptic Calabi–Yau
threefolds on Hirzebruch surfaces $F_r$ and their blow-ups, under stability and anomaly
constraints, and tabulated the resulting generation numbers $N' = |\lambda \cdot \eta
\cdot (\eta - n c_1)|$. The tables are theirs.

**Our computation** (`code/stage_b_enumerate.py`, `code/stage_b_results.json`; source:
`reports/STAGE_B_REPORT.md`, preregistration `reports/PREREG_stageB_v2.md`, fixed before
computing). We re-enumerated the ensemble ($F_r$, $r = 0..12$; blow-ups $\hat F_r$, $r =
0..3$, as sensitivity; del Pezzo bases excluded) with no generation-number constraint in
the denominator, and computed the equal-weight fraction at $N' = 3$. Validation against
the published tables: the blow-up ensemble matches every cell; the Hirzebruch ensemble
matches except 4 cells (24 bundles, 0.17% of the total, in $r \ge 3$ exception
conditions; the primary numerator and denominator match).

Primary result, SU(5) sub-ensemble: 4 of 4,228 bundles have $N' = 3$,

$$P(N'=3) = 0.00095,$$

with modes at $N' = 155$ and 245, median 230, mean 242, $P(N' \le 3) = 0.19\%$, support
of 414 values from 2 to 686. This is *below* the uniform-over-support control (0.0024):
three is not merely unselected, it sits in the tail. Sensitivity: adding blow-ups gives
0.0021, blow-ups only 0.0024, per-$r$ normalized average 0.00051, leave-one-$r$-out
0–0.0011, all $n$ combined 0.0014, highest (SO(10)) 0.018 — all far below the
preregistered fail threshold 0.05. Allowing discrete quotients, bundles reducible to
three generations ($k = N'/3 \mid \chi$, $k \le 10$) number 68 (1.6%).

**Limits, stated plainly.** Equal-weight bundle counting is not a vacuum measure;
moduli-volume, index, or cosmological weightings were not evaluated here and could in
principle overturn the conclusion, though doing so requires a weighting that raises
$P_3$ by a factor $\gtrsim 50$ toward small $N'$. $N' = 0$ bundles are excluded by the
classification's condition (29), so $P(N'=0)$ is undefined. Del Pezzo bases — where
bundle counts are orders of magnitude larger — are out of scope, so the claim covers
Hirzebruch bases and their blow-ups only, not heterotic vacua in general. SU(5) breaking
was not assessed. The preregistration forbade shopping for a different ensemble with
higher $P_3$ after the fact, and we did not.

**Falsification.** Show an enumeration error affecting the SU(5) counts, or exhibit a
derived (not assumed) measure on this ensemble under which $P(N'=3)$ is large — noting
that a measure chosen to favour small $N'$ is the thing to be explained, not an
explanation.

## 5. Survival selection needs a second top Yukawa; the hierarchy mechanism forbids it

**Premises (cited).** (i) Dai–Freed anomalies of baryon triality force the generation
number to be a multiple of three *if* the discrete symmetry is gauged (García-Etxebarria
& Montero, arXiv:1808.00009; Wang, arXiv:2312.14928); the absence of exact global
symmetries in quantum gravity is a strongly supported conjecture (Harlow & Ooguri,
arXiv:1810.05337/1810.05338; McNamara & Vafa, arXiv:1909.10355), but it yields "gauge or
break", and unbroken exact discrete gauge baryon triality is a further assumption.
Perturbativity to the Planck scale then leaves $N_f \in \{3, 6\}$; no theory-only
condition we checked excludes 6 (source: `reports/VERIFY1_exclude_six.md`). (ii) Heavy
extra generations destabilize the Higgs vacuum through the $-y^4$ term in
$\beta_\lambda$ — known since the fourth-generation literature (e.g. arXiv:1109.5140).

**Our computations.** First, the size of the effect at $N_f = 6$
(`code/higgs_lifetime_ratio.py`; source: `reports/HIGGS_LIFETIME_RATIO.md`; scenarios
and verdict criteria preregistered). One-loop RG with threshold decoupling,
$\overline{\rm MS}$ matching at $\mu_0 = m_t$; the $N_f = 3$ control reproduces the
known metastability in lifetime terms ($\log_{10} N_{\rm dec} \approx -804$ at higher-
loop $\lambda_{\min}$). For six generations with a replicated top-like hierarchy,
$\lambda$ crosses zero at $5.8 \times 10^3$ GeV, $\lambda_{\min} = -0.214$, $\log_{10}
N_{\rm dec} \approx +152$: $\tau_6 \ll t_U$, fully perturbative, insensitive to $m_t,
m_H, \alpha_s$ uncertainties (150–154). Degenerate 0.5 TeV extra generations behave
similarly; degenerate 1 and 2 TeV scenarios breach the perturbativity stop condition ($y
= 5.7, 11.5 > \sqrt{4\pi}$) and were excluded from the evidence, not counted. A light
control ($y = 0.01$) shows no effect ($\lambda_{\min} = +0.054$). So survival selection
*would* decide $\{3,6\}$ — conditional on the counterfactual six-generation spectrum
being heavy. Quantifying that condition (`code/ed03_premises_calc.py`; source:
`reports/ED03_PREMISES.md`): it needs a second top-like Yukawa ($y \sim 0.9$) or all
extra fermions at $y \gtrsim 0.39$, i.e. an added $\sum N_c y^4 \gtrsim 1.2$ (total $S_6
= \sum N_c y^4 > 3.50$ against the SM value 2.30). The threshold is sharp: hierarchy
replication scaled by 0.8 fails, by 0.85 works.

Second, whether hierarchy generation mechanisms supply that spectrum
(`code/six_gen_yukawa_mc.py`, seed 20261212, 200,000 samples per mechanism; source:
`reports/SIX_GEN_YUKAWA_MC.md`; extension rules, threshold, and verdict criteria
preregistered). Three mechanisms, extended to six generations and normalized to the
observed top Yukawa 0.936: FN/clockwork-type (charges extended as a single hierarchy),
stochastic hierarchy (products of random matrices), anarchy control (single random
matrix per sector). Exceedance fractions for $S_6 > 3.50$:

| Mechanism | Exceedance $f$ | Verdict | Conditioning acceptance |
|---|---|---|---|
| FN-type | 0.00000 | rejected | 50.8% (and $f=0$ after conditioning) |
| Stochastic hierarchy | 0.0731 | inconclusive (sensitivity flip; $f \le 0.124$ in all distributions) | 0% |
| Anarchy | 0.99985 | supported | 0% |

In the FN-type ensemble, 99.6% of samples have exactly one fermion with $y > 0.39$ — the
top. The only mechanism that crosses the threshold is anarchy, which cannot reproduce
the observed hierarchy (conditioning acceptance 0%, and rejected independently in the
three-generation comparison, `reports/MASS_HIERARCHY_MC.md`, where FN-type was
inconclusive by sensitivity flip, $p = 0.0030$ main analysis, 0.00041–0.035 across
distributions, and stochastic hierarchy was rejected at $p = 5\times10^{-5}$).

**The connection, which is our claim:** survival selection excludes $N_f = 6$ only if
the hierarchy mechanism is anarchy-like. Under the mechanism class that actually
reproduces the hierarchy, the six-generation spectrum stays light in the relevant sense
and survival selection does not act. The observed hierarchy — exactly one $O(1)$ Yukawa
— is itself the obstacle. Grading: the generation-number explanation via divisibility
plus survival selection is a *conditional explanation with strong conditions*, both
premises remaining debt (§8). We do not claim it as a resolution.

**Limits.** The FN charge extension rule (extending to lighter generations) is one
formulation of a single-hierarchy extension; extending to heavier generations collides
with perturbativity or with reproducing the observed hierarchy. Top normalization
conditions on one top-like Yukawa existing. One-loop RG; bounce prefactor uncertainties
are negligible against the exponents involved.

**Falsification.** Exhibit a hierarchy mechanism, compatible with the observed three-
generation spectrum, whose six-generation extension produces $S_6 > 3.50$ in a majority
of samples without post-hoc tuning — §6 is our one candidate — or find an error in the
threshold or the Monte Carlo.

## 6. Candidate rescue tested and rejected: an anomaly-budget FN mechanism

**Premise (cited).** If the FN symmetry is an anomalous $U(1)_X$ cancelled by the GS
mechanism, the mixed anomaly coefficients must be proportional to Kac–Moody levels with
a universal ratio (arXiv:hep-ph/9403338; arXiv:hep-ph/0501071). The condition equations
themselves are established; what follows is our observation about their six-generation
consequence, and it is a candidate, not a result (source:
`reports/TWO_TOP_MECHANISM.md`).

The right-hand side of the GS conditions contains no generation number. If matter
charges are non-negative integers, the charge-sum and sum-of-squares budgets therefore
cannot grow when $N_f$ doubles, which pressures the six-generation assignment toward
duplicated low charges — i.e. duplicated top-like Yukawas. Illustrative arithmetic:
imposing the three-generation standard assignment's sums and sums of squares ($Q$: sum
5, squares 13; $U$: sum 7, squares 29) on six non-negative integer charges leaves the
unique sorted solutions $Q = (0,0,0,0,2,3)$, $U = (0,0,0,0,2,5)$, with several top-like
Yukawas. But the actual GS conditions mix sectors in a few weighted equations rather
than fixing each sector's budget separately, so whether dispersed assignments survive is
unknown until enumeration. Other rescue routes fail on circularity (block replication
assumes block size 3), quantitative shortfall (geometric density: $y_2/y_t \sim 0.06$;
$N_f$-dependent $\epsilon$: $y_2 \approx 0.096$), or post-hoc distribution choice
(random-charge collisions).

**Preregistered test** (fixed in `reports/TWO_TOP_MECHANISM.md` before any enumeration):
fix the GS universality conditions from the literature above, including the treatment of
$U(1)_X^2 U(1)_Y$ and $U(1)_X^3$; field content $N_f$ generations of $Q,U,D,L,E$, two
Higgs doublets, one flavon, no exotic chiral fields; non-negative integer charges $\le
5$ (sensitivity 6); $\epsilon = 0.22$ (sensitivity 0.15, 0.30). Enumerate $N_f = 3$
assignments and require some to reproduce the orders (RMS $< 0.5$ dex, as in §3);
enumerate $N_f = 6$ under identical conditions and compute the fraction with $S_6 >
3.50$. Strong pass: $\ge 90\%$; weak pass: 50–90% with measure dependence stated; fail:
$< 50\%$, or no order-reproducing $N_f = 3$ assignment, or the sum-of-squares/cubic
conditions dissolving into free parameters when the conditions are fixed from the
literature. Sensitivity flips are recorded as inconclusive. Adding exotic fields or
changing conditions after seeing results is prohibited. If the test fails, survival
selection is to be recorded as unrescuable as an explanation of three generations, and
the remaining debt is the selection of the minimal nonzero solution.

Note this does not conflict with §3: that enumeration imposed SU(5) relations; this
candidate imposes GS conditions without SU(5) relations, and asks about forced
duplication at $N_f = 6$, not uniqueness at $N_f = 3$.

**Test executed (2026-12-12): fail.** The conditions were fixed from the literature
(arXiv:hep-ph/9403338; arXiv:hep-ph/0501071, eqs. (5), (9)–(16)) as the four conditions
actually imposed there: $C_2 = C_3$, $(3/5)C_1 = C_2$, $C_{XXY} = 0$, $\mathrm{Tr}(XY) =
0$. The cubic and gravitational conditions do not constrain, because $C'_X$, $C'_g$ and
$k_X$ are free parameters in the literature treatment — itself a partial hit on the
preregistered kill criteria. Imposing the gravitational condition strictly
(sensitivity) leaves zero assignments. Either interpretation kills the candidate. The
root cause: the four conditions are relations among sector sums, and the universal
quantity $C_2$ itself is free, so the absolute charge budget is never fixed and
doubling $N_f$ creates no pressure to lower the mean charge. Numerically
(`code/gs_budget_enumeration.py`, completeness cross-checked by two independent
counts): at $N_f = 3$, 327 of 356,485 assignments reproduce the orders; at $N_f = 6$,
the fraction with $S_6 > 3.50$ is $f = 0.052$ (154,954,582 / 2,970,680,629), far below
the 50% fail threshold, with no sensitivity flip (charge cap 6: 0.032; top
normalization 0.936: 0.038; $O(1)$-coefficient Monte Carlo: 0.093). Accounting: 17
charges plus $\epsilon$, four conditions, effective freedom $\approx 13$ against 11
observables. Per the preregistered fail handling, survival selection is recorded as
unrescuable as an explanation of three generations. Reopening requires an independent
derivation of block size 3, a model deriving a bimodal charge distribution, or a
re-preregistered test including an $\epsilon$–$C_2$ relation.

## 7. Lean formalization of a mixing-ratio no-go core

**Premise (reconstructed, caveated).** In local F-theory flavour models of a certain
form — shared kinetic Gram matrix for the left-handed $\mathbf{10}$ zero modes,
vanishing orders 0,1,2 at the up-type Yukawa point, mixing only from displacement within
one local coordinate, perturbative corrections — the mixing ratio takes the form
$|V_{us}/V_{cb}| = 2 D_2^{3/2} / (D_1^{3/2} D_3^{1/2})$, where $D_k$ are Gram
determinants of the monomials $1, z, z^2$. This definition of $D_k$ is our
reconstruction from summary material, consistent with the claimed Gaussian value $\sqrt
2$ and rotationally symmetric bound 2, but it may differ from the original definition.
The derivation of the ratio formula from the physical assumptions, and the measured
value $\approx 5.5$, are **not** formalized.

**Our formalization** (`lean/NoGoCore.lean`, Lean 4.36.0 + Mathlib, compiles with no
`sorry`, standard axioms only: `propext`, `Classical.choice`, `Quot.sound`). Under
rotational symmetry the Gram matrix diagonalizes with moments $m_k = \int
|z|^{2k}\,d\mu$, giving $D_1 = m_0$, $D_2 = m_0 m_1$, $D_3 = m_0 m_1 m_2$. Proved: the
moment inequality $m_1^2 \le m_0 m_2$ for discrete measures (Cauchy–Schwarz); hence
$D_2^3 \le D_1^3 D_3$; hence $R = 2 D_2^{3/2}/(D_1^{3/2} D_3^{1/2}) \le 2$; Gaussian
moments $(m_0, m_1, m_2) = (1,1,2)$ give $R^2 = 2$; and a counterexample showing the
symmetry assumption is essential — for arbitrary positive $D_1, D_2, D_3$ the bound
fails. Symmetric localization therefore cannot reach the observed $\approx 5.5$; any
localization explanation must explicitly break the symmetry premises, which is a
constraint on model building, not a no-go for localization in general.

**Falsification.** A counterexample to any proved statement (the Lean kernel is the
arbiter), or a demonstration that the original $D_k$ definition differs in a way that
voids the bound — which would reduce this section to a formalization of the wrong
statement, a possibility we flag rather than hide.

## 8. Remaining debts, stated precisely

**Generation number (ED-03): unresolved.** The accurate statement of where things stand:
divisibility plus perturbativity narrow the candidates to $N_f \in \{3, 6\}$,
conditional on (i) baryon triality being an exact discrete gauge symmetry in the UV
completion — an assumption beyond the no-global-symmetries conjecture, since accidental
symmetries generically break and extra matter or topological sectors are escape routes.
Excluding 6 by Higgs-vacuum survival selection additionally requires (ii) a six-
generation spectrum with a second top-like Yukawa, which §5 shows the hierarchy-
reproducing mechanism class does not supply, and the one candidate rescue mechanism
failed its preregistered test (§6). The remaining debt is therefore exactly "selection
of the minimal nonzero
solution" — a minimality principle or monotone preference with an independent
derivation, which we do not have. A dedicated search (`reports/MINIMAL_SOLUTION.md`)
found no such principle: the $\epsilon$–$C_2$ relation merely trades the $C_2$ freedom
for dilaton freedom (preliminary exceedance $f \simeq 0.051$), block size 3 from
$Z_3$ orbifolds relocates vacuum selection, bimodality has no deriving model, new
measure angles fail, and universal minimality has counterexamples
($\theta_{\rm QCD}$, the cosmological constant, gauge-group rank). One preregistered
enumeration including $\epsilon(C_2)$ remains; if it fails, ED-03 is recorded as
having no known resolution route. Statistical selection in the one fully enumerable
ensemble we tested does not select three (§4), and we did not search other ensembles for
a favourable $P_3$.

**Mass hierarchy: unresolved.** Decomposed as MH-1 (orders of magnitude of charged-
fermion masses), MH-2 (sector differences), MH-3 (small quark mixing, $V_{us}/V_{cb}
\approx 5.5$), MH-4 (large lepton mixing), MH-5 (neutrino mass scale and mild
hierarchy), MH-6 (CP phases), MH-7 (the values themselves). No candidate we assessed
predicts values; orders, correlations, and typicality are the ceiling so far. FN-type
mechanisms give orders but their charge assignments are not forced (§3), and their
typicality verdict is distribution-dependent (inconclusive, §5). Stochastic hierarchy
and anarchy, in the formulations tested, are rejected. The neutrino sector (MH-4, MH-5)
was tested separately (`reports/NEUTRINO_SECTOR.md`, type-I seesaw, same three
mechanisms and criteria): FN-type fails (mixing too small, hierarchy too strong; the
seesaw squares the hierarchy), stochastic hierarchy fails on the mass-squared ratio
(median $\approx 1/300$ of observed) despite producing the quark/lepton mixing contrast
in 20.7% of samples, and anarchy passes for the neutrino sector alone — a reconfirmation
of known results that does not explain the contrast (0.05%). Without the seesaw, FN-type
and stochastic hierarchy pass, but the smallness of the absolute mass scale then returns
as an unexplained input. No tested mechanism reproduces the contrast and the mild
hierarchy simultaneously.

**What would change these gradings.** A derived vacuum measure that selects small $N'$
without assuming it; a structure forcing charge assignments with input count below
observables; or a demonstration that any computation above is wrong. Until then, the
honest summary is the title of this report: the specific, checkable claims are negative
or conditional, and the two problems that motivated the project are still open.

## References

Premises cited above; the computations are ours and are reproduced by the scripts in
`code/`.

  - V. Braun, T. Watari, arXiv:1408.6156; companion arXiv:1408.6167.
  - M. Gabella, Y.-H. He, A. Lukas, arXiv:0808.2142.
  - I. García-Etxebarria, M. Montero, arXiv:1808.00009.
  - J. Wang, arXiv:2312.14928.
  - D. Harlow, H. Ooguri, arXiv:1810.05337, arXiv:1810.05338.
  - S. McNamara, C. Vafa, arXiv:1909.10355.
  - L. E. Ibáñez, G. G. Ross, arXiv:hep-ph/9403338; update on anomalous horizontal
  $U(1)$ models, arXiv:hep-ph/0501071.
  - Fourth-generation Higgs vacuum literature, e.g. arXiv:1109.5140; quasi-fixed points,
  arXiv:0911.3890, arXiv:0911.3892.

Source reports (Japanese) for every section, including preregistrations and the full
list of rejected routes with reasons, are in `reports/`; scripts and result JSONs in
`code/`; the Lean formalization in `lean/`.

