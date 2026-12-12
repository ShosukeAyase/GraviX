# GraviX: Preregistered Negative Results and Conditional Explanations
## for the Number of Fermion Generations and the Fermion Mass Hierarchy

*An AI-assisted exploratory research report, published for expert criticism.
December 2026.*

---

## 0. Honest positioning — read this first

This report does **not** present a theory of everything, and it does not solve
the problems it addresses. The number of fermion generations (why three?) and
the origin of the fermion mass hierarchy both remain **unresolved**.

What this report contains is a sequence of mostly **negative results** and
**carefully graded conditional explanations**, obtained under a preregistered
methodology (Section 1). The claims are of the following kinds only:

1. A machine-verified mathematical inequality underlying a no-go statement for
   a class of local flavor models (Section 2) — with explicit caveats about
   what was *not* formalized.
2. Recomputations and enumerations showing that specific statistical-selection
   mechanisms do **not** select three generations in the ensembles where they
   can be computed exactly (Sections 3–4).
3. Assessments of candidate structural mechanisms, most of which are rejected
   or shelved with stated reasons (Sections 5–7, 10).
4. One conditional explanation that survives quantitative testing — Higgs
   vacuum survival selection — together with an audit showing that both of its
   premises remain debts, and a Monte Carlo test that further weakens one of
   them (Sections 8–9).
5. Monte Carlo typicality tests and a complete enumeration showing that
   current statistical and charge-assignment explanations of the mass
   hierarchy either fail or are inconclusive under preregistered criteria
   (Sections 10–11).

We publish this to invite criticism. Section 12 lists, for each claim, the
assumptions it depends on and what would refute it. If you find an error — in
a computation, a literature reading, a preregistration loophole, or the
grading of a conditional explanation — we would rather hear about it than not.
Please use GitHub Issues.

**AI assistance disclosure.** This work was carried out with substantial
assistance from AI systems (literature search, computation, drafting, and
internal review were all AI-assisted, under human direction). Every numerical
claim below is tied to a script and a results file in this repository so that
it can be checked independently of how it was produced. Literature claims
were checked for existence (arXiv identifiers are given), but AI-assisted
literature reading is a known error source; Section 12 flags the readings
whose failure would change conclusions.

**Terminology.** We use "explanation debt" (ED) for an explicitly recorded,
unresolved explanatory obligation. ED-03 is the debt "why is the number of
generations three?" Mass-hierarchy debts are labeled MH-1 … MH-7
(Section 10.1). A result is called a *conditional explanation* when it derives
the target fact from premises that are themselves unproven debts; the
conditions are always stated.

---

## 1. Methodology

The working rules were fixed before the computations reported here and applied
uniformly:

- **Preregistration.** For each quantitative test, the ensemble/model family,
  the primary endpoint, the decision thresholds, the controls, and the stop
  conditions were written down (and, where applicable, hashed) *before* the
  distribution or result was computed. Preregistration documents are in this
  repository (`PREREG_vacuum_distribution_v1.md`, `PREREG_stageB_v2.md`, and
  preregistration drafts embedded in the individual reports).
- **Fixed decision criteria.** Pass/fail thresholds were not moved after
  seeing results. Negative results are reported as negative results, with the
  preregistered "what happens if this fails" action carried out (typically:
  prune the route, do not search for a friendlier variant).
- **Controls.** Tests include explicit controls: e.g. a uniform distribution
  over the reachable support as a null for generation counting (Section 4), a
  light-spectrum control scenario for vacuum survival selection (Section 8),
  and an anarchy control model for mass-hierarchy generation (Sections 10–11).
- **Sensitivity analyses and the "inconclusive" rule.** Each test includes at
  least one sensitivity analysis over a modeling choice that could plausibly
  be made differently (ensemble definition, O(1)-coefficient distribution,
  ε value, …). **If the verdict flips under the sensitivity analysis, the
  result is recorded as "inconclusive / depends on the choice,"** and the
  favorable variant is not selected. This rule fired twice below
  (Sections 10.2 and 9).
- **No post-hoc family or denominator changes.** After a negative result,
  searching for a different ensemble, sub-ensemble, or weighting in which the
  desired answer appears is prohibited. Where a framework had to be replaced
  before a test could run at all (Section 4), the replacement and its reasons
  were recorded in a new preregistration before computing.
- **Parameter accounting.** A mechanism counts as an *explanation* only if its
  inputs (including discrete choices such as charge assignments) are
  substantially fewer than the observables it accounts for, and ideally it
  predicts an observable not used in fixing it. "Permits" is distinguished
  from "forces" throughout.
- **Sign discipline.** A candidate mechanism whose *sign* (which outcome it
  favors) is determined by an assumption, a normalization convention, or an
  ensemble choice rather than by physics is rejected as having no predictive
  power, however large an effect it could produce. This rule eliminated
  several measure candidates (Sections 6–7).
- **Circularity checks.** Each candidate is checked for whether the answer
  (three generations; the observed hierarchy) was smuggled into the premises,
  e.g. via an inclusion criterion, a minimality assumption, or an
  observational input applied to a counterfactual vacuum.

Known limitations of this methodology: preregistration by the same party that
runs the test is weaker than registered reports with external review;
thresholds (e.g. P₃ ≥ 0.05) are conventions, stated so they can be disputed;
and literature assessment (Sections 5, 7, 10.1, 11.1) is judgment, not
computation.

---

## 2. A mixing-ratio no-go for local F-theory flavor models, and its Lean formalization

### 2.1 The claim and its scope

In a class of local F-theory flavor models (local E-point models) one can
argue, under four physical assumptions — (i) the left-handed **10** zero modes
share a single kinetic Gram matrix, (ii) the up-type Yukawa point has
generation zero-orders 0, 1, 2, (iii) mixing arises only from displacement of
the Yukawa point within one local coordinate, (iv) corrections are
perturbative — that the mixing ratio takes the form

$$ \left|\frac{V_{us}}{V_{cb}}\right| = \frac{2\,D_2^{3/2}}{D_1^{3/2}\,D_3^{1/2}}, $$

where D_k are Gram determinants of the monomials 1, z, z². If the zero-mode
distribution is rotationally symmetric, the Gram matrix diagonalizes and, with
moments m_k = ∫|z|^{2k} dμ, one has D₁ = m₀, D₂ = m₀m₁, D₃ = m₀m₁m₂.

The mathematical core is then elementary: the moment inequality
m₁² ≤ m₀m₂ (Cauchy–Schwarz) implies D₂³ ≤ D₁³D₃, hence the ratio
R := 2D₂^{3/2}/(D₁^{3/2}D₃^{1/2}) satisfies **R ≤ 2** for any rotationally
symmetric distribution, and for Gaussian moments (m₀, m₁, m₂) = (1, 1, 2),
**R² = 2**, i.e. R = √2. The measured value is V_us/V_cb ≈ 5.5. So within
this model class, rotationally symmetric (in particular Gaussian) localization
cannot reproduce the observed mixing ratio; an extension to multiple matter
curves was also claimed in the originating work.

### 2.2 What was formalized, and what was not

The mathematical core was formalized in Lean 4.36.0 with Mathlib
(`NoGoCore.lean` in this repository): the moment inequality for discrete
measures, D₂³ ≤ D₁³D₃, R ≤ 2, the Gaussian case R² = 2, and a counterexample
showing that the rotational-symmetry (diagonal Gram) assumption is essential —
for arbitrary positive D₁, D₂, D₃ the bound fails (e.g. D₁ = D₃ = 1, D₂ = 2
gives R = 4√2 > 2). The file compiles with no `sorry` and only the standard
axioms (`propext`, `Classical.choice`, `Quot.sound`).

Explicit caveats, which critics should weigh:

- **The definition of D_k is a reconstruction.** The originating derivation
  was not available to us in full; "Gram determinants of 1, z, z²" is the
  reconstruction consistent with both the Gaussian value √2 and the bound 2.
  If the original D_k differ, the formalization proves the inequality for the
  reconstructed quantities, not necessarily for the original ones.
- **The physics is outside the formalization.** That the four assumptions
  imply the ratio formula, and that the measured ratio is ≈ 5.5, are not
  formalized and not proven here.
- Consequently the correct statement is: *the inequality at the heart of the
  no-go is machine-verified; the no-go as a physics statement inherits all
  the uncertainty of its four assumptions and of the reconstruction.*

The practical consequence used later in this report is narrow: symmetric
localization is excluded as a hierarchy mechanism, while localization that
explicitly breaks the premises (non-rotationally-symmetric configurations,
multiple centers, non-Gaussian profiles) is not touched by this result
(Sections 10–11).

---

## 3. Stage A: Reproduction and calibration of Braun–Watari flux-vacuum counting

### 3.1 Purpose

A widely cited heuristic says that in F-theory flux vacua the number of
generations is distributed roughly as exp(−5c·N_gen²), suggesting statistical
selection of small |N_gen|. Before using any such distribution as evidence,
we reproduced the concrete example of Braun & Watari (arXiv:1408.6156, with
companion arXiv:1408.6167): SU(5) models over
B₃ = ℙ[𝒪_ℙ² ⊕ 𝒪_ℙ²(n)], n = −3…3, where λ ∈ ½ + ℤ,
N_gen = −(18−n)(3−n)λ, and the vacuum-index weight is estimated by
W = exp(f(L_*)), f(L) = L·ln(√(2π)K/L), with
L_* = χ/24 − c_L·N_gen², c_L = 5/[2(18−n)(3−n)]. This stage was preregistered
as calibration only, not as evidence about generation selection. Inputs were
only the printed equations and tables; table values were recomputed from
independent quantities rather than fed back in.

### 3.2 Results

1. **Internal consistency of the tables holds.** K recomputed from
   K = 2 + 2h^{3,1}_* + h^{2,2}_{H*} matches Table 1 for all n = −3…3 (and
   Table 2); L_*^max = χ/24 − (G_fix)²/2 matches for n = −3…2; (G_fix)²/2 at
   λ = ±½ matches the formula 5(18−n)(3−n)/8 throughout. The statistical cost
   of SU(5), ΔK = 19716 − 12953 = 6763, gives exp(−ΔK/6) = exp(−1127)
   = 10^{−489.5}, consistent in order of magnitude with the paper's
   "of order e^{−1000}".
2. **An inconsistency in eq. (10).** The constant term of eq. (10) as printed
   differs from χ/24 in the companion paper's Table 6 by −25n/2 (agreeing
   only at n = 0). The quadratic reproducing Table 6 is
   χ/24 = 2163/4 + (125/8)n² + (975/8)n, i.e. eq. (10)'s constant term is
   missing a (25/2)n term. The deciding check is integrality: with the χ/24
   version, L_* is an integer at every point of the support; with eq. (10) as
   printed it is half-integer for n ≠ 0, although L_* is a D3-charge bound and
   must be integral. We therefore judge eq. (10) (and companion eqs. (278),
   (279)) to be missing the (25/2)n term. The support itself is the same in
   both versions. Whether an erratum exists was not confirmed; we invite
   correction on this point.
3. **Three generations are unreachable, and the distribution degenerates.**
   The reachable |N_gen| values are:

   | n | c_L | reachable \|N_gen\| | weight ratio to next point (log₁₀) |
   |---|---|---|---|
   | −3 | 5/252 ≈ 0.0198 | {63} | — (single point) |
   | −2 | 1/40 = 0.025 | {50} | — (single point) |
   | −1 | 5/152 ≈ 0.0329 | {38, 114} | −682.6 |
   | 0 | 5/108 ≈ 0.0463 | {27, 81} | −409.5 |
   | 1 | 5/68 ≈ 0.0735 | {17, 51, 85} | −241.4 |
   | 2 | 5/32 = 0.156 | {8, 24, 40, 56, 72} | −109.7 |
   | 3 | — | {0} | — |

   |N_gen| = 3 is unreachable for every n; 0 is unreachable except at n = 3.
   Normalized on its support, the distribution puts essentially all weight on
   the minimal reachable |N_gen| (next-point ratios at most 10^{−109.7}).
   The "Gaussian distribution" is an envelope describing astronomically large
   weight ratios between reachable ensembles, not a probability distribution
   over generation numbers. Only n = 2, |N_gen| = 8 falls in the paper's
   claimed range |N_gen| ≲ 10.
