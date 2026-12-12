#!/usr/bin/env python3
"""検証2: 真の束モジュライ次元 d(V)=h^1(End V) を段B列挙(SU5,F_r)に適用し
モジュライ体積重み c^d の閾値を測る。

公式: n(V) = (h^0(X,O_X(C))-1) + h^1(X,O_X(C))
  (Andreas-Hernandez Ruiperez hep-th/0410170 §3.7;
   arXiv:1806.04669 eq.(2.14))
C: スペクトル被覆 [C]=5σ+η, η=aS+bE on F_r。
π_* O_X(C) = ⊕_{i∈{0,2,3,4,5}} O_B(η - i c1(B)), c1=2S+(r+2)E
  (係数 a_i ∈ H^0(B, η-i c1))
よって d(V) = Σ_i [h^0(B,η-i c1)+h^1(B,η-i c1)] - 1。λ には依存しない。
F_r 上の直線束 O(pS+qE) のコホモロジー:
  h0: p≥0 なら Σ_{j=0}^p max(0, q-rj+1), p<0 なら 0
  h2: Serre双対 h0(K-D), K=-c1
  χ: Riemann-Roch 1+(D^2+D·c1)/2, D^2=-rp^2+2pq, D·c1=p(2-r)+2q
  h1 = h0+h2-χ
"""
import json, math
from collections import Counter
from fractions import Fraction as F


def h0_line(r, p, q):
    if p < 0:
        return 0
    return sum(max(0, q - r * j + 1) for j in range(p + 1))


def coh_line(r, p, q):
    h0 = h0_line(r, p, q)
    # K - D = -(2S+(r+2)E) - (pS+qE)
    h2 = h0_line(r, -2 - p, -(r + 2) - q)
    chi = 1 + ((-r * p * p + 2 * p * q) + (p * (2 - r) + 2 * q)) // 2
    h1 = h0 + h2 - chi
    assert h1 >= 0, (r, p, q, h0, h1, h2, chi)
    return h0, h1, h2


def dim_moduli(r, a, b):
    total = -1
    parts = {}
    for i in (0, 2, 3, 4, 5):
        p = a - 2 * i
        q = b - i * (r + 2)
        h0, h1, h2 = coh_line(r, p, q)
        parts[i] = (h0, h1)
        total += h0 + h1
    return total, parts


def bundles():
    rows = []
    n = 5
    for r in range(13):
        for a in range(25):
            for b in range(12 * (r + 2) + 1):
                if b < r * a or a < 2 * n or b < n * (r + 2):
                    continue
                I = 2 * a * b - 2 * n * a - 2 * n * b + n * r * a - r * a * a
                if I == 0:
                    continue
                rhs = 0 if r < 3 else 96 + a * r - 2 * a - 2 * b
                m = 0
                while True:
                    lam = F(2 * m + 1, 2)
                    af = 92 + F(n**3 - n, 3) - F(n, 2) * (lam * lam - F(1, 4)) * I
                    if af >= rhs:
                        d, parts = dim_moduli(r, a, b)
                        dim_eta = sum(b - r * j + 1 for j in range(a + 1))
                        rows.append(dict(r=r, a=a, b=b, lam=float(lam), I=I,
                                         N=int(lam * I), af=float(af),
                                         dim_eta=dim_eta, d=d))
                        m += 1
                    else:
                        break
    return rows


def P3(rows, alpha, key='d'):
    logw = [alpha * x[key] for x in rows]
    mx = max(logw)
    ws = [math.exp(x - mx) for x in logw]
    tot = sum(ws)
    p3 = sum(w for w, x in zip(ws, rows) if x['N'] == 3) / tot
    dist = Counter()
    for w, x in zip(ws, rows):
        dist[x['N']] += w
    mode = max(dist, key=dist.get)
    return p3, mode, dist[mode] / tot


def main():
    rows = bundles()
    assert 2 * len(rows) == 4228
    assert 2 * sum(1 for x in rows if x['N'] == 3) == 4
    out = {}
    n3 = [x for x in rows if x['N'] == 3]
    out['N3_bundles_signless'] = n3
    for key in ('d', 'dim_eta'):
        out[f'mean_{key}_N3'] = sum(x[key] for x in n3) / len(n3)
        out[f'mean_{key}_all'] = sum(x[key] for x in rows) / len(rows)
        out[f'median_{key}_all'] = sorted(x[key] for x in rows)[len(rows) // 2]
        out[f'min_{key}'] = min(x[key] for x in rows)
        out[f'max_{key}'] = max(x[key] for x in rows)
    # correlation d vs dim_eta, d vs N
    def corr(xs, ys):
        mx = sum(xs) / len(xs); my = sum(ys) / len(ys)
        cov = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
        vx = sum((x - mx) ** 2 for x in xs); vy = sum((y - my) ** 2 for y in ys)
        return cov / math.sqrt(vx * vy)
    out['corr_d_dim_eta'] = corr([x['d'] for x in rows], [x['dim_eta'] for x in rows])
    out['corr_d_N'] = corr([float(x['d']) for x in rows], [float(x['N']) for x in rows])
    # P3(alpha) for true d: alpha = ln c
    for alpha in (0.01, 0.001, 0.0, -0.001, -0.01, -0.03, -0.06, -0.1):
        p3, mode, pm = P3(rows, alpha)
        out[f'P3_alpha_{alpha}'] = {'P3': p3, 'mode': mode, 'P_mode': pm,
                                    'c': math.exp(alpha)}
    # threshold alpha for P3>=0.05 (P3 decreasing in alpha since d_N3 < d_typical)
    lo, hi = -0.1, 0.0  # P3(lo) > 0.05 > P3(hi) expected
    if P3(rows, lo)[0] >= 0.05:
        for _ in range(80):
            mid = (lo + hi) / 2
            if P3(rows, mid)[0] >= 0.05:
                lo = mid
            else:
                hi = mid
        alpha_star = (lo + hi) / 2
        out['alpha_threshold_P3_0.05'] = alpha_star
        out['c_threshold_P3_0.05'] = math.exp(alpha_star)
    # max P3 over alpha grid
    grid = [i / 2000 for i in range(-1000, 201)]
    vals = [(P3(rows, t)[0], t) for t in grid]
    out['max_P3'] = max(vals)[0]
    out['alpha_at_max'] = max(vals)[1]
    out['c_at_max'] = math.exp(max(vals)[1])
    # alpha range for P3>=0.05
    cand = [t for p, t in vals if p >= 0.05]
    out['alpha_range_P3ge0.05'] = [min(cand), max(cand)] if cand else None
    print(json.dumps(out, indent=2))
    with open('verify2_results.json', 'w') as fh:
        json.dump(out, fh, indent=2)


if __name__ == '__main__':
    main()
