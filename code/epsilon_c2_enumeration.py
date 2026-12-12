#!/usr/bin/env python3
"""epsilon(C2)込み電荷割当完全列挙 (MINIMAL_SOLUTION.md 事前登録ドラフト).

条件・場の内容・電荷範囲は GS_BUDGET_ENUMERATION 主解析と同一
(4条件、非負整数電荷<=5、ヒッグス2個、フラボン-1、エキゾチック追加禁止)。
変更点は1つだけ: eps を固定せず割当ごとに
  eps = sqrt(alpha2*C2/(4*pi)), C2 = 3*sum(q)+sum(l)+hu+hd
(arXiv:hep-ph/0501071 eq.(8)) で決める。alpha2^-1=24 主解析、20/30 感度。

判定基準 (事前固定): 強い合格 f>=0.9、弱い合格 0.5<=f<0.9、不合格 f<0.5。
感度解析で区分が反転すれば「結論なし」。
Nf=3 整合性条件: 桁を出す割当 (RMS<0.5 dex, epsは割当ごとに計算) の中で
予測 eps が 0.15-0.30 に入るものが存在すること。
Nf=6: S6>3.50 の割合 f を完全列挙 (Cヘルパー epsilon_c2_enumeration.c、
全指数で厳密評価)。O(1)係数対数一様[1/3,3]のMCを感度解析とする。
"""
import itertools, json, math, os, subprocess, sys
from collections import defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OBS_RATIO = {  # CHARGE_ENUMERATION.md / gs_budget_enumeration.py と同一
    "mu/mt": 0.22 ** 7.44, "mc/mt": 0.22 ** 3.24, "md/mb": 0.22 ** 4.48,
    "ms/mb": 0.22 ** 2.51, "me/mtau": 0.22 ** 5.39, "mmu/mtau": 0.22 ** 1.86,
    "mb/mt": 0.22 ** 2.46, "mtau/mt": 0.22 ** 3.02,
    "s12": 0.22 ** 0.99, "s23": 0.22 ** 2.11, "s13": 0.22 ** 3.70,
}
ALPHA_INVS = [20, 24, 30]


def eps_of(c2, alpha_inv):
    return math.sqrt(c2 / (4 * math.pi * alpha_inv)) if c2 > 0 else 0.0


def sectors(nf, qmax=5):
    out = []
    for t in itertools.combinations_with_replacement(range(qmax + 1), nf):
        out.append((t, sum(t), sum(x * x for x in t)))
    return out


def rms_dex(q, u, d, l, e, hu, hd, eps):
    if eps <= 0:
        return float("inf")
    up = sorted(q[i] + u[i] + hu for i in range(3))
    dn = sorted(q[i] + d[i] + hd for i in range(3))
    lep = sorted(l[i] + e[i] + hd for i in range(3))
    pred_exp = {
        "mu/mt": up[2] - up[0], "mc/mt": up[1] - up[0],
        "md/mb": dn[2] - dn[0], "ms/mb": dn[1] - dn[0],
        "me/mtau": lep[2] - lep[0], "mmu/mtau": lep[1] - lep[0],
        "mb/mt": dn[0] - up[0], "mtau/mt": lep[0] - up[0],
        "s12": q[2] - q[1], "s23": q[1] - q[0], "s13": q[2] - q[0],
    }
    errs = [math.log10(eps ** pe / OBS_RATIO[k]) for k, pe in pred_exp.items()]
    return math.sqrt(sum(x * x for x in errs) / len(errs))


