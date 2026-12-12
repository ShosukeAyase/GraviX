#!/usr/bin/env python3
"""
段A: Braun-Watari (arXiv:1408.6156 / 1408.6167) 再現・較正

事前登録ドラフト PREREG_vacuum_distribution_v1.md §3.1 に従う。
目的は方法の較正であり、世代数選択の証拠として使わない。

入力は論文に印刷された式と表の値のみ:
  - 1408.6156 式(9)(10)(11), 表1, 表2
  - 1408.6167 式(276)(277)(278)(279), 表6 (chi/24 と (G_fix)^2/2)

照合は入力から独立か: 表の値を入力に使って表の値を「再現」しないよう、
  (a) K は表1の h^{3,1}_*, h^{2,2}_{H*} から K = 2 + 2m + h^{2,2}_{H*} で再計算
  (b) L_*^max は表6の chi/24 と (G_fix)^2/2 の差として再計算
  (c) 式(10) の定数項と chi/24 を独立に比較
の3点を分けて行う。
"""
import json
import math
from fractions import Fraction as F

# 表1 (1408.6156): n -> (h31*, h22_H*, h22_V*, Lmax_table, K_table)
TABLE1 = {
    -3: (1249, 5057, 9, 237, 7557),
    -2: (1423, 5755, 9, 297, 8603),
    -1: (1723, 6955, 9, 387, 10403),
    0: (2148, 8655, 9, 507, 12953),
    1: (2698, 10855, 9, 657, 16253),
    2: (3373, 13555, 9, 837, 20303),
    3: (4173, 16756, 8, 1047, 25104),  # Lmax は [1047] と括弧付き
}
# 表6 (1408.6167): n -> (chi/24, (G_fix)^2/2 at lambda=+-1/2, Lmax, K)
TABLE6 = {
    -3: (F(1263, 4), F(315, 4), 237, 7557),
    -2: (F(719, 2), F(125, 2), 297, 8603),
    -1: (F(869, 2), F(95, 2), 387, 10403),
    0: (F(2163, 4), F(135, 4), 507, 12953),
    1: (F(2713, 4), F(85, 4), 657, 16253),
    2: (F(847), F(10), 837, 20303),
}
# 表2 (1408.6156, n=0): name -> (h11, h31, h22_V*, h22_H*, chi, K)
TABLE2 = {
    "no gauge group": (3, 3277, 4, 13160, 19728, 19716),
    "SU(5)": (7, 2148, 9, 8655, 12978, 12953),
    "SO(10)": (8, 2138, 10, 8618, 12924, 12896),
}


def eq10_const(n):
    """式(10) の定数項 2163/4 + 125/8 n(n+7)"""
    return F(2163, 4) + F(125, 8) * n * (n + 7)


def c_L(n):
    """L_*(N) = L0 - c_L N^2 の係数 5 / (2(18-n)(3-n))"""
    return F(5, 2 * (18 - n) * (3 - n))


def chi_over_24_fit(n):
    """表6の chi/24 を再現する二次式 (n=-3..2 で一致を確認する)"""
    return F(2163, 4) + F(125, 8) * n * n + F(975, 8) * n


def f_weight(L, K):
    """置換近似の指数 f(L) = L ln(sqrt(2pi) K / L)"""
    return L * math.log(math.sqrt(2 * math.pi) * K / L)


results = {"per_n": {}, "checks": []}

