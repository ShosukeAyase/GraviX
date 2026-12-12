# ルートA次計算: アクシオン結合行列の導出と模型の生死判定

日付: 2026-12-12
対象: GraviX-6D v1（`ROUTE_A_6D_SM.md`）。既存結果（6D GSラグランジアンと次元削減）は
Fabbrichesi–Piai–Tasinato, arXiv:hep-ph/0108039 から引用し、我々の計算は
「結合行列の明示、物理的アクシオン／随伴ALPへの回転、窓内での数値確定、
現在の制限との突き合わせ」である。スクリプト: `route_a_axion_couplings.py`、
結果: `route_a_axion_couplings_results.json`。

## 0. 結論

1. **$\Delta_{L,c}\sim M_f$ という「自然な選択」は死んでいる。**
   $\Delta_{L,c}=M_f$ では $f_a\sim2$–$170$ GeV、$g_{a\gamma}^{\rm tot}\sim10^{-4}$–$10^{-2}$
   GeV$^{-1}$ となり、制限 $g_{a\gamma}<0.66\times10^{-10}$ GeV$^{-1}$
   （CAST, arXiv:1705.02290, $m_a\lesssim0.02$ eV）を6〜8桁超過する。
   前レポート §3 の「$f_a$ が基本スケール程度なら $m_a\sim(2$–$6)\times10^{-8}$ eV」
   という桁推定は誤りであり、ここで訂正する。
2. **模型自体は生き残るが、$\Delta_{L,c}$ はコンパクト化スケール級でなければならない。**
   生存域は $\Delta_{L,c}\sim(1$–$30)/R\sim10^{9}$–$10^{11}$ GeV で、
   このとき $f_a\sim10^{8}$–$10^{9}$ GeV、$m_a\sim$ 数 meV、
   $g_{a\gamma}\sim10^{-12}$–$10^{-11}$ GeV$^{-1}$ となる。
   $\Delta$ が $M_f$ でなく $1/R$ 級であることは、GSテンソルの質量パラメータが
   コンパクト化で決まるという解釈とは整合的だが、模型の入力として明示が必要である。
