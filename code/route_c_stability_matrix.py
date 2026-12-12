#!/usr/bin/env python3
"""
Route C: stability matrix of the full-generation Yukawa system at the
asymptotically safe fixed point (GraviX).

Setup (literature premises, cited in ROUTE_C_STABILITY_MATRIX.md):
  - One-loop SM Yukawa matrix beta functions (Machacek-Vaughn form) plus a
    universal gravity-induced term -f_y * Y for each Yukawa matrix, and
    beta_{g_i} = b0_i g_i^3/(16 pi^2) - f_g g_i  (Eichhorn-Held,
    arXiv:1803.04027, eqs. (1) and (3), extended to all generations and
    to matrix form).
  - Fixed point: g3* = g2* = 0, gY*^2 = 16 pi^2 f_g / b0Y, b0Y = 41/6.
  - Dimensionless variables: Yhat = Y / sqrt(G), ghat = g / sqrt(G),
    G = gY*^2, r = 16 pi^2 f_y / G = 41 f_y / (6 f_g).
    Eigenvalues below are in units of G/(16 pi^2); physical eigenvalues
    lambda_phys = eig * G/(16 pi^2).  Relevant = lambda < 0
    (IR-repulsive, free parameter), irrelevant = lambda > 0 (predicted),
    marginal = lambda = 0.

Physical branch: only the third-generation up (and, for r > 1/12, down)
Yukawa eigenvalue is nonzero at the fixed point; all other diagonal
entries vanish.  This is the branch connected to Eichhorn-Held's
top/bottom fixed point.  Other fixed-point branches exist and are not
selected by the fixed point itself (see report).

Outputs: route_c_stability_results.json next to this script.
"""
import json
import os

import numpy as np

B0 = {"g3": -7.0, "g2": -19.0 / 6.0, "gY": 41.0 / 6.0}
# gauge coefficients in Yukawa brackets: (g3^2, g2^2, gY^2)
GAUGE_COEF = {
    "u": (8.0, 9.0 / 4.0, 17.0 / 12.0),
    "d": (8.0, 9.0 / 4.0, 5.0 / 12.0),
    "e": (0.0, 9.0 / 4.0, 15.0 / 4.0),
    "nu": (0.0, 9.0 / 4.0, 3.0 / 4.0),
}
SECTORS = ["u", "d", "e", "nu"]
PARTNER = {"u": "d", "d": "u", "e": "nu", "nu": "e"}
WEIGHT = {"u": 3.0, "d": 3.0, "e": 1.0, "nu": 1.0}


def unpack(v, complex_):
    g = v[:3]
    mats = []
    if complex_:
        for k in range(4):
            seg = v[3 + k * 18: 3 + (k + 1) * 18]
            mats.append((seg[:9] + 1j * seg[9:]).reshape(3, 3))
    else:
        for k in range(4):
            mats.append(v[3 + k * 9: 3 + (k + 1) * 9].reshape(3, 3).astype(complex))
    return g, dict(zip(SECTORS, mats))


def beta(v, r, complex_=False):
    """Dimensionless beta functions, scaled by 16 pi^2 / G."""
    g, Y = unpack(v, complex_)
    tau = sum(WEIGHT[s] * np.trace(Y[s].conj().T @ Y[s]).real for s in SECTORS)
    out = [B0["g3"] * g[0] ** 3 - B0["gY"] * g[0],
           B0["g2"] * g[1] ** 3 - B0["gY"] * g[1],
           B0["gY"] * g[2] ** 3 - B0["gY"] * g[2]]
    for s in SECTORS:
        c3, c2, cY = GAUGE_COEF[s]
        gauge = c3 * g[0] ** 2 + c2 * g[1] ** 2 + cY * g[2] ** 2
        bracket = (1.5 * (Y[s].conj().T @ Y[s]
                          - Y[PARTNER[s]].conj().T @ Y[PARTNER[s]])
                   + (tau - r - gauge) * np.eye(3))
        M = Y[s] @ bracket
        if complex_:
            out += list(M.real.ravel()) + list(M.imag.ravel())
        else:
            out += list(M.real.ravel())
    return np.array(out, dtype=float)


def jacobian(v, r, complex_=False, eps=1e-6):
    n = len(v)
    J = np.zeros((n, n))
    for j in range(n):
        vp = v.copy(); vp[j] += eps
        vm = v.copy(); vm[j] -= eps
        J[:, j] = (beta(vp, r, complex_) - beta(vm, r, complex_)) / (2 * eps)
    return J


def fixed_point(r, with_down, complex_=False):
    """Physical branch: Yu33 != 0; Yd33 != 0 iff with_down (requires r > 1/12)."""
    if with_down:
        xd = (r - 1.0 / 12.0) / 6.0
        xu = xd + 1.0 / 3.0
    else:
        xu = (r + 17.0 / 12.0) / 4.5
        xd = 0.0
    n = 75 if complex_ else 39
    v = np.zeros(n)
    v[2] = 1.0  # gYhat = 1
    if complex_:
        v[3 + 8] = np.sqrt(xu)
        v[3 + 18 + 8] = np.sqrt(max(xd, 0.0))
    else:
        v[11] = np.sqrt(xu)
        v[20] = np.sqrt(max(xd, 0.0))
    return v, xu, xd


