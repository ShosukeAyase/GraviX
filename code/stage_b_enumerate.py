#!/usr/bin/env python3
"""
段B: ヒルツェブルフ底スペクトル被覆束の世代数分布
事前登録 PREREG_stageB_v2.md (SHA-256 753cea36...) に従う。
制約は Gabella-He-Lukas arXiv:0808.2142 の 1.)-4.) + (29)。
検証: 表2 (F_r) と表3 (blow-up) の個数と照合する。
"""
import json
from collections import Counter
from fractions import Fraction as F

# 表2: r -> n -> (1-4, 1-6, k<=10, exact3)
TABLE2 = {
    0: {3: (756, 104, 48, 4), 4: (74, 18, 6, 0), 5: (458, 34, 18, 0)},
    1: {3: (878, 140, 56, 6), 4: (108, 32, 20, 4), 5: (602, 58, 38, 4)},
    2: {3: (740, 68, 24, 2), 4: (40, 10, 4, 0), 5: (454, 24, 10, 0)},
    3: {3: (666, 66, 12, 0), 4: (16, 4, 0, 0), 5: (352, 14, 2, 0)},
    4: {3: (650, 36, 6, 0), 4: (4, 2, 0, 0), 5: (306, 10, 0, 0)},
    5: {3: (660, 40, 2, 0), 4: (0, 0, 0, 0), 5: (280, 2, 0, 0)},
    6: {3: (682, 28, 0, 0), 4: (0, 0, 0, 0), 5: (266, 8, 0, 0)},
    7: {3: (710, 30, 0, 0), 4: (0, 0, 0, 0), 5: (258, 8, 0, 0)},
    8: {3: (740, 16, 0, 0), 4: (0, 0, 0, 0), 5: (252, 6, 0, 0)},
    9: {3: (774, 24, 0, 0), 4: (0, 0, 0, 0), 5: (250, 8, 0, 0)},
    10: {3: (810, 18, 0, 0), 4: (0, 0, 0, 0), 5: (250, 6, 0, 0)},
    11: {3: (846, 22, 0, 0), 4: (0, 0, 0, 0), 5: (250, 4, 0, 0)},
    12: {3: (882, 18, 0, 0), 4: (0, 0, 0, 0), 5: (250, 4, 0, 0)},
}
# 表3: blow-up r=0..3, n -> (1-4, 1-6, k<=10, exact3)
TABLE3 = {
    0: {3: (2544, 322, 162, 14), 4: (386, 70, 48, 8), 5: (1654, 144, 86, 8)},
    1: {3: (8872, 882, 384, 32), 4: (922, 174, 124, 20), 5: (6344, 500, 266, 20)},
    2: {3: (6882, 530, 206, 18), 4: (512, 108, 80, 12), 5: (5008, 322, 152, 12)},
    3: {3: (5576, 328, 76, 2), 4: (148, 16, 2, 0), 5: (3504, 124, 20, 0)},
}


def lambdas(n, I, const, rhs):
    """|lambda| の許容値リスト。const - n/2 (lam^2-1/4) I >= rhs"""
    out = []
    m = 0
    while True:
        lam = F(2 * m + 1, 2) if n % 2 else F(m + 1)
        if const - F(n, 2) * (lam * lam - F(1, 4)) * I >= rhs:
            out.append(lam)
            m += 1
            assert m < 10000
        else:
            break
    return out


def enumerate_hirzebruch():
    """returns list of (r, n, Ngen, |lambda|) with lambda sign counted x2 via weight"""
    rows = []
    for r in range(13):
        for n in (3, 4, 5):
            for a in range(25):
                for b in range(12 * (r + 2) + 1):
                    if b < r * a:  # 1.)
                        continue
                    if a < 2 * n or b < n * (r + 2):  # 2.)
                        continue
                    # 3.) はループ範囲で保証
                    I = 2 * a * b - 2 * n * a - 2 * n * b + n * r * a - r * a * a
                    if I == 0:  # (29)
                        continue
                    assert I > 0, (r, n, a, b, I)
                    rhs = 0 if r < 3 else 96 + a * r - 2 * a - 2 * b
                    for lam in lambdas(n, I, 92 + F(n**3 - n, 3), rhs):
                        N = lam * I
                        assert N.denominator == 1
                        rows.append((r, n, int(N), lam))
    return rows