3. **随伴ALPは無質量で、光子結合はアクシオンと同程度か大きい。**
   直接結合だけでは比 $g_{a'\gamma}/g_{a\gamma}$ はパラメータ依存で固定値にならないが、
   $\pi^0$ 混合寄与を含めると生存域で比は $O(0.1$–$10)$ である。
   「無質量ALP＋meVアクシオンの組」が模型の検証可能な予測になる。

## 1. 結合行列の導出

### 1.1 前提（引用と仮定の明示）

- 6D GS項と次元削減後の4Dラグランジアンは hep-ph/0108039 eqs. (4), (14) を引用する。
  オービフォールド射影による因子 $1/2$ は同論文の削減に含まれている。
- 擬スカラー4個 $(b^L,b^c,c^L,c^c)$ の運動項は正準形
  $\frac12\sum(\partial\varphi)^2$（同 eq. (14)）。追加の波動関数規格化は入れない。
- 固定点局在の擬スカラー質量項は入れない（最小分枝、模型の定義）。
- ゲージ結合は低エネルギーの実測値で評価する:
  $\alpha_s=0.118$、$g=0.652$、$g'=0.358$、$\sin^2\theta_W=0.231$。
  $1/R$ スケールへの繰り込み群発展は $O(1)$ の変更であり、結論の桁は変えない。
- $M_{\rm Pl}=RM_f^2$ で $M_{\rm Pl}=1.22\times10^{19}$ GeV（hep-ph/0108039 の規約。
  同論文の $1/R>10^6$ TeV $\Rightarrow M_f>10^{11}$ TeV と整合する）。

### 1.2 結合行列

${\cal L}\supset\sum_i\varphi_i\left[C^G_i\,{\rm Tr}\,V\tilde V
+C^W_i\,{\rm Tr}\,L\tilde L+C^Y_i\,F\tilde F\right]$ と書くと、
$A\equiv R^3/(\sqrt3\,\pi^3)$ として（hep-ph/0108039 eq. (14) の読み取り）

$$
C=\begin{pmatrix}
A\,\dfrac{g_s^2g^2\Delta_L^2}{48} & 0 & 0 & -\dfrac{1}{3\Delta_c^2R}\\[6pt]
A\,\dfrac{g^4\Delta_L^2}{6} & A\,\dfrac{g_s^2g^2\Delta_c^2}{48} &
-\dfrac{1}{3\Delta_L^2R} & 0\\[6pt]
A\,\dfrac{g^2g'^2\Delta_L^2}{144} & -A\,\dfrac{g_s^2g'^2\Delta_c^2}{96} & 0 & 0
\end{pmatrix}
$$

行は $(G,W,Y)$、列は $(b^L,b^c,c^L,c^c)$。構造の要点は2つである。

- $b$ 場の結合は $\Delta^2R^3$ に比例し、$c$ 場の結合は $1/(\Delta^2R)$ に比例する。
  したがって $\Delta$ を大きくすると $b$ 結合が発散的に大きくなり、
  $\Delta$ を小さくすると $c$ 結合が大きくなる。最小化の釣り合いは
  $\Delta^4\sim R^{-4}$、すなわち $\Delta\sim1/R$ である。
  これが結論1・2の起源であり、$\Delta\sim M_f\gg1/R$ は釣り合いから
  $(M_fR)^2=M_{\rm Pl}/M_f\sim10^{5}$ 倍ずれている。
- $c^c$ はグルオンにのみ、$c^L$ は $SU(2)$ にのみ結合する。
  光子結合は $b^L,b^c,c^L$ から来る。

### 1.3 物理的アクシオンと随伴ALPへの回転

光子結合ベクトルは電弱回転（hep-ph/0108039 eq. (21)）から
$\mathbf v_\gamma=\frac12\sin^2\theta_W\,\mathbf C^W+\cos^2\theta_W\,\mathbf C^Y$、
グルオン結合ベクトルは $\mathbf v_G=\mathbf C^G$。
運動項が正準形なので回転は直交変換である。

- 物理的アクシオン: $a=\hat{\mathbf v}_G\cdot\boldsymbol\varphi$。
  崩壊定数は標準規約
  ${\cal L}\supset\frac{\alpha_s}{8\pi}\frac{a}{f_a}G^a\tilde G^a$ と
  ${\rm Tr}\,V\tilde V=\frac12G^a\tilde G^a$ から
  $|\mathbf v_G|=g_s^2/(16\pi^2f_a)$、すなわち
  $f_a=g_s^2/(16\pi^2|\mathbf v_G|)$。質量は
  $m_a\simeq5.7\,\mu{\rm eV}\,(10^{12}\,{\rm GeV}/f_a)$。
- 随伴ALP: $a'$ は $\mathbf v_\gamma$ の $\mathbf v_G$ に直交する成分方向。
  グルオン結合を持たないためQCDポテンシャルを受けず、無質量である
  （$SU(2)$ インスタントン寄与は指数関数的に小さい）。
- 光子結合: ${\cal L}=-\frac14g_{\varphi\gamma}\varphi F_{\rm em}\tilde F_{\rm em}$
  の規約で直接結合は $g_{a\gamma}^{\rm dir}=4|\mathbf v_\gamma\cdot\hat{\mathbf v}_G|$、
  $g_{a'\gamma}=4|\mathbf v_\gamma^{\perp}|$。
  恒星冷却等に効く総量は回転不変量
  $\sqrt{g_{a\gamma}^{{\rm dir}\,2}+g_{a'\gamma}^2}=4|\mathbf v_\gamma|$ である。
- $\pi^0$ 混合によるアクシオン光子結合の寄与は標準形
  $|g_{a\gamma}^{\rm mix}|\simeq\frac{\alpha}{\pi f_a}\times0.96$
  （$E/N-1.92$ の $-1.92$ 部分）を別に評価する。符号の干渉は $O(1)$ の不確定性として扱う。

## 2. 数値表（窓 $M_f\in[10^{14},3\times10^{14}]$ GeV）

$\Delta_L=\Delta_c=\xi/R$ と置いた場合（$\xi$ は無次元比）:

| $M_f$ [GeV] | $\xi$ | $f_a$ [GeV] | $m_a$ | $g_{a\gamma}^{\rm dir}$ | $g_{a\gamma}^{\rm mix}$ | $g_{a'\gamma}$ | $4|\mathbf v_\gamma|$ |
|---|---|---|---|---|---|---|---|
| $10^{14}$ | 1 | $2.3\times10^{7}$ | 0.25 eV | $2.5\times10^{-16}$ | $9.7\times10^{-11}$ | $1.9\times10^{-10}$ | $1.9\times10^{-10}$ |
| $10^{14}$ | 3 | $2.1\times10^{8}$ | 27 meV | $1.8\times10^{-13}$ | $1.1\times10^{-11}$ | $2.1\times10^{-11}$ | $2.1\times10^{-11}$ |
| $10^{14}$ | 10 | $3.1\times10^{8}$ | 18 meV | $3.4\times10^{-11}$ | $7.1\times10^{-12}$ | $5.0\times10^{-12}$ | $3.4\times10^{-11}$ |
| $2\times10^{14}$ | 1 | $9.2\times10^{7}$ | 62 meV | $6.3\times10^{-17}$ | $2.4\times10^{-11}$ | $4.7\times10^{-11}$ | $4.7\times10^{-11}$ |
| $2\times10^{14}$ | 3 | $8.3\times10^{8}$ | 6.9 meV | $4.6\times10^{-14}$ | $2.7\times10^{-12}$ | $5.3\times10^{-12}$ | $5.3\times10^{-12}$ |
| $2\times10^{14}$ | 10 | $1.2\times10^{9}$ | 4.6 meV | $8.5\times10^{-12}$ | $1.8\times10^{-12}$ | $1.2\times10^{-12}$ | $8.6\times10^{-12}$ |
| $3\times10^{14}$ | 3 | $1.9\times10^{9}$ | 3.1 meV | $2.0\times10^{-14}$ | $1.2\times10^{-12}$ | $2.3\times10^{-12}$ | $2.3\times10^{-12}$ |
| $3\times10^{14}$ | 10 | $2.8\times10^{9}$ | 2.0 meV | $3.8\times10^{-12}$ | $7.9\times10^{-13}$ | $5.5\times10^{-13}$ | $3.8\times10^{-12}$ |

$\Delta_{L,c}=M_f$ の場合（棄却）: $f_a=2.1$ / $34$ / $170$ GeV、
$4|\mathbf v_\gamma|=5.1\times10^{-3}$ / $3.2\times10^{-4}$ / $6.3\times10^{-5}$ GeV$^{-1}$
（$M_f=1,2,3\times10^{14}$ GeV）。

生存域の走査（条件: $4|\mathbf v_\gamma|<0.66\times10^{-10}$ GeV$^{-1}$ かつ
$f_a>10^9$ GeV、後者はSN1987A級の核子結合制限の目安）:

| $M_f$ [GeV] | $\log_{10}(\Delta_L/{\rm GeV})$ | $\log_{10}(\Delta_c/{\rm GeV})$ | $1/R$ [GeV] |
|---|---|---|---|
| $10^{14}$ | 9.15–9.65 | 9.75–11.38 | $8.2\times10^{8}$ |
| $2\times10^{14}$ | 9.45–10.55 | 10.05–12.28 | $3.3\times10^{9}$ |
| $3\times10^{14}$ | 9.62–11.07 | 10.22–12.80 | $7.4\times10^{9}$ |

すなわち $\Delta_L$ は $1/R$ の数倍以内に強く制限され（$b^L$ と $c^L$ の光子結合の
釣り合い）、$\Delta_c$ はやや広い。$\Delta\sim M_f\sim10^{14}$ GeV は生存域から
2〜5桁外れている。

## 3. 制限との突き合わせと判定

- CAST制限 $g_{a\gamma}<0.66\times10^{-10}$ GeV$^{-1}$（$m_a\lesssim0.02$ eV、
  arXiv:1705.02290）: 生存域（$\xi\gtrsim3$）では総量
  $4|\mathbf v_\gamma|\lesssim3\times10^{-11}$ GeV$^{-1}$ で満たす。
  $\xi=1$、$M_f=10^{14}$ GeV では $1.9\times10^{-10}$ で超過し棄却される。
- 核子結合／SN1987A: $f_a\gtrsim10^9$ GeV が目安。$\xi=3$–$10$、
  $M_f\gtrsim2\times10^{14}$ GeV で満たす。$M_f=10^{14}$ GeV では
  $\Delta_L$ の微調整域でのみ $f_a>10^9$ GeV に届く。
- 無質量ALP: $g_{a'\gamma}\sim10^{-12}$–$10^{-11}$ GeV$^{-1}$ は
  CAST・恒星制限の直下であり、次世代ヘリオスコープ（IAXO級）の到達域に入る。

**判定**: 模型の最小分枝は生き残る。ただし予測は前レポートから次のように修正される。

1. $f_a$ は基本スケールではなく $10^{8}$–$10^{9}$ GeV 級、$m_a$ は
   $10^{-8}$ eV 級ではなく **meV 級**である。これはむしろ検証可能性を上げる
   （meVアクシオンはMADMAX級・誘電体ハロスコープの標的域）。
2. $\Delta_{L,c}\sim1/R$ 級であることが模型の必須入力になる。
   GSテンソルの質量パラメータがコンパクト化スケールで決まる機構
   （例: 2形式の運動項の起源が余剰次元幾何にある場合）は未構築であり、
   債務として明示する。
3. 随伴ALPは無質量で $g_{a'\gamma}$ がアクシオン光子結合と同程度以上であり、
   「meVアクシオン＋無質量ALP」の組が模型の署名になる。
   比 $g_{a'\gamma}/g_{a\gamma}$ は直接結合だけでは固定値にならない
   （$\xi$ に強く依存）が、混合寄与込みで生存域では $O(0.1$–$10)$ である。
   前レポート §5 の判定基準「比が $O(1)$ の固定値として出れば確定」は
   満たされず、比は予測ではなくパラメータ依存量として記録する。

## 4. 残る不確定性

- ゲージ結合の評価スケール（低エネルギー値 vs $1/R$ での値）で係数は $O(1)$ 動く。
- $\pi^0$–$\eta$ 混合の正確な係数と符号干渉は $g_{a\gamma}$ に $O(1)$ の不確定性を与える。
- 固定点局在項を入れれば全結合が変わるが、それは最小分枝の定義から外れる。
- $\Delta_{L,c}$ の起源（なぜ $1/R$ 級か）は未構築。UV完備化の債務は前レポートの通り残る。

## 参考文献

- Fabbrichesi–Piai–Tasinato, arXiv:hep-ph/0108039（GS項、次元削減、eq. (14) の結合）
- Dobrescu–Poppitz, arXiv:hep-ph/0102010（場内容と世代数）
- CAST Collaboration, arXiv:1705.02290（$g_{a\gamma}$ 制限）
- 本プロジェクト: `ROUTE_A_6D_SM.md`（模型定義と窓）、
  `route_a_axion_couplings.py`（本計算）