def spectrum(r, with_down, complex_):
    v, xu, xd = fixed_point(r, with_down, complex_)
    resid = np.max(np.abs(beta(v, r, complex_)))
    ev = np.linalg.eigvals(jacobian(v, r, complex_))
    evr = np.sort(ev.real)
    tol = 1e-6
    return {
        "r": r, "with_down": with_down, "complex": complex_,
        "xu_dimless": xu, "xd_dimless": xd,
        "beta_residual_max": float(resid),
        "n_relevant": int(np.sum(evr < -tol)),
        "n_irrelevant": int(np.sum(evr > tol)),
        "n_marginal": int(np.sum(np.abs(evr) <= tol)),
        "eigenvalues_dimless": [float(x) for x in evr],
        "max_imag_part": float(np.max(np.abs(ev.imag))),
    }


def diagonal_sector(r, with_down):
    """Eigenvalue signs for the 12 diagonal Yukawa entries (mass directions)."""
    v, xu, xd = fixed_point(r, with_down, complex_=False)
    tau = 3 * xu + 3 * xd
    out = {}
    # zero entries: eigenvalue = bracket value; nonzero entries from 2x2 block
    for s in SECTORS:
        c = GAUGE_COEF[s][2]  # gYhat = 1, g3 = g2 = 0
        out[s] = [float(tau - r - c)] * 3
    # overwrite third generation u/d with the coupled-block eigenvalues
    # d beta_yi / d yi block for (yu3, yd3), dimensionless
    yu, yd = np.sqrt(xu), np.sqrt(max(xd, 0.0))
    if with_down:
        # B_u = 1.5(xu-xd)+tau-r-17/12 = 0 ; B_d = 0 at FP
        J = np.array([[yu * (3 * yu + 6 * yu), yu * (-3 * yd + 6 * yd)],
                      [yd * (-3 * yu + 6 * yu), yd * (3 * yd + 6 * yd)]])
        ev = np.sort(np.linalg.eigvals(J).real)
        out["u"][2] = float(ev[1])
        out["d"][2] = float(ev[0])
    else:
        out["u"][2] = float(9 * xu)  # yu * dB_u/dyu, B_u = 0 at FP
    return out


def physical_rank(r=0.2, seed=0):
    """Rank of the map from relevant directions to physical invariants
    (12 singular values + |CKM| entries; PMNS excluded because Yn = 0 at
    the fixed point makes PMNS undefined there).  Gauge directions included.
    """
    rng = np.random.default_rng(seed)
    v, _, _ = fixed_point(r, True, complex_=True)
    J = jacobian(v, r, complex_=True)
    ev, vec = np.linalg.eig(J)
    order = np.argsort(ev.real)
    ev, vec = ev[order], vec[:, order]
    rel = [i for i in range(75) if ev[i].real < -1e-6]
    R = np.real(vec[:, rel])
    t = 1.0  # e-folds of linear IR flow

    def point(coef):
        return v + R @ (coef * np.exp(-ev[rel].real * t))

    def invariants(vv):
        _, Y = unpack(vv, True)
        vals, left = [], []
        for s in SECTORS:
            U, sv, _ = np.linalg.svd(Y[s])
            vals += list(sv)
            left.append(U)
        vals += list(np.abs(left[0].conj().T @ left[1]).ravel())
        return np.array(vals)

    coef = rng.normal(size=len(rel)) * 0.01
    base = invariants(point(coef))
    Jac = np.zeros((len(base), len(coef)))
    for j in range(len(coef)):
        dc = np.zeros(len(coef)); dc[j] = 1e-6
        Jac[:, j] = (invariants(point(coef + dc))
                     - invariants(point(coef - dc))) / 2e-6
    sv = np.linalg.svd(Jac, compute_uv=False)
    return {
        "n_relevant_entry_directions": len(rel),
        "rank_masses_plus_ckm": int(np.sum(sv > 1e-3)),
        "singular_values": [float(x) for x in sv],
    }


def main():
    results = {"scan": [], "diagonal": {}, "physical_rank": physical_rank()}
    for r in [-0.5, 0.0, 1.0 / 12.0, 0.2, 0.5, 1.0, 2.0]:
        for with_down in ([False, True] if r > 1.0 / 12.0 else [False]):
            for cx in (False, True):
                results["scan"].append(spectrum(r, with_down, cx))
        results["diagonal"][str(round(r, 4))] = diagonal_sector(
            r, with_down=(r > 1.0 / 12.0))
    # benchmark physical values: f_g = 9.7e-3 (Eichhorn-Held), r = 0.2
    f_g = 9.7e-3
    G = 16 * np.pi ** 2 * f_g * 6.0 / 41.0
    results["benchmark"] = {
        "f_g": f_g, "gY_star": float(np.sqrt(G)), "G": float(G),
        "eigenvalue_unit_G_over_16pi2": float(G / (16 * np.pi ** 2)),
        "r": 0.2, "f_y": float(0.2 * 6 * f_g / 41.0),
        "yt_star": float(np.sqrt(G * fixed_point(0.2, True)[1])),
        "yb_star": float(np.sqrt(G * fixed_point(0.2, True)[2])),
    }
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "route_c_stability_results.json")
    with open(out, "w") as fh:
        json.dump(results, fh, indent=1)
    for row in results["scan"]:
        print(f"r={row['r']:+.4f} down={row['with_down']} complex={row['complex']} "
              f"rel={row['n_relevant']} irr={row['n_irrelevant']} "
              f"marg={row['n_marginal']} resid={row['beta_residual_max']:.2e}")
    print("diagonal r=0.2:", results["diagonal"]["0.2"])
    print("physical rank:", results["physical_rank"]["rank_masses_plus_ckm"],
          "of", results["physical_rank"]["n_relevant_entry_directions"],
          "relevant entry directions")
    print("benchmark:", results["benchmark"])
    print("wrote", out)


if __name__ == "__main__":
    main()
