#!/usr/bin/env python3
"""
ニュートリノ部門 (MH-4・MH-5) 生成機構モンテカルロ検定
実施日: 2026-12-12。既存MC (mass_hierarchy_mc.py) の枠組みをレプトン部門へ拡張。

計算前に固定した設計 (結果を見て変更しない):
- 観測量ベクトル4次元: log10(sinθ12, sinθ23, sinθ13) [PMNS],
  log10(Δm21^2/|Δm31^2|)。観測値 (PDG 2024 概数, 正常順序):
  sin^2θ12=0.307, sin^2θ23=0.546, sin^2θ13=0.0220,
  Δm21^2=7.53e-5 eV^2, Δm31^2=2.45e-3 eV^2 (比 0.0307)。
- 絶対質量スケールは予測対象外: m3 を観測 sqrt(Δm31^2)=0.0495 eV に
  規格化する (シーソー尺度1入力のフィット)。Σmν の中央値と
  Σ<0.12 eV (宇宙論上限の概数) を満たす割合のみ整合性として報告。
- 生成機構 (既存MCと同一):
  M1 FN型: eps=0.22, Q=(3,2,0), U=(5,2,0), D=(3,2,2), L=(3,2,1), E=(4,2,1)。
    ニュートリノ Dirac 湯川 Ynu は左電荷 L、右巻き電荷 N=(0,0,0) (FN中性)。
  M2 確率的階層: Yu=(共通5因子)(up固有5因子), Yd=共通5因子,
    Ye=独立7因子, Ynu=独立7因子。
  M3 アナーキー対照: 全セクター単一ランダム行列。
- シーソー: 主解析はタイプI、M_R = M0 * I (縮退・無構造)。
  感度解析として (a) Dirac (シーソーなし, mν=Ynu),
  (b) M_R がランダム対称O(1)行列、を分けて報告する。
  変種で判定が変われば結論は変種条件付きと記録する。
- O(1)係数: 主解析 対数一様絶対値[1/3,3]+一様位相, E|z|^2=1/3 規格化。
  感度解析: [1/2,2], [1/5,5], 複素ガウス (既存MCと同一)。
- 典型性p値: マハラノビス距離の順位。証拠: ガウス近似密度、対照M3比。
- 判定: 合格 p>=0.01 かつ証拠比>=10 / 不合格 p<0.001 または証拠比<3 /
  それ以外は中間。感度解析 (分布) で反転すれば「結論なし」。
- 主指標 (MH-2/MH-4対比): 同一標本で
  sinθ12^CKM<0.3 かつ sinθ23^CKM<0.1 (クォーク混合が小さい) かつ
  sinθ12^PMNS>0.4 かつ sinθ23^PMNS>0.6 (レプトン混合が大きい)
  を同時に満たす割合。
- 質量順序は昇順ソートで正常順序を課す (逆順序の区別はしない)。
- 乱数種 20261212。主解析 N=200,000/モデル、感度・変種 N=100,000。
"""
import json
import numpy as np

SEED = 20261212
EPS = 0.22
CHARGES = {"u": ((3, 2, 0), (5, 2, 0)), "d": ((3, 2, 0), (3, 2, 2)),
           "e": ((3, 2, 1), (4, 2, 1)), "nu": ((3, 2, 1), (0, 0, 0))}
OBS_SIN2 = [0.307, 0.546, 0.0220]
OBS_SIN = [float(np.sqrt(s)) for s in OBS_SIN2]
OBS_RATIO = 7.53e-5 / 2.45e-3
OBS = np.array([np.log10(s) for s in OBS_SIN] + [np.log10(OBS_RATIO)])
OBS_NAMES = ["log10(sin12_PMNS)", "log10(sin23_PMNS)", "log10(sin13_PMNS)",
             "log10(dm21sq/dm31sq)"]
M3_EV = float(np.sqrt(2.45e-3))


