#!/usr/bin/env python3
"""
SU(5)関係+アノマリー相殺の下での電荷割当完全列挙
事前登録ドラフト: CHARGE_ORIGIN.md §3 (2026-12-12)
基準はドラフト通り固定し、結果を見て変更しない:
- 未知数 x_i (10_i), y_i (5bar_i), h_u, h_d 計8個の整数、|q|<=5
- 単調性 x1>=x2>=x3, y1>=y2>=y3、トップ湯川無抑制の規格化 2*x3+h_u=0
- 主解析 (a): エキゾチックなし、右巻きニュートリノ3個まで許容した完全相殺
- 感度解析 (b): Green-Schwarz比条件
- スコア: eps=0.22固定 (感度 [0.15,0.30])、質量比8+CKM指数3の
  log10 RMS誤差 (dex)、RMS<0.5 dex を「桁を出す」と定義
- 判定: 桁を出す割当 <=3通り (最小最大電荷クラス) 強い合格、
  <=20通り+共通予測 弱い合格、0通り or >=21通り 不合格

計算前に固定した実装決定 (ドラフト未指定項目、文献標準形):
- 湯川指数: Yu_ij ~ eps^(x_i+x_j+h_u), Yd_ij ~ eps^(x_i+y_j+h_d),
  Ye = Yd の転置指数 (SU(5)関係)。特異値指数は因子化型の標準評価:
  up: 2*x_i+h_u、down/lepton: x_i+y_i+h_d (世代順に対応付け)。
  CKM: sin(theta_ij) ~ eps^|x_i-x_j|。
- 観測値は MASS_HIERARCHY_MC.md と同じPDG概数。
- 右巻きニュートリノ電荷 z_i も整数で |z|<=5 (電荷範囲の事前固定を
  全場に適用)、世代置換の重複除去のため z1>=z2>=z3。個数は0〜3個を
  許容し、割当は「存在すれば1通り」と数え、最小個数と例を記録する。
  RHN電荷は追加入力として会計に明記する。
- GS比条件 (b): A_SU3 = A_SU2 = A_Y2/(5/3) のみ (ドラフト通り)。
  参考として (b2) GS比 + U(1)_Y U(1)_F^2 相殺 + RHNによる
  三次・重力アノマリー相殺も併記する。
"""
import itertools
import json
import math
from fractions import Fraction as F

EPS_MAIN = 0.22
EPS_SENS = [0.15, 0.22, 0.30]
QMAX = 5
RMS_THRESHOLD = 0.5

MASS = {"u": 0.0022, "c": 1.27, "t": 172.7, "d": 0.0047, "s": 0.093,
        "b": 4.18, "e": 0.000511, "mu": 0.10566, "tau": 1.777}
OBS_RATIOS = [MASS["u"] / MASS["t"], MASS["c"] / MASS["t"],
              MASS["d"] / MASS["b"], MASS["s"] / MASS["b"],
              MASS["e"] / MASS["tau"], MASS["mu"] / MASS["tau"],
              MASS["b"] / MASS["t"], MASS["tau"] / MASS["t"]]
OBS_SIN = [0.225, 0.041, 0.0037]
OBS_LOG10 = [math.log10(v) for v in OBS_RATIOS + OBS_SIN]
OBS_NAMES = ["mu/mt", "mc/mt", "md/mb", "ms/mb", "me/mtau", "mmu/mtau",
             "mb/mt", "mtau/mt", "sin12", "sin23", "sin13"]


def exponents(x, y, hu, hd):
    """11観測量の eps 指数 (質量比8 + CKM3)"""
    return [
        2 * (x[0] - x[2]),                    # mu/mt
        2 * (x[1] - x[2]),                    # mc/mt
        (x[0] + y[0]) - (x[2] + y[2]),        # md/mb
        (x[1] + y[1]) - (x[2] + y[2]),        # ms/mb
        (x[0] + y[0]) - (x[2] + y[2]),        # me/mtau (SU5: downと同一)
        (x[1] + y[1]) - (x[2] + y[2]),        # mmu/mtau
        (x[2] + y[2] + hd) - (2 * x[2] + hu),  # mb/mt
        (x[2] + y[2] + hd) - (2 * x[2] + hu),  # mtau/mt
        x[0] - x[1],                          # sin12
        x[1] - x[2],                          # sin23
        x[0] - x[2],                          # sin13
    ]


