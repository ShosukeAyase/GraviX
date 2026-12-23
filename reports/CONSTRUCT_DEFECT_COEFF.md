# 欠陥結合係数3/4のバルク作用からの導出（構築チャンクC13）

日付: 2026-12-24
対象: C1 `CONSTRUCT_B2_FORMULATION.md` §4–5、C12
`CONSTRUCT_COCYCLE_U1.md` §3残部(ii)「欠陥結合係数 $3/4$ の
バルク作用からの導出と規格化の確定」。C1では欠陥結合
$S_{\rm defect}=\frac34\int_{\Sigma_4}\hat B^L\wedge(f_Y+3f_X)$ が
「規格化はD18の係数に一致させる」と手で置かれ、well-defined条件
$\frac34m\in\mathbb{Z}$、すなわち $4\mid m$ が規格化条件つきで
課されていた。本レポートはこの係数をバルクGS項の局在化として
導出し、規格化と $4\mid m$ 条件の成否を確定する。
計算スクリプト: `construct_defect_coeff_check.py`（有理数厳密計算）。

## 0. 事前登録した成功基準・棄却基準（試行前に固定）

- **成功基準**: (S1) 欠陥結合が、手で加えた項ではなくバルク
  GS作用を $\Phi$ ひも背景で評価した帰結として導出され、
  係数が固定される。(S2) 規格化（$b^L=\hat B^L/2\pi$ の周期
  $m$、位相 $\exp(2\pi i\Gamma)$、$\Gamma=S/2\pi$）の下で
  well-defined条件が確定し、$4\mid m$ の要否が決まる。
  (S3) 追加の選択・入力なしで成立するか、必要な場合は価格が
  明示される。
- **棄却基準**: (R1) 係数が未計上の選択に依存し、その選択で
  well-defined条件が変わる場合は、導出とは数えず選択を入力として
  明示し直す。(R2) D4因数分解・D12周期条件・D18流入係数と
  矛盾する場合は、どちらが誤りかを特定する。(R3) 対称化因子
  （同一因子の二重出現）を落とした代入を導出として使わない。

## 1. 規格化の固定

C6 §1、C12 §1の規格化を採用する。$b^i=\hat B^i/(2\pi)$、
曲面ホロノミーは $\exp(2\pi i\int_\Sigma b^i)$、大ゲージ変換の
シフト単位は $\int b^i\in m\mathbb{Z}$（格子 $\Lambda^{(m)}$、
D12）。位相は $\exp(2\pi i\Gamma)$、$\Gamma=S/(2\pi)$ と書く。
バルクGS項はC1 §2.2、C12 §2.1のペアリング

$$
\Gamma_{\rm GS}\supset \int_{M_6} b^L\wedge Z_L'(A)
\;+\; b^c\wedge Z_c'(A),
$$

係数1である。ここで $Z_L'$ は $Y_4$ に $X_4$ の定数倍を加えた
もの（$Z_L'=Y_4+aX_4$、$a$ は降下スキーム／反項の選択。
$Z_L'=\partial I_8/\partial t_2=Y_4+\frac{N_{\rm gen}}{12}X_4$ が
代表例、C8）であり、$Z_c'$ は $X_4$ の定数倍である。
以下の導出で効くのは $Z_L'$ の $f_X$ 依存部分のみであり、
$X_4=t_2-\frac12f_Y^2$ は $f_X$ を含まないため、$a$ の選択に
依存しない。係数1という規格化はD12周期条件
（$m\int Y_4\in\mathbb{Z}$）の前提そのものであり、本レポートは
この前提の下で欠陥係数を導出する。前提自体の原典
（hep-ph/0108039 eq. (4)）からの独立確認は §5 に残部として
明示する。

因数分解（D4、$N_{\rm gen}=3$）:

$$
I_8=X_4\wedge Y_4,\qquad
Y_4\supset N_{\rm gen}\,f_X\bigl(f_Y+3f_X\bigr)
=3f_Yf_X+9f_X^2 .
$$

## 2. 導出: バルク項のひも背景での局在化

$\Phi$（$U(1)_X$ 電荷4）の単位巻きひも $\Sigma_4\subset M_6$ の
周りでは、横断円盤 $D_2$ に対して

$$
\int_{D_2} f_X=\pm\frac14
$$

である（$\oint A_X=\pm2\pi/4$、D18 11b。符号は巻き付きの向き）。
背景場を、ひもに局在する部分と滑らかな接線方向背景に分解する:

$$
f_X=f_0+\frac14\,\eta,\qquad
\int_{D_2}\eta=1,
$$

$\eta$ は $\Sigma_4$ のPoincaré双対2形式カレント、
$f_0$ は $\Sigma_4$ への制限が接線方向背景 $f_X|_{\Sigma_4}$ を
与える滑らかな延長である。$\eta$ は横断2次元方向の最高次形式
なので $\eta\wedge\eta=0$ である。

