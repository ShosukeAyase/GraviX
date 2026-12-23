# Adversarial review of REPORT.md Part II (§§8–13) — D38

Date: 2026-12-24. Scope: overstatement, dropped conditionality, cross-section
numerical inconsistency, accounting double-counting/omission. Per the
circularity audit, items already corrected in D27/D29/D32/D33/D36/D37
(absorption assumptions and the 11–14 spread, structural-input ledger
items (i)–(vii), the eight D32 inconsistencies, falsification grading,
reference-verification status) are **not** re-raised. Only new findings
below. Line numbers refer to the current local `REPORT.md` (3,782 lines).

## Summary

No finding overturns a headline verdict (form 2 adoption, suppression
shortfall, Δ origin, radion closure). But there are three accounting
inconsistencies that should be fixed before the numbers are quoted
further (A1–A3), four numerical/conditionality slips (B1–B4), and five
presentation-level overstatements (C1–C5).

## A. Accounting inconsistencies

### A1. The three forms' totals do not share a denominator (lines 2526, 2684–2685, 2957, 3002)

Form 2: 12 + 11 + 4 = 27 quantities. Forms 1 and 3: 9 + 12 + 4 = 25.
Route C alone (§11): 12 + 10 + 4 = 26 = SM19 + 7 neutrino quantities.
Form 2's 27 is explicable (the axion sector adds $f_a$ as a 27th
quantity), but forms 1/3 then should also total 27; two quantities are
missing from every column. They are presumably the two neutrino
mass-squared ratios (or mass ratios): in form 1 they are neither
predicted, nor counted as inputs, nor listed unresolved — the $y_\nu$
boundary value (+1) and $M_N\sim M_f$ scale (+1) fix only the heaviest
mass, and the flavour structure that fixes the ratios is uncounted.
Form 3 at least appends "+ $M_N$ flavour structure" outside the count;
form 1 has no such clause, so the two forms that §12.5 says "converge
to the same accounting" are not actually booked the same way. Fix:
state the denominator (27 with axion sector) once in §12.5, and book
the neutrino ratios explicitly in forms 1/3 (input via flavour
structure, or unresolved).

### A2. Form 2's matter-content check omits form 2's own added fields (lines 2448–2466)

The $(N_S,N_D,N_V)=(8,24,12)$ substitution counts route A's 4D content.
Form 2 additionally gauges $U(1)_X$ (+1 vector) and adds the complex
scalar $\Phi$ (+2 real scalars), i.e. $(10,24,13)$ before any
$\Phi$-potential sector. The conclusion happens to survive — benchmark
boundary $N_D<15.5+26-5=36.5$ (margin 12.5), type-Ia boundary
$N_D<3.5+26-5=24.5$ (margin +0.5, i.e. form 2 is *inside* where route A
alone was 0.5 outside) — but as written §12.1/§13.3 present the check
as covering "any form" while using the field content of none of the
forms exactly (form 1/3: $(8,24,12)$ correct; form 2: not). Fix: add
the $(10,24,13)$ line; it strengthens, not weakens, the claim.

### A3. §13.4 condition (2) quotes route C alone, not the adopted model (line 3451)

"(2) is partial (9 predictions, 10 inputs, …)" is route C's SM19
accounting. The adopted joined model is 12 predictions (3 conditional)
against 11–14 continuous inputs plus a 7-item structural ledger plus
the $\mu$–$\tau$ layer. Quoting 9/10 in the ToE-distance balance sheet
understates the input side of the model the report actually adopts,
and is inconsistent with §12.5's own precision statement. Fix: quote
the form-2 numbers with the absorption spread.

## B. Numerical / conditionality slips

### B1. §11 eigenvalue growth rate is wrong by a factor ~2.5 (lines 2415–2418)

"Eigenvalues are $O(0.1$–$1)$ dimensionless, i.e. $\sim1.4\times10^{-3}$
per e-fold physically, so relevant growth is at most $e^{0.004}$ per
e-fold." The spectrum table directly above contains $-41/6\approx-6.83$
(relevant, $g_3,g_2$) and $+41/3\approx13.67$ ($g_Y$), which are not
$O(0.1$–$1)$. With $G/(16\pi^2)=1.42\times10^{-3}$, the fastest
relevant growth is $6.83\times1.42\times10^{-3}\approx9.7\times10^{-3}$
per e-fold, i.e. $e^{0.0097}$, not $e^{0.004}$. The qualitative point
(two-loop corrections cannot flip signs) is unaffected, but the stated
bound is numerically wrong against the report's own table.

