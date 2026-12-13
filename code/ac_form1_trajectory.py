#!/usr/bin/env python3
"""
A x C connection, Form 1 (A priority: Majorana + seesaw).
Finite-interval RG trajectory of y_nu from M_Pl to M_f in [1e14, 3e14] GeV,
using the Route C fixed-point setup (Eichhorn-Held form, as in
route_c_stability_matrix.py): one-loop SM Yukawa beta functions plus
universal gravity term -f_y Y, beta_gi = b0_i g_i^3/(16 pi^2) - f_g g_i.

Key structural fact: beta_{Y_nu} is multiplicative in Y_nu, and Y_nu* = 0 at
the fixed point, so an exactly fixed-point initial condition gives
y_nu = 0 at all scales.  Form 1 therefore requires a nonzero UV boundary
value y_nu(M_Pl); this script quantifies (i) the suppression factor over
the finite interval, (ii) the required y_nu(M_Pl) for the Route A target
m_D in [71, 123] GeV at M_f, (iii) sensitivity to f_g, r, branch, and to
gravitational decoupling below M_Pl.

Variants for the gravity term on [M_f, M_Pl]:
  const : f_g, f_y constant (upper bound on suppression; AS regime extended
          over the whole interval)
  decpl : f( mu ) = f * (mu/M_Pl)^2 (gravitational decoupling below M_Pl)

Diagonal approximation: third-generation y_t, y_b, y_tau, y_nu (largest
eigenvalue) plus gauge couplings; tau = 3(y_t^2+y_b^2)+y_tau^2+y_nu^2
(light generations neglected in tau, consistent with Route C setup).
Initial conditions at M_Pl: gauge and y_t, y_b at fixed-point values
(g3=g2=0, gY^2=G, y_t^2=G*xu, y_b^2=G*xd), y_tau=0, y_nu = y_nu0 (scan).
"""
import json
import os

import numpy as np
from scipy.integrate import solve_ivp

M_PL = 1.22e19
V_OVER_SQRT2 = 246.22 / np.sqrt(2.0)  # 174.1 GeV; m_D = y_nu * this
B0 = np.array([-7.0, -19.0 / 6.0, 41.0 / 6.0])  # g3, g2, gY
# gauge coefficients (g3^2, g2^2, gY^2) per sector
GC = {"u": (8.0, 9 / 4, 17 / 12), "d": (8.0, 9 / 4, 5 / 12),
      "e": (0.0, 9 / 4, 15 / 4), "nu": (0.0, 9 / 4, 3 / 4)}


def fp_values(f_g, r, with_down):
    G = 16 * np.pi**2 * f_g * 6.0 / 41.0
    if with_down:
        xd = (r - 1.0 / 12.0) / 6.0
        xu = xd + 1.0 / 3.0
    else:
        xu = (r + 17.0 / 12.0) / 4.5
        xd = 0.0
    return G, xu, xd


def rhs_factory(f_g, r, variant):
    f_y = r * 6.0 * f_g / 41.0

    def rhs(t, v):
        # t = ln(mu/M_Pl), t in [ln(M_f/M_Pl), 0]; integrate downward
        g = v[:3]
        yt, yb, ytau, ynu = v[3:]
        scale = 1.0 if variant == "const" else np.exp(2 * t)
        fg, fy = f_g * scale, f_y * scale
        dg = B0 * g**3 / (16 * np.pi**2) - fg * g
        tau = 3 * (yt**2 + yb**2) + ytau**2 + ynu**2
        out = list(dg)
        # (y, sector, partner_y, self-coef sign structure of bracket)
        # bracket_s = 1.5*(y_s^2 - y_partner^2) + tau - gauge_s ; beta = y*bracket/(16pi^2) - f_y y
        for y, s, yp in [(yt, "u", yb), (yb, "d", yt),
                         (ytau, "e", ynu), (ynu, "nu", ytau)]:
            gauge = sum(c * gi**2 for c, gi in zip(GC[s], g))
            bracket = 1.5 * (y**2 - yp**2) + tau - gauge
            out.append(y * bracket / (16 * np.pi**2) - fy * y)
        return out

    return rhs