def enumerate_nf3():
    """Nf=3 完全列挙: eps(C2) で RMS を評価し、整合性条件を確認する."""
    sec = sectors(3)
    by_sum = defaultdict(list)
    for s in sec:
        by_sum[s[1]].append(s)
    dl = defaultdict(list)
    for ds in sec:
        for ls in sec:
            dl[(ds[1] - ls[1], ds[2] - ls[2])].append((ds, ls))
    res = {ai: {"good": 0, "good_eps_in_range": 0, "best_rms": 1e9,
                "best": None, "eps_min_good": None, "eps_max_good": None}
           for ai in ALPHA_INVS}
    total = 0
    for hu in range(6):
        for hd in range(6):
            for qs in sec:
                for us in by_sum.get(qs[1] + hu, []):
                    for es in by_sum.get(qs[1], []):
                        need_q = hd * hd - hu * hu - (qs[2] - 2 * us[2] + es[2])
                        for ds, ls in dl.get((hu + hd, need_q), []):
                            total += 1
                            c2 = 3 * qs[1] + ls[1] + hu + hd
                            for ai in ALPHA_INVS:
                                eps = eps_of(c2, ai)
                                r = rms_dex(qs[0], us[0], ds[0], ls[0],
                                            es[0], hu, hd, eps)
                                a = res[ai]
                                if r < a["best_rms"]:
                                    a["best_rms"] = r
                                    a["best"] = [qs[0], us[0], ds[0], ls[0],
                                                 es[0], hu, hd, c2,
                                                 round(eps, 4)]
                                if r < 0.5:
                                    a["good"] += 1
                                    if 0.15 <= eps <= 0.30:
                                        a["good_eps_in_range"] += 1
                                    a["eps_min_good"] = eps if a["eps_min_good"] is None else min(a["eps_min_good"], eps)
                                    a["eps_max_good"] = eps if a["eps_max_good"] is None else max(a["eps_max_good"], eps)
    return {"total": total,
            "by_alpha_inv": {str(k): v for k, v in res.items()},
            "sector_multisets": len(sec)}


def run_c_helper():
    src = os.path.join(HERE, "epsilon_c2_enumeration.c")
    exe = os.path.join(HERE, "epsilon_c2_enumeration_bin")
    subprocess.run(["cc", "-O3", "-fopenmp", "-o", exe, src, "-lm"],
                   check=True)
    out = subprocess.run([exe], check=True, capture_output=True, text=True)
    return json.loads(out.stdout)


def o1_mc(samples=4_000_000, seed=20261212):
    """O(1)係数感度MC: 重要度重み付き標本化 (minimal_solution_eps_mc.py と
    同一方式) + 特異値ごとに独立な対数一様[1/3,3]係数。"""
    rng = np.random.default_rng(seed)
    sec = sectors(6)
    tuples = np.array([s[0] for s in sec], dtype=np.int64)      # (462,6)
    sums = np.array([s[1] for s in sec], dtype=np.int64)
    sqs = np.array([s[2] for s in sec], dtype=np.int64)
    by_sum = defaultdict(list)
    for i, s in enumerate(sec):
        by_sum[s[1]].append(i)
    maxlen = max(len(v) for v in by_sum.values())
    padded = np.zeros((31, maxlen), dtype=np.int64)
    lengths = np.zeros(31, dtype=np.int64)
    for s, idxs in by_sum.items():
        padded[s, :len(idxs)] = idxs
        lengths[s] = len(idxs)

    def draw_cond(target_sum):
        """sum=target_sum のセクターを一様抽出。範囲外は -1."""
        ok = (target_sum >= 0) & (target_sum <= 30)
        ts = np.clip(target_sum, 0, 30)
        ln = lengths[ts]
        ok &= ln > 0
        pick = (rng.random(len(ts)) * np.maximum(ln, 1)).astype(np.int64)
        idx = padded[ts, pick]
        return np.where(ok, idx, -1), np.where(ok, ln, 0)

    hu = rng.integers(0, 6, samples)
    hd = rng.integers(0, 6, samples)
    qi = rng.integers(0, len(sec), samples)
    di = rng.integers(0, len(sec), samples)
    ui, lu = draw_cond(sums[qi] + hu)
    ei, le = draw_cond(sums[qi])
    li, ll = draw_cond(sums[di] - hu - hd)
    ok = (ui >= 0) & (ei >= 0) & (li >= 0)
    quad = np.zeros(samples, dtype=np.int64)
    quad[ok] = (sqs[qi[ok]] - 2 * sqs[ui[ok]] + sqs[di[ok]]
                - sqs[li[ok]] + sqs[ei[ok]])
    ok &= quad == hd * hd - hu * hu
    idx = np.where(ok)[0]
    w = (lu[idx] * le[idx] * ll[idx]).astype(np.float64)
    q, u, d, l, e = (tuples[qi[idx]], tuples[ui[idx]], tuples[di[idx]],
                     tuples[li[idx]], tuples[ei[idx]])
    hu_a, hd_a = hu[idx][:, None], hd[idx][:, None]
    exps = np.concatenate([q + u + hu_a, q + d + hd_a, l + e + hd_a], axis=1)
    coef_w = np.array([3.0] * 12 + [1.0] * 6)
    c2 = 3 * sums[qi[idx]] + sums[li[idx]] + hu[idx] + hd[idx]
    logc = rng.uniform(-math.log(3), math.log(3), size=exps.shape)
    out = {"trials": samples, "accepted": int(len(idx)), "seed": seed}
    for ai in ALPHA_INVS:
        eps = np.sqrt(c2 / (4 * math.pi * ai))
        s6 = np.sum(coef_w * np.exp(4 * logc) * eps[:, None] ** (4 * exps),
                    axis=1)
        hit = (s6 > 3.50).astype(np.float64)
        f = float(np.sum(w * hit) / np.sum(w))
        ess = float(np.sum(w) ** 2 / np.sum(w ** 2))
        out[f"f_alpha_inv_{ai}"] = f
        out[f"ess_alpha_inv_{ai}"] = ess
        out[f"se_alpha_inv_{ai}"] = float(math.sqrt(f * (1 - f) / ess))
    return out