### B2. Route B $f_a$ range is inconsistent with its own $M_5$ range (lines 2015–2023, 2056)

§9.2 gives $M_5\simeq6\times10^8$ GeV at benchmark, $3\times10^8$–$10^9$
GeV over the window, then "$f_a\sim M_5\sim10^9$–$10^{10}$ GeV, hence
$m_a\sim0.6$–$6$ meV". The $f_a$ range is shifted up by an order of
magnitude relative to $M_5$; $f_a\sim M_5$ over the stated window gives
$f_a\sim3\times10^8$–$10^9$ GeV and $m_a\sim6$–$19$ meV. This also
propagates: the A/B overlap window $f_a\sim10^9$–$2.8\times10^9$ GeV
(§12.5, §13.4) and "decay constants partially overlap (A: $10^8$–$10^9$;
B: $10^9$–$10^{10}$)" rest on the shifted range. Either $f_a\sim M_5$
carries an unstated $O(10)$ coefficient (then say so, and the overlap
is coefficient-dependent), or the B window moves down and the overlap
with A widens. As written the two ranges in the same paragraph
contradict each other.

### B3. Surviving-region statements for $\Delta_c$ contradict the report's own scan (lines 1833–1834, 1867, 2939)

§8.4: "The model survives with $\Delta_{L,c}\sim(1$–$30)/R$." Same
section, D8 paragraph: surviving region at $M_f=10^{14}$ GeV is
$\xi_L\in[1.7,5.5]$, $\xi_c\in[6.9,295]$. $\xi_c$ up to 295 is not
"$\sim(1$–$30)$". §12.4 repeats "$(1$–$30)/R$". The $(1$–$30)$ figure
describes neither $\xi_L$ (narrower) nor $\xi_c$ (much wider); it is a
leftover from the equal-$\xi$ table. Relatedly, the table's first row
($m_a=27$ meV) is compared against the CAST bound quoted for
$m_a\lesssim0.02$ eV (line 1831) — outside that bound's stated mass
range; stellar-cooling limits are the applicable ones there. And the
signature range $f_a\sim10^8$–$10^9$ GeV (line 1851) sits mostly below
the $f_a>10^9$ GeV SN criterion used two paragraphs earlier to define
survival (line 1848); §12.3's D26 range $f_a\simeq0.83$–$2.8\times10^9$
GeV is then described as meeting "$f_a\gtrsim10^9$ GeV" although its
lower edge does not. Fix: quote $\xi_L$ and $\xi_c$ regions separately
everywhere, and mark which bound applies at which $m_a$.

### B4. D26 cosmology package mixes mutually exclusive branches (lines 2885–2919)

The simultaneous substitution claims misalignment abundance
$\sim10^{-3}$ of DM, $\Delta N_{\rm eff}\approx0.027$, and isocurvature
"suppressed by the small dark-matter fraction", alongside the string
branch choice (i) breaking before inflation. These do not hold
simultaneously on one branch: if $U(1)_X$ (and with it the axion's
$U(1)$ origin) breaks before inflation, the axion field is a light
spectator during inflation and isocurvature depends on $H_{\rm inf}/f_a$
and the initial angle — not only on the DM fraction — while the
misalignment abundance becomes initial-angle-dependent rather than the
post-inflationary average implicitly used. If breaking is after
inflation, strings are present and the PTA tension applies. The text
prices branch (i) as a discrete choice but does not re-derive the
axion cosmology on that branch. Fix: state the axion numbers as
post-inflationary-breaking values, and flag the pre-inflationary
branch as requiring $H_{\rm inf}$ and $\theta_i$ inputs (which would
also belong in the ledger discussion).

## C. Presentation-level overstatements

### C1. CKM "relations" in §10.2 are unitarity identities (lines 2240–2245, 2276–2279)