バルク項の $f_X$ 依存部分に代入すると、

$$
\begin{aligned}
N_{\rm gen}\bigl(f_Y\wedge f_X+3f_X\wedge f_X\bigr)
&=N_{\rm gen}\bigl(f_Y\wedge f_0+3f_0\wedge f_0\bigr)\\
&\quad+N_{\rm gen}\Bigl[\frac14\,\eta\wedge f_Y
+3\cdot2\cdot\frac14\,\eta\wedge f_0\Bigr]
+3N_{\rm gen}\cdot\frac1{16}\,\eta\wedge\eta .
\end{aligned}
$$

第3項は消え、第2項が欠陥上に局在する。$f_X^2$ 項では
局在部分と接線部分の交差が2通り現れるため、係数は
$3\times2\times\frac14=\frac32$（$N_{\rm gen}=3$ で $9/2$）と
なる。したがって欠陥結合は手で加える項ではなく、

$$
\boxed{\;
\Gamma_{\rm defect}
=\frac34\int_{\Sigma_4} b^L\wedge\bigl(f_Y+6f_X\bigr)
\;}
\qquad
\Bigl(S_{\rm defect}=\frac34\int_{\Sigma_4}
\hat B^L\wedge\bigl(f_Y+6f_X\bigr)\Bigr)
$$

と導出される。$b^c$ 項は $Z_c'\propto X_4$ が $f_X$ を含まない
ため欠陥結合を生じない。

### 2.1 D18・C1・C12の形の訂正

D18 11eの流入多項式 $\frac{N_{\rm gen}}4(f_Y+3f_X)X_4$ と
C1 §4の欠陥結合 $\frac34\hat B^L\wedge(f_Y+3f_X)$ は、
$f_X(f_Y+3f_X)$ の一方の $f_X$ だけを局在磁束に置換し、
$f_X^2$ 項の交差因子2を落とした代入である（棄却基準R3に
該当）。正しい流入多項式は、$I_8$ の $f_X$ 微分に磁束
$1/4$ を掛けた

$$
I_6^{\rm inflow}
=\frac14\,\frac{\partial I_8}{\partial f_X}\Big|_{f_0}
=\frac34\,\bigl(f_Y+6f_X\bigr)\wedge X_4
$$

であり、欠陥結合の形もこれに対応する。係数 $3/4$ 自体は
$f_Y$ 項の係数として正しく、誤っていたのは $f_X$ 項の
相対係数（3でなく6）である。

### 2.2 独立照合: 流入アノマリー相殺

欠陥上の流入アノマリーの $SU(2)$ 成分は、降下
$I_5^{\rm inflow}=\frac34(f_Y+6f_X)\wedge X_3$ の変分
$\delta I_5=d\bigl[\frac34(f_Y+6f_X)\wedge\omega_2^X\bigr]$
で与えられる。欠陥結合の変分は、シフト
$\delta b^L=-\omega_2^{SU(2)}$（規格化した降下）の下で
$\delta\Gamma_{\rm defect}
=-\frac34\int_{\Sigma_4}\omega_2^{SU(2)}\wedge(f_Y+6f_X)$
であり、$SU(2)$ 成分をちょうど相殺する。係数 $3/4$ は
局在化と流入相殺の2経路で一致する。$U(1)_Y,U(1)_X$ 成分は
$\sigma,\theta$ のWZ項の局在化が担う部門であり、本導出の
対象外である（§5）。

## 3. well-defined条件: $4\mid m$ は不要

大ゲージ変換 $\delta b^L=m\,u$（$u$ は $\Sigma_4$ 上の整数
2クラス）に対する位相変化は

$$
\exp\Bigl(2\pi i\,m\Bigl[\frac34\int_{\Sigma_4}u\wedge f_Y
+\frac92\int_{\Sigma_4}u\wedge f_X\Bigr]\Bigr)
$$

である。フラックス量子化（D12表）:
$\int_{\Sigma_2}f_Y\in\frac6n\mathbb{Z}$（商構造 $\Gamma_n$）、
$\int_{\Sigma_2}f_X\in\mathbb{Z}$。相関を無視した最悪ケースで
指数の整数性を判定すると（スクリプト）:

| 組 | $f_Y$ 項の指数 | $f_X$ 項の指数 | 整数か |
|---|---|---|---|
| $(\Gamma_1,m=2)$ | $9$ | $9$ | ○ |
| $(\Gamma_3,m=2)$ | $3$ | $9$ | ○ |
| $(\Gamma_2,m=4)$ | $9$ | $18$ | ○ |
| $(\Gamma_6,m=4)$ | $3$ | $18$ | ○ |
| $(\Gamma_2,\Gamma_6,m=8)$ | 整数 | 整数 | ○ |
| $m$ 奇数（全 $\Gamma_n$） | — | 半整数 | × |

