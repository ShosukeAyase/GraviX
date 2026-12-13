# GraviX

## 0 of 137: Full Anomaly Cancellation Cannot Reproduce $m_b/m_t$, and Other Preregistered Audits of the Three-Generation Problem

AI-assisted exploratory research on why there are three fermion
generations and what generates the mass hierarchy. **Neither problem is
solved here, and no theory of everything is claimed.** The physics
background is established literature and is cited as premises, not
restated as our results. What this repository claims is only the
computations, enumerations, and connections we actually carried out,
under criteria fixed before each computation. Expert criticism is
explicitly invited via GitHub Issues.

**[Read REPORT.md](REPORT.md)** — the full report (~2,950 lines), written
to be criticized claim by claim. Part I (§§2–7) gives the preregistered
audits with definitions, derivations, computation procedures, sensitivity
analyses, and falsification conditions in the text. Part II (§§8–12) gives
three positive-construction routes (6D SM with Green–Schwarz cancellation,
Dark Dimension, asymptotic safety) and the three resolutions of their
interface conflict, with prediction/input accounting. §13 states the
remaining debts precisely.

## Headline results (ours only)

- **Braun–Watari eq. (10) appears to be missing a $(25/2)n$ term.**
  Its constant term disagrees with the companion paper's $\chi/24$ by
  $-25n/2$; integrality of $L_*$ on the support selects the $\chi/24$
  side. Erratum existence unverified. In that family $|N_{\rm gen}|=3$
  is unreachable, and the Gaussian envelope errs by 33–173 in log-weight.
- **SU(5) relations + full anomaly cancellation: 0 of 137** charge
  assignments reproduce the observed mass/mixing orders, with an
  analytic obstruction $e_b \le 0$ on the $m_b/m_t$ exponent (observed
  2.46). The Green–Schwarz-ratio-only variant gives 34 assignments
  (14 distinct patterns) — degenerate, not a prediction.
- **$P(N'=3) = 0.00095$** for equal-weight counting in the heterotic
  spectral-cover ensemble (Gabella–He–Lukas tables; arithmetic on their
  classification, Hirzebruch bases and blow-ups only, del Pezzo
  excluded). Equal-weight counting is not a vacuum measure.
- **Survival selection vs hierarchy:** Higgs-vacuum survival selection
  would exclude six generations *if* the six-generation spectrum had a
  second top-like Yukawa ($S_6 = \sum N_c y^4 > 3.50$). In a
  six-generation Monte Carlo, the hierarchy-reproducing FN-type
  mechanism crosses that threshold in 0 of 200,000 samples; only
  anarchy crosses it, and anarchy cannot reproduce the hierarchy.
- **Candidate rescue tested and rejected:** an anomalous FN $U(1)$ whose
  Green–Schwarz anomaly budget might force duplicated low charges at
  $N_f=6$ failed its preregistered enumeration test (threshold exceedance
  fraction 0.052, fail threshold 50%; report §6). Survival selection is
  recorded as unrescuable as an explanation of three generations.
- **Lean formalization** of a mixing-ratio no-go core ($R \le 2$ under
  rotational symmetry, $R = \sqrt 2$ Gaussian), with the caveat that the
  Gram-determinant definition is our reconstruction and the physical
  assumptions are outside the formalization.

Remaining debts are stated precisely in REPORT.md §13: generation number
unresolved (conditional explanation with strong conditions at best),
mass hierarchy unresolved (no candidate predicts values).

## Repository contents

- `REPORT.md` — English report (the document to criticize).
- `reports/` — source reports (Japanese) for each section, including
  preregistrations (`PREREG_*.md`), the status ledger
  (`STATUS_LEDGER_2026-12-12.md`), and rejected routes with reasons.
- `code/` — computation scripts (Python) and result JSONs:
  `stage_a_braun_watari.py`, `charge_enumeration.py`,
  `stage_b_enumerate.py`, `higgs_lifetime_ratio.py`,
  `ed03_premises_calc.py`, `six_gen_yukawa_mc.py`,
  `mass_hierarchy_mc.py`, and supporting sensitivity scripts.
- `lean/` — `NoGoCore.lean` (Lean 4.36.0 + Mathlib, no `sorry`,
  standard axioms only) and project skeleton.

## Reproducing the computations

Each Python script in `code/` is self-contained and writes the
corresponding `*_results.json`; Monte Carlo seed is 20261212. The Lean
file compiles against Lean 4.36.0 + Mathlib v4.36.0. If your
reproduction disagrees with a number in the report, that is exactly the
kind of error we want reported.

## Criticism welcome

Please open a **GitHub Issue** identifying the claim (report section),
the assumption or computation challenged, and ideally a counterexample,
corrected computation, or literature reference — including literature
showing that a claim above was already known, which we would record and
correct. Challenges to preregistration integrity (thresholds,
denominators, sensitivity-flip rules) are as welcome as physics
challenges.

## Disclosure and license

This work was carried out with substantial AI assistance (literature
search, computation, drafting) under human direction; claims were
checked against the source reports and scripts in this repository, but
errors — including missed prior literature — are likely and are the
reason for publishing. No license has been chosen yet; until one is,
all rights are reserved by default, but reading, reproducing the
computations, and criticizing the results are explicitly encouraged.