$|V_{ud}|^2+|V_{us}|^2\approx1$ with deviation $\approx-1.0\times10^{-5}$
is $1-|V_{ub}|^2$ by CKM unitarity ($|V_{ub}|^2\approx1.4\times10^{-5}$);
$|V_{cd}|^2+|V_{cs}|^2\approx1$ with deviation $-1.75\times10^{-3}$ is
$1-|V_{cb}|^2$ ($|V_{cb}|^2\approx1.7\times10^{-3}$). Presenting the
deviations' precision as measuring "the length of the asymptotic-safety
scaling regime" that "future precision measurements test" is therefore
misleading as stated: any unitary CKM matrix satisfies these to exactly
the quoted deviations, with no AS input. Whatever [EGH25] actually
claims (presumably a relation among the small elements themselves),
the report's formulation does not distinguish it from unitarity. This
also touches §11's counting of "3 CKM combinations" as predictions:
if two of the combinations are these, they are not predictions. Fix:
state the non-trivial content explicitly or downgrade to cited claim
with the unitarity caveat.

### C2. "Parameter-free held-out prediction" for $m_H$ (lines 2192–2196)

The Shaposhnikov–Wetterich prediction is conditional in the same
sentence ($A_\lambda>0$, desert) and uses measured $m_t$ and gauge
couplings as inputs; "parameter-free" overstates it, and §13.4's "one
retained prediction matched ($m_H$)" inherits the overstatement
without the conditions (which §12.5 does state for the joined model).
Fix: "no free parameter beyond measured SM inputs, conditional on
$A_\lambda>0$ and the desert".

### C3. Component (9) disappears from the global-anomaly enumeration (lines 2750–2855)

Components (1)–(8), (10), (11) are discussed; (9) is never mentioned in
Part II. From the source reports (9) is the B2 tensor-quantization
item, folded into the "undecided remainder", but a reader of REPORT.md
alone sees a numbering gap in what is presented as an exhaustive
decomposition — exactly where completeness is the claim. Fix: one
sentence naming (9) and its disposition.

### C4. $\mu$–$\tau$ layer price omits the branch/ordering selections (lines 2830–2860)

The layer is priced at one discrete input for
$\theta_{23}=45^\circ$, $\delta=\pm90^\circ$. But the prediction is a
disjunction ($\delta=+90^\circ$ or $-90^\circ$), and its testability
is stated to sharpen only once the mass ordering — itself not
predicted by form 2 — is settled. Neither the sign branch nor the
ordering is in the structural ledger. This does not change the
one-for-two arithmetic if the disjunction is accepted as one
prediction, but by the report's own standard (cf. the cosmic-string
disjunction graded "weak" in §12.5 for exactly this reason) the
$\mu$–$\tau$ $\delta$ prediction should carry the same disjunctive
discount in the grading, or the sign should be fixed by an additional
stated choice. Currently §12.5 grades it "strong" without noting the
disjunction that §12.3 itself reports.

### C5. §8.2 lists a definition as an output (lines 1736–1740)

Outputs include "the relation $M_{\rm Pl}=RM_f^2$ between the
fundamental scale $M_f$ and the radius". This is the dimensional-
reduction definition of $M_f$ given $R$ (used as such in §8.4), not a
derived output; listing it among outputs inflates the output column
in the one section whose purpose is honest input/output accounting.
Similarly "the seesaw scale of neutrino masses under the assumption
$M_N\sim M_f$" is an assumption restated. Fix: move both to inputs/
definitions.

## Checked and found consistent (no finding)

- Suppression arithmetic: $0.0091$ vs $28.9$, ratio $3178$,
  $\sim1.2\times10^5$ e-folds, $f_g\simeq30.8$, $G\simeq712$ — mutually
  consistent across §§10.2, 12.3, 12.5, 13.3.
- $M_f$ window, $1/R$ range, $m_D\in[71,174]$ GeV, species scale —
  consistent §§8.3, 12.1–12.3.
- Radion $D$ values 81.7/100.9/54.6, $t\le200$ vs $t\ge1.3\times10^{60}$
  incompatibility, $\alpha=-1/(2\sqrt6)$, suppression $2\times10^4$ —
  consistent §9.3/§13.3 (the $t=41$ vs $43$ coexistence is already
  recorded as a correction in §0.2/D11 and is not re-raised; note only
  that table line 2103 still prints $43\,\rho_\Lambda$).
- §11 counts 28/33/14 and the 9/10 SM19 split arithmetic.
- $\mathbb{Z}_4$ charge table and all-orders forbiddance including
  $\Phi$ insertions (charge $2\bmod4$ never reaches $0$).
- $3\mid N_{\rm gen}$ with QCD asymptotic freedom $N_{\rm gen}\le8$
  ($b_0=11-\tfrac43N_{\rm gen}$) giving $\{3,6\}$.
