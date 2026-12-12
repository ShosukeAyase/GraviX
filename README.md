# GraviX

**Preregistered negative results and conditional explanations for the number
of fermion generations and the fermion mass hierarchy.**

GraviX is an exploratory research project aimed, in the long run, at
understanding why the Standard Model has three fermion generations and why
fermion masses and mixings are hierarchical. It has **not** achieved that
goal: there is no theory of everything here, and both target problems remain
unresolved.

What this repository contains is a sequence of mostly negative results and
carefully graded conditional explanations, produced under a preregistered
methodology: decision criteria fixed before computing, explicit controls,
sensitivity analyses (with an "inconclusive" verdict recorded whenever a
sensitivity analysis flips the result), no post-hoc changes of ensemble or
denominator, and parameter accounting that distinguishes "permits" from
"forces."

## Start here

- **[REPORT.md](REPORT.md)** — the full English report, written for expert
  criticism. It states each claim with its assumptions, its refutation
  conditions, and its known limitations (Section 12), and lists all rejected
  routes with reasons.

Headline results (details and caveats in the report):

- A machine-verified (Lean 4 + Mathlib) inequality behind a mixing-ratio
  no-go for rotationally symmetric local flavor models: R ≤ 2, Gaussian
  R = √2, vs measured V_us/V_cb ≈ 5.5 — with the physics assumptions and the
  reconstructed definition explicitly outside the formalization.
- Statistical selection does not select three generations in either
  computable form tested: Braun–Watari flux counting (3 unreachable;
  distribution degenerates onto the minimal reachable |N_gen|; an apparent
  missing (25/2)n term in eq. (10)) and complete enumeration of heterotic
  spectral-cover bundles over Hirzebruch bases (P(N′=3) = 0.00095, below the
  uniform-on-support control).
- Divisibility from discrete anomalies plus Planck-scale perturbativity
  narrow the candidates to {3, 6}; six cannot be excluded by theory-only
  conditions alone.
- Higgs vacuum survival selection is the only monotone preference whose sign
  is fixed by physics, and it decisively eliminates 6 *if* the
  six-generation spectrum is heavy — but a premise audit and a
  mechanism-by-mechanism Monte Carlo show that condition is unsupported
  (exceedance fraction 0 under FN-type hierarchy generation; only anarchy,
  which fails to reproduce the observed hierarchy, exceeds the threshold).
- Mass-hierarchy generation mechanisms under identical preregistered
  typicality tests: stochastic hierarchy and anarchy rejected; FN/clockwork
  type inconclusive (verdict flips with the O(1)-coefficient distribution).
- Charge assignments are not forced by SU(5) relations + anomaly
  cancellation: complete enumeration gives 0 order-reproducing assignments
  under full cancellation and 34 (degenerate) under the Green–Schwarz ratio
  condition.

## Repository contents

- `REPORT.md` — English synthesis report (this is the document to criticize).
- Source reports (Japanese) in `reports/` for each section, e.g. `STAGE_A_REPORT.md`,
  `STAGE_B_REPORT.md`, `DIRECTION_A_structural_forcing.md`,
  `DIRECTION_B_measure.md`, `VERIFY1_exclude_six.md`,
  `VERIFY2_moduli_volume.md`, `VERIFY3_331_survival.md`,
  `MONOTONE_PREFERENCE.md`, `HIGGS_LIFETIME_RATIO.md`, `ED03_PREMISES.md`,
  `SIX_GEN_YUKAWA_MC.md`, `MASS_HIERARCHY_ASSESSMENT.md`,
  `MASS_HIERARCHY_MC.md`, `CHARGE_ORIGIN.md`, `CHARGE_ENUMERATION.md`,
  `STATUS_LEDGER_2026-12-12.md`, `TWO_TOP_MECHANISM.md`.
- Preregistrations in `reports/`: `PREREG_vacuum_distribution_v1.md`,
  `PREREG_stageB_v2.md`, plus preregistration drafts embedded in individual
  reports.
- Computation scripts (Python) and results (JSON) in `code/`: `stage_a_braun_watari.py`,
  `stage_b_enumerate.py`, `direction_b_sensitivity.py`, `verify1_calc.py`,
  `verify2_moduli_volume.py`, `higgs_lifetime_ratio.py`,
  `ed03_premises_calc.py`, `six_gen_yukawa_mc.py`, `mass_hierarchy_mc.py`,
  `charge_enumeration.py`.
- `lean/NoGoCore.lean` — Lean 4.36.0 + Mathlib formalization of the no-go
  inequality (no `sorry`, standard axioms only); project skeleton in
  `lean/`.

## Reproducing the computations

Each Python script is self-contained and writes/reads the corresponding
`*_results.json`; Monte Carlo seeds are recorded in the source reports (main
seed 20261212). The Lean file compiles with `lake env lean lean/NoGoCore.lean`
against Lean 4.36.0 + Mathlib v4.36.0. If your reproduction disagrees with a
number in the report, that is exactly the kind of error we want reported.

## Criticism welcome

Please open a **GitHub Issue** identifying the claim (report section), the
assumption or computation challenged, and ideally a counterexample, corrected
computation, or literature reference. Challenges to preregistration integrity
(thresholds, denominators, sensitivity-flip rules) are as welcome as physics
challenges. Known limitations — del Pezzo bases out of scope, equal-weight
counting is not a measure, one-loop RG, O(1)-distribution dependence,
neutrino sector untested — are listed in REPORT.md §12.4; pointing out
further ones is also useful.

## AI assistance

This work was carried out with substantial AI assistance (literature search,
computation, drafting, internal review) under human direction. Numerical
claims are tied to scripts and results files for independent checking;
literature existence was checked (arXiv IDs given), but AI-assisted
literature reading is a known error source and the report flags the readings
whose failure would change conclusions.

## License

License not yet decided. Until a license is added, all rights are reserved;
please open an Issue if you want to reuse material.