def run(f_g, r, with_down, variant, m_f, ynu0):
    G, xu, xd = fp_values(f_g, r, with_down)
    v0 = [0.0, 0.0, np.sqrt(G), np.sqrt(G * xu), np.sqrt(G * max(xd, 0.0)),
          0.0, ynu0]
    t_end = np.log(m_f / M_PL)
    sol = solve_ivp(rhs_factory(f_g, r, variant), (0.0, t_end), v0,
                    rtol=1e-10, atol=1e-13)
    v = sol.y[:, -1]
    return {"g": [float(x) for x in v[:3]], "yt": float(v[3]),
            "yb": float(v[4]), "ytau": float(v[5]), "ynu": float(v[6])}


def required_ynu0(f_g, r, with_down, variant, m_f, ynu_target):
    """Bisection on ynu0 (monotone map)."""
    lo, hi = 0.0, 3.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if run(f_g, r, with_down, variant, m_f, mid)["ynu"] < ynu_target:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def main():
    targets = {"mD71": 71.0 / V_OVER_SQRT2, "mD123": 123.0 / V_OVER_SQRT2}
    results = {"M_Pl": M_PL, "v_over_sqrt2_GeV": float(V_OVER_SQRT2),
               "ynu_targets": targets, "cases": []}
    cases = []
    for variant in ["const", "decpl"]:
        for f_g in [1e-3, 9.7e-3, 5e-2, 0.1]:
            cases.append((variant, f_g, 0.2, True))
    cases += [("const", 9.7e-3, r, r > 1 / 12) for r in [-0.5, 0.0, 0.5, 1.0, 2.0]]
    cases += [("const", 9.7e-3, 0.2, False)]
    for variant, f_g, r, with_down in cases:
        for m_f in [1e14, 3e14]:
            # suppression factor at small ynu0 (linear regime) and at O(1)
            small = run(f_g, r, with_down, variant, m_f, 1e-3)["ynu"] / 1e-3
            one = run(f_g, r, with_down, variant, m_f, 1.0)
            req = {k: required_ynu0(f_g, r, with_down, variant, m_f, tv)
                   for k, tv in targets.items()}
            row = {"variant": variant, "f_g": f_g, "r": r,
                   "with_down": with_down, "M_f": m_f,
                   "efolds": float(np.log(M_PL / m_f)),
                   "suppression_linear": float(small),
                   "ynu_at_Mf_from_ynu0_1": one["ynu"],
                   "yt_at_Mf": one["yt"], "yb_at_Mf": one["yb"],
                   "required_ynu0": req}
            results["cases"].append(row)
            print(f"{variant} f_g={f_g:g} r={r:g} down={with_down} "
                  f"Mf={m_f:.0e} supp={small:.4f} ynu(1)->{one['ynu']:.4f} "
                  f"req71={req['mD71']:.4f} req123={req['mD123']:.4f}")
    # eigenvalue check: lambda_phys for y_nu at benchmark
    f_g, r = 9.7e-3, 0.2
    G, xu, xd = fp_values(f_g, r, True)
    unit = G / (16 * np.pi**2)
    results["benchmark_eigen"] = {
        "f_g": f_g, "r": r, "G": float(G), "unit_G_over_16pi2": float(unit),
        "lambda_ynu_phys_per_efold": float(unit / 6.0),
        "efolds_Mpl_to_1e14": float(np.log(M_PL / 1e14)),
        "linear_suppression_estimate": float(
            np.exp(-unit / 6.0 * np.log(M_PL / 1e14)))}
    print("benchmark eigen:", results["benchmark_eigen"])
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "ac_form1_results.json")
    with open(out, "w") as fh:
        json.dump(results, fh, indent=1)
    print("wrote", out)


if __name__ == "__main__":
    main()