def rms_dex(x, y, hu, hd, eps):
    le = math.log10(eps)
    errs = [e * le - o for e, o in zip(exponents(x, y, hu, hd), OBS_LOG10)]
    return math.sqrt(sum(e * e for e in errs) / len(errs)), errs


def anomaly_coeffs(x, y, hu, hd):
    """左巻きWeyl場の表からアノマリー係数を厳密有理数で計算。
    場: (多重度, 色三重項か, 弱二重項か, Y, U(1)_F電荷)"""
    fields = []
    for i in range(3):
        fields += [
            (6, True, True, F(1, 6), x[i]),    # Q
            (3, True, False, F(-2, 3), x[i]),  # u^c
            (1, False, False, F(1), x[i]),     # e^c
            (3, True, False, F(1, 3), y[i]),   # d^c
            (2, False, True, F(-1, 2), y[i]),  # L
        ]
    fields += [
        (2, False, True, F(1, 2), hu),   # H_u
        (2, False, True, F(-1, 2), hd),  # H_d
    ]
    a_su3 = sum(F(weak_mult, 2) * q for (m, col, weak, Y, q) in fields
                if col for weak_mult in [2 if weak else 1])
    a_su2 = sum(F(col_mult, 2) * q for (m, col, weak, Y, q) in fields
                if weak for col_mult in [3 if col else 1])
    a_y2 = sum(m * Y * Y * q for (m, col, weak, Y, q) in fields)
    a_yq2 = sum(m * Y * q * q for (m, col, weak, Y, q) in fields)
    a_q3 = sum(m * q ** 3 for (m, col, weak, Y, q) in fields)
    a_grav = sum(m * q for (m, col, weak, Y, q) in fields)
    return {"su3": a_su3, "su2": a_su2, "y2": a_y2,
            "yq2": a_yq2, "q3": a_q3, "grav": a_grav}


def rhn_solution(a_q3, a_grav):
    """RHN k=0..3個 (|z|<=5, z1>=z2>=z3) で三次・重力を相殺できるか。
    戻り値: (最小個数, zの例) or None"""
    # 必要な和: sum z = -a_grav, sum z^3 = -a_q3
    need_s = -a_grav
    need_c = -a_q3
    if need_s.denominator != 1 or need_c.denominator != 1:
        return None
    need_s, need_c = int(need_s), int(need_c)
    if need_s == 0 and need_c == 0:
        return (0, [])
    for k in (1, 2, 3):
        for z in itertools.combinations_with_replacement(
                range(QMAX, -QMAX - 1, -1), k):
            if sum(z) == need_s and sum(v ** 3 for v in z) == need_c:
                return (k, list(z))
    return None