def rand_o1(rng, shape, dist):
    if dist == "gauss":
        z = (rng.standard_normal(shape) + 1j * rng.standard_normal(shape)) / np.sqrt(2)
        return z / np.sqrt(3)
    lo, hi = {"logU_1/3-3": (1 / 3, 3), "logU_1/2-2": (1 / 2, 2),
              "logU_1/5-5": (1 / 5, 5)}[dist]
    mag = np.exp(rng.uniform(np.log(lo), np.log(hi), shape))
    phase = rng.uniform(0, 2 * np.pi, shape)
    z = mag * np.exp(1j * phase)
    e_z2 = (hi**2 - lo**2) / (2 * np.log(hi / lo))
    return z * np.sqrt((1 / 3) / e_z2)


def left_and_sing(Y):
    U, s, _ = np.linalg.svd(Y)
    order = np.argsort(s, axis=1)
    s_sorted = np.take_along_axis(s, order, axis=1)
    U_sorted = np.take_along_axis(U, order[:, None, :], axis=2)
    return U_sorted, s_sorted


def angles(Ua, Ub):
    """混合行列 Ua^dagger Ub から (sin12, sin23, sin13)"""
    V = np.einsum("nij,njk->nik", np.conj(np.transpose(Ua, (0, 2, 1))), Ub)
    s13 = np.abs(V[:, 0, 2])
    c13 = np.sqrt(np.maximum(1 - s13**2, 1e-30))
    return np.abs(V[:, 0, 1]) / c13, np.abs(V[:, 1, 2]) / c13, s13


def generate(model, n, dist, rng, variant="seesaw_I"):
    def mat():
        return rand_o1(rng, (n, 3, 3), dist)
    if model == "M3_anarchy":
        Yu, Yd, Ye, Ynu = mat(), mat(), mat(), mat()
    elif model == "M1_FN":
        Ys = {}
        for sec, (ql, qr) in CHARGES.items():
            fl = EPS ** np.array(ql, dtype=float)
            fr = EPS ** np.array(qr, dtype=float)
            Ys[sec] = mat() * fl[None, :, None] * fr[None, None, :]
        Yu, Yd, Ye, Ynu = Ys["u"], Ys["d"], Ys["e"], Ys["nu"]
    elif model == "M2_stochastic":
        def prod(k):
            Y = mat()
            for _ in range(k - 1):
                Y = np.einsum("nij,njk->nik", Y, mat())
            return Y
        common = prod(5)
        Yu = np.einsum("nij,njk->nik", common, prod(5))
        Yd, Ye, Ynu = common, prod(7), prod(7)
    else:
        raise ValueError(model)

    Uu, _ = left_and_sing(Yu)
    Ud, _ = left_and_sing(Yd)
    Ue, _ = left_and_sing(Ye)
    if variant == "dirac":
        mnu = Ynu
    elif variant == "seesaw_I":
        mnu = np.einsum("nij,nkj->nik", Ynu, Ynu)  # Ynu Ynu^T
    elif variant == "seesaw_randomMR":
        A = mat()
        MR = A + np.transpose(A, (0, 2, 1))
        mnu = np.einsum("nij,njk,nlk->nil", Ynu, np.linalg.inv(MR), Ynu)
    else:
        raise ValueError(variant)
    Unu, m = left_and_sing(mnu)  # 特異値=質量 (昇順)
    s12, s23, s13 = angles(Ue, Unu)
    c12, c23, _ = angles(Uu, Ud)
    ratio = (m[:, 1]**2 - m[:, 0]**2) / np.maximum(m[:, 2]**2 - m[:, 0]**2, 1e-300)
    vec = np.column_stack([np.log10(np.maximum(s12, 1e-30)),
                           np.log10(np.maximum(s23, 1e-30)),
                           np.log10(np.maximum(s13, 1e-30)),
                           np.log10(np.maximum(ratio, 1e-300))])
    contrast = float(np.mean((c12 < 0.3) & (c23 < 0.1) & (s12 > 0.4) & (s23 > 0.6)))
    m_norm = m / m[:, 2:3] * M3_EV
    sigma = m_norm.sum(axis=1)
    extra = {"contrast_fraction": contrast,
             "median_sin_PMNS": [float(np.median(s12)), float(np.median(s23)),
                                 float(np.median(s13))],
             "median_ratio": float(np.median(ratio)),
             "median_m1_over_m3": float(np.median(m[:, 0] / m[:, 2])),
             "median_Sigma_eV": float(np.median(sigma)),
             "frac_Sigma_lt_0.12eV": float(np.mean(sigma < 0.12))}
    return vec, extra