すなわち欠陥結合のwell-defined条件は、D12で許容された組
（$(\Gamma_1,\Lambda^{(2)})$、$(\Gamma_3,\Lambda^{(2)})$、
$(\Gamma_2,\Lambda^{(8)})$、$(\Gamma_6,\Lambda^{(8)})$）を
全て含み、新しい制限を課さない。C1 §4・C12 §2.3の
「$4\mid m$ が必要で $m=2$ の組は棄却」は、誤った相対係数
（$f_X$ 係数 $9/4$）とフラックス量子化を入れない評価
（$\frac34m\in\mathbb{Z}$）の二重の人工物であり、撤回する。
$m=2$ の組は欠陥部門でも生き残る。

これは当然の帰結でもある。欠陥結合はバルク項の評価そのもの
であり、バルク・ペアリングがwell-definedな組では、その
局在化が追加条件を課すことはない。今回の計算は、その
整合性が係数レベルで実際に成り立つことの確認である。

## 4. 事前登録基準に対する判定

- S1（バルクからの導出）: **達成**。係数は
  $\Gamma_{\rm defect}=\frac34\int b^L\wedge(f_Y+6f_X)$ と
  固定され、手置きの規格化は不要になった。D18・C1の形は
  $f_X$ 相対係数について訂正される。
- S2（well-defined条件）: **達成**。$4\mid m$ は不要であり、
  欠陥部門はD12許容組に新しい制限を課さない。C12残部(ii)は
  この形で閉じる。
- S3（価格）: 追加価格なし。構造的入力「大域形＋格子の組+1」の
  内訳は $4\mid m$ への絞り込みを受けず、D12の許容組のままである。
- R1: 発火しない。係数は降下スキーム選択 $a$（$Z_L'$ の
  $X_4$ 混合）に依存しない。
- R2: D4・D12とは整合する。D18 11eとC1 §4の形とは矛盾し、
  §2.1の通りそちらが対称化因子の落としとして訂正される。
- R3: 本導出は交差因子2を明示して行った。

## 5. 残部（成果に数えない）

1. バルク・ペアリング係数1（$\Gamma_{\rm GS}\supset\int b^L\wedge
   Z_L'$）の、原典 hep-ph/0108039 eq. (4) の規格化からの
   独立確認。本導出はD12周期条件と同一の前提の下にある。
   前提が係数 $\kappa_L\ne1$ に変われば欠陥係数は
   $\kappa_L\cdot\frac34$ に比例して変わり、D12の許容組も
   連動して変わるため、模型内部の整合性は保たれるが、
   組の同定は前提に依存する。
2. $\sigma,\theta$ WZ項の局在化が担う $U(1)_Y,U(1)_X$ 成分の
   係数確定。特にC12 §2.3の $\theta$ 項の形
   $\frac34(f_Y+3f_X)X_4$ には本レポートと同型の対称化の
   問題があり、スキーム指定なしには確定しない。
3. $\Gamma_2,\Gamma_6$ の分数フラックス相関込み周期算術
   （C12残部(i)、バルク側の問題であり欠陥係数とは独立）。

## 6. ToE完成4条件への距離

- 条件1（量子重力の定式化）: 近づいていない。UV完備化には
  触れていない。
- 条件2（SM導出・入力削減）: 不変。入力数は変わらない
  （$4\mid m$ 絞り込みの撤回は選択肢を広げる方向であり、
  入力削減ではない）。
- 条件3（新予測の確認）: 不変。
- 条件4（数学的整合性・一意性）: わずかに前進。欠陥結合が
  手置きから導出に変わり、誤った相対係数と人工的な
  $4\mid m$ 条件が除去され、バルクと欠陥の整合性が
  係数レベルで確認された。一意性は依然として得られていない
  （許容組は複数残る）。

## 出典

- `CONSTRUCT_B2_FORMULATION.md`（C1。欠陥結合の手置きと
  $4\mid m$ 条件、ペアリング定義）
- `CONSTRUCT_COCYCLE_U1.md`（C12。残部(ii)の所在、規格化）
- `PHI_DEFECT_SCOPE.md`（D18。流入係数、$\Phi$ 電荷4、
  ひも磁束 $1/4$）
- `Z4_ANOMALY_CHECK.md`（D4。因数分解 $I_8=X_4\wedge Y_4$）
- `GS_QUANTIZATION_PAIRS.md`（D12。周期格子 $\Lambda^{(m)}$、
  フラックス量子化表、許容組）
- `CONSTRUCT_XIC_SCALING.md`（C8。$Z_L'$ の形
  $\partial I_8/\partial t_2$ との比例）
- 本レポートの計算: `construct_defect_coeff_check.py`
  （局在化係数、well-defined条件の表、旧形との比較）