if __name__ == "__main__":
    res = {}
    res["nf3"] = enumerate_nf3()
    print("nf3 total:", res["nf3"]["total"])
    for ai in ALPHA_INVS:
        a = res["nf3"]["by_alpha_inv"][str(ai)]
        print(f"nf3 alpha_inv={ai}: good={a['good']} "
              f"good_eps_in_[0.15,0.30]={a['good_eps_in_range']} "
              f"best_rms={a['best_rms']:.3f} eps_range_good="
              f"[{a['eps_min_good']}, {a['eps_max_good']}]")
    assert res["nf3"]["total"] == 356485, res["nf3"]["total"]

    res["nf6"] = run_c_helper()
    tot = res["nf6"]["nf6_total"]
    print("nf6 total:", tot)
    assert tot == 2970680629, tot
    assert res["nf6"]["nf6_exceed_eps_fixed_0.22_check"] == 154954582
    print("eps=0.22 fixed cross-check: OK (154,954,582)")
    for ai in ALPHA_INVS:
        ex = res["nf6"][f"nf6_exceed_alpha_inv_{ai}"]
        res["nf6"][f"f_alpha_inv_{ai}"] = ex / tot
        print(f"nf6 alpha_inv={ai}: exceed={ex} f={ex/tot:.6f}")
    hist = res["nf6"]["hist_total_by_c2"]
    mean_c2 = sum(c2 * n for c2, n in enumerate(hist)) / tot
    mean_eps24 = sum(eps_of(c2, 24) * n for c2, n in enumerate(hist)) / tot
    res["nf6"]["mean_c2"] = mean_c2
    res["nf6"]["mean_eps_alpha_inv_24"] = mean_eps24
    print(f"mean C2={mean_c2:.2f} mean eps(24)={mean_eps24:.4f}")

    res["o1_mc"] = o1_mc()
    print("O(1) MC:", res["o1_mc"])

    with open(os.path.join(HERE, "epsilon_c2_enumeration_results.json"),
              "w") as f:
        json.dump(res, f, indent=1, ensure_ascii=False)
    print("written epsilon_c2_enumeration_results.json")