def analyse(vec, extra):
    mu = vec.mean(axis=0)
    cov = np.cov(vec.T)
    inv = np.linalg.inv(cov)
    d = vec - mu
    dist2 = np.einsum("ni,ij,nj->n", d, inv, d)
    do = OBS - mu
    dist2_obs = float(do @ inv @ do)
    p = float(np.mean(dist2 >= dist2_obs))
    _, logdet = np.linalg.slogdet(cov)
    log_ev = -0.5 * (len(OBS) * np.log(2 * np.pi) + logdet + dist2_obs)
    out = {"p_typicality": p,
           "p_mc_error": float(np.sqrt(max(p * (1 - p), 0) / len(vec))),
           "log_evidence_gauss_approx": float(log_ev),
           "median": {OBS_NAMES[i]: float(np.median(vec[:, i]))
                      for i in range(len(OBS))},
           "obs": {OBS_NAMES[i]: float(OBS[i]) for i in range(len(OBS))}}
    out.update(extra)
    return out


def verdict(p, ev_ratio):
    if p >= 0.01 and ev_ratio >= 10:
        return "合格"
    if p < 0.001 or ev_ratio < 3:
        return "不合格"
    return "中間"


def run(dist, n, seed, variant="seesaw_I"):
    rng = np.random.default_rng(seed)
    res = {}
    for model in ["M1_FN", "M2_stochastic", "M3_anarchy"]:
        vec, extra = generate(model, n, dist, rng, variant)
        res[model] = analyse(vec, extra)
    base = res["M3_anarchy"]["log_evidence_gauss_approx"]
    for model in res:
        ev = float(np.exp(res[model]["log_evidence_gauss_approx"] - base))
        res[model]["evidence_ratio_vs_M3"] = ev
        # M3は対照だが、ニュートリノ部門では候補でもあるため判定も付す
        # (証拠比は自己比1のため p のみで見る)
        if model == "M3_anarchy":
            p = res[model]["p_typicality"]
            res[model]["verdict"] = ("合格" if p >= 0.01 else
                                     "不合格" if p < 0.001 else "中間")
        else:
            res[model]["verdict"] = verdict(res[model]["p_typicality"], ev)
    return res


def main():
    result = {"seed": SEED, "main_dist": "logU_1/3-3", "main_N": 200000,
              "sensitivity_N": 100000, "main_variant": "seesaw_I",
              "obs_sin_PMNS": OBS_SIN, "obs_ratio": OBS_RATIO}
    result["main"] = run("logU_1/3-3", 200000, SEED)
    result["sensitivity_dist"] = {}
    for i, dist in enumerate(["logU_1/2-2", "logU_1/5-5", "gauss"]):
        result["sensitivity_dist"][dist] = run(dist, 100000, SEED + 1 + i)
    result["sensitivity_variant"] = {}
    for i, var in enumerate(["dirac", "seesaw_randomMR"]):
        result["sensitivity_variant"][var] = run("logU_1/3-3", 100000,
                                                 SEED + 11 + i, var)
    flips = {}
    for model in ["M1_FN", "M2_stochastic", "M3_anarchy"]:
        main_v = result["main"][model]["verdict"]
        sens_v = {d: result["sensitivity_dist"][d][model]["verdict"]
                  for d in result["sensitivity_dist"]}
        var_v = {v: result["sensitivity_variant"][v][model]["verdict"]
                 for v in result["sensitivity_variant"]}
        flips[model] = {"main": main_v, "sensitivity_dist": sens_v,
                        "sensitivity_variant": var_v,
                        "dist_flipped": any(v != main_v for v in sens_v.values()),
                        "variant_flipped": any(v != main_v for v in var_v.values())}
    result["verdict_flips"] = flips
    print(json.dumps(result, indent=2, ensure_ascii=False))
    with open("neutrino_sector_results.json", "w") as fh:
        json.dump(result, fh, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    main()
