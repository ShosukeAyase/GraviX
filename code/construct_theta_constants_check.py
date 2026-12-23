#!/usr/bin/env python3
"""C18 check: Theta_i correspondence-table constants and B^{L,c} counting.

Exact rational arithmetic where possible. Verifies:
1. C16 table inconsistency (factor 2 and c <-> 1/c) and the corrected table.
2. Theta_i = c * (K_i/90.25)^2 from xi = 9.5/sqrt(K).
3. Convention-invariant ratio Theta_L/Theta_c = (xi_c/xi_L)^4.
4. Degree-of-freedom counting: non-chiral 2-form in 6d = 6, self-dual = 3;
   zero-mode pseudoscalars per tensor: non-chiral 2, self-dual 1.
5. ** on 3-forms in 6d Lorentzian signature = +1 (self-duality possible).
"""
from fractions import Fraction
import json
import math

results = {}

# --- 1. Table consistency -------------------------------------------------
# Definition (C16): Gamma > int[-(Theta/2) h^*h + beta^Z], beta=b, GS coeff 1.
# C11 ansatz: -(1/(2 D^2)) H^*H + B^X4. GS-coefficient matching B=beta, H=h
# gives Theta/2 = 1/(2 D^2), i.e. Theta = 1/D^2.
# C16 table claimed Theta = 1/(2 D^2) and D = sqrt(c/2) xi^2, with
# Theta = c xi^-4. Substituting: Theta = 1/(2 * (c/2) xi^4) = 1/(c xi^4),
# which equals c xi^-4 only if c^2 = 1. Inconsistent for general c.
# Corrected: Theta = 1/D^2 and Theta = c xi^-4  =>  D = xi^2/sqrt(c).
for c in [Fraction(1, 3), Fraction(2), Fraction(7, 5)]:
    xi = Fraction(3)
    theta_def = c / xi**4
    d_c16_sq = c / 2 * xi**4            # (sqrt(c/2) xi^2)^2
    theta_c16_table = 1 / (2 * d_c16_sq)
    assert theta_c16_table == 1 / (c * xi**4)
    assert theta_c16_table != theta_def  # c <-> 1/c inconsistency
    d_corr_sq = xi**4 / c                # (xi^2/sqrt(c))^2
    assert 1 / d_corr_sq == theta_def    # corrected table consistent
results["c16_table_inconsistent"] = True
results["corrected_table_consistent"] = True
results["factor2"] = "Theta = 1/Delta_C11^2 (not 1/(2 Delta_C11^2))"

# Kinetic-form conversion check: -(1/12) H_mnr H^mnr dvol = -(1/2) H^*H
# because H^*H = (1/3!) H_mnr H^mnr dvol. So a_FPT = 1 in -(a/2) H^*H.
assert Fraction(1, 12) == Fraction(1, 2) * Fraction(1, 6)
results["a_FPT_in_minus_a_over_2_convention"] = 1

# --- 2. Theta vs K ---------------------------------------------------------
# xi = Delta R, K = (9.5/xi)^2  =>  xi^-4 = (K/90.25)^2 exactly (9.5^2=90.25).
assert Fraction(95, 10) ** 2 == Fraction(9025, 100)
for K in [Fraction(1, 2), Fraction(3), Fraction(30)]:
    xi_sq = Fraction(9025, 100) / K
    assert 1 / xi_sq**2 == (K / Fraction(9025, 100)) ** 2
results["theta_eq_c_times_K_over_90p25_squared"] = True

# --- 3. Convention-invariant ratio ------------------------------------------
xi_L, xi_c = 2.0, 20.0
ratio = (xi_c / xi_L) ** 4
for c in [0.01, 1.0, 37.0]:
    assert math.isclose((c * xi_L**-4) / (c * xi_c**-4), ratio)
results["theta_ratio_c_independent"] = ratio

# Illustrative Theta ranges at the c=1 convention (NOT a determination of c):
# xi_L in [1.7,5.5], xi_c in [6.9,295] (signature-domain separated ranges).
results["theta_L_range_c1_convention"] = [5.5**-4, 1.7**-4]
results["theta_c_range_c1_convention"] = [295.0**-4, 6.9**-4]
# A factor-2 error in Theta shifts inferred xi by 2^(1/4).
results["xi_shift_from_factor2_in_theta"] = 2 ** 0.25

# --- 4/5. Tensor counting ---------------------------------------------------
# Massless p-form in d=6: dof = C(d-2, p). p=2: C(4,2)=6. Self-dual: half = 3.
assert math.comb(4, 2) == 6
# ** on p-forms: (-1)^(p(d-p)) * sign(det g); d=6, p=3, Lorentzian sign=-1.
star_star = (-1) ** (3 * 3) * (-1)
assert star_star == 1
results["star_star_3form_6d_lorentzian"] = star_star
results["dof_nonchiral_2form"] = 6
results["dof_selfdual_2form"] = 3
# Zero modes on T^2/Z2 (standard assignment): {0123} dual scalar + {56}
# scalar per non-chiral tensor = 2; self-duality relates the two = 1.
results["pseudoscalars_two_tensors_nonchiral"] = 4
results["pseudoscalars_two_tensors_selfdual"] = 2
# DEP tensor coefficient (C16/D64): non-chiral B_m=+72 each, two tensors.
results["tensor_Bm_total_nonchiral"] = 2 * 72

print(json.dumps(results, indent=2))
