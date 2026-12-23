"""C16 check: heat-kernel coefficients for p-forms inserted into DEP d=6 beta functions.

Mapping (derived in CONSTRUCT_FRG_TENSOR.md):
  bracket_matter = -24*d * a1_eff/R
  inside_matter  = 4*(d+2) * a0_eff
verified against scalar / Dirac / vector coefficients of C11 script.
p-form gauge field: Gamma = sum_q (1/2)(-1)^(p-q)(p-q+1) Tr log Delta_q
  a0(Delta_q) = C(d,q)
  a1(Delta_q)/R = C(d,q)/6 - C(d-2,q-1)
Self-dual tensor in d=6: half of non-chiral (real part).
"""
import json
from math import comb, gamma, pi
import mpmath as mp

mp.mp.dps = 30

def a0_a1_pform(d, p):
    a0 = mp.mpf(0); a1 = mp.mpf(0)
    for q in range(p + 1):
        coeff = mp.mpf(1) / 2 * (-1) ** (p - q) * (p - q + 1)
        a0_q = comb(d, q)
        a1_q = mp.mpf(comb(d, q)) / 6 - (comb(d - 2, q - 1) if q >= 1 else 0)
        a0 += coeff * a0_q
        a1 += coeff * a1_q
    return a0, a1

def matter_coeffs(d, NS, ND, NV, NT_nonchiral=0, NT_selfdual=0):
    """Return (bracket_matter, inside_matter) in C11/DEP conventions."""
    s = 2 ** (d // 2)
    # a0_eff, a1_eff per field
    fields = [
        (NS, mp.mpf(1) / 2, mp.mpf(1) / 12),                 # real scalar
        (ND, -mp.mpf(s) / 2, mp.mpf(s) / 24),               # Dirac
        (NV, mp.mpf(d - 2) / 2, mp.mpf(d - 8) / 12),         # vector
    ]
    a0t, a1t = a0_a1_pform(d, 2)
    fields.append((NT_nonchiral, a0t, a1t))
    fields.append((NT_selfdual, a0t / 2, a1t / 2))
    a0 = sum(n * x for n, x, y in fields)
    a1 = sum(n * y for n, x, y in fields)
    bracket = -24 * d * a1
    inside = 4 * (d + 2) * a0
    return bracket, inside, a0, a1

def betas(d, bracket_m, inside_m, G, L):
    prefG = 4 * mp.pi / (3 * d * (4 * mp.pi) ** (d / 2) * mp.gamma(d / 2))
    grav = d * (5 * d - 7) * d + 4 * (d + 6) * d
    bracket = grav / (1 - 2 * L) + bracket_m
    bG = (d - 2) * G - prefG * G ** 2 * bracket
    prefL = 8 * mp.pi / ((4 * mp.pi) ** (d / 2) * d * (d + 2) * mp.gamma(d / 2))
    inside = d * (d + 1) * (d + 2) / (1 - 2 * L) - 4 * d * (d + 2) + inside_m
    bL = -2 * L + prefL * G * inside - prefG * G * L * bracket
    return bG, bL

def scan(d, bracket_m, inside_m, Lmin=-100, Lmax=100):
    import numpy as np
    prefG = 4 * pi / (3 * d * (4 * pi) ** (d / 2) * gamma(d / 2))
    grav = d * (5 * d - 7) * d + 4 * (d + 6) * d
    prefL = 8 * pi / ((4 * pi) ** (d / 2) * d * (d + 2) * gamma(d / 2))
    bm = float(bracket_m); im = float(inside_m)
    def val(L):
        den = grav / (1 - 2 * L) + bm
        if den == 0: return None, None
        G = (d - 2) / (prefG * den)
        if G <= 0: return None, None
        inside = d * (d + 1) * (d + 2) / (1 - 2 * L) - 4 * d * (d + 2) + im
        return G, -2 * L + prefL * G * inside - prefG * G * L * den
    roots = []; prev = None
    for L in np.linspace(Lmin, Lmax, 400001):
        if abs(1 - 2 * L) < 0.01:
            prev = None; continue
        G, v = val(L)
        if v is None:
            prev = None; continue
        if prev and prev[1] * v < 0 and abs(v) < 100 and abs(prev[1]) < 100:
            lo, hi = prev[0], L
            for _ in range(80):
                mid = (lo + hi) / 2
                _, vm = val(mid)
                if prev[1] * vm <= 0: hi = mid
                else: lo = mid; prev = (mid, vm)
            r = (lo + hi) / 2
            roots.append([float(val(r)[0]), float(r)])
        prev = (L, v)
    return roots

def perturbative(d, bracket_m, inside_m):
    # C11 leading-order formal FP: bracket/inside evaluated at L=0,
    # beta_G=(d-2)G-prefG*G^2*bracket0, beta_L=-2L+prefL*G*inside0
    prefG = float(4 * pi / (3 * d * (4 * pi) ** (d / 2) * gamma(d / 2)))
    grav = d * (5 * d - 7) * d + 4 * (d + 6) * d
    prefL = float(8 * pi / ((4 * pi) ** (d / 2) * d * (d + 2) * gamma(d / 2)))
    inside0 = d * (d + 1) * (d + 2) - 4 * d * (d + 2) + float(inside_m)
    bracket0 = grav + float(bracket_m)
    Gstar = (d - 2) / (prefG * bracket0) if bracket0 != 0 else None
    Lstar = prefL * Gstar * inside0 / 2 if Gstar is not None else None
    return {'bracket0': bracket0, 'inside0': inside0,
            'leading_order_Gstar': Gstar, 'leading_order_Lstar': Lstar}


def domain_max_betaL(d, bracket_m, inside_m):
    """G>0 domain from beta_G=0 and max of beta_L on it (eta=0 equations)."""
    import numpy as np
    prefG = 4 * pi / (3 * d * (4 * pi) ** (d / 2) * gamma(d / 2))
    grav = d * (5 * d - 7) * d + 4 * (d + 6) * d
    prefL = 8 * pi / ((4 * pi) ** (d / 2) * d * (d + 2) * gamma(d / 2))
    bm = float(bracket_m); im = float(inside_m)
    Lmin = (1 - grav / abs(bm)) / 2 if bm < 0 else None
    Ls = np.linspace(Lmin + 1e-7, 0.5 - 1e-7, 2000001)
    den = grav / (1 - 2 * Ls) + bm
    G = (d - 2) / (prefG * den)
    inside = d * (d + 1) * (d + 2) / (1 - 2 * Ls) - 4 * d * (d + 2) + im
    bL = -2 * Ls + prefL * G * inside - prefG * G * Ls * den
    i = int(np.argmax(bL))
    return {'G_positive_L_domain': [float(Lmin), 0.5],
            'max_beta_L': float(bL[i]), 'at_L': float(Ls[i]), 'at_G': float(G[i])}

if __name__ == '__main__':
    d = 6
    # verification of mapping against C11 coefficients
    for label, (NS, ND, NV) in [('scalar', (1, 0, 0)), ('Dirac', (0, 1, 0)), ('vector', (0, 0, 1))]:
        br, ins, a0, a1 = matter_coeffs(d, NS, ND, NV)
        print(label, 'a0=', float(a0), 'a1/R=', float(a1), 'bracket=', float(br), 'inside=', float(ins))
    a0t, a1t = a0_a1_pform(6, 2)
    print('non-chiral 2-form d=6: a0=', float(a0t), 'a1/R=', float(a1t),
          'bracket=', float(-24 * d * a1t), 'inside=', float(4 * (d + 2) * a0t))
    print('self-dual 2-form d=6: a0=', float(a0t / 2), 'a1/R=', float(a1t / 2),
          'bracket=', float(-12 * d * a1t), 'inside=', float(2 * (d + 2) * a0t))
    # p-form table d=6
    for p in range(0, 6):
        a0, a1 = a0_a1_pform(6, p)
        print(f'p={p}: a0_eff={float(a0):.4f} a1_eff/R={float(a1):.4f} '
              f'bracket={float(-24*d*a1):.1f} inside={float(4*(d+2)*a0):.1f}')
    variants = [
        ('bulk_no_tensor_6_24_13', (6, 24, 13, 0, 0)),
        ('bulk_2_nonchiral_tensors', (6, 24, 13, 2, 0)),
        ('bulk_2_selfdual_tensors', (6, 24, 13, 0, 2)),
        ('bulk_1SD_1ASD (=2 selfdual coeffs)', (6, 24, 13, 0, 2)),
        ('tensor_as_12_scalars_18_24_13', (18, 24, 13, 0, 0)),
        ('pure_gravity', (0, 0, 0, 0, 0)),
        ('pure_gravity_2_nonchiral', (0, 0, 0, 2, 0)),
    ]
    out = {}
    for label, args in variants:
        br, ins, a0, a1 = matter_coeffs(d, *args)
        entry = {'bracket_matter': float(br), 'inside_matter': float(ins),
                 'eta0_scan_roots_GL_Lin[-100,100]': scan(d, br, ins),
                 'perturbative': perturbative(d, br, ins),
                 'domain': domain_max_betaL(d, br, ins) if float(br) < 0 else None}
        out[label] = entry
        print(label, entry)
    json.dump(out, open('/home/hatch/workspace/gravix/construct_frg_tensor_results.json', 'w'), indent=1)
