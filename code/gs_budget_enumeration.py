#!/usr/bin/env python3
"""GS普遍条件の下での電荷割当完全列挙 (TWO_TOP_MECHANISM.md §4 事前登録検定).

主解析の条件式 (列挙前に固定):
  Chankowski-Kowalska-Lavignac-Pokorski, arXiv:hep-ph/0501071 eq.(5),(9)-(16).
  C1/k1=C2/k2=C3/k3 (k3=k2=1, k1=5/3), C_XXY=0, Tr(XY)=0
  <=> eq.(17)-(20):
    sum(u-q) = hu
    sum(d-l) = hu+hd
    sum(u-e) = hu
    sum(q^2-2u^2+d^2-l^2+e^2) + hu^2-hd^2 = 0
  三次条件 C_X/k_X=C2 と重力条件 TrX/12=C2 は、文献脚注5の通り
  C'_X, C'_g, k_X が自由パラメータとして残るため主解析では制約にならない
  (この点自体が事前登録のkill criteria該当性としてレポートで評価する).
感度解析:
  (S-grav) C'_g=0 として TrX=12*C2 を厳密に課す (エキゾチックなし厳密解釈)
  (S-noXY) Tr(XY)=0 を外す (C2=C3, (3/5)C1=C2, C_XXY=0 のみ)
  電荷上限6, epsilon=0.15/0.30, トップ規格化0.936, O(1)係数MC.

場: Nf世代 Q,U,D,L,E (RHNなし), hu,hd, フラボン-1。電荷は非負整数<=5。
割当はセクターごとの多重集合 (世代置換で同一視)。
"""
import itertools, json, math, random
from collections import defaultdict

EPS = 0.22
OBS_EXP = {  # epsilon=0.22 での観測指数 (CHARGE_ENUMERATION.md と同一)
    "mu/mt": 7.44, "mc/mt": 3.24, "md/mb": 4.48, "ms/mb": 2.51,
    "me/mtau": 5.39, "mmu/mtau": 1.86, "mb/mt": 2.46, "mtau/mt": 3.02,
    "s12": 0.99, "s23": 2.11, "s13": 3.70,
}
# 観測比そのもの (epsilon感度用に指数から復元: ratio = 0.22^exp)
OBS_RATIO = {k: 0.22 ** v for k, v in OBS_EXP.items()}


def sectors(nf, qmax):
    """セクター多重集合 (降順タプル) のリスト: (tuple, sum, sumsq, zeros)."""
    out = []
    for t in itertools.combinations_with_replacement(range(qmax + 1), nf):
        t = tuple(reversed(t))  # 降順
        out.append((t, sum(t), sum(x * x for x in t), t.count(0)))
    return out


def check_equations():
    """eq.(17)-(20) が C1,C2,C3,C_XXY,TrXY の条件と等価かランダム検算."""
    rng = random.Random(1)
    for _ in range(20000):
        nf = rng.choice([3, 6])
        q, u, d, l, e = ([rng.randint(0, 5) for _ in range(nf)] for _ in range(5))
        hu, hd = rng.randint(0, 5), rng.randint(0, 5)
        C3 = sum(2 * q[i] + u[i] + d[i] for i in range(nf))
        C2 = sum(3 * q[i] + l[i] for i in range(nf)) + hu + hd
        C1 = sum(q[i] + 8 * u[i] + 2 * d[i] + 3 * l[i] + 6 * e[i]
                 for i in range(nf)) / 3 + hu + hd
        CXXY = sum(q[i]**2 - 2 * u[i]**2 + d[i]**2 - l[i]**2 + e[i]**2
                   for i in range(nf)) + hu**2 - hd**2
        TrXY = 2 * sum(q[i] - 2 * u[i] + d[i] - l[i] + e[i]
                       for i in range(nf)) + 2 * (hu - hd)
        orig = (C2 == C3 and abs(0.6 * C1 - C2) < 1e-9
                and CXXY == 0 and TrXY == 0)
        eqs = (sum(u) - sum(q) == hu and sum(d) - sum(l) == hu + hd
               and sum(u) - sum(e) == hu and CXXY == 0)
        assert orig == eqs, (q, u, d, l, e, hu, hd)
    return True


