#!/usr/bin/env python3
"""
質量階層生成機構モンテカルロ比較
事前登録ドラフト: MASS_HIERARCHY_ASSESSMENT.md §3 (2026-12-12)
実行前に固定した実装決定 (結果を見て変更しない):
- 観測量ベクトル12次元: log10質量比8個
  (mu/mt, mc/mt, md/mb, ms/mb, me/mtau, mmu/mtau, mb/mt, mtau/mt),
  log10(sinθ12, sinθ23, sinθ13), cosδ
- M1 FN型: eps=0.22, 左電荷 Q=(3,2,0), L=(3,2,1);
  右電荷 U=(5,2,0), D=(3,2,2), E=(4,2,1)。
  Y_f = diag(eps^qL) Yhat diag(eps^qR)。Q=(3,2,0)はLeurer-Nir-Seiberg標準形。
- M2 確率的階層 (von Gersdorff arXiv:1705.05430):
  Yu = (共通5因子積)(up固有5因子積), Yd = 共通5因子積,
  Ye = 独立7因子積 (同論文 Fig.1 の N=7)。
- M3 アナーキー: 各セクター単一ランダム行列。
- O(1)係数: 主解析 log一様絶対値[1/3,3]+一様位相。
  感度解析: log一様[1/2,2], [1/5,5], 複素ガウス。
  全分布で E|z|^2=1/3 に規格化 (von Gersdorffの分散規約。
  最大固有値が段数によらずO(1)になる規約)。
- 典型性p値: 標本平均・共分散によるマハラノビス距離の順位
  (観測点以上の距離を持つ標本の割合)。
- 証拠: 観測量ベクトルの多変量ガウス近似密度 (近似ベイズ証拠)。
  証拠比は対照M3に対する比。
- 判定: 合格 p>=0.01 かつ証拠比>=10 / 不合格 p<0.001 または証拠比<3。
  感度解析で判定反転なら「結論なし」。
- 乱数種: 20261212。主解析 N=200,000/モデル、感度 N=100,000/モデル/分布。
"""
import json
import numpy as np

SEED = 20261212
EPS = 0.22
CHARGES = {  # sector: (left, right)
    "u": ((3, 2, 0), (5, 2, 0)),
    "d": ((3, 2, 0), (3, 2, 2)),
    "e": ((3, 2, 1), (4, 2, 1)),
}
# 観測値 (PDG概数, GeV)
MASS = {"u": 0.0022, "c": 1.27, "t": 172.7, "d": 0.0047, "s": 0.093,
        "b": 4.18, "e": 0.000511, "mu": 0.10566, "tau": 1.777}
OBS_RATIOS = [MASS["u"] / MASS["t"], MASS["c"] / MASS["t"],
              MASS["d"] / MASS["b"], MASS["s"] / MASS["b"],
              MASS["e"] / MASS["tau"], MASS["mu"] / MASS["tau"],
              MASS["b"] / MASS["t"], MASS["tau"] / MASS["t"]]
OBS_SIN = [0.225, 0.041, 0.0037]
OBS_COSDELTA = np.cos(np.deg2rad(65.0))
OBS = np.array([np.log10(r) for r in OBS_RATIOS]
               + [np.log10(s) for s in OBS_SIN] + [OBS_COSDELTA])
OBS_NAMES = ["log10(mu/mt)", "log10(mc/mt)", "log10(md/mb)", "log10(ms/mb)",
             "log10(me/mtau)", "log10(mmu/mtau)", "log10(mb/mt)",
             "log10(mtau/mt)", "log10(sin12)", "log10(sin23)",
             "log10(sin13)", "cos_delta"]


def rand_o1(rng, shape, dist):
    if dist == "gauss":
        z = (rng.standard_normal(shape) + 1j * rng.standard_normal(shape)) / np.sqrt(2)
        return z / np.sqrt(3)  # E|z|^2 = 1/3
    lo, hi = {"logU_1/3-3": (1 / 3, 3), "logU_1/2-2": (1 / 2, 2),
              "logU_1/5-5": (1 / 5, 5)}[dist]
    mag = np.exp(rng.uniform(np.log(lo), np.log(hi), shape))
    phase = rng.uniform(0, 2 * np.pi, shape)
    z = mag * np.exp(1j * phase)
    e_z2 = (hi**2 - lo**2) / (2 * np.log(hi / lo))  # E|z|^2 for log-uniform
    return z * np.sqrt((1 / 3) / e_z2)


