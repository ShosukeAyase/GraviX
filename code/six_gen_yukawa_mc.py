#!/usr/bin/env python3
"""
6世代湯川スペクトルの生成機構別モンテカルロ
事前登録 (2026-12-12, 計算前に固定。結果を見て変更しない):

背景: ED03_PREMISES.md 前提(ii)。生存選択が効く閾値は追加分
  sum N_c y^4 ~= 1.2 (N_c=3 for u,d; 1 for e)。
  SM全体は top支配で S_SM = 3*0.936^4 + ... ~= 2.30。
  よって6世代真空の全体 S6 = sum_sectors N_c sum_i y_i^4 に対する
  閾値は S_crit = S_SM + 1.2 ~= 3.50 とする。

生成機構 (MASS_HIERARCHY_MC.md の定式化を6世代に拡張):
- M1 FN/クロックワーク型: eps=0.22。電荷は「重い3世代の電荷を
  3世代模型のまま保ち、軽い側へ最後の段差 (q1-q2) を等差に延長」
  する単一階層延長。例 Q: (3,2,0) -> (6,5,4,3,2,0) (軽い順)。
  Y_f = diag(eps^qL) Yhat diag(eps^qR), Yhat は6x6 O(1)行列。
- M2 確率的階層 (von Gersdorff): Yu=(共通5因子積)(up固有5因子積),
  Yd=共通5因子積, Ye=独立7因子積。行列は6x6。
- M3 アナーキー対照: 各セクター単一ランダム6x6行列。
- O(1)係数: 主解析 log一様絶対値[1/3,3]+一様位相, E|z|^2=1/3規格化
  (MCと同じ)。感度解析: [1/2,2], [1/5,5], 複素ガウス。

規格化 (主解析): 各標本の全セクターに共通因子を掛け、upセクター
  最大特異値を観測トップ湯川 0.936 に規格化する。
  理由: 機構が決めるのは相対階層であり、絶対スケールは
  「トップ型湯川が1つ存在する」ことへの条件付けとして固定する。
  感度解析として規格化なし (生のO(1)規約) も報告する。

条件付け (副次解析): 規格化後、各セクター重い3世代の比8個
  (mc/mt, mu/mt, ms/mb, md/mb, mmu/mtau, me/mtau, mb/mt, mtau/mt に対応)
  が全て観測値の1.0 dex以内にある標本のみに制限し、採択率と
  閾値超過割合を報告する。注意: 重い順に取るため残り3世代は
  定義上軽く、この条件付けは超過割合を下げる方向に偏る。
  主判定には使わない。

判定 (主解析・無条件・規格化ありの閾値超過割合 f):
- 機構ごと: f>=0.5 支持 / f<0.1 棄却 / その他 中間。
- 全体: 全機構 f>=0.5 なら前提(ii)は生成機構の帰結として支持。
  全機構 f<0.1 なら前提(ii)棄却 (生存選択は格下げ)。
  それ以外は「機構次第」と記録する。
- 感度解析 (O(1)分布変更) で機構ごとの判定区分が反転すれば
  その機構は「結論なし」と記録する。

乱数種: 20261212 (感度解析 +1,+2,+3)。
標本数: 主解析 200,000/機構、感度解析 100,000/機構/分布。
"""
import json
import numpy as np

SEED = 20261212
EPS = 0.22
Y_TOP = 0.936
S_SM = 3 * (0.936**4 + 0.0036**4 + 0.000012**4
            + 0.016**4 + 0.00055**4 + 0.000027**4) \
    + (0.010**4 + 0.00060**4 + 0.0000029**4)
S_CRIT = S_SM + 1.2
CHARGES3 = {  # sector: (left, right), 軽い順3世代
    "u": ((3, 2, 0), (5, 2, 0)),
    "d": ((3, 2, 0), (3, 2, 2)),
    "e": ((3, 2, 1), (4, 2, 1)),
}
# 観測比 (重い順): mc/mt, mu/mt, ms/mb, md/mb, mmu/mtau, me/mtau, mb/mt, mtau/mt
OBS_RATIOS = np.array([1.27/172.7, 0.0022/172.7, 0.093/4.18, 0.0047/4.18,
                       0.10566/1.777, 0.000511/1.777, 4.18/172.7, 1.777/172.7])


def extend_charges(q):
    """軽い順3世代電荷を6世代へ: 重い3つを保ち、軽い側へ段差(q1-q2)で延長"""
    d = q[0] - q[1]
    return tuple(q[0] + d * k for k in (3, 2, 1)) + tuple(q)


CHARGES6 = {sec: (extend_charges(ql), extend_charges(qr))
            for sec, (ql, qr) in CHARGES3.items()}


def rand_o1(rng, shape, dist):
    if dist == "gauss":
        z = (rng.standard_normal(shape) + 1j * rng.standard_normal(shape)) / np.sqrt(2)
        return z / np.sqrt(3)
    lo, hi = {"logU_1/3-3": (1/3, 3), "logU_1/2-2": (1/2, 2),
              "logU_1/5-5": (1/5, 5)}[dist]
    mag = np.exp(rng.uniform(np.log(lo), np.log(hi), shape))
    phase = rng.uniform(0, 2 * np.pi, shape)
    z = mag * np.exp(1j * phase)
    e_z2 = (hi**2 - lo**2) / (2 * np.log(hi / lo))
    return z * np.sqrt((1/3) / e_z2)