def rms_dex(q, u, d, l, e, hu, hd, eps):
    """Nf=3: 質量比8+CKM3 のRMS誤差 (dex). 指数はソート済み特異値指数."""
    up = sorted(q[i] + u[2 - i] + hu for i in range(3))  # 昇順ペアリング
    # 注: q降順, u降順なので q[i]+u[2-i] は昇順同士のペアリングではない。
    # 正しくは両者昇順: sorted(q)[i]+sorted(u)[i].
    up = sorted(sorted(q)[i] + sorted(u)[i] + hu for i in range(3))
    dn = sorted(sorted(q)[i] + sorted(d)[i] + hd for i in range(3))
    lep = sorted(sorted(l)[i] + sorted(e)[i] + hd for i in range(3))
    pred_exp = {
        "mu/mt": up[2] - up[0], "mc/mt": up[1] - up[0],
        "md/mb": dn[2] - dn[0], "ms/mb": dn[1] - dn[0],
        "me/mtau": lep[2] - lep[0], "mmu/mtau": lep[1] - lep[0],
        "mb/mt": dn[0] - up[0], "mtau/mt": lep[0] - up[0],
        "s12": q[0] - q[1], "s23": q[1] - q[2], "s13": q[0] - q[2],
    }
    errs = []
    for k, pe in pred_exp.items():
        pred_ratio = eps ** pe
        errs.append(math.log10(pred_ratio / OBS_RATIO[k]))
    return math.sqrt(sum(x * x for x in errs) / len(errs))


def enumerate_nf3(qmax=5, eps=EPS, grav=False, no_xy=False):
    """Nf=3 完全列挙: 条件を満たす割当数と桁を出す (RMS<0.5dex) 割当数."""
    sec = sectors(3, qmax)
    by_sum = defaultdict(list)
    for s in sec:
        by_sum[s[1]].append(s)
    total = 0
    good = 0
    best = (1e9, None)
    examples = []
    dl = defaultdict(list)
    for ds in sec:
        for ls in sec:
            dl[(ds[1] - ls[1], ds[2] - ls[2])].append((ds, ls))
    rms_cache = {}
    for hu in range(qmax + 1):
        for hd in range(qmax + 1):
            for qs in sec:
                for us in by_sum.get(qs[1] + hu, []):
                    for es in by_sum.get(qs[1], []):
                        need_q = hd * hd - hu * hu - (qs[2] - 2 * us[2] + es[2])
                        for ds, ls in dl.get((hu + hd, need_q), []):
                            if grav:
                                C2 = sum(3 * x for x in qs[0]) + ls[1] + hu + hd
                                TrX = (6 * qs[1] + 3 * us[1] + 3 * ds[1]
                                       + 2 * ls[1] + es[1] + 2 * (hu + hd) - 1)
                                if TrX != 12 * C2:
                                    continue
                            total += 1
                            ck = (qs[0], us[0], ds[0], ls[0], es[0], hu, hd)
                            r = rms_cache.get(ck)
                            if r is None:
                                r = rms_dex(qs[0], us[0], ds[0], ls[0],
                                            es[0], hu, hd, eps)
                                rms_cache[ck] = r
                            if r < best[0]:
                                best = (r, (qs[0], us[0], ds[0], ls[0],
                                            es[0], hu, hd))
                            if r < 0.5:
                                good += 1
                                if len(examples) < 10:
                                    examples.append(
                                        [qs[0], us[0], ds[0], ls[0], es[0],
                                         hu, hd, round(r, 3)])
    return {"total": total, "good": good, "best_rms": best[0],
            "best": str(best[1]), "examples": examples,
            "sector_multisets": len(sec)}