4. **The Gaussian approximation, eq. (11), is quantitatively crude.**
   log W from the saddle form f(L_*(N)) exceeds eq. (11)'s K/6 − 5c_L N² by
   33–85 at N = 0, by 37–115 at N = 10, and by 104–173 at the minimal
   reachable |N|. The effective suppression coefficient is c_L·f′(L₀) with
   f′(L₀) ≈ 3.09 (nearly n-independent), so eq. (11)'s 5c_L overestimates the
   suppression by a factor ≈ 1.6. Also c_L itself is 0.020–0.156 in this
   example (5c_L = 0.099–0.78), so "c is of order one" does not hold in the
   paper's own example. Eq. (11) is an order-of-magnitude device, unusable
   for numerical distribution work.
5. **Cost of misreading (control).** If exp(−5c_L N²) is misread as a
   distribution over all integers and normalized, one obtains
   P(|N| = 3) = 0.0009–0.146 depending on n and P(N = 0) = 0.18–0.50 —
   assigning up to ~15% probability to vacua that do not exist in the family.
   On the true support both probabilities are 0 (except P(0) = 1 at n = 3).

### 3.3 Limitations and implication

This is a recomputation of printed equations and tables, not an independent
recomputation of Hodge numbers or intersection forms. The weight is a vacuum
*index* estimate (signed counting), not a count of vacua; the ∫ρ_I ≈ 1
assumption and saddle/continuum errors were not assessed. The missing-term
judgment rests on integrality plus Table 6 consistency.

Implication: this family cannot serve as a sample for testing statistical
selection of three generations (3 is not in the support). If statistical
selection means anything here, the question is not the shape of a distribution
but why the minimal reachable |N_gen| takes the value it does — a question
about quantization and geometry, i.e. structure, not statistics. This
motivated the ensemble replacement in Stage B.


---

## 4. Stage B: Statistical selection test in a completely enumerable heterotic ensemble

### 4.1 Design (preregistered before computing)

The originally planned Stage B (F-theory SU(5) flux vacua) hit two preregistered
stop conditions: no inclusion criterion for the family could be fixed
independently of three-generation reachability, and the required input data
were not available. Rather than abandon the question, the target was replaced
— in a new preregistration (`PREREG_stageB_v2.md`, fixed before computing the
distribution) — by the dual-side ensemble where complete enumeration is
possible: spectral-cover SU(n) bundles (n = 3, 4, 5, giving E₆, SO(10), SU(5))
on elliptic Calabi–Yau threefolds over Hirzebruch surfaces F_r, r = 0…12,
with blow-ups F̂_r (r = 0…3) added in sensitivity analysis. Del Pezzo bases
were excluded and recorded as a limitation. Constraints are those of
Gabella–He–Lukas (arXiv:0808.2142), stability/anomaly constraints 1.)–4.) plus
condition (29); **no generation-number constraint enters the denominator**.
The generation number is N′ = |λ·η·(η − n·c₁)|; the primary endpoint is
P(N′ = 3) in the SU(5) sub-ensemble under equal-weight bundle counting
(sign of λ counted as distinct bundles; no index or moduli-volume weighting).
Decision criteria, inherited from the v1 preregistration: strong pass
P₃ ≥ 0.5 with N′ = 3 the mode and ≥ 10× the uniform-on-support control;
weak pass P₃ ≥ 0.2, mode, ≥ 3× control; fail P₃ < 0.05, or mode in {1, 2},
or indistinguishable from control. Post-hoc changes of family, denominator,
or thresholds, and post-hoc observer selection, were prohibited.

### 4.2 Validation

The enumeration code was validated against the published tables before the
distribution was examined. The blow-up ensemble matches every cell of
Gabella–He–Lukas Table 3 exactly. The Hirzebruch ensemble matches most of
Table 2, with four discrepant cells: (r, n) = (3,3), (3,4), (4,4) have a
combined 24 fewer bundles (attributed to a reading difference in the r ≥ 3
exceptional condition), and at (5,5) the count of bundles with N′ divisible
by 3 satisfying the quotient condition is 12 versus the table's 2. The primary
endpoint's denominator (SU(5) total 4,228) and numerator (N′ = 3 count 4)
agree with the table; discrepancies total 0.17% of all bundles and cannot
affect the verdict. We flag the four cells as a concrete point where an
expert check of our reading of the constraints would be valuable.

### 4.3 Result: fail

| quantity (SU(5), F_r) | value |
|---|---|
| total bundles | 4,228 |
| bundles with N′ = 3 | 4 |
| **P(N′ = 3)** | **0.00095 (0.095%)** |
| mode | N′ = 155 and 245 (≈1.0% each) |
| median / mean | 230 / 242 |
| P(N′ ≤ 3) | 0.19% |
| P(N′ divisible by 3) | 24.0% |
| support | 414 values, range 2–686 |
| control C1 (uniform on support) | 0.0024 |

P(N′ = 3) is *below* the uniform-on-support control: three is not favored; it
sits in the far tail of a distribution centered at O(100). Small generation
numbers are uniformly rare (N′ = 2, 3, 6, 8, 9 have 4 bundles each; 5 has 8;
10 has 16). Even allowing discrete quotients, bundles reducible to three
generations (k = N′/3 dividing χ = −480, k ≤ 10) number only 68 (1.6%).

Sensitivity analyses do not change the verdict: adding blow-ups gives
P₃ = 0.0021 (median 119); blow-ups only 0.0024; per-r normalized average
0.00051; leave-one-r-out 0–0.0011; minimal-|λ| sub-ensemble 0.00096; all n
combined 0.0014; the highest, SO(10), 0.018 — all far below the fail
threshold 0.05.

### 4.4 Limitations

Equal-weight counting is not a vacuum measure. Moduli-volume, index, or
cosmological weightings are unassessed here (Sections 6–7 assess several and
reject them); overturning the result would require a weighting that raises P₃
by a factor ≳ 50 *and* favors 3 specifically. N′ = 0 bundles are excluded by
condition (29), so P(N′ = 0) is undefined in this ensemble and the mode
comparison is among positive generation numbers. Del Pezzo bases — notably
dP₃, where bundle counts are orders of magnitude larger — are outside the
scope; the conclusion applies to Hirzebruch bases and their blow-ups, and we
do not generalize it to all heterotic vacua. SU(5) breaking (hypercharge flux
/ Wilson lines) was not assessed; the statement concerns vacua with unbroken
unification group.

**Verdict.** In the form "equal-weight counting in a completely enumerable
ensemble," statistical selection does not select three generations, and this
route is pruned. Per preregistration, we do not go looking for an ensemble
with higher P₃. The remaining directions are structural forcing mechanisms
(Section 5) and the measure problem itself (Section 6). ED-03 remains open;
this test removes one candidate explanation quantitatively and adds no debt.

---

## 5. Structural forcing mechanisms: assessment

We assessed mechanisms in which "3" is inscribed in the admissibility
conditions rather than selected statistically. **Conclusion: no mechanism
currently forces exactly three generations.** What exists falls into three
types: (1) divisibility (N_f a multiple of 3), (2) an equality N_f = N_c with
the 3 input elsewhere, (3) structures where 3 is distinguished (e.g. three
complex planes) but the multiplicity per sector is set by projection choices.

### 5.1 Divisibility from discrete anomalies (strongest candidate)

García-Etxebarria & Montero (arXiv:1808.00009) showed, in the Dai–Freed
framework, that baryon triality carries a ℤ₉ anomaly canceling only when the
generation number is a multiple of 3. Wang (arXiv:2312.14928) claims
N_f ∈ 3ℤ from 16 Weyl fermions per generation and the framing anomaly
(c₋ = 0 mod 24). This *forces divisibility* — excluding 1, 2, 4, 5 — but does
not distinguish 3, 6, 9, …. Premises: the discrete symmetry must be gauged
(or global symmetries absent in quantum gravity, so anomaly cancellation is
mandatory; the cobordism conjecture, McNamara & Vafa arXiv:1909.10355,
supports but does not prove this); Wang's argument assumes 16 fermions per
generation including right-handed neutrinos and allows cancellation by
topological sectors; extra chiral matter could break divisibility. A chiral
fourth generation would refute it immediately. This mechanism, if its
premises hold, discharges half the debt (why not 1, 2, 4, 5); "why not 6"
remains (Section 7).

A 2026 preprint (Wan–Wang–Yau, arXiv:2605.26202, unrefereed) claims uniqueness
of N = N_c = N_f = 3 as the minimal nonzero solution when the discrete (B+L)
anomaly is canceled by a TQFT sector without right-handed neutrinos. The
uniqueness holds only under a minimality condition and an identification of
the extension order with the color center; non-minimal solutions (N_f = 6)
are not excluded, the absence of right-handed neutrinos is assumed, and
cancellation by particles (adding ν_R) is always available. We treat this as
a refinement of the divisibility mechanism, not an independent candidate:
its minimality assumption relocates the vacuum-selection problem into the
word "minimal."

### 5.2 The 331 model (N_f = N_c)

In 331 models SU(3)_C × SU(3)_L × U(1)_X (Pisano, arXiv:hep-ph/9609358),
anomalies cancel only across generations, requiring N_f = N_c, with the third
generation in a different representation. The equality is forced, but the "3"
is input when the weak group is extended to SU(3)_L; the origin question
moves to "why SU(3)_L." Its strength is experimental testability (bileptons,
exotic quarks, generation-nonuniversal Z′). Survival analysis (Section 5.4)
shelves it.

### 5.3 Rejected or subordinate candidates

- **Family-dependent U(1)_X anomalies** (e.g. arXiv:2603.24072): same
  divisibility, stronger ansatz dependence; subordinate to 5.1.
- **Six-dimensional global anomalies** (Dobrescu & Poppitz,
  arXiv:hep-ph/0102010): divisibility under heavy premises (two universal
  extra dimensions, chirality assignment); KK-mode absence already pressures
  the premise.
- **Three twisted sectors** (Z₂×Z₂ orbifolds; Faraggi, arXiv:hep-ph/9501288,
  hep-th/9511093): distinguishes 3 via 6 = 2×3 compact dimensions, but
  per-sector multiplicities are 16 or 8 before projection and reducing to 1
  is a choice of boundary conditions; Donagi & Faraggi
  (arXiv:hep-th/0403272) showed three-generation vacua are not obtained by
  symmetric-shift quotients. Partial answer to "why is 3 special," not a
  forcing mechanism; the exact number returns to vacuum selection.
- **Euler number χ = ±6** (standard embedding N_gen = |χ|/2): an existence
  example, not a mechanism. Why that vacuum is the vacuum-selection problem
  itself. Zero contribution to ED-03.
- **Family symmetries (SU(3)_F, A₄, …), triality, dimensional numerology:**
  the 3 is input in choosing a group with a 3-dimensional representation.
  Modular flavor symmetry was rejected in earlier work. Rejected.
- **Boundary conditions:** a physical CKM phase requires N_f ≥ 3
  (Kobayashi–Maskawa); QCD asymptotic freedom gives N_f ≤ 8. Alone these give
  a range; combined with divisibility they frame the {3, 6} question
  (Section 7). The CP phase's existence is an observed fact; its necessity
  for baryogenesis is unproven, so observer-selection circularity must be
  watched.

### 5.4 331-model survival

Variants are classified by β in Q = T₃ + βT₈ + X; the Landau pole at
sin²θ_W = 1/(1+β²) decides whether an upper bound on M_Z′ exists.

- **Minimal variant (β = √3): effectively closed.** Perturbativity gives
  M_Z′ ≤ 3.1 TeV (pole scale ≈ 4 TeV). Against this: a combined
  electroweak/collider/g−2 bound M_Z′ > 2.4 TeV (Kelso et al.,
  arXiv:1408.6203); Cs and proton weak-charge plus top-Yukawa perturbativity
  giving M_Z′ ≳ 4 TeV, with Long et al. (arXiv:1812.08669) concluding
  β = ±√3 excluded; and an LHC bilepton bound m_Y > 1.3 TeV (Calabrese et
  al., Phys. Rev. D 109, 055030 (2024)), which with m_Y ≤ M_Z′/2 implies
  M_Z′ > 2.6 TeV. Even discounting the 4 TeV bound, the remaining window is
  ≲ 0.5 TeV wide and covered by HL-LHC bilepton reach (m_Y ≲ 2 TeV,
  arXiv:2605.15286, unrefereed).