def generate(model, n, dist, rng):
    def mat():
        return rand_o1(rng, (n, 6, 6), dist)
    if model == "M3_anarchy":
        return mat(), mat(), mat()
    if model == "M1_FN":
        Ys = {}
        for sec, (ql, qr) in CHARGES6.items():
            fl = EPS ** np.array(ql, dtype=float)
            fr = EPS ** np.array(qr, dtype=float)
            Ys[sec] = mat() * fl[None, :, None] * fr[None, None, :]
        return Ys["u"], Ys["d"], Ys["e"]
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
        return Yu, Yd, Ye
    raise ValueError(model)


def analyse(Yu, Yd, Ye):
    """特異値スペクトルから S6 と条件付け統計を計算"""
    sing = {}
    for name, Y in [("u", Yu), ("d", Yd), ("e", Ye)]:
        s = np.linalg.svd(Y, compute_uv=False)
        sing[name] = np.sort(s, axis=1)[:, ::-1]  # 降順 (重い順)
    su, sd, se = sing["u"], sing["d"], sing["e"]

    def S(su_, sd_, se_):
        return 3 * np.sum(su_**4, axis=1) + 3 * np.sum(sd_**4, axis=1) \
            + np.sum(se_**4, axis=1)

    # 主解析: トップ規格化
    scale = Y_TOP / su[:, 0]
    su_n, sd_n, se_n = su * scale[:, None], sd * scale[:, None], se * scale[:, None]
    S_norm = S(su_n, sd_n, se_n)
    f_norm = float(np.mean(S_norm > S_CRIT))
    # 感度: 規格化なし
    S_raw = S(su, sd, se)
    f_raw = float(np.mean(S_raw > S_CRIT))
    # 条件付け: 重い3世代の比8個が観測の1 dex以内
    ratios = np.column_stack([
        su_n[:, 1] / su_n[:, 0], su_n[:, 2] / su_n[:, 0],
        sd_n[:, 1] / sd_n[:, 0], sd_n[:, 2] / sd_n[:, 0],
        se_n[:, 1] / se_n[:, 0], se_n[:, 2] / se_n[:, 0],
        sd_n[:, 0] / su_n[:, 0], se_n[:, 0] / su_n[:, 0],
    ])
    accept = np.all(np.abs(np.log10(ratios / OBS_RATIOS[None, :])) <= 1.0, axis=1)
    n_acc = int(np.sum(accept))
    f_cond = float(np.mean(S_norm[accept] > S_CRIT)) if n_acc else None
    # 補助統計: 2番目に大きい湯川 (全セクター, 規格化後) の中央値、
    # y>0.39 のフェルミオン数 (色重みなし単純カウント) の分布
    all_y = np.concatenate([su_n, sd_n, se_n], axis=1)
    all_y_sorted = np.sort(all_y, axis=1)[:, ::-1]
    n_heavy = np.sum(all_y > 0.39, axis=1)
    return {
        "f_exceed_normalized": f_norm,
        "f_mc_error": float(np.sqrt(f_norm * (1 - f_norm) / len(S_norm))),
        "f_exceed_raw": f_raw,
        "S_norm_median": float(np.median(S_norm)),
        "S_norm_p90": float(np.percentile(S_norm, 90)),
        "second_largest_y_median": float(np.median(all_y_sorted[:, 1])),
        "frac_n_heavy_y_gt_0.39": {str(k): float(np.mean(n_heavy == k))
                                   for k in range(0, 7)},
        "conditioned_accept_rate": float(np.mean(accept)),
        "conditioned_n": n_acc,
        "conditioned_f_exceed": f_cond,
    }


def category(f):
    if f >= 0.5:
        return "支持"
    if f < 0.1:
        return "棄却"
    return "中間"


def run(dist, n, seed):
    rng = np.random.default_rng(seed)
    res = {}
    for model in ["M1_FN", "M2_stochastic", "M3_anarchy"]:
        Yu, Yd, Ye = generate(model, n, dist, rng)
        res[model] = analyse(Yu, Yd, Ye)
        res[model]["category"] = category(res[model]["f_exceed_normalized"])
    return res


def main():
    result = {"seed": SEED, "S_SM": S_SM, "S_crit": S_CRIT,
              "charges6": {k: [list(a), list(b)] for k, (a, b) in CHARGES6.items()},
              "main_dist": "logU_1/3-3", "main_N": 200000,
              "sensitivity_N": 100000}
    result["main"] = run("logU_1/3-3", 200000, SEED)
    result["sensitivity"] = {}
    for i, dist in enumerate(["logU_1/2-2", "logU_1/5-5", "gauss"]):
        result["sensitivity"][dist] = run(dist, 100000, SEED + 1 + i)
    flips = {}
    for model in ["M1_FN", "M2_stochastic", "M3_anarchy"]:
        main_c = result["main"][model]["category"]
        sens_c = {d: result["sensitivity"][d][model]["category"]
                  for d in result["sensitivity"]}
        flips[model] = {"main": main_c, "sensitivity": sens_c,
                        "flipped": any(v != main_c for v in sens_c.values())}
    result["category_flips"] = flips
    cats = [result["main"][m]["category"] for m in result["main"]]
    if all(c == "支持" for c in cats):
        overall = "前提(ii)は生成機構の帰結として支持"
    elif all(c == "棄却" for c in cats):
        overall = "前提(ii)は棄却、生存選択による説明は格下げ"
    else:
        overall = "機構次第"
    result["overall_verdict"] = overall
    print(json.dumps(result, indent=2, ensure_ascii=False))
    with open("six_gen_yukawa_mc_results.json", "w") as fh:
        json.dump(result, fh, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    main()
