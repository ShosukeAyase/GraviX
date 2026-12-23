#!/usr/bin/env python3
"""D49: viability of the two non-SUSY full-cancellation FN assignments.

Independent checks:
 1. Re-enumerate non-SUSY full cancellation (S=0 + cubic/grav cancellable
    with 0-3 RHN, |z|<=5) in the preregistered space; confirm 1507 / 2.
 2. Required O(1) coefficient per observable for both assignments.
 3. Epsilon scan: RMS(eps) and count of order-reproducing assignments.
 4. Texture Monte Carlo: random complex O(1) coefficients in
    Yu_ij ~ c eps^(xi+xj+hu), Yd_ij ~ c eps^(xi+yj+hd),
    Ye_ij ~ c eps^(yi+xj+hd); singular values, CKM angles, delta, J.
    Two coefficient priors: log-uniform magnitude in [1/3,3],
    lognormal magnitude with sigma=0.5 dex. Uniform phases.
"""
import itertools, json, math
import numpy as np

rng = np.random.default_rng(20261224)
OBS = {  # PDG round numbers as in CHARGE_ENUMERATION.md
    "mu/mt": 0.0022/172.7, "mc/mt": 1.27/172.7,
    "md/mb": 0.0047/4.18, "ms/mb": 0.093/4.18,
    "me/mtau": 0.000511/1.777, "mmu/mtau": 0.10566/1.777,
    "mb/mt": 4.18/172.7, "mtau/mt": 1.777/172.7,
    "s12": 0.225, "s23": 0.041, "s13": 0.0037,
}
KEYS = list(OBS)

def exponents(x, y, hd):
    return [2*(x[0]-x[2]), 2*(x[1]-x[2]),
            (x[0]+y[0])-(x[2]+y[2]), (x[1]+y[1])-(x[2]+y[2]),
            (x[0]+y[0])-(x[2]+y[2]), (x[1]+y[1])-(x[2]+y[2]),
            (x[2]+y[2]+hd), (x[2]+y[2]+hd),
            x[0]-x[1], x[1]-x[2], x[0]-x[2]]

def rms_dex(exps, eps):
    return math.sqrt(np.mean([(e*math.log10(eps)-math.log10(OBS[k]))**2
                              for e, k in zip(exps, KEYS)]))

# ---- 1. re-enumeration (non-SUSY: S=0; cubic/grav via 0-3 RHN) ----
triples = [t for t in itertools.combinations_with_replacement(range(-5, 6), 3)]
triples = [tuple(reversed(t)) for t in triples]  # descending
xs = [t for t in triples if abs(-2*t[2]) <= 5]
# RHN cancellability: need sum z = -Agrav_matter, sum z^3 = -Acubic_matter
zsets = [()]
for n in (1, 2, 3):
    zsets += list(itertools.combinations_with_replacement(range(-5, 6), n))
zmap = {}
for z in zsets:
    zmap.setdefault((sum(z), sum(v**3 for v in z)), []).append(z)

def count_pass(eps):
    total = 0; passing = []
    for x in xs:
        hu = -2*x[2]
        for y in triples:
            if sum(3*x[i]+y[i] for i in range(3)) != 0:
                continue
            agrav = 10*sum(x) + 5*sum(y)
            acub = 10*sum(v**3 for v in x) + 5*sum(v**3 for v in y)
            if (-agrav, -acub) not in zmap:
                continue
            for hd in range(-5, 6):
                total += 1
                r = rms_dex(exponents(x, y, hd), eps)
                if r < 0.5:
                    passing.append((x, y, hu, hd, round(r, 4)))
    return total, passing

res = {}
for eps in (0.15, 0.22, 0.30):
    tot, pas = count_pass(eps)
    res[f"count_eps{eps}"] = {"total": tot, "passing": pas}
    print(eps, tot, pas)

# ---- 2. required coefficients ----
for hd in (5, 4):
    exps = exponents((2, 0, -2), (0, 0, 0), hd)
    req = {k: OBS[k] / 0.22**e for k, e in zip(KEYS, exps)}
    res[f"required_coeff_hd{hd}"] = {k: round(v, 3) for k, v in req.items()}
    print("hd", hd, "exponents", exps)
    print("  required c:", {k: round(v, 2) for k, v in req.items()})
    print("  max |log10 c| =", round(max(abs(math.log10(v)) for v in req.values()), 3))