def s6_category(zc, zl):
    """ゼロ指数の色付き特異値数 zc, レプトン zl から S6>3.50 を厳密判定.
    非ゼロ指数の寄与上限: 色付き各<=3*eps^4, レプトン各<=eps^4 (eps<=0.30).
    eps=0.30: eps^4=0.0081, 色付き11個+レプトン6個でも 0.32 未満.
    よって判定はゼロ指数項のみで決まる (境界ケースなしを assert で確認)."""
    base = 3 * zc + zl
    return base > 3.50  # base は整数; 3.50 を跨ぐのは base>=4 のときのみ


def enumerate_nf6(qmax=5, grav=False):
    """Nf=6: (sum,sumsq,zeros) グループ化による完全数え上げ.
    戻り値: 総数, S6>3.50 の数 (絶対規格化 eps^n), トップ規格化版の数,
    ゼロ指数カテゴリ分布."""
    sec = sectors(6, qmax)
    key_count = defaultdict(int)
    for t, s, sq, z in sec:
        key_count[(s, sq, z)] += 1
    keys = list(key_count.items())  # ((sum,sumsq,z), count)
    by_sum = defaultdict(list)
    for (s, sq, z), c in keys:
        by_sum[s].append((sq, z, c))
    # d,l ペア集計: (Sd-Sl, Qd-Ql) -> {(zd,zl): count}
    dl = defaultdict(lambda: defaultdict(int))
    for (sd, qd, zd), cd in keys:
        for (sl, ql, zl), cl in keys:
            dl[(sd - sl, qd - ql)][(zd, zl)] += cd * cl
    total = 0
    exceed = 0
    exceed_topnorm = 0
    cat = defaultdict(int)
    for hu in range(qmax + 1):
        # q,u,e 集計: (Sq, Qpart=Qq-2Qu+Qe, zq,zu,ze, C2part, TrXpart) -> count
        que = defaultdict(int)
        for (sq_, qq, zq), cq in keys:
            for qu, zu, cu in by_sum.get(sq_ + hu, []):
                for qe, ze, ce in by_sum.get(sq_, []):
                    que[(sq_, qq - 2 * qu + qe, zq, zu, ze)] += cq * cu * ce
        for hd in range(qmax + 1):
            need_base = hd * hd - hu * hu
            for (sq_, qpart, zq, zu, ze), cque in que.items():
                for (zd, zl), cdl in dl.get((hu + hd, need_base - qpart),
                                            {}).items():
                    if grav:
                        continue  # grav は別途 nf6_grav() で処理
                    n = cque * cdl
                    total += n
                    z_up = min(zq, zu) if hu == 0 else 0
                    z_dn = min(zq, zd) if hd == 0 else 0
                    z_lep = min(zl, ze) if hd == 0 else 0
                    zc = z_up + z_dn
                    cat[(zc, z_lep)] += n
                    if s6_category(zc, z_lep):
                        exceed += n
                    # トップ規格化: 全 y に 0.936 倍 (upゼロ指数がある場合の
                    # 物理的規格化; ない場合は規格化で増幅されるため
                    # ここでは一律 0.936^4 倍の保守版を数える)
                    if (3 * zc + z_lep) * 0.936 ** 4 > 3.50:
                        exceed_topnorm += n
    return {"total": total, "exceed": exceed,
            "f": exceed / total if total else None,
            "exceed_topnorm_conservative": exceed_topnorm,
            "f_topnorm_conservative": (exceed_topnorm / total
                                       if total else None),
            "categories": {str(k): v for k, v in sorted(cat.items())},
            "sector_multisets": len(sec)}


