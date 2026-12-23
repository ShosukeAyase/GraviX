"""Z4^{3(B-L)} anomaly check for GraviX-6D v1 (route A field content).

Computes the 6D anomaly polynomial I8 for SM + U(1)_X, X = 3(B-L) integer
charges, from I8 = s[Tr A^4/24 - p1 Tr A^2/48 + d(7p1^2-4p2)/5760],
and verifies exact Green-Schwarz factorization I8 = X4 ^ Y4.
Basis: t3=tr_3 x3^2, t2=tr_2 x2^2, u3=tr_3 x3^3, fY, fX (x=iF/2pi).
"""
from fractions import Fraction as F
from collections import defaultdict
import json

# name, 6D chirality s, d3, d2, Y, qX=3(B-L) integer, SU3 type, SU2 doublet
FIELDS = [
    ("Q", +1, 3, 2, F(1, 6), 1, +1, True),
    ("U", -1, 3, 1, F(-2, 3), -1, -1, False),
    ("D", -1, 3, 1, F(1, 3), -1, -1, False),
    ("L", +1, 1, 2, F(-1, 2), -3, 0, True),
    ("E", -1, 1, 1, F(1), 3, 0, False),
    ("N", -1, 1, 1, F(0), 3, 0, False),
]

def anomaly_per_generation():
    coef = defaultdict(F)
    for name, s, d3, d2, Y, q, su3, doub in FIELDS:
        d = d3 * d2
        tr2 = defaultdict(F)
        if su3: tr2['t3'] += d2
        if doub: tr2['t2'] += d3
        tr2['fY2'] += d*Y*Y; tr2['fYfX'] += 2*d*Y*q; tr2['fX2'] += d*q*q
        tr4 = defaultdict(F)
        if su3: tr4['t3^2'] += d2*F(1, 2)      # tr_f x^4 = (1/2)(tr_f x^2)^2
        if doub: tr4['t2^2'] += d3*F(1, 2)
        if su3 and doub: tr4['t3t2'] += 6
        b2 = {'fY2': Y*Y, 'fYfX': 2*Y*q, 'fX2': F(q*q)}
        if su3:
            for m, v in b2.items(): tr4['t3_'+m] += 6*d2*v
        if doub:
            for m, v in b2.items(): tr4['t2_'+m] += 6*d3*v
        if su3:
            tr4['u3_fY'] += 4*d2*su3*Y
            tr4['u3_fX'] += 4*d2*su3*q
        for m, v in [('fY4', Y**4), ('fY3fX', 4*Y**3*q), ('fY2fX2', 6*Y*Y*q*q),
                     ('fYfX3', 4*Y*q**3), ('fX4', F(q**4))]:
            tr4[m] += d*v
        for m, v in tr4.items(): coef[m] += s*v/24
        for m, v in tr2.items(): coef['p1_'+m] += s*(-v/48)
        coef['p1^2'] += s*d*F(7, 5760); coef['p2'] += s*d*F(-4, 5760)
    return {m: v for m, v in coef.items() if v != 0}

def factorized(n_gen):
    """X4 ^ Y4 with X4 = t2 - fY2/2,
    Y4 = n_gen*[t3/4 + t2/12 + fY2/8 - p1/12 + fYfX + 3 fX2]."""
    X = {'t2': F(1), 'fY2': F(-1, 2)}
    Y = {'t3': F(n_gen, 4), 't2': F(n_gen, 12), 'fY2': F(n_gen, 8),
         'p1': F(-n_gen, 12), 'fYfX': F(n_gen), 'fX2': F(3*n_gen)}
    out = defaultdict(F)
    name = {('t2','t3'):'t3t2', ('t2','t2'):'t2^2', ('t2','fY2'):'t2_fY2',
            ('t2','p1'):'p1_t2', ('t2','fYfX'):'t2_fYfX', ('t2','fX2'):'t2_fX2',
            ('fY2','t3'):'t3_fY2', ('fY2','t2'):'t2_fY2', ('fY2','fY2'):'fY4',
            ('fY2','p1'):'p1_fY2', ('fY2','fYfX'):'fY3fX', ('fY2','fX2'):'fY2fX2'}
    for a, va in X.items():
        for b, vb in Y.items():
            out[name[(a, b)]] += va*vb
    return {m: v for m, v in out.items() if v != 0}

coef1 = anomaly_per_generation()
result = {"per_generation_coefficients": {m: str(v) for m, v in sorted(coef1.items())}}
for n in (3, 6):
    total = {m: n*v for m, v in coef1.items()}
    result[f"factorization_exact_Ngen{n}"] = (total == factorized(n))
# 4D zero-mode cross-check: continuous B-L anomaly sums (integer q), per generation
lh = [(d3*d2, Y, q) for _, s, d3, d2, Y, q, _, _ in FIELDS]  # all as LH Weyl in 4D
result["4D_sums_per_generation"] = {
    "grav_X": str(sum(d*q for d, Y, q in lh)),
    "X3": str(sum(d*q**3 for d, Y, q in lh)),
    "Y2X": str(sum(d*Y*Y*q for d, Y, q in lh)),
    "YX2": str(sum(d*Y*q*q for d, Y, q in lh)),
}
print(json.dumps(result, indent=2))
with open("z4_anomaly_check_results.json", "w") as fh:
    json.dump(result, fh, indent=2)