# ---- 3. epsilon scan for the two assignments ----
scan = {}
for hd in (5, 4):
    exps = exponents((2, 0, -2), (0, 0, 0), hd)
    grid = np.linspace(0.05, 0.60, 1101)
    vals = [rms_dex(exps, e) for e in grid]
    ok = grid[np.array(vals) < 0.5]
    i = int(np.argmin(vals))
    scan[f"hd{hd}"] = {"rms_at_0.22": round(rms_dex(exps, 0.22), 4),
                       "best_eps": round(float(grid[i]), 3),
                       "best_rms": round(float(vals[i]), 4),
                       "eps_range_rms_lt_0.5": [round(float(ok.min()), 3),
                                                round(float(ok.max()), 3)] if len(ok) else None}
    print("scan hd", hd, scan[f"hd{hd}"])
res["eps_scan"] = scan

# ---- 4. texture Monte Carlo ----
x = np.array([2, 0, -2]); y = np.array([0, 0, 0]); hu = 4; EPS = 0.22
def rand_coeff(shape, prior):
    if prior == "loguniform":
        mag = 10**rng.uniform(-math.log10(3), math.log10(3), shape)
    else:
        mag = 10**rng.normal(0, 0.5, shape)
    return mag * np.exp(1j*rng.uniform(0, 2*np.pi, shape))

def texture(prior, hd, n=40000):
    Eu = x[:, None] + x[None, :] + hu
    Ed = x[:, None] + y[None, :] + hd
    Ee = y[:, None] + x[None, :] + hd
    out = []
    for _ in range(n):
        Yu = rand_coeff((3, 3), prior) * EPS**Eu
        Yd = rand_coeff((3, 3), prior) * EPS**Ed
        Ye = rand_coeff((3, 3), prior) * EPS**Ee
        def svd_sorted(Y):
            U, s, Vh = np.linalg.svd(Y)
            idx = np.argsort(s)  # ascending mass
            return U[:, idx], s[idx]
        Uu, su = svd_sorted(Yu); Ud, sd = svd_sorted(Yd); Ue, se = svd_sorted(Ye)
        V = Uu.conj().T @ Ud
        # rephase to standard form for delta: use Jarlskog + angles from |V|
        s13 = abs(V[0, 2]); s12 = abs(V[0, 1])/math.sqrt(max(1-s13**2, 1e-12))
        s23 = abs(V[1, 2])/math.sqrt(max(1-s13**2, 1e-12))
        J = abs(np.imag(V[0, 0]*V[1, 1]*np.conj(V[0, 1])*np.conj(V[1, 0])))
        pred = [su[0]/su[2], su[1]/su[2], sd[0]/sd[2], sd[1]/sd[2],
                se[0]/se[2], se[1]/se[2], sd[2]/su[2], se[2]/su[2],
                s12, s23, s13]
        rms = math.sqrt(np.mean([(math.log10(p)-math.log10(OBS[k]))**2
                                 for p, k in zip(pred, KEYS)]))
        out.append((rms, s12, s23, s13, J, sd[2]/su[2]))
    a = np.array(out)
    return {
        "frac_rms_lt_0.5": round(float(np.mean(a[:, 0] < 0.5)), 4),
        "median_rms": round(float(np.median(a[:, 0])), 3),
        "s12_median": round(float(np.median(a[:, 1])), 4),
        "frac_s12_within_factor2_of_0.225": round(float(np.mean((a[:, 1] > 0.1125) & (a[:, 1] < 0.45))), 4),
        "s23_median": round(float(np.median(a[:, 2])), 4),
        "s13_median": round(float(np.median(a[:, 3])), 5),
        "J_median": float(np.median(a[:, 4])),
        "frac_J_within_factor3_of_3.1e-5": round(float(np.mean((a[:, 4] > 1.0e-5) & (a[:, 4] < 9.3e-5))), 4),
    }

for prior in ("loguniform", "lognormal0.5dex"):
    for hd in (5, 4):
        r = texture(prior, hd)
        res[f"mc_{prior}_hd{hd}"] = r
        print(prior, "hd", hd, r)

with open("nonsusy_fn_viability_results.json", "w") as f:
    json.dump(res, f, indent=1, default=str)
print("written nonsusy_fn_viability_results.json")