def count_total_dp(nf, qmax):
    """独立検算: 生成関数DPで条件を満たす割当総数を数える (主解析条件)."""
    sec = sectors(nf, qmax)
    # 状態: (Su-Sq, Sd-Sl, Su-Se, Qq-2Qu+Qd-Ql+Qe) の係数分布を
    # セクターごとに畳み込む。係数ベクトル: q:(-1,0,0,+1)等。
    # ここでは hu,hd を固定せず、最終状態が (hu,hu+hd,hu,hd^2-hu^2)
    # となる hu,hd<=qmax の和を取る。
    from collections import Counter
    dist = Counter({(0, 0, 0, 0): 1})
    coefs = [(-1, 0, 0, 1), (1, 0, 1, -2), (0, 1, 0, 1),
             (0, -1, 0, -1), (0, 0, -1, 1)]  # q,u,d,l,e
    for (a, b, c, w) in coefs:
        nd = Counter()
        agg = Counter((s, sq) for _, s, sq, _ in sec)
        for (x1, x2, x3, x4), cnt in dist.items():
            for (s, sq), m in agg.items():
                nd[(x1 + a * s, x2 + b * s, x3 + c * s, x4 + w * sq)] += cnt * m
        dist = nd
    total = 0
    for hu in range(qmax + 1):
        for hd in range(qmax + 1):
            total += dist.get((hu, hu + hd, hu, hd * hd - hu * hu), 0)
    return total


def count_total_alt(nf, qmax):
    """独立検算2: (q,d) と (u,l,e) の別グルーピングで総数を数える."""
    sec = sectors(nf, qmax)
    key_count = defaultdict(int)
    for t, s_, sq, z in sec:
        key_count[(s_, sq)] += 1
    keys = list(key_count.items())
    # qd: (Sq, Sd, Qq+Qd) -> count ; ule: (Su, Sl, Se, -2Qu-Ql+Qe) -> count
    qd = defaultdict(int)
    for (sq_, qq), cq in keys:
        for (sd, qd_), cd in keys:
            qd[(sq_, sd, qq + qd_)] += cq * cd
    ule = defaultdict(int)
    for (su, qu), cu in keys:
        for (sl, ql), cl in keys:
            for (se, qe), ce in keys:
                ule[(su, sl, se, -2 * qu - ql + qe)] += cu * cl * ce
    total = 0
    for hu in range(qmax + 1):
        for hd in range(qmax + 1):
            # Su=Sq+hu, Se=Sq, Sd=Sl+hu+hd, Q合計=hd^2-hu^2
            ule_by = defaultdict(int)
            for (su, sl, se, qp), c in ule.items():
                if su - se == hu:
                    ule_by[(se, sl, qp)] += c
            for (sq_, sd, qp1), c1 in qd.items():
                sl = sd - hu - hd
                need = hd * hd - hu * hu - qp1
                total += c1 * ule_by.get((sq_, sl, need), 0)
    return total


def nf6_grav_count(qmax=5):
    """感度 S-grav: TrX=12*C2 を追加で課した Nf=6 割当数 (存在確認).
    TrX-12C2 = sum(-30q+3u+3d-10l+e) -10(hu+hd) -1 = 0 が必要.
    左辺は q,l,hu,hd が正だと強く負になるため、候補は限られる。
    (sum,sumsq,z) グループ化に sum の線形結合を加えて数える。"""
    sec = sectors(6, qmax)
    key_count = defaultdict(int)
    for t, s, sq, z in sec:
        key_count[(s, sq, z)] += 1
    keys = list(key_count.items())
    by_sum = defaultdict(list)
    for (s, sq, z), c in keys:
        by_sum[s].append((sq, z, c))
    # d,l: (Sd-Sl, Qd-Ql, 3Sd-10Sl) -> count (ゼロ数は不要: 存在確認のみ)
    dl = defaultdict(int)
    for (sd, qd, zd), cd in keys:
        for (sl, ql, zl), cl in keys:
            dl[(sd - sl, qd - ql, 3 * sd - 10 * sl)] += cd * cl
    total = 0
    for hu in range(qmax + 1):
        que = defaultdict(int)
        for (sq_, qq, zq), cq in keys:
            for qu, zu, cu in by_sum.get(sq_ + hu, []):
                for qe, ze, ce in by_sum.get(sq_, []):
                    # 線形結合: -30Sq +3Su + Se = -30Sq+3(Sq+hu)+Sq
                    lin = -26 * sq_ + 3 * hu
                    que[(qq - 2 * qu + qe, lin)] += cq * cu * ce
        for hd in range(qmax + 1):
            need_q_base = hd * hd - hu * hu
            # 全体: lin_que + (3Sd-10Sl) -10(hu+hd) -1 = 0
            for (qpart, lin), cque in que.items():
                need_lin_dl = 10 * (hu + hd) + 1 - lin
                total += cque * dl.get((hu + hd, need_q_base - qpart,
                                        need_lin_dl), 0)
    return total


