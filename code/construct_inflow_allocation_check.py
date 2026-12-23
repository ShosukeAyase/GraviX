#!/usr/bin/env python3
"""Exact rational check for CONSTRUCT_INFLOW_ALLOCATION.md (chunk C7).

Allocation coefficient: orbifold projection 1/2 times fixed-point
localization denominator 1/(1-(-1)) = 1/2, giving kappa = 1/4.
Fermion eta allocation per fixed point: kappa * n_d/2, n_d = 4*N_gen.
GS variation allocation for the Witten test background (A=0, B=0,
large SU(2) gauge transformation constant in internal directions):
total variation 0, hence per-fixed-point allocation 0.
"""
from fractions import Fraction
import json

kappa = Fraction(1, 2) * Fraction(1, 1 - (-1))
rows = []
for n_gen in (1, 3, 6):
    n_d = 4 * n_gen
    eta_zero = Fraction(n_d, 2)
    eta_fp = kappa * eta_zero
    rows.append({
        "N_gen": n_gen,
        "n_d": n_d,
        "eta_zero": str(eta_zero),
        "eta_per_fixed_point": str(eta_fp),
        "eta_per_fixed_point_mod1": str(eta_fp % 1),
        "sum_over_4_fixed_points": str(4 * eta_fp),
        "gs_variation_total_witten_test": "0",
        "gs_variation_per_fixed_point": "0",
        "global_phase_fermion": "+1" if eta_zero.denominator == 1 else "-1",
        "global_phase_gs": "+1",
    })

result = {
    "kappa_projection_factor": "1/2",
    "kappa_localization_denominator": "1/(1-(-1)) = 1/2",
    "kappa": str(kappa),
    "rows": rows,
    "representative_shift_per_fixed_point_for_integer_n": "n/4",
}
print(json.dumps(result, indent=2))
with open("construct_inflow_allocation_results.json", "w") as f:
    json.dump(result, f, indent=2)