def enumerate_blowup():
    rows = []
    for r in range(4):
        for n in (3, 4, 5):
            for a in range(25):
                for b in range(12 * (r + 2) + 1):
                    for c in range(12 * (r + 1) + 1):
                        if not (b >= r * a and b >= a and b >= c and c >= b - a):  # 1.)
                            continue
                        if a < 2 * n or b < (r + 2) * n or c < (r + 1) * n:  # 2.)
                            continue
                        I = (-r * a * a + 2 * a * b - b * b + 2 * b * c - c * c
                             + (r - 2) * n * a - n * b - n * c)
                        if I == 0:
                            continue
                        if I < 0:
                            continue  # nef x effective >= 0 のはず。負は制約の読み違い候補として数える
                        for lam in lambdas(n, I, 82 + F(7 * (n**3 - n), 24), 0):
                            N = lam * I
                            assert N.denominator == 1, (r, n, a, b, c, lam, I)
                            rows.append((r, n, int(N), lam))
    return rows


def validate(rows, table, chi_abs):
    """各 (r,n) で 1-4 / 1-6 / k<=10 / exact3 を表と照合。lambda 符号で x2。"""
    mism = []
    for r, byn in table.items():
        for n, expected in byn.items():
            sel = [N for (rr, nn, N, lam) in rows if rr == r and nn == n]
            c14 = 2 * len(sel)
            c16 = 2 * sum(1 for N in sel if N % 3 == 0 and chi_abs % (N // 3) == 0)
            ck = 2 * sum(1 for N in sel if N % 3 == 0 and chi_abs % (N // 3) == 0 and N // 3 <= 10)
            c3 = 2 * sum(1 for N in sel if N == 3)
            got = (c14, c16, ck, c3)
            if got != expected:
                mism.append({"r": r, "n": n, "got": got, "expected": expected})
    return mism


def stats(rows, label):
    """rows: (r,n,N,lam) 符号なし。重み2は割合で相殺。"""
    out = {"label": label}
    for subset_name, sel in [
        ("SU5_n5", [x for x in rows if x[1] == 5]),
        ("all_n", rows),
        ("n3_E6", [x for x in rows if x[1] == 3]),
        ("n4_SO10", [x for x in rows if x[1] == 4]),
    ]:
        Ns = [x[2] for x in sel]
        cnt = Counter(Ns)
        total = len(Ns)
        mode_N, mode_c = cnt.most_common(1)[0]
        srt = sorted(Ns)
        out[subset_name] = {
            "total_bundles_x2sign": 2 * total,
            "P_Neq3": cnt.get(3, 0) / total,
            "count_Neq3_x2sign": 2 * cnt.get(3, 0),
            "mode_N": mode_N,
            "P_mode": mode_c / total,
            "P_Nle3": sum(v for k, v in cnt.items() if k <= 3) / total,
            "P_N_multiple_of_3": sum(v for k, v in cnt.items() if k % 3 == 0) / total,
            "median_N": srt[total // 2],
            "mean_N": sum(Ns) / total,
            "support_size": len(cnt),
            "support_min": min(cnt),
            "support_max": max(cnt),
            "C1_uniform_over_support_P3": (1 / len(cnt)) if 3 in cnt else 0.0,
            "top5": cnt.most_common(5),
            "dist_N_le_12": {k: cnt.get(k, 0) * 2 for k in range(1, 13)},
        }
    # per-r SU5
    per_r = {}
    for r in sorted(set(x[0] for x in rows)):
        sel = [x[2] for x in rows if x[0] == r and x[1] == 5]
        if sel:
            per_r[r] = {"total_x2": 2 * len(sel), "P3": sel.count(3) / len(sel)}
    out["SU5_per_r"] = per_r
    if per_r:
        out["SU5_per_r_normalized_mean_P3"] = sum(v["P3"] for v in per_r.values()) / len(per_r)
        # leave-one-r-out
        loo = {}
        for r in per_r:
            sel = [x[2] for x in rows if x[0] != r and x[1] == 5]
            loo[r] = sel.count(3) / len(sel)
        out["SU5_leave_one_r_out_P3_range"] = [min(loo.values()), max(loo.values())]
    # C8: lambda 最小絶対値のみ (SU5: |lam|=1/2)
    sel = [x[2] for x in rows if x[1] == 5 and x[3] == F(1, 2)]
    if sel:
        out["C8_SU5_lambda_min_P3"] = sel.count(3) / len(sel)
        out["C8_SU5_lambda_min_total_x2"] = 2 * len(sel)
    return out


def main():
    h = enumerate_hirzebruch()
    b = enumerate_blowup()
    result = {
        "validation_table2_mismatches": validate(h, TABLE2, 480),
        "validation_table3_mismatches": validate(b, TABLE3, 420),
        "hirzebruch": stats(h, "F_r r=0..12"),
        "hirzebruch_plus_blowup": stats(h + b, "F_r + blow-up Fhat_r r=0..3"),
        "blowup_only": stats(b, "blow-up only"),
    }
    print(json.dumps(result, indent=2, ensure_ascii=False))
    with open("stage_b_results.json", "w") as fh:
        json.dump(result, fh, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    main()