- **Right-handed-neutrino and economical variants (β = −1/√3), β = +1/√3,
  β = 0: survival region open.** The pole sits at sin²θ_W = 3/4 or 1, so
  there is no perturbativity upper bound. Flavor lower bounds are strongly
  mixing-matrix-configuration dependent (M_Z′ ≳ 0.47 TeV to 165 TeV,
  arXiv:2503.14653); weak-charge bounds allow these β with
  M_Z′ ≳ 1.27 TeV at minimum (arXiv:1812.08669). But because the scale can
  always be raised, these variants cannot be decisively killed
  experimentally, and the original predictivity ("new physics at the TeV
  scale") is lost.

Verdict: not rejected as a class, but **shelved, with low tracking value**.
The N_f = N_c equality survives in the open variants; the relocation of the
3-input does not improve. A future Z′ or bilepton-like discovery would
trigger re-evaluation; as a main route to ED-03 it is not pursued.

---

## 6. The measure problem

Stage B's equal-weight counting is not a measure. Could a correct measure
raise P₃ by the required factor ≳ 50 and favor 3? We assessed candidates,
including a sensitivity analysis applying weight families to the Stage B
enumeration (SU(5), 4,228 bundles).

**Conclusion: the measure problem is unresolved, and no current candidate can
claim that changing the measure selects three generations.** Candidates that
can supply large weight ratios (cosmological volume weighting exp(3N_e),
quantum-cosmological wave functions, vacuum transition rates exp(−B)) have
no computed coupling to the generation number in any model; "a large ratio
could exist" has no logical connection to "3 is favored." Even the scale
factor measure (arXiv:0808.3770) is known to mispredict the cosmological
constant, illustrating that the measure is not settled. Computable candidates
are largely rejected by the sensitivity analysis:

| weight family | requirement for P₃ ≥ 0.05 | max P₃ | verdict |
|---|---|---|---|
| exp(β·a_f), (a_f+1)^q (anomaly residual / fivebrane number) | none exists | 0.00096 | rejected (a_f mean 132.0 at N′=3 vs 131.0 overall) |
| exp(−δ\|λ\|) (flux suppression) | none exists | 0.00096 | rejected (λ at minimum ½ for almost all bundles) |
| exp(α·dim\|η\|) (moduli-dimension proxy) | per-dimension factor e^α ≤ 0.94 | 0.071 | natural sign α > 0 lowers P₃ (4.5×10⁻⁷ at α = 0.01); see Section 6.1 |
| N^{−p} (small-N preference) | p ≥ 1.15 | 0.16 | selects 2, not 3 |
| exp(−γN) | γ ≥ 0.075 | 0.27 | same; needs N ≥ 3 lower bound as well |
| observer condition N ≥ 3 only | — | P(3\|N≥3) = 0.00095 | ineffective |
| observer condition N ≤ 10 only | — | P(3\|N≤10) = 0.091 | effective only if the upper bound is justified; currently circular |

The structural point: any "small N is favored" weighting, strengthened,
selects the minimal reachable value N′ = 2. Selecting 3 requires a
*composite*: a lower bound (N ≥ 3) **and** a small-N preference. This mirrors
Stage A, where index weighting degenerated onto the minimal reachable |N_gen|.

Candidate-by-candidate:

- **Vacuum index counting** (Denef–Douglas, arXiv:hep-th/0404116;
  Ashok–Douglas, arXiv:hep-th/0307049): signed counting is not a probability
  (negative weights, cancellations). In Stage A it already degenerated onto
  minimal |N| with 3 not in the support; on the heterotic side the index *is*
  the generation number. Rejected as a measure.
- **Observer conditioning** P(N|observer) ∝ P(N)·L(N): the concrete proposal
  of Ibe–Kusenko–Yanagida (arXiv:1602.03003) yields only the lower bound
  N ≥ 3 (right-handed neutrinos for leptogenesis and dark matter), which is
  ineffective on the Stage B distribution (P(3|N≥3) = 0.00095); their claim
  is "3 or more is favored," not "3 is selected." Experimental limits exclude
  a light fourth generation and say nothing about observer likelihood in
  vacua with 100 heavy generations. Shaping L(N) to peak at 3 is circular;
  if L's shape came from a structural mechanism, the credit belongs to
  Section 5, not to conditioning. Rejected alone; meaningful only in the
  composite above.
- **Dynamical selection:** flux transitions via membrane nucleation
  (Bousso–Polchinski, arXiv:hep-th/0004134) lower the cosmological constant,
  but rates for transitions changing bundle topology (hence N) are
  uncomputed, so the gradient in the N direction is unknown. Relaxation
  mechanisms (Graham–Kaplan–Rajendran, arXiv:1504.07551) scan continuous
  parameters; applying them to a discrete generation number requires a
  scanning field plus a barrier that stops at N = 3, whose origin inputs the
  3. Cosmological natural selection faces the counter-argument that raising
  the cosmological constant increases black-hole production (Vilenkin,
  arXiv:hep-th/0610051) and has no computed N coupling. Rejected.
- **Deriving the measure (quantum cosmology):** no-boundary
  (Hartle–Hawking–Hertog, arXiv:0711.4630) and tunneling wave functions give
  opposite-sign weights exp(∓const/Λ); which is correct is unresolved, and
  neither couples to generation number. Not attempted. The only defensible
  statement is negative: the measure is not derived, so statistical-selection
  explanations of the generation number currently lack their premise.

### 6.1 Moduli-volume weighting: rejected

The one computable candidate left open above was bundle-moduli volume
weighting, w = c^{d(V)} with d(V) = h¹(X, End V). We computed the true moduli
dimension for all 4,228 SU(5) bundles using
d(V) = Σ_{i∈{0,2,3,4,5}} [h⁰(B, η − i·c₁) + h¹(B, η − i·c₁)] − 1
(Andreas–Hernández Ruipérez, arXiv:hep-th/0410170 §3.7; arXiv:1806.04669
eq. (2.14)), with line-bundle cohomology on F_r computed exactly
(pushforward decomposition, Serre duality, Riemann–Roch; generic-position
assumption that the spectral cover is smooth and irreducible).

Results: mean d(V) is 226.5 for N′ = 3 bundles versus 1,483.6 overall
(median 1,419, range 215–3,790) — about 2.6× the proxy dim|η| (131.5 vs
576.8). d(V) correlates with N′ at 0.9996 (d ≈ 5.29N′ + 204), so any
dimension-based weighting reduces to the small-N-preference family. The
threshold for P₃ ≥ 0.05 updates from c ≤ 0.94 (proxy) to **c ≤ 0.979**. For
c ≥ 1 (the natural sign, volume growing with dimension) P₃ falls below the
equal-weight value, collapsing to ~10⁻¹⁵ at c = 1.01. Even optimizing c, the
maximum achievable P₃ is 0.083 (at c ≈ 0.92), below the weak-pass criterion
0.2, and the mode is then N′ = 15, not 3.

Rejection rests on two independent grounds, either sufficient:
(1) **c is not determined by theory.** The form c^{d} has no derivation; the
actual weight would be Vol(ℳ_V) for disjoint moduli spaces of different
bundles, and placing a common measure on their disjoint union is the measure
problem itself. Volume depends on metric normalization to the d-th power
(Cheng–Moore–Paquette, arXiv:1909.04666, emphasize correct normalization and
find geometric factors as small as 10⁻⁸ in flux counting); heterotic bundle
moduli metrics exist but their normalization depends on the string scale, CY
volume, and other moduli stabilization values, which differ per bundle, so no
universal constant c exists. The sign intuition also runs both ways
(radius > 1 vs < 1 in Planck units is uncomputed). Choosing a favorable sign
is exactly what our sign discipline prohibits. (2) **Even optimally chosen,
c does not select 3** (max P₃ = 0.083, mode 15), so it does not survive even
as a component of the composite; as a small-N preference it is a degraded
version of exp(−γN).


---

## 7. Can six be excluded? Candidates {3, 6}

Grant divisibility (Section 5.1). Can N_f = 6 (and 9, 12, …) be excluded by
independent conditions, without appealing to observation? We ran a systematic
check with preregistered grading: *strong exclusion* = theory-only conditions
exclude 6 and allow 3; *weak exclusion* = exclusion only under additional
assumptions; *no exclusion* = 6 survives every independent condition. Setup:
Standard Model extended to N_f generations, one Higgs doublet; one-loop gauge
coefficients b₁ = (4/3)N_f + 1/10, b₂ = −22/3 + (4/3)N_f + 1/6,
b₃ = −11 + (4/3)N_f (GUT-normalized U(1)); initial values from observed
couplings at M_Z (α₁⁻¹ = 59.02, α₂⁻¹ = 29.58, α₃⁻¹ = 8.47). Using observed
initial couplings is a conditional starting point, flagged for circularity;
the coupling values themselves do not input the generation number.

**Verdict: no strong exclusion exists.** But there is partial progress:
perturbativity to the Planck scale excludes 9 and 12, leaving **{3, 6}**.

- **Asymptotic freedom / Landau poles.** QCD asymptotic freedom requires
  N_f ≤ 8. The U(1)_Y Landau pole is at 10^{21.8} GeV for N_f = 6 (above the
  Planck scale; α₁ = 0.122 at the Planck scale, perturbative) and at
  10^{15.3} GeV for N_f = 9 (below). SU(2)_L loses asymptotic freedom at
  N_f = 6 (b₂ = +0.83) but its Landau pole is at 10^{98.8} GeV — harmless.
  Demanding SU(2)_L asymptotic freedom to kill 6 is arbitrary, since U(1)_Y
  is not asymptotically free even at N_f = 3 and no principle imposes
  asymptotic freedom on non-abelian factors only.
- **Gauge coupling unification.** At one loop, b₁ − b₂ = 7.43 and
  b₂ − b₃ = 3.83 are N_f-independent (complete generations contribute equally
  to all b_i), so the quality of (non-supersymmetric) unification is
  identical for 3 and 6; only the unified coupling grows (α_i⁻¹ at
  10¹⁶ GeV: (37.9, 45.9, 44.5) for N_f = 3 vs (17.3, 25.3, 23.9) for
  N_f = 6, neither meeting exactly — the known non-SUSY problem). Proton
  decay speeds up by ~3.5×, but minimal SU(5) is already excluded at
  N_f = 3. Under MSSM-type supersymmetric unification, complete extra
  generations drive all couplings through Landau poles before 10¹⁶ GeV, so 6
  is excluded — a weak exclusion, since supersymmetry is unobserved and the
  assumption outweighs the conclusion.
- **Yukawa perturbativity / unitarity.** y ≲ √(4π) bounds sequential fermion
  masses (m ≲ 600 GeV; partial-wave unitarity ~500 GeV), but light extra
  generations evade everything. No bound on generation number exists without
  a mass-spectrum assumption, and "extra generations must be heavy" is the
  observational exclusion of light ones in disguise.
- **Higgs vacuum stability.** Heavy fermions drag β_λ down via
  −2ΣN_c y⁴. In four-generation models the stability and triviality bounds
  cross, requiring m_H ≈ 400–700 GeV (arXiv:1109.5140); the observed
  125 GeV is incompatible with even one heavy sequential generation, let
  alone three more. But this inputs the observed m_H and a heavy spectrum:
  "light ⇒ excluded by observation, heavy ⇒ excluded by stability" is a
  pincer built from observational facts, not a theoretical explanation of
  why extra generations do not exist.
- **Precision / cosmology (observational, not explanatory).** ΔS ≈ 0.21 per
  degenerate extra generation (arXiv:hep-ph/0102144), ≈ 0.64 for three,
  against S ≈ 0 ± 0.1; light extra neutrinos would give N_eff ≈ 6 against
  2.99 ± 0.17; Z width, direct searches, and gluon-fusion Higgs rates exclude
  light generations. These confirm our vacuum has no extra generations; they
  do not explain why.
- **Other conditions.** Gauge anomalies cancel per generation for any N_f.
  The CKM phase gives the lower bound N_f ≥ 3 only. The species bound
  (Λ ~ M_Pl/√N_species ~ 10¹⁸ GeV at N_f = 6) is far from excluding 6. No
  established quantum-gravity condition caps N_f.

| condition | N_f = 3 | N_f = 6 | N_f = 9, 12 | type |
|---|---|---|---|---|
| QCD asymptotic freedom | allowed | allowed | excluded | theory (perturbativity) |
| perturbative to Planck | allowed | allowed (α₁ = 0.12) | excluded (Landau pole) | theory |
| SU(2)_L asymptotic freedom | allowed | excluded | excluded | theory, but demand arbitrary |
| non-SUSY unification | imperfect | equally imperfect | excluded by perturbativity | does not distinguish 6 |
| MSSM unification | allowed | excluded | excluded | weak (SUSY assumption) |
| Yukawa perturbativity | allowed | mass-dependent | mass-dependent | weak (mass assumption) |
| Higgs stability (m_H = 125) | metastable, allowed | excluded if heavy | same | weak (observed value + mass) |
| S, N_eff, direct searches | allowed | excluded | excluded | observational, not explanation |

So divisibility is established (conditionally) as a mechanism narrowing the
candidates to {3, 6}, and the remaining debt is exactly "selection of the
minimal nonzero solution." Note the correspondence with Section 6: after
narrowing to {3, 6}, *any* monotonically decreasing weighting w₃/w₆ > 1
suffices — a far weaker requirement than the factor ~50 needed in the full
ensemble. The question becomes whether physics supplies such a monotone
preference with a determined sign.

---

## 8. Monotone preference and Higgs vacuum survival selection

### 8.1 Search over monotone preferences

We searched for mechanisms supplying w₃/w₆ > 1 whose sign is fixed by physics
(not by assumption, normalization, or ensemble choice), with an explicit
principle converting the monotone quantity into a weight. **Exactly one
candidate survived: Higgs vacuum survival selection, conditionally.**

- **Higgs vacuum survival (survives, conditional).** Heavy chiral fermions
  contribute negative-definite terms to the Higgs quartic beta function,
  16π²β_λ ⊃ −6Σ_quarks y_q⁴ − 2Σ_leptons y_ℓ⁴ at one loop, regardless of
  Yukawa signs. λ(μ) turns negative at a lower scale, the bounce action
  S ≃ 8π²/(3|λ_min|) shrinks, and the decay rate Γ/V ~ e^{−S} grows
  monotonically with N_f; survival probability w = exp(−ΓVt) decreases
  monotonically. The sign is fixed by perturbative calculation; the magnitude
  is ample (three extra generations with y ~ 1 give
  Δβ_λ ≃ −42/(16π²) ≃ −0.27 per e-fold, driving λ ≃ 0.13 negative within
  one e-fold; y = 0.5 still gives −0.017 per e-fold). The condition: the
  extra generations must be heavy (y not small). For light extra generations
  the effect vanishes, and excluding light generations by observation lowers
  the grade to "conditional explanation by observation + survival selection."
  Three itself is not input.
- **Species-scale margin (rejected).** Λ_sp ≃ M_P/√N_sp (Dvali–Redi,
  arXiv:0710.4344; species entropy arXiv:2305.10489): g_* = 106.75 at
  N_f = 3 vs 185.5 at N_f = 6, so the cutoff is ~24% lower at 6 (ratio 1.32).
  A monotone quantity exists, but it is a constraint margin, not a weight;
  "vacua with higher cutoff are favored" is minimality restated. Revival
  condition: a dynamical mechanism linking cutoff size to vacuum production
  or survival rates.
- **Landscape toppling instability (rejected).** Numerical evidence that
  metastable-vacuum fractions fall exponentially with moduli-space dimension
  (arXiv:1303.4428) points the right way, but concerns bundle moduli
  dimension (Section 6.1: correlation 0.9996 with N′ in the heterotic
  ensemble), not the Standard Model {3, 6} choice, in a toy model whose sign
  generality is unproven. Wrong target.
- **Thermal selection (rejected, wrong sign).** At fixed temperature,
  f = −(π²/90)g_*T⁴ is lower and entropy higher for 6 generations; other
  ensembles can flip the conclusion, so ensemble choice fixes the sign.
- **Casimir / vacuum energy (rejected).** Fermion zero-point energy is
  negative and grows in magnitude with degrees of freedom and m⁴; whether
  that favors 6 or disfavors it depends on the selection criterion chosen.
  Criterion choice fixes the sign (same failure as Section 6.1).
- **Cosmological selection (rejected).** Expansion-rate/BBN effects are
  observational exclusions; baryogenesis dependence on N_f is model-dependent
  with no general sign; cosmological natural selection (Smolin,
  arXiv:gr-qc/9404011) has no computed coupling to N_f (heavy extra
  generations barely affect stellar physics).
- **Minimality principles (rejected).** Action/complexity minimization
  without a derived functional is the debt restated; Occam's razor is
  methodology, not mechanism.
- **Naturalness / fine-tuning (rejected).** Heavy extra generations worsen
  Higgs-mass tuning (∝ Σy_f²Λ²), with conditionally fixed sign, but "less
  tuned vacua are favored" is a prior assumption, not dynamics — a degraded
  version of the survival candidate, which has an actual dynamical quantity.

Kill criterion fixed in advance: if across the observationally allowed
spectrum w₃/w₆ stays near 1 (say < 2) or the sign flips, the candidate is
rejected and the monotone-preference search stops, leaving minimality as the
stated debt.

### 8.2 Lifetime-ratio computation (preregistered scenarios)

Scenarios and criteria were fixed before computing. Model: SM + 3 sequential
generations (extra-neutrino Yukawas zero), one Higgs doublet,
m_H = 125.25 GeV fixed (observational input). One-loop RG for gauge, Yukawa,
and λ couplings with threshold decoupling; MS-bar matched initial values at
μ₀ = m_t (λ = 0.1260, y_t = 0.9369, g₃ = 1.1666, g₂ = 0.6483, g′ = 0.3587).
Bounce action S ≃ 8π²/(3|λ_min|), Γ/V ~ μ_b⁴e^{−S}, expected decays in the
past light cone N_dec ~ (Γ/V)t_U⁴. Stop condition: integration halted and
excluded from conclusions if any y or gauge coupling exceeds √(4π) or
|λ| > 1.

Code validation at N_f = 3: one-loop λ_min = +0.0036 at μ ≃ 3.9×10¹⁴ GeV,
versus higher-loop results λ_min ≃ −0.01 (metastable, zero crossing at
10¹⁰–10¹¹ GeV): a one-loop systematic of ~0.015 in λ_min, too large to fix
the sign but ample for the lifetime (even λ_min = −0.011 gives S ≃ 2393,
log₁₀N_dec ≃ −804, τ₃ ≫ t_U). Input sensitivity (m_t ± 1 GeV,
m_H ± 0.17 GeV, α_s ± 0.001) moves λ_min within −0.004…+0.011 and does not
change the lifetime conclusion. The systematic (~0.015) is an order of
magnitude below the |λ_min| values (≥ 0.21) in the N_f = 6 scenarios.

| scenario | threshold y | λ zero crossing | λ_min | S | log₁₀N_dec |
|---|---|---|---|---|---|
| N_f = 3 (SM) | — | none (1-loop) | +0.0036 | ~2393 (higher-loop) | ≈ −804 |
| A: degenerate M = 0.5 TeV | 2.87 | 518 GeV | −1.29 (cut off) | ~20 | +169 |
| A: degenerate M = 1 TeV | 5.74 | — | — | — | excluded (non-perturbative) |
| A: degenerate M = 2 TeV | 11.5 | — | — | — | excluded (non-perturbative) |
| B: top-like hierarchy replication | 0.936 | 5.8×10³ GeV | −0.214 | 123 | +152 |
| C: light control, y = 0.01 | 0.01 | none | +0.054 | — | no decay |

Scenario B is fully perturbative and most reliable: λ crosses zero at
~6 TeV, λ_min = −0.214, N_dec ~ 10¹⁵², survival probability effectively zero;
input sensitivity gives log₁₀N_dec = 150–154. Scenario A at 0.5 TeV is
marginally perturbative (y²/(4π) ≃ 0.66) but the zero crossing (518 GeV)
precedes the cutoff (539 GeV) and Δβ_λ ≃ −18 per e-fold at threshold makes
the sign and immediacy robust to higher orders, though the quantitative τ₆
is not trustworthy. Scenarios A at 1 and 2 TeV exceed the perturbative limit
√(4π) ≃ 3.54 at threshold (sequential fermions above ~620 GeV are
non-perturbative by construction) and were excluded under the stop condition,
not counted as evidence. The light control C confirms the mechanism switches
off: λ_min = +0.054, *more* stable than the SM (enlarged gauge couplings push
λ up).

**Verdict: strong support, conditional.** In the perturbatively valid heavy
scenarios, τ₆ ≪ t_U ≪ τ₃ and w₃/w₆ ≫ 2 by orders of magnitude; survival
selection supplies more than enough preference to decide {3, 6}. The grading
is "conditional explanation," for two reasons: (1) the spectrum must be heavy,
which is assumed, not derived — observational exclusion of extra generations
in our vacuum does not fix the spectrum in the counterfactual N_f = 6 vacuum;
(2) m_H and the initial couplings are observational inputs (though 3 itself
is not input). The explanation's current form:

> Divisibility (premise unproven) gives N_f ∈ {3, 6}. If the extra
> generations are heavy, the N_f = 6 vacuum decays via Higgs vacuum tunneling
> well within the age of the universe, and survival selection leaves 3. If
> they are light, the mechanism does not operate and the debt remains.

Unresolved: (i) the divisibility premise, (ii) grounds for the spectrum not
being light. Section 9 audits both.

---

## 9. Premise audit and the six-generation Yukawa Monte Carlo

### 9.1 Premise (i): absence of global symmetries — strong conjecture, insufficient alone

The needed chain is: (1) exact global symmetries do not exist in quantum
gravity (gauged or broken); (2) baryon triality is not broken but remains as
an exact discrete gauge symmetry in the UV; (3) no extra chiral matter,
topological sector, or Green–Schwarz mechanism cancels the anomaly instead.

Link (1) is a strongly supported conjecture: Harlow & Ooguri
(arXiv:1810.05337, 1810.05338) prove it in AdS/CFT (bulk global symmetries,
including discrete and higher-form, contradict boundary CFT consistency via
entanglement-wedge reconstruction); black-hole arguments (global charge
cannot be measured by a surface integral; remnants would proliferate) point
the same way heuristically; all known string-theory examples have no global
symmetries or only residual discrete subgroups of gauge symmetries
(Banks & Seiberg, arXiv:1011.5120), with no known counterexample in
four-dimensional holographic quantum gravity (low-dimensional
non-holographic models can allow global symmetries; Harlow & Shaghoulian,
arXiv:2010.10539). The cobordism conjecture (arXiv:1909.10355) extends the
idea but is derived assuming it, so it is not independent evidence.

Link (2) is the weak point. Absence of global symmetries gives "gauge or
break" and does not decide which; for accidental symmetries, breaking by
quantum-gravity effects is arguably the generic expectation. Baryon triality
was introduced to protect proton stability in the MSSM (Ibáñez–Ross); in the
non-supersymmetric SM the renormalizable Lagrangian already conserves baryon
number accidentally, and Planck-suppressed breaking is small enough, so an
exact triality is not needed. Realizations as a discrete gauge symmetry exist
(e.g. D-brane models where R-parity/baryon triality arise as remnants of
continuous U(1) gauge symmetries, arXiv:1106.4169; see also
arXiv:1007.1040), but existence is not necessity, and constructions involve
choices such as family-dependent charges. Escape routes for link (3) are
multiple: extra chiral matter, topological-sector cancellation, embedding in
family-dependent U(1) charges (noted as possible already in
arXiv:1808.00009). **Premise (i) therefore remains a debt:** its substance is
"choose a UV completion in which baryon triality is an exact discrete gauge
symmetry," which relocates vacuum selection rather than resolving it. No
verification means beyond literature audit currently exists for this premise;
it is held as an explicitly stated debt.

### 9.2 Premise (ii): is the six-generation spectrum heavy? — quantified, unsupported

Scanning extra-generation spectra with the same one-loop RG:

| extra spectrum | λ_min | survival selection |
|---|---|---|
| hierarchy replication ×0.5 | +0.045 | ineffective |
| hierarchy replication ×0.8 | −0.033 | ineffective (log₁₀N_dec ≈ −145) |
| hierarchy replication ×0.85 | −0.064 | effective (log₁₀N_dec ≈ +27) |
| hierarchy replication ×1.0 | −0.214 | effective (log₁₀N_dec ≈ +152) |
| uniform y = 0.35 (m ≈ 61 GeV) | +0.021 | ineffective |
| uniform y = 0.40 (m ≈ 70 GeV) | −0.124 | effective |
| extra generations second-generation-like (light) | +0.054 | ineffective (stabilizing) |
| two top-like Yukawas in total | −0.215 | effective |

Survival selection requires a *second* top-like Yukawa (y ~ 0.9) among the
extra generations, or all extra fermions at y ≳ 0.39 (m ≳ 68 GeV);
equivalently an extra contribution ΣN_c y⁴ ≳ 1.2. The threshold is sharp
(replication ×0.8 fails, ×0.85 works).

Against this, the observed hierarchy has exactly one O(1) Yukawa: per
generation, maximal Yukawas run 0.94, 0.0036, 0.000012. Two natural
extrapolations to a six-generation vacuum: a *single-hierarchy extension*
(one hierarchy across six generations, one O(1) Yukawa — FN charges growing
per generation, or geometrically falling eigenvalues in stochastic models),
under which survival selection is ineffective and λ is if anything
stabilized; or *hierarchy replication* (two copies of the three-generation
block, two top-like Yukawas), under which it is effective but for which
there is no reason — doubling the generation number does not imply doubling
the hierarchy structure. Extrapolating mass monotonicity ("generations 4–6
heavier still") is a sign choice while charge-assignment origin is
unexplained (Section 11). Yukawa quasi-fixed-point arguments
(arXiv:0911.3890, 0911.3892, in four-generation contexts) say a heavy
generation's Yukawa stays near O(1); they do not make a light generation
heavy. Circularity check: "extra generations should be heavy" tends to be
the observational exclusion of light ones read backwards; with hierarchy
origin unexplained, there are no grounds to call a light six-generation
spectrum unnatural — the observed shape (one O(1) Yukawa) if anything favors
the single-hierarchy extension. **Premise (ii) is graded unsupported**, in
tension with current understanding of the hierarchy.

### 9.3 Six-generation Yukawa Monte Carlo by generation mechanism

To convert premise (ii) from assumption to consequence-of-mechanism, we
extended the three hierarchy-generation mechanisms of Section 10 to six
generations under preregistered rules. Threshold: total
S₆ = Σ_sectors N_c Σ_i y_i⁴ > 3.50 (SM value ≈ 2.30, top-dominated, plus the
required extra ≈ 1.2). Mechanisms: M1 FN/clockwork type (ε = 0.22; charges
keep the heavy three generations as in the three-generation model and extend
arithmetically to the light side, e.g. Q: (3,2,0) → (6,5,4,3,2,0) — a
single-hierarchy extension); M2 stochastic hierarchy (6×6 matrix products,
same factor structure as Section 10); M3 anarchy control (single random 6×6
matrix per sector). Main analysis: O(1) coefficients log-uniform in [1/3, 3]
with uniform phases, E|z|² = 1/3 normalization, overall normalization fixing
the largest up-type singular value to the observed top Yukawa 0.936
(conditioning on one top-like Yukawa existing); 200,000 samples per
mechanism, seed 20261212. Verdict per mechanism: exceedance fraction
f ≥ 0.5 supports premise (ii), f < 0.1 rejects it; sensitivity flips record
"inconclusive." A secondary conditioned analysis (heavy-three-generation
ratios within 1.0 dex of observed) was reported separately and not used for
the main verdict, since taking the heaviest three biases the remainder light
by construction.

| mechanism | exceedance f | verdict | median S₆ | median 2nd-largest y | conditioning acceptance | f after conditioning |
|---|---|---|---|---|---|---|
| M1 FN type | 0.00000 | rejected | 2.303 | 0.088 | 50.8% | 0 |
| M2 stochastic hierarchy | 0.0731 ± 0.0006 | rejected* | 2.353 | 0.393 | 0% | — |
| M3 anarchy | 0.99985 | supported | 8.271 | 0.936 | 0% | — |

*M2 flipped category under the [1/5, 5] sensitivity distribution (f = 0.124)
and is recorded as inconclusive per preregistration; f ≤ 0.124 under all
distributions, far from the 0.5 support threshold. M1 rejection and M3
support are robust across all O(1) distributions ([1/2,2], [1/5,5], complex
Gaussian). In M1, 99.6% of samples have exactly one fermion with y > 0.39
(the top), and S₆ barely exceeds the SM value. Without top normalization,
M2/M3 exceedance becomes 1.0, but that reflects arbitrary absolute-scale
conventions for matrix products/6×6 matrices; the top-normalized comparison
is the physical one.

**Verdict: preregistered overall verdict "mechanism-dependent"; substantively,
premise (ii) is not supported.** The only mechanism exceeding the threshold
is anarchy, which cannot reproduce the observed hierarchy (conditioning
acceptance 0%; rejected already in the three-generation test, Section 10).
The hierarchy-compatible mechanism (M1, acceptance 50.8%) has exceedance
exactly 0. Survival selection therefore excludes N_f = 6 only if the
hierarchy-generation mechanism is anarchy-like; under FN-like hierarchy
mechanisms it is inoperative. Rescuing it requires exhibiting a mechanism
that produces two top-like Yukawas while preserving the hierarchy. ED-03's
grading stays "conditional explanation (strong conditions)"; condition (ii)
was further weakened by this test.

Limitations: the FN charge-extension rule is one formulation of
single-hierarchy extension; extending to the heavy side would change the
conclusion but then Yukawas become non-perturbative or collide with
reproducing the observed hierarchy — the choice of extension rule is itself
part of the debt. Top normalization conditions on one top-like Yukawa;
models where the absolute scale is mechanism-determined could differ. The
1.0 dex conditioning tolerance is coarse; M2/M3 acceptance 0% reflects
structural inter-sector mismatch, not tolerance width. Neutrino sector
excluded (negligible S₆ contribution).


---

## 10. The mass hierarchy: debt decomposition and Monte Carlo typicality test

### 10.1 Debt decomposition and candidate assessment

The hierarchy is not one number but several structures of different character;
conflating them invites mistaking "right order of magnitude" for "explained."

| ID | debt | observed fact (approx.) | what would discharge it |
|---|---|---|---|
| MH-1 | orders of magnitude of charged-fermion masses | m_t/m_u ~ 7×10⁴, m_b/m_d ~ 9×10², m_τ/m_e ~ 3×10³; inter-generation ratios ~10² | near-log-uniform hierarchy without small inputs |
| MH-2 | inter-sector differences | up sector most hierarchical; down/charged-lepton milder; m_b/m_τ O(1); only m_t has O(1) Yukawa | why hierarchy strength differs by sector; b–τ unification |
| MH-3 | smallness and hierarchy of quark mixing | θ₁₂ ~ 13°, θ₂₃ ~ 2.4°, θ₁₃ ~ 0.2°; V_us/V_cb ≈ 5.5 | linkage of mixing and mass hierarchies |
| MH-4 | largeness of lepton mixing | PMNS angles ~34°, 38–49°, 9° | why leptons differ (seesaw cancellation? anarchy?) |
| MH-5 | neutrino mass smallness, mild hierarchy | Δm²₂₁/Δm²₃₁ ≈ 0.030, sub-eV scale | smallness mechanism + mildness |
| MH-6 | CP phases | CKM δ ~ 65°, O(1); PMNS phase possibly large | phases not small, compatible with mixing hierarchy |
| MH-7 | the values themselves | precision mass ratios and angles | values, not orders, from fewer inputs than observables; no candidate achieves this |

Accounting baseline: ~19 flavor observables (9 charged-fermion masses, 3 CKM
angles + phase, 2 neutrino mass-squared differences, 3 PMNS angles + phase(s)).
An explanation needs inputs — including discrete choices and O(1)-coefficient
freedom — substantially fewer than that, plus a prediction for an unused
observable. Models that can tune O(1) coefficients per observable explain
orders of magnitude, not values.

Candidate assessment (summary; details in the source report):

- **Froggatt–Nielsen flavor symmetry:** ε ~ 0.2 powers give mass and CKM
  orders classically. Orders only; charge assignment and ε's smallness are
  relocated debts. Anomaly/GUT constraints on charges improve accounting
  (e.g. horizontal U(1) with Green–Schwarz, arXiv:hep-ph/9403338).
  Falsifiable via flavor-changing processes and flavons/Z′. No conflict with
  the Section 2 no-go (mixing ratio adjustable via charge differences).
- **Clockwork** (Patel, arXiv:1711.05393; Alonso et al., arXiv:1807.09792;
  SO(10) implementation Babu–Saad, arXiv:2007.16085): exponential suppression
  from gear chains without a small input — one debt lighter than FN (ε's
  origin explained); gear-number assignment remains, same accounting problem
  as charges. Orders only.
- **Localization / split fermions** (Arkani-Hamed–Schmaltz,
  arXiv:hep-ph/9903417; Mirabelli–Schmaltz, arXiv:hep-ph/9912265): orders
  from wavefunction overlaps; positions are continuous inputs comparable in
  number to observables. Must explicitly evade the Section 2 no-go premises
  (non-rotationally-symmetric, multi-center, or non-Gaussian). "Localization
  in general" is not excluded; "symmetric localization" is.
- **Radiative generation** (Dobrescu–Fox, arXiv:0805.0822; Cárcamo Hernández
  et al., arXiv:1611.09797; Mohanta, arXiv:2207.10407): loop factor
  (16π²)⁻¹ ~ 6×10⁻³ matches inter-generation ratios; which generation gets
  mass at which loop order is discrete input; the forbidding symmetry's
  origin remains. Relatively high falsifiability (raising the scale makes
  masses too small).
- **Anarchy + statistics** (Haba–Murayama, arXiv:hep-ph/0009174;
  de Gouvêa–Murayama, arXiv:hep-ph/0301050; Babu–Khanov–Saad,
  arXiv:1612.07787; stochastic hierarchy, von Gersdorff, arXiv:1705.05430):
  fewest inputs; distributions, not values; carries a measure-type debt
  (distribution shape choice can move conclusions; choosing it after seeing
  data is circular). Strength: falsifiable by typicality tests — the subject
  of Section 10.2.
- **Texture zeros** (e.g. Berger–Kim, arXiv:hep-ph/0005249): predict
  correlations, not hierarchy magnitudes; nonzero entries are separate
  inputs; explanatory only if zeros derive from a symmetry (then it reduces
  to FN).
- **RG fixed points** (Barger–Berger–Ohmann, arXiv:hep-ph/9305236; Bando et
  al., arXiv:hep-ph/0008120): explain the top's O(1) Yukawa, near value
  level; light-generation hierarchy needs additional structure. Rejected as a
  standalone candidate; retained as auxiliary.

No candidate reaches MH-7. The realistic target is orders + correlations +
typicality. The most promising combination — statistical framework as base,
FN/clockwork suppression as generator — had never, to our knowledge, been
compared on equal footing: model-by-model choice of favorable O(1)
distributions is not accounting. Hence the preregistered comparison.

### 10.2 Monte Carlo comparison (preregistered)

Three generation mechanisms, identical 12-dimensional observable vector
(log₁₀ mass ratios mu/mt, mc/mt, md/mb, ms/mb, me/mτ, mμ/mτ, mb/mt, mτ/mt;
log₁₀(sinθ₁₂, sinθ₂₃, sinθ₁₃); cosδ; PDG approximate values), identical O(1)
distribution (main: log-uniform magnitude [1/3, 3], uniform phase,
E|z|² = 1/3 normalization; sensitivity: [1/2, 2], [1/5, 5], complex
Gaussian). Neutrino sector excluded from the main analysis (seesaw assumptions
kept separate; MH-4/MH-5 untested). Implementations fixed before computing,
using literature-standard assignments: M1 FN/clockwork type, ε = 0.22, left
charges Q = (3,2,0) (Leurer–Nir–Seiberg standard form), L = (3,2,1), right
charges U = (5,2,0), D = (3,2,2), E = (4,2,1),
Y_f = diag(ε^{q_L}) Ŷ_f diag(ε^{q_R}); M2 stochastic hierarchy (von
Gersdorff settings: Yu = (common 5-factor product)(up-specific 5-factor
product), Yd = common 5-factor product, Ye = independent 7-factor product);
M3 anarchy control (single random matrix per sector). Typicality p-value:
fraction of samples at Mahalanobis distance (sample mean/covariance) ≥ that
of the observed point. Evidence: multivariate-Gaussian density approximation;
evidence ratio versus M3. Criteria: pass p ≥ 0.01 and evidence ratio ≥ 10;
fail p < 0.001 or evidence ratio < 3; sensitivity flip ⇒ inconclusive.
200,000 samples/model main, 100,000 per sensitivity distribution; seed
20261212.

| model | typicality p | evidence ratio vs M3 | verdict | median V_us/V_cb (obs. 5.5) | observed percentile |
|---|---|---|---|---|---|
| M1 FN type | 0.0030 ± 0.0001 | 3.8×10¹⁹² | intermediate → **inconclusive** | 5.04 | 53% |
| M2 stochastic hierarchy | 0.00005 ± 0.00001 | 2.1×10¹⁸² | **fail / rejected** | 0.28 | 91% |
| M3 anarchy | 0 (< 5×10⁻⁶) | 1 | control, rejected | 1.00 | 98% |

Evidence ratios are astronomically large for both models because the anarchy
control essentially cannot produce the observations; the evidence criterion
had no discriminating power in this comparison and the Gaussian tail values
are not trustworthy in absolute terms (the ≥ 10 conclusion is nonetheless
robust across sensitivities). Discrimination was carried by the typicality
p-value.

- **M1 (FN/clockwork type): inconclusive.** Main-analysis p = 0.0030
  (intermediate); sensitivity p-values 0.00041 ([1/2,2], fail), 0.035
  ([1/5,5], pass), 0.0015 (Gaussian, intermediate) flip the verdict, so by
  preregistered rule the result is recorded as "depends on distribution
  choice; no conclusion," and the favorable distribution is not selected.
  Suggestively, M1 medians lie within ~0.5 dex of observation for all
  observables, and V_us/V_cb median 5.04 with observation at the 53rd
  percentile — factorized suppression produces the mixing ratio naturally,
  in contrast to the Section 2 bound ≤ 2 for symmetric localization. But
  suggestive is not passing. Accounting: 15 discrete charge choices + ε
  against 12 observables; even demonstrated typicality would not be a value
  explanation (MH-7). Charge origin and ε smallness remain debts
  (Section 11).
- **M2 (stochastic hierarchy): fail, robustly.** p = 5×10⁻⁵ main, failing
  under every sensitivity distribution. It produces intra-sector hierarchy
  orders (e.g. median mu/mt = 10^{−4.08} vs observed 10^{−4.89}) but median
  inter-sector ratios mb/mt and mτ/mt are O(1) (observed 0.024, 0.010),
  median sinθ₁₂ = 0.035 (observed 0.225), median V_us/V_cb = 0.28
  (observation at 91st percentile). Rejection applies to this formulation
  (common-factor alignment, no inter-sector scale); variants adding overall
  down-sector suppression (e.g. large tanβ, a freedom noted in the original
  paper) are outside the test's scope and not rejected by it.
- **M3 (anarchy): rejected as charged-sector mechanism** (neutrino-sector
  anarchy untested here).

Accounting: M1 inputs 15 charges + ε vs 12 observables; M2, 4 stage numbers;
M3, none. O(1) matrices (27 complex numbers) were treated as distributions,
not fits. The model with fewest inputs was rejected on typicality; the model
that looks typical has more discrete inputs than observables and an
inconclusive verdict.

Limitations: Gaussian-approximation evidence tails; Mahalanobis typicality is
a ranking device for non-Gaussian distributions, supplemented by median
comparisons for direction; RG running and threshold corrections ignored
(judged unlikely to flip verdicts at order-of-magnitude level, but unverified);
neutrino sector excluded.

**Verdict.** The statistical explanation route, in this form, is pruned —
as with generation number. What remains is structure that explains the
charge/stage assignments themselves, in which case deriving the assignment
becomes the debt prior to any typicality test. MH-7 is unmet by all
candidates; MH-1/MH-3 order-of-magnitude explanation was not quantified.

---

## 11. Origin of charge assignments

### 11.1 Candidate structures

Accounting standard: a structure explains the assignment's origin only if it
*forces* the assignment, or reduces effective inputs well below the 12
observables with a prediction for an unused observable. Merely *permitting*
many assignments is not an origin explanation. Sign/assignment determined by
assumption ⇒ no predictive power, rejected (the Section 6.1 lesson).

| framework | inputs | vs 12 observables |
|---|---|---|
| naive FN | 15 charges + ε = 16 | inputs exceed observables |
| U(1)_F with anomaly cancellation | 15 charges − ≤6 constraints + ε | ~10 degrees of freedom remain |
| SU(5) unification + FN | 6 charges (**10**_i, **5̄**_i) + 2 Higgs + ε = 9 | below observables |
| SO(10) unification + FN | 3 charges (**16**_i) + 1 Higgs + ε = 5 | well below, but inter-sector relations too strong |
| SO(10) clockwork | 2 chain lengths + q + mixing ≈ 6 | below |
| localization | 15 positions (continuous) + width | inputs exceed observables |

- **Grand-unified charge relations (strongest candidate).** SU(5) forces
  charge *relations* (Q = U = E, D = L per generation in the notation of
  Section 10.2) though not charge *values*; with 9 inputs against 12
  observables, value choices can convert into predictions — and there is an
  existence proof: with SU(5)-respecting FN charges, the size of lepton
  mixing follows necessarily from quark mass data (Bando et al.,
  arXiv:hep-ph/0306035), a prediction for an unused observable. Weaknesses:
  the standard assignment used in Section 10.2 does not satisfy SU(5)
  relations; imposing them makes inter-sector hierarchy differences (MH-2)
  hard to obtain, requiring unification-breaking insertions (adjoint Higgs
  etc.) as extra inputs; SO(10) makes all sectors' exponent matrices
  identical and needs **126**/**120** Higgs mixing for inter-sector ratios.
  Counting the extra inputs shrinks the accounting advantage. Circularity
  risk if insertion choices effectively retune the assignment; insertions
  must be counted.
- **Anomaly cancellation alone: permits, does not force.** Gauged U(1)_F
  imposes six anomaly conditions; Green–Schwarz cancellation fixes mixed
  anomaly ratios and derives sin²θ_W = 3/8 at the string scale
  (Binétruy–Ramond–Savoy, arXiv:hep-ph/9412385, hep-ph/9506319). But 15
  charges (+3 right-handed neutrinos, +2 Higgs) against ≤ 6 constraints
  leaves a high-dimensional solution space; classification studies find many
  phenomenologically viable assignments (e.g. 3×34 assignments remain even
  with residual ℤ₄^R imposed, arXiv:1308.0332; multiple models from algebraic
  classification, arXiv:1902.08529; textures narrowed to 4 only under strong
  extra assumptions, arXiv:hep-ph/9504292, which are themselves inputs).
  Adding exotic fields can void the constraints unless "no exotics" is
  explicit. Combined with SU(5) relations (9 unknowns, 6 constraints),
  however, the solution space could collapse — the combination is the
  testable candidate (Section 11.2).
- **Replicated gauge groups breaking to the diagonal** (e.g. E₆³, SO(10)³;
  Ling–Ramond, arXiv:hep-ph/0302264): charges derive from the embedding, more
  structural than anomaly constraints alone, but the breaking-pattern choice
  is effectively equivalent to the assignment choice, explanatory range is
  limited by the authors' own assessment, exotic spectra add debt, and
  generation number 3 is input as the replication count (no ED-03 linkage).
  Retained as candidate; less testable than the Section 11.2 enumeration.
- **Non-abelian horizontal SU(3)_F** (e.g. gauged SU(3)_F + radiative
  generation, arXiv:2308.05642): flavon vacuum alignment parameters remain
  as continuous inputs; the assignment problem relocates to alignment;
  assumes 3 generations as a triplet, so no ED-03 contribution. Shelved
  absent an alignment-origin explanation.
- **Clockwork gear-number origin:** SO(10) clockwork (arXiv:2007.16085)
  produces hierarchy without generation-distinguishing symmetry, ~6 inputs,
  good accounting — but chain length 16 is fit to observation with no origin
  given. Gear-number origin is the same problem as charge origin. Retained
  as FN alternative implementation; does not discharge the debt.
- **Geometric origin (asymmetric localization, intersection numbers):**
  15 continuous positions exceed observables; position origin relocates to
  moduli vacuum expectation values, whose stabilization is unresolved
  (isomorphic to the Section 6 measure problem). Rejected as origin
  explanation; localization remains only as a suppression implementation,
  and must evade Section 2 premises.
- **Charge quantization + minimality:** alone, an underived restatement;
  which quantity is minimized (max charge? sum of squares?) decides the
  conclusion, so no predictive power. Rejected alone; as a hypothesis inside
  the constrained enumeration ("is the order-reproducing assignment unique in
  the minimal class?") it becomes testable.
- **ED-03 linkage:** Dai–Freed divisibility constrains N_f, not charges;
  family-U(1) anomaly conditions use N_f = 3 as input; survival selection
  depends on the spectrum that charges determine, but does not force charges.
  No structure discharging both debts simultaneously was found.

### 11.2 Complete enumeration under SU(5) relations + anomaly cancellation

Preregistered test: unknowns x_i (**10**_i charges), y_i (**5̄**_i charges),
h_u, h_d — 8 integers, |q| ≤ 5 fixed in advance, monotonicity
x₁ ≥ x₂ ≥ x₃, y₁ ≥ y₂ ≥ y₃, top-Yukawa unsuppressed normalization. Two
anomaly schemes: (a) full cancellation, no exotics, up to 3 right-handed
neutrinos (main analysis); (b) Green–Schwarz ratio conditions (sensitivity).
Score: RMS error in dex over 8 mass ratios + 3 CKM angles at ε = 0.22 fixed
(sensitivity ε ∈ [0.15, 0.30]); RMS < 0.5 dex defines "reproduces the orders"
(cos δ excluded, not determined by exponents). Criteria: strong pass ≤ 3
order-reproducing assignments up to symmetry, in the minimal-max-charge
class; weak pass ≤ 20 with a common prediction for an unused observable;
fail = none exist, or ≥ 21 exist. Prohibited: changing charge range, ε, or
RMS threshold after seeing results; adding exotics post hoc; per-sector ε.

Implementation fixed before computing: Yukawa exponents
Y^u_ij ~ ε^{x_i+x_j+h_u}, Y^d_ij ~ ε^{x_i+y_j+h_d}, Y^e the transpose
exponents of Y^d (SU(5) relation); singular-value exponents 2x_i + h_u (up),
x_i + y_i + h_d (down/lepton); sinθ_ij ~ ε^{|x_i−x_j|}. Observed exponents at
ε = 0.22: mu/mt 7.44, mc/mt 3.24, md/mb 4.48, ms/mb 2.51, me/mτ 5.39,
mμ/mτ 1.86, mb/mt 2.46, mτ/mt 3.02, sinθ₁₂ 0.99, sinθ₂₃ 2.11, sinθ₁₃ 3.70.
Right-handed neutrino charges z_i integers, |z| ≤ 5, monotone, 0–3 of them,
counted as extra inputs; an assignment counts once if some z cancels.

Anomaly coefficients computed exactly (rational arithmetic) from the
left-handed Weyl field table reduce, with S = Σ_i(3x_i + y_i) and
H = h_u + h_d, to A_{SU(3)²U(1)_F} = S/2, A_{SU(2)²U(1)_F} = (S+H)/2,
A_{U(1)_Y²U(1)_F} = (5S+3H)/6, A_{U(1)_Y U(1)_F²} = h_u² − h_d², plus cubic
and gravitational conditions. Full cancellation's mixed conditions thus
reduce to **S = 0 and H = 0**; the GS ratio condition reduces to **H = 0**
alone. With top normalization h_u = −2x₃, H = 0 gives h_d = 2x₃.

Completeness: monotone triples from 11 values number 286 each for x and y;
x-triples with |h_u| = |−2x₃| ≤ 5 number 110; h_d has 11 values; total
110 × 286 × 11 = 346,060, matching the script's enumeration count.
Generation-permutation duplicates are removed by monotonicity (generations
labeled by mass order); charge sign flip is not a symmetry under monotonicity
plus normalization and was not quotiented.

| scheme | assignments satisfying conditions | reproducing orders (RMS < 0.5 dex) | best RMS |
|---|---|---|---|
| (a) full cancellation (main) | 137 | **0** | 2.00 dex |
| (b) GS ratio only (sensitivity) | 31,460 | **34** | 0.34 dex |
| (b2) GS ratio + remaining cancellation (reference) | 569 | **0** | 1.57 dex |
| no anomaly conditions (control) | 346,060 | 411 | 0.34 dex |

ε sensitivity (0.15 / 0.22 / 0.30) for order-reproducing counts: (a) 0/0/0,
(b) 9/34/49, (b2) 0/0/0. The main conclusion is ε-independent.

**Verdict: fail, on both preregistered fail conditions.** Full cancellation:
no assignment reproduces the orders. GS ratio only: 34 assignments, ≥ 21,
degenerate. Neither forces the assignment.

Analytic reason for (a): S = 0 gives Σy_i = −3Σx_i. The mb/mt exponent is
e_b = y₃ + 3x₃, and monotonicity gives y₃ ≤ Σy_i/3 = −Σx_i, hence
e_b ≤ 3x₃ − Σx_i = −[(x₁−x₃) + (x₂−x₃)] ≤ 0, against the observed exponent
2.46. The two observables mb/mt and mτ/mt (identical exponent under SU(5)
relations) alone force ≥ 1.6 dex error each and RMS ≥ 0.69 dex; the actual
best is 2.00 dex. The argument is independent of right-handed-neutrino charge
range, so allowing unlimited RHN charges does not change the conclusion.
Full cancellation structurally pushes b and τ heavier than the top: SU(5)
relations + full cancellation is too strong.

Degeneracy in (b): H = 0 alone is weak. The 34 assignments include duplicates
under the exponent-preserving shift
(x_i, y_i, h_u, h_d) → (x_i+t, y_i−3t, h_u−2t, h_d+2t); distinct exponent
patterns number 14 — still not ≤ 3 after quotienting — and counts swing
9–49 with ε, so no stable prediction. Minimal max-charge is 4; no unique
minimal-class selection occurs.

Inter-sector ratios: SU(5) relations identify lepton and down-quark exponent
patterns, but observed exponents differ systematically (me/mτ 5.39 vs
md/mb 4.48; mμ/mτ 1.86 vs ms/mb 2.51; mτ/mt 3.02 vs mb/mt 2.46). Repairing
this needs unification-breaking insertions, extra inputs not included in the
enumeration. Accounting: 8 charge inputs (effectively 6 free after
normalization and H = 0) + ε, up to 3 RHN charges under full cancellation,
plus unification-breaking insertions if used, against 11 observables. The
accounting advantage existed; the solutions either do not reproduce the
orders or remain degenerate. Even a pass would not have been a value
explanation (MH-7).

Per preregistered failure handling, we record: **charge-assignment origin is
not forced by unification + anomaly cancellation either.** Full cancellation
is too strong (nonexistent), the GS condition too weak (degenerate). The
mass-hierarchy debt remains at MH-1/MH-3 order-of-magnitude level (FN
typicality inconclusive), and charge origin remains an open debt. Exotics and
per-sector ε were prohibited and not used.


---

## 12. Rejected routes, remaining debts, and invitation to criticize

### 12.1 Routes rejected or pruned, with reasons

From the work reported here (we do not re-examine these without new input
that changes their premises):

- **Statistical selection of three generations** in both computable forms:
  Braun–Watari index weighting (3 unreachable; distribution degenerates onto
  minimal reachable |N_gen|, Section 3) and equal-weight counting in the
  heterotic spectral-cover ensemble (P(N′=3) = 0.00095, below uniform
  control, Section 4). Searching for an ensemble with higher P₃ is
  prohibited by our own preregistration.
- **Measure candidates:** vacuum index as probability; anomaly-residual a_f
  and λ weightings (max P₃ = 0.00096); moduli-volume weighting (c
  normalization-dependent with no predictive sign, and max P₃ = 0.083 with
  mode 15 even when optimized); observer conditioning alone (lower bound
  ineffective, P(3|N≥3) = 0.00095); dynamical selection/relaxation for a
  discrete generation number; cosmological natural selection (no N coupling,
  counter-argument exists). Cosmological and quantum-cosmological measures:
  not rejected as physics, rejected as *explanations of 3* until an N
  coupling is computed.
- **Structural mechanisms:** Euler-number existence examples; family
  symmetries/triality/numerology (3 input); three-sector orbifold structure
  as forcing (multiplicity is projection choice); six-dimensional global
  anomalies (premises too heavy); family-U(1)_X divisibility as independent
  candidate (subordinate); 331 minimal variant (effectively closed
  experimentally); other 331 variants shelved (scale retreat destroys
  predictivity, 3-input relocation unresolved).
- **Monotone preferences:** species-scale margin (no weight-conversion
  principle); thermal selection (wrong sign); Casimir/vacuum energy
  (criterion fixes sign); landscape toppling (wrong target); cosmological
  selection (coupling uncomputed or observational); bare minimality and
  naturalness (restatements/priors, not dynamics).
- **Mass-hierarchy mechanisms in tested forms:** stochastic hierarchy as
  formulated in Section 10.2 (p = 5×10⁻⁵, robust; down-suppressed variants
  untested); charged-sector anarchy (p ≈ 0); RG fixed points standalone;
  symmetric (rotationally symmetric/Gaussian) localization (Section 2 bound
  R ≤ 2 vs observed ≈ 5.5); FN/clockwork typicality *as a demonstrated
  result* (inconclusive by distribution dependence — the mechanism is not
  rejected, the claim of demonstrated typicality is).
- **Charge-origin structures:** anomaly cancellation alone (permits many);
  SU(5) relations + full anomaly cancellation (zero order-reproducing
  assignments, analytically obstructed); SU(5) + GS ratio (34 assignments,
  14 patterns, ε-unstable); geometric localization as origin (accounting);
  minimality alone (restatement); SU(3)_F without alignment origin
  (assumes 3).
- **Earlier GraviX routes** (rejected in prior work, recorded in the project
  ledger, not re-derived in this report): F-theory flux / ℤ₃ symmetric point,
  D3-branes at ℂ³/ℤ₃ and dP₁–dP₃, heterotic ℤ₃, magnetized tori, F-theory
  E₈/E₇ points, modular flavor symmetry, multiple matter curves, nonlocal
  up-mass variants. We flag honestly that the detailed rejection records for
  these predate this report's preregistered sequence and are summarized, not
  reproduced, here; critics are entitled to discount them accordingly.

### 12.2 Remaining debts, precisely stated

**ED-03 (why three generations?): conditional explanation with strong
conditions; not resolved.** Current form: *In a UV completion where baryon
triality is an exact discrete gauge symmetry, divisibility plus Planck-scale
perturbativity give N_f ∈ {3, 6}. If, in addition, the six-generation
spectrum contains two top-like Yukawas (or all extra fermions at y ≳ 0.39),
Higgs vacuum survival selection eliminates 6.* Remaining premises:

1. **Premise (i), exactness of the discrete gauge symmetry.** "No global
   symmetries" is a strongly supported conjecture (proven in AdS/CFT, no
   known 4d holographic counterexample) but yields only "gauge or break."
   Unbroken exact discrete gauge baryon triality is a further,
   model-dependent assumption; accidental symmetries generically break in
   quantum gravity; extra matter/topological sectors are escape routes. This
   relocates vacuum selection.
2. **Premise (ii), heaviness of the six-generation spectrum.** Quantified
   threshold: second top-like Yukawa or uniform y ≳ 0.39, sharp
   (replication ×0.8 fails, ×0.85 works). The observed hierarchy has one
   O(1) Yukawa; single-hierarchy extension gives exceedance fraction
   f = 0.00000 under FN-type generation, f ≤ 0.124 under stochastic
   hierarchy in all distributions, and f = 0.99985 only under anarchy, which
   cannot reproduce the observed hierarchy. Premise (ii) is substantively
   unsupported.

The two debts (ED-03 and mass hierarchy) connect at premise (ii): a mechanism
producing two top-like Yukawas while preserving the hierarchy would rescue
condition (ii); without one, the survival-selection explanation does not go
through. The monotone-preference search is closed unless such a mechanism, or
a derivation of a minimality principle, is produced.

**Mass hierarchy:** debt remains at MH-1/MH-3 order-of-magnitude level.
MH-7 (values) is unmet by every candidate. MH-4/MH-5 (neutrino sector) are
untested in this work. FN/clockwork typicality is inconclusive
(p = 0.0030 main; 0.00041–0.035 across O(1) distributions). Charge-assignment
origin is not forced by unification + anomaly cancellation. What would move
this: a structure deriving charge/gear assignments with accounting below
observables and a prediction for an unused observable, or a generation
mechanism whose typicality verdict is stable across O(1) distributions.

**Vacuum selection / measure (ED-08/12 in project notation):** unresolved.
No candidate measure currently selects 3; selecting 3 requires a composite of
a lower bound plus a small-N preference, i.e. an independently supplied
mechanism — which is what Sections 5–9 attempted to supply, with the result
above.

### 12.3 Claim-by-claim dependence and refutation conditions

| claim | depends on | refuted / weakened by |
|---|---|---|
| R ≤ 2, Gaussian R = √2 (Lean) | reconstructed D_k definition; four physical assumptions for the ratio formula; measured ≈ 5.5 outside formalization | showing original D_k differ materially; a local model violating an assumption while keeping the framework |
| Braun–Watari eq. (10) missing (25/2)n | printed eqs./tables as read by us; integrality of L_* | an erratum or a reading under which L_* need not be integral on the support; independent Hodge/intersection recomputation |
| Reachable \|N_gen\| sets; degeneracy; eq. (11) error 33–173 in log W | saddle weight form W = exp(f(L_*)); printed inputs | errors in our recomputation (script provided); a different weight definition changing support (it cannot: support is kinematic) |
| P(N′=3) = 0.00095, fail verdict | Gabella–He–Lukas constraints as read by us (4 discrepant cells noted); Hirzebruch + blow-up scope; equal-weight counting | a constraint reading changing SU(5) counts materially (numerator/denominator currently match the table); del Pezzo enumeration with different distribution (scope limit, not refutation); a derived measure raising P₃ ≳ 50× favoring 3 |
| Divisibility 3 \| N_f | baryon triality exact discrete gauge symmetry; no extra chiral matter/topological cancellation | chiral fourth generation (immediate); construction canceling the anomaly without divisibility; proof triality must break |
| 331 minimal closed; variants shelved | cited experimental bounds and their assumptions (esp. weak-charge bound) | weakened bounds reopening a window; discovery of Z′/bilepton-like states (would revive, not refute shelving rationale) |
| Measure candidates rejected | Stage B enumeration; sign-discipline rule | computed N-coupling for a cosmological/dynamical measure concentrating on 3; derived moduli-volume sign with c ≤ 0.979 *and* mode at 3 (currently impossible in c^d family: max P₃ = 0.083, mode 15) |
| {3, 6} narrowing; 6 not excludable by theory alone | one-loop RG; observed initial couplings; perturbativity-to-Planck demand | a theory-only condition excluding 6 (we searched the standard list; a new one refutes "not found," which is the claim); higher-loop effects are not expected to move Landau poles across the Planck scale but were not computed |
| Survival selection strong support (conditional) | heavy spectrum; m_H and initial couplings as inputs; one-loop RG (systematic ~0.015 in λ_min); bounce approximation | spectrum shown light in any hierarchy-compatible mechanism (Section 9.3 already shows FN-type does this); two-loop RG reversing λ_min sign at \|λ_min\| ≥ 0.21 (implausible, uncomputed) |
| Premise (i) remains debt | literature reading of Harlow–Ooguri scope, triality status, escape routes | a derivation that triality must remain exact and gauged, or must break (either resolves the debt, in opposite directions) |
| Premise (ii) unsupported; FN exceedance f = 0 | charge-extension rule (single-hierarchy); top normalization; mechanism formulations from Section 10 | a hierarchy mechanism with two top-like Yukawas; a justified heavy-side extension rule compatible with observed hierarchy and perturbativity |
| M2 stochastic hierarchy rejected; M3 rejected | von Gersdorff formulation as implemented; observable vector; O(1) distributions tested | down-suppressed or otherwise modified formulation passing typicality stably (outside tested scope); implementation error (script provided) |
| M1 FN inconclusive | preregistered flip rule; distributions tested | a principled derivation of the O(1) distribution (would convert inconclusive to a verdict either way) |
| Charge enumeration fail (0 / 34 assignments) | SU(5) exponent relations; \|q\| ≤ 5; monotonicity; ε = 0.22 (robust 0.15–0.30 for main); RMS < 0.5 dex definition; no exotics; single ε | assignments outside \|q\| ≤ 5 reproducing orders under full cancellation (analytic obstruction e_b ≤ 0 is range-independent, so this would require breaking an assumption, e.g. monotonicity or SU(5) relations); unification-breaking insertions with counted inputs changing the accounting |

### 12.4 Known limitations (consolidated)

- Del Pezzo bases excluded from Stage B; dP₃ bundle counts are orders of
  magnitude larger and the distribution there is unknown to us.
- Equal-weight counting is not a vacuum measure; all Stage B statements are
  about bundle-count fractions.
- N′ = 0 excluded by condition (29); P(N′ = 0) undefined in that ensemble.
- SU(5) breaking not assessed in Stage B; unbroken-unification vacua only.
- One-loop RG in Sections 7–9 (systematics quantified where it matters:
  λ_min systematic ~0.015 vs signals ≥ 0.21; Landau-pole positions are
  one-loop).
- O(1)-distribution dependence is real and decisive for FN typicality and
  for the stochastic-hierarchy six-generation verdict; we report
  inconclusive rather than choosing.
- Gaussian-approximation evidence values in Section 10.2 are not reliable in
  absolute terms; verdicts rest on typicality.
- Neutrino sector (MH-4, MH-5) untested throughout.
- Literature assessment is AI-assisted; existence of cited preprints was
  checked, correctness of our readings was not externally reviewed. Two
  cited items are 2026 unrefereed preprints (arXiv:2605.26202,
  arXiv:2605.15286) and one is a 2026 family-U(1) re-examination
  (arXiv:2603.24072); conclusions do not rest on them.
- The Section 2 no-go's D_k definition is a reconstruction; earlier-route
  rejections (Section 12.1, last item) are summarized from project records,
  not re-derived under the preregistered methodology.

### 12.5 Reproduction

All computations are in this repository as Python scripts with JSON results:
`stage_a_braun_watari.py`, `stage_b_enumerate.py`,
`direction_b_sensitivity.py`, `verify1_calc.py`,
`verify2_moduli_volume.py`, `higgs_lifetime_ratio.py`,
`ed03_premises_calc.py`, `six_gen_yukawa_mc.py`, `mass_hierarchy_mc.py`,
`charge_enumeration.py` (each with a corresponding `*_results.json` where
applicable), plus `NoGoCore.lean` (Lean 4.36.0 + Mathlib; project skeleton in
`gravixlean/`). Monte Carlo seeds are recorded in the individual reports
(main seed 20261212). Source reports (in Japanese) for every section are also
in the repository; this English report is a faithful synthesis, and any
discrepancy between this report and a source report/script should be treated
as an error in this report and reported.

**How to criticize effectively:** open a GitHub Issue identifying (a) the
claim (section number), (b) the assumption or computation challenged, and
(c) ideally a counterexample, corrected computation, or literature reference.
Challenges to preregistration integrity (thresholds, denominators, flip
rules) are as welcome as physics challenges; the preregistration documents
are in the repository for exactly that audit.

---

## References

Only works cited in the source reports are listed. Titles are given where the
source reports record them; otherwise the arXiv identifier and context are
given. No reference was added in preparing this English report.

- Braun & Watari, arXiv:1408.6156; companion arXiv:1408.6167.
- Gabella, He & Lukas, "An Abundance of Heterotic Vacua," arXiv:0808.2142.
- García-Etxebarria & Montero, "Dai-Freed anomalies in particle physics,"
  arXiv:1808.00009.
- Wang, "Family Puzzle, Framing Topology, c₋ = 24 and 3(E8)₁ Conformal Field
  Theories," arXiv:2312.14928.
- Wan, Wang & Yau, "Fermion Families and Pontryagin Class," arXiv:2605.26202
  (2026, unrefereed).
- McNamara & Vafa, "Cobordism Classes and the Swampland," arXiv:1909.10355.
- Pisano, "A simple solution for the flavor question," arXiv:hep-ph/9609358.
- Dobrescu & Poppitz, "Number of Fermion Generations Derived from Anomaly
  Cancellation," arXiv:hep-ph/0102010.
- Faraggi, arXiv:hep-ph/9501288; arXiv:hep-th/9511093.
- Donagi & Faraggi, "On the Number of Chiral Generations in Z₂×Z₂
  Orbifolds," arXiv:hep-th/0403272.
- Family-dependent U(1)_X re-examination, arXiv:2603.24072.
- Kelso, Long, Martinez & Queiroz, arXiv:1408.6203 (331 constraints).
- Long, Hop, Hue & Van, arXiv:1812.08669 (weak-charge bounds on 331 variants).
- Nepomuceno & Meirose, arXiv:1911.12783 (LHC bilepton limits).
- Calabrese et al., Phys. Rev. D 109, 055030 (2024) (m_Y > 1.3 TeV).
- Meson-mixing bounds in 331RHN, arXiv:2503.14653 (JHEP 07 (2025) 105).
- FCNC in 331RHN review, arXiv:2510.17979.
- Buras et al., arXiv:1211.1237; arXiv:1311.6729.
- Atomic parity violation in economical 331, arXiv:hep-ph/0604199.
- Crivellin, Frampton & Hammad, arXiv:2605.15286 (2026, unrefereed; HL-LHC
  bilepton reach).
- Landau-pole bound context for 331 minimal variant: arXiv:0908.3728;
  arXiv:hep-ph/0402156 (as cited in source report).
- Denef & Douglas, "Distributions of flux vacua," arXiv:hep-th/0404116.
- Ashok & Douglas, "Counting flux vacua," arXiv:hep-th/0307049.
- Cheng, Moore & Paquette, "Flux vacua: A voluminous recount,"
  arXiv:1909.04666.
- Bousso, Freivogel & Yang, "Properties of the scale factor measure,"
  arXiv:0808.3770.
- Bousso, "Complementarity in the multiverse," arXiv:0901.4806.
- Ibe, Kusenko & Yanagida, "Why three generations?," arXiv:1602.03003.
- Bousso & Polchinski, arXiv:hep-th/0004134 (flux transitions).
- Graham, Kaplan & Rajendran, "Cosmological Relaxation of the Electroweak
  Scale," arXiv:1504.07551.
- Vilenkin, "On cosmic natural selection," arXiv:hep-th/0610051.
- Hartle, Hawking & Hertog, "The No-Boundary Measure of the Universe,"
  arXiv:0711.4630.
- Andreas & Hernández Ruipérez, "U(n) Vector Bundles on Calabi-Yau
  Threefolds," arXiv:hep-th/0410170 (§3.7 moduli-dimension formula).
- "Non-vanishing Heterotic Superpotentials on Elliptic Fibrations,"
  arXiv:1806.04669 (eq. (2.14)).
- Four-generation Higgs stability/triviality analysis, arXiv:1109.5140.
- Oblique corrections from extra generations (ΔS = 2/(3π)),
  arXiv:hep-ph/0102144.
- Vacuum-decay analysis cited for bounce rate, arXiv:2003.06219.
- Dvali & Redi (species scale), arXiv:0710.4344; species entropy,
  arXiv:2305.10489.
- Landscape toppling instability numerics, arXiv:1303.4428.
- Smolin, cosmological natural selection, arXiv:gr-qc/9404011.
- Harlow & Ooguri, "Symmetries in quantum field theory and quantum gravity,"
  arXiv:1810.05337; arXiv:1810.05338.
- Harlow & Shaghoulian, "Global symmetry and Euclidean wormholes,"
  arXiv:2010.10539.
- Banks & Seiberg, "Symmetries and strings in field theory and gravity,"
  arXiv:1011.5120.
- "Discrete gauge symmetries in D-brane models," arXiv:1106.4169.
- Lee, "Minimal gauge origin of baryon triality," arXiv:1007.1040.
- Hung & Xiong, four-generation quasi-fixed points, arXiv:0911.3890;
  arXiv:0911.3892.
- von Gersdorff, "Natural fermion hierarchies from random Yukawa couplings,"
  arXiv:1705.05430.
- Horizontal U(1) with Green–Schwarz mechanism, arXiv:hep-ph/9403338.
- Patel (clockwork), arXiv:1711.05393; Alonso et al., arXiv:1807.09792;
  Babu & Saad (SO(10) clockwork), arXiv:2007.16085.
- Arkani-Hamed & Schmaltz, arXiv:hep-ph/9903417; Mirabelli & Schmaltz,
  arXiv:hep-ph/9912265 (split fermions).
- Dobrescu & Fox, arXiv:0805.0822; Cárcamo Hernández et al.,
  arXiv:1611.09797; Mohanta, arXiv:2207.10407 (radiative generation).
- Haba & Murayama, arXiv:hep-ph/0009174; de Gouvêa & Murayama,
  arXiv:hep-ph/0301050 (anarchy).
- Babu, Khanov & Saad, arXiv:1612.07787 (statistical Yukawa reproduction).
- Berger & Kim, arXiv:hep-ph/0005249 (texture zeros).
- Barger, Berger & Ohmann, arXiv:hep-ph/9305236; Bando et al.,
  arXiv:hep-ph/0008120 (RG fixed points).
- Bando et al., arXiv:hep-ph/0306035 (SU(5) FN charges and lepton mixing).
- Binétruy, Ramond & Savoy, arXiv:hep-ph/9412385; arXiv:hep-ph/9506319
  (Green–Schwarz anomaly ratios).
- FN assignments with residual ℤ₄^R, arXiv:1308.0332; algebraic
  classification, arXiv:1902.08529; restricted texture classification,
  arXiv:hep-ph/9504292.
- Ling & Ramond, arXiv:hep-ph/0302264 (replicated gauge groups).
- Gauged SU(3)_F with radiative generation, arXiv:2308.05642.

*End of report.*

---

## Addendum (2026-12-12): a candidate rescue mechanism for premise (ii)

After the main text was finalized, one candidate mechanism was identified that
could in principle reconcile the observed hierarchy at $N_f=3$ with two
top-like Yukawas at $N_f=6$: an anomalous Froggatt–Nielsen $U(1)$ cancelled
by the Green–Schwarz mechanism, where the anomaly conditions have a
generation-number-independent right-hand side (universal ratio to the
Kac–Moody levels). If charges are non-negative integers, the charge-sum and
sum-of-squares budgets cannot grow when the generation number doubles, which
can force duplicated low charges — hence multiple top-like Yukawas — at
$N_f=6$. This is a testable candidate, not an established result: the actual
anomaly conditions mix sectors, and whether dispersed assignments survive is
unknown until enumeration. A preregistered test is specified in
`reports/TWO_TOP_MECHANISM.md`: fix the Green–Schwarz universality conditions
from the literature (arXiv:hep-ph/9403338, arXiv:hep-ph/0501071), enumerate
charge assignments at $N_f=3$ and $6$; strong pass if order-reproducing
assignments exist at $N_f=3$ and at least 90% of $N_f=6$ assignments give
$S_6>3.50$, fail below 50%. If it fails, the survival-selection explanation
of ED-03 is to be recorded as unrescuable.