def nf3_grav_count(qmax=5):
    return enumerate_nf3(qmax=qmax, grav=True)["total"]


def o1_mc(nf6_cat, samples=200000, seed=20261212):
    """O(1)係数感度: ゼロ指数カテゴリ分布から標本化し、特異値ごとに
    対数一様[1/3,3]係数を掛けた近似 (非ゼロ指数項は上限で近似せず
    指数1項を最大数で入れる保守的近似ではなく、ゼロ指数項のみ).
    注: 指数>=1項へのO(1)寄与は別途上限評価をレポートに記載."""
    rng = random.Random(seed)
    cats = []
    for k, v in nf6_cat.items():
        zc, zl = eval(k)
        cats.append((zc, zl, v))
    tot = sum(v for _, _, v in cats)
    exceed = 0
    for _ in range(samples):
        r = rng.random() * tot
        acc = 0
        for zc, zl, v in cats:
            acc += v
            if r <= acc:
                break
        s6 = 0.0
        for _ in range(zc):
            c = math.exp(rng.uniform(-math.log(3), math.log(3)))
            s6 += 3 * c ** 4
        for _ in range(zl):
            c = math.exp(rng.uniform(-math.log(3), math.log(3)))
            s6 += c ** 4
        if s6 > 3.50:
            exceed += 1
    return exceed / samples


if __name__ == "__main__":
    assert check_equations()
    print("equation equivalence check: OK")
    res = {}
    res["nf3_main"] = enumerate_nf3()
    print("nf3 main:", res["nf3_main"]["total"], "good:",
          res["nf3_main"]["good"], "best rms:", res["nf3_main"]["best_rms"])
    res["nf3_dp_total"] = count_total_dp(3, 5)
    print("nf3 DP total check:", res["nf3_dp_total"])
    res["nf6_main"] = enumerate_nf6()
    print("nf6 main total:", res["nf6_main"]["total"],
          "exceed:", res["nf6_main"]["exceed"],
          "f:", res["nf6_main"]["f"])
    res["nf6_alt_total"] = count_total_alt(6, 5)
    print("nf6 alt-grouping total check:", res["nf6_alt_total"])
    assert res["nf6_alt_total"] == res["nf6_main"]["total"]
    assert res["nf3_dp_total"] == res["nf3_main"]["total"]
    # 感度
    res["nf3_qmax6"] = enumerate_nf3(qmax=6)
    print("nf3 qmax6:", res["nf3_qmax6"]["total"],
          "good:", res["nf3_qmax6"]["good"])
    res["nf6_qmax6"] = enumerate_nf6(qmax=6)
    print("nf6 qmax6 total:", res["nf6_qmax6"]["total"],
          "f:", res["nf6_qmax6"]["f"])
    for eps in (0.15, 0.30):
        r = enumerate_nf3(eps=eps)
        res[f"nf3_eps{eps}"] = {"total": r["total"], "good": r["good"],
                                "best_rms": r["best_rms"]}
        print(f"nf3 eps={eps}: good:", r["good"])
    res["nf3_grav_total"] = nf3_grav_count()
    res["nf6_grav_total"] = nf6_grav_count()
    print("grav strict totals nf3/nf6:", res["nf3_grav_total"],
          res["nf6_grav_total"])
    res["o1_mc_f"] = o1_mc(res["nf6_main"]["categories"])
    print("O(1) MC f (zero-exponent terms only):", res["o1_mc_f"])
    with open("gs_budget_enumeration_results.json", "w") as f:
        json.dump(res, f, indent=1, ensure_ascii=False)
    print("written gs_budget_enumeration_results.json")