def main():
    # 単調三つ組の完全列挙: 11値から重複組合せ C(13,3)=286通り
    triples = [t for t in itertools.combinations_with_replacement(
        range(QMAX, -QMAX - 1, -1), 3)]
    assert len(triples) == 286, len(triples)

    records = []
    n_total = 0
    for x in triples:
        hu = -2 * x[2]  # トップ規格化
        if abs(hu) > QMAX:
            continue
        for y in triples:
            for hd in range(-QMAX, QMAX + 1):
                n_total += 1
                a = anomaly_coeffs(x, y, hu, hd)
                # (a) 完全相殺: 混合4条件 + RHNで三次・重力
                mixed_zero = (a["su3"] == 0 and a["su2"] == 0
                              and a["y2"] == 0 and a["yq2"] == 0)
                rhn = rhn_solution(a["q3"], a["grav"]) if mixed_zero else None
                mode_a = mixed_zero and rhn is not None
                # (b) GS比条件のみ
                mode_b = (a["su3"] == a["su2"]
                          and a["y2"] == F(5, 3) * a["su3"])
                # (b2) GS比 + yq2相殺 + RHNで三次・重力
                rhn_b2 = (rhn_solution(a["q3"], a["grav"])
                          if mode_b and a["yq2"] == 0 else None)
                mode_b2 = mode_b and a["yq2"] == 0 and rhn_b2 is not None
                rms, _ = rms_dex(x, y, hu, hd, EPS_MAIN)
                records.append({
                    "x": list(x), "y": list(y), "hu": hu, "hd": hd,
                    "rms": rms, "mode_a": mode_a, "mode_b": mode_b,
                    "mode_b2": mode_b2,
                    "rhn_a": rhn, "rhn_b2": rhn_b2,
                    "max_abs_q": max(max(abs(v) for v in x),
                                     max(abs(v) for v in y),
                                     abs(hu), abs(hd)),
                    "exponents": exponents(x, y, hu, hd),
                })

    def summarise(mode_key, eps=EPS_MAIN):
        sel = [r for r in records if r[mode_key]]
        good = []
        for r in sel:
            rms, _ = rms_dex(r["x"], r["y"], r["hu"], r["hd"], eps)
            if rms < RMS_THRESHOLD:
                good.append({**r, "rms_eps": rms})
        best = sorted(sel, key=lambda r: rms_dex(
            r["x"], r["y"], r["hu"], r["hd"], eps)[0])[:5]
        return {
            "n_assignments": len(sel),
            "n_good_rms_lt_0.5": len(good),
            "good": [{"x": g["x"], "y": g["y"], "hu": g["hu"], "hd": g["hd"],
                      "rms": g["rms_eps"], "max_abs_q": g["max_abs_q"],
                      "rhn_a": g["rhn_a"], "rhn_b2": g["rhn_b2"]}
                     for g in sorted(good, key=lambda g: g["rms_eps"])],
            "min_max_abs_q_among_good": (min(g["max_abs_q"] for g in good)
                                         if good else None),
            "best5": [{"x": b["x"], "y": b["y"], "hu": b["hu"], "hd": b["hd"],
                       "rms": rms_dex(b["x"], b["y"], b["hu"], b["hd"], eps)[0],
                       "exponents": b["exponents"]} for b in best],
        }

    result = {
        "fixed": {"eps_main": EPS_MAIN, "qmax": QMAX,
                  "rms_threshold_dex": RMS_THRESHOLD,
                  "obs_names": OBS_NAMES,
                  "obs_log10": OBS_LOG10,
                  "obs_exponents_at_eps": [o / math.log10(EPS_MAIN)
                                           for o in OBS_LOG10]},
        "enumeration": {
            "monotonic_triples_each": len(triples),
            "n_total_assignments_monotonic_norm_bounds": n_total,
        },
        "mode_a_complete_cancellation": summarise("mode_a"),
        "mode_b_gs_ratio": summarise("mode_b"),
        "mode_b2_gs_plus_rhn": summarise("mode_b2"),
        "no_anomaly_baseline": {
            "n_assignments": len(records),
            "n_good_rms_lt_0.5": sum(1 for r in records
                                     if r["rms"] < RMS_THRESHOLD),
            "best_rms": min(r["rms"] for r in records),
        },
        "eps_sensitivity": {
            str(eps): {
                "mode_a_n_good": summarise("mode_a", eps)["n_good_rms_lt_0.5"],
                "mode_b_n_good": summarise("mode_b", eps)["n_good_rms_lt_0.5"],
                "mode_b2_n_good": summarise("mode_b2", eps)["n_good_rms_lt_0.5"],
            } for eps in EPS_SENS
        },
    }
    print(json.dumps(result, indent=2, ensure_ascii=False))
    with open("charge_enumeration_results.json",
              "w") as fh:
        json.dump(result, fh, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    main()