def observables(Yu, Yd, Ye):
    """Yu,Yd,Ye: (N,3,3) complex -> (N,12) observable vectors, plus Vus/Vcb"""
    out = {}
    left = {}
    sing = {}
    for name, Y in [("u", Yu), ("d", Yd), ("e", Ye)]:
        U, s, _ = np.linalg.svd(Y)
        order = np.argsort(s, axis=1)  # ascending mass
        s_sorted = np.take_along_axis(s, order, axis=1)
        # left rotation columns reordered to ascending mass
        U_sorted = np.take_along_axis(U, order[:, None, :], axis=2)
        sing[name] = s_sorted
        left[name] = U_sorted
    su, sd, se = sing["u"], sing["d"], sing["e"]
    ratios = np.column_stack([
        su[:, 0] / su[:, 2], su[:, 1] / su[:, 2],
        sd[:, 0] / sd[:, 2], sd[:, 1] / sd[:, 2],
        se[:, 0] / se[:, 2], se[:, 1] / se[:, 2],
        sd[:, 2] / su[:, 2], se[:, 2] / su[:, 2],
    ])
    V = np.einsum("nij,njk->nik", np.conj(np.transpose(left["u"], (0, 2, 1))),
                  left["d"])  # CKM, rows/cols ascending generation
    s13 = np.abs(V[:, 0, 2])
    c13 = np.sqrt(np.maximum(1 - s13**2, 1e-30))
    s12 = np.abs(V[:, 0, 1]) / c13
    s23 = np.abs(V[:, 1, 2]) / c13
    c12 = np.sqrt(np.maximum(1 - s12**2, 1e-30))
    c23 = np.sqrt(np.maximum(1 - s23**2, 1e-30))
    # |Vtd|^2 = (s12 s23)^2 + (c12 c23 s13)^2 - 2 s12 s23 c12 c23 s13 cosδ
    denom = 2 * s12 * s23 * c12 * c23 * s13
    cosd = np.where(denom > 1e-12,
                    ((s12 * s23)**2 + (c12 * c23 * s13)**2
                     - np.abs(V[:, 2, 0])**2) / np.maximum(denom, 1e-30),
                    0.0)
    cosd = np.clip(cosd, -1, 1)
    vec = np.column_stack([np.log10(ratios), np.log10(np.maximum(s12, 1e-30)),
                           np.log10(np.maximum(s23, 1e-30)),
                           np.log10(np.maximum(s13, 1e-30)), cosd])
    vus_vcb = np.abs(V[:, 0, 1]) / np.maximum(np.abs(V[:, 1, 2]), 1e-30)
    return vec, vus_vcb


def generate(model, n, dist, rng):
    def mat():
        return rand_o1(rng, (n, 3, 3), dist)
    if model == "M3_anarchy":
        return observables(mat(), mat(), mat())
    if model == "M1_FN":
        Ys = {}
        for sec, (ql, qr) in CHARGES.items():
            fl = EPS ** np.array(ql, dtype=float)
            fr = EPS ** np.array(qr, dtype=float)
            Ys[sec] = mat() * fl[None, :, None] * fr[None, None, :]
        return observables(Ys["u"], Ys["d"], Ys["e"])
    if model == "M2_stochastic":
        def prod(k):
            Y = mat()
            for _ in range(k - 1):
                Y = np.einsum("nij,njk->nik", Y, mat())
            return Y
        common = prod(5)
        Yu = np.einsum("nij,njk->nik", common, prod(5))
        Yd = common
        Ye = prod(7)
        return observables(Yu, Yd, Ye)
    raise ValueError(model)


def analyse(vec, vus_vcb):
    mu = vec.mean(axis=0)
    cov = np.cov(vec.T)
    inv = np.linalg.inv(cov)
    d = vec - mu
    dist2 = np.einsum("ni,ij,nj->n", d, inv, d)
    do = OBS - mu
    dist2_obs = float(do @ inv @ do)
    p = float(np.mean(dist2 >= dist2_obs))
    sign, logdet = np.linalg.slogdet(cov)
    log_ev = -0.5 * (len(OBS) * np.log(2 * np.pi) + logdet + dist2_obs)
    obs_ratio = OBS_SIN[0] / OBS_SIN[1]
    return {
        "p_typicality": p,
        "p_mc_error": float(np.sqrt(max(p * (1 - p), 0) / len(vec))),
        "mahalanobis2_obs": dist2_obs,
        "log_evidence_gauss_approx": float(log_ev),
        "median": {OBS_NAMES[i]: float(np.median(vec[:, i]))
                   for i in range(len(OBS))},
        "obs": {OBS_NAMES[i]: float(OBS[i]) for i in range(len(OBS))},
        "Vus_Vcb_median": float(np.median(vus_vcb)),
        "Vus_Vcb_obs": float(obs_ratio),
        "Vus_Vcb_percentile_of_obs": float(np.mean(vus_vcb <= obs_ratio)),
    }


def verdict(p, ev_ratio):
    if p >= 0.01 and ev_ratio >= 10:
        return "合格"
    if p < 0.001 or ev_ratio < 3:
        return "不合格"
    return "中間"


def run(dist, n, seed):
    rng = np.random.default_rng(seed)
    res = {}
    for model in ["M1_FN", "M2_stochastic", "M3_anarchy"]:
        vec, ratio = generate(model, n, dist, rng)
        res[model] = analyse(vec, ratio)
    base = res["M3_anarchy"]["log_evidence_gauss_approx"]
    for model in res:
        ev = float(np.exp(res[model]["log_evidence_gauss_approx"] - base))
        res[model]["evidence_ratio_vs_M3"] = ev
        res[model]["verdict"] = (verdict(res[model]["p_typicality"], ev)
                                 if model != "M3_anarchy" else "対照")
    return res


def main():
    result = {"seed": SEED, "main_dist": "logU_1/3-3", "main_N": 200000,
              "sensitivity_N": 100000}
    result["main"] = run("logU_1/3-3", 200000, SEED)
    result["sensitivity"] = {}
    for i, dist in enumerate(["logU_1/2-2", "logU_1/5-5", "gauss"]):
        result["sensitivity"][dist] = run(dist, 100000, SEED + 1 + i)
    # 判定反転チェック
    flips = {}
    for model in ["M1_FN", "M2_stochastic"]:
        main_v = result["main"][model]["verdict"]
        sens_v = {d: result["sensitivity"][d][model]["verdict"]
                  for d in result["sensitivity"]}
        flips[model] = {"main": main_v, "sensitivity": sens_v,
                        "flipped": any(v != main_v for v in sens_v.values())}
    result["verdict_flips"] = flips
    print(json.dumps(result, indent=2, ensure_ascii=False))
    with open("mass_hierarchy_mc_results.json", "w") as fh:
        json.dump(result, fh, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    main()