for n in range(-3, 4):
    h31, h22h, h22v, lmax_tab, k_tab = TABLE1[n]
    entry = {}
    # (a) K の再計算
    k_recalc = 2 + 2 * h31 + h22h
    entry["K_table"] = k_tab
    entry["K_recalc"] = k_recalc
    entry["K_match"] = k_recalc == k_tab

    if n == 3:
        entry["note"] = "N_gen=0 のみ。式(10)は分母 (3-n)=0 で使えない"
        entry["chi_over_24_table"] = str(F(lmax_tab))
        results["per_n"][str(n)] = entry
        continue

    chi24, gfix_half, lmax6, k6 = TABLE6[n]
    entry["chi_over_24"] = str(chi24)
    entry["chi_over_24_fit_match"] = chi_over_24_fit(n) == chi24
    # (b) Lmax を chi/24 - (G_fix)^2/2 として再計算
    entry["Lmax_table"] = lmax_tab
    entry["Lmax_recalc_from_table6"] = str(chi24 - gfix_half)
    entry["Lmax_match"] = (chi24 - gfix_half) == lmax_tab == lmax6
    # (c) 式(10) 定数項 vs chi/24
    entry["eq10_const"] = str(eq10_const(n))
    entry["eq10_const_minus_chi24"] = str(eq10_const(n) - chi24)
    # (G_fix)^2/2 at lambda=1/2 の式との照合: 5(18-n)(3-n)/8
    entry["gfix_half_formula_match"] = F(5 * (18 - n) * (3 - n), 8) == gfix_half

    # 台 (support): lambda = (2k+1)/2, |N| = (18-n)(3-n)(2k+1)/2, L_* >= 0
    # L_* は定義 L_* = chi/24 - c_L N^2 (表6と整合する側) を主解析とする
    step_half = F((18 - n) * (3 - n), 2)  # |N| の最小値、刻みはこの2倍
    c = c_L(n)
    entry["c_L"] = str(c)
    entry["c_L_float"] = float(c)
    entry["five_c_L"] = float(5 * c)
    support = []
    k = 0
    while True:
        N = step_half * (2 * k + 1)
        L = chi24 - c * N * N
        if L < 0:
            break
        support.append((N, L))
        k += 1
    entry["support_abs_N"] = [str(N) for N, _ in support]
    entry["support_size"] = len(support)
    entry["N_min_abs"] = str(support[0][0])
    entry["contains_3"] = any(N == 3 for N, _ in support)
    entry["contains_0"] = any(N == 0 for N, _ in support)

    # 重み: W = exp(f(L_*)), 台の上で規格化 (符号 +- は同じ |N| に合算、因子2は相殺)
    K = k_tab
    logw = [f_weight(float(L), K) for _, L in support]
    mx = max(logw)
    ws = [math.exp(x - mx) for x in logw]
    tot = sum(ws)
    probs = [w / tot for w in ws]
    entry["logW_at_support"] = [round(x, 3) for x in logw]
    entry["P_absN_min_on_support"] = probs[0]
    if len(support) > 1:
        entry["log10_ratio_next_over_min"] = (logw[1] - logw[0]) / math.log(10)

    # 式(11) 近似との比較: logW_approx = K/6 - 5 c_L N^2
    # (i) 台の上、(ii) 連続な N in [0,10] (論文の主張範囲 |N| <~ 10)
    def logw_exact(N):
        L = float(chi24) - float(c) * N * N
        return f_weight(L, K)

    def logw_approx(N):
        return K / 6 - 5 * float(c) * N * N

    entry["eq11_error_at_Nmin"] = logw_exact(float(support[0][0])) - logw_approx(float(support[0][0]))
    entry["eq11_error_at_N0"] = logw_exact(0) - logw_approx(0)
    entry["eq11_error_at_N10"] = logw_exact(10) - logw_approx(10)
    # 展開の実効係数: c_eff = c_L * (ln(sqrt(2pi)K/L0) - 1), 5c_L との比
    L0 = float(chi24)
    entry["f_prime_L0"] = math.log(math.sqrt(2 * math.pi) * K / L0) - 1
    entry["c_eff_over_5c_L"] = entry["f_prime_L0"] / 5
    entry["f_L0_minus_K_over_6"] = f_weight(L0, K) - K / 6

    # 誤読の較正: ガウス型 exp(-5c_L N^2) を全整数上の分布と誤読した場合の P(|N|=3)
    gw = {N: math.exp(-5 * float(c) * N * N) for N in range(-200, 201)}
    entry["naive_gaussian_P_abs3"] = (gw[3] + gw[-3]) / sum(gw.values())
    entry["naive_gaussian_P_0"] = gw[0] / sum(gw.values())

    results["per_n"][str(n)] = entry

# 表2 の内部整合性と SU(5) コスト
t2 = {}
for name, (h11, h31, h22v, h22h, chi, K) in TABLE2.items():
    t2[name] = {
        "K_table": K,
        "K_recalc_2plus2h31plusH": 2 + 2 * h31 + h22h,
        "chi_over_24": chi / 24,
    }
dk = TABLE2["no gauge group"][5] - TABLE2["SU(5)"][5]
t2["DeltaK_no_gauge_minus_SU5"] = dk
t2["exp_minus_DeltaK_over_6_log10"] = -(dk / 6) / math.log(10)
t2["paper_claim"] = "e^{-1000} 程度"
results["table2"] = t2

print(json.dumps(results, indent=2, ensure_ascii=False))
with open("stage_a_results.json", "w") as fh:
    json.dump(results, fh, indent=2, ensure_ascii=False)
