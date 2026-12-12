/-
  GraviX no-go の数学的核の形式化

  主張（Claude共有チャットで得られた結果の再構成）:
  F理論局所E点模型において、左巻き10零モードが一つの運動項グラム行列を共有し、
  アップ型湯川点で各世代の零点次数が 0,1,2、混合が一つの局所座標内での
  湯川点ずれからのみ生じ、補正が摂動的であるという4仮定の下で、混合比は

      |V_us / V_cb| = 2 * D2^(3/2) / (D1^(3/2) * D3^(1/2))

  と書ける。ここで Dk は単項式 1, z, z^2 のグラム行列式（k=1,2,3）である。
  零モード分布が回転対称ならグラム行列は対角化され、モーメント
  m_k = ∫ |z|^(2k) dμ を用いて D1 = m0, D2 = m0*m1, D3 = m0*m1*m2 となる。

  このファイルで証明するのは、その数学的核である:
    (1) モーメント不等式 m1^2 ≤ m0*m2（Cauchy–Schwarz）。離散測度で形式化する。
    (2) したがって D2^3 ≤ D1^3 * D3。
    (3) したがって混合比 R = 2*D2^(3/2)/(D1^(3/2)*D3^(1/2)) は R ≤ 2 を満たす。
    (4) ガウス型モーメント (m0,m1,m2) = (1,1,2) では R^2 = 2、すなわち R = √2。
    (5) 回転対称性（グラム行列の対角性）の仮定は本質的である:
        任意の正の D1,D2,D3 に対しては R ≤ 2 は成り立たない。

  物理側の仮定（4仮定から混合比の公式が導かれること、実測値が約5.5であること）は
  このファイルの範囲外であり、ここでは証明していない。
-/

import Mathlib.Tactic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

open Finset

namespace GraviX.NoGo

/-- 離散測度に対するモーメント。`w i` は重み、`x i = |z_i|^2`。 -/
noncomputable def moment {ι : Type*} (s : Finset ι) (w x : ι → ℝ) (k : ℕ) : ℝ :=
  ∑ i ∈ s, w i * x i ^ k

/-- (1) モーメント不等式: 重みが非負なら m1^2 ≤ m0 * m2。
    Cauchy–Schwarz 不等式を f i = √(w i), g i = √(w i) * x i に適用する。 -/
theorem moment_sq_le {ι : Type*} (s : Finset ι) (w x : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) :
    (moment s w x 1) ^ 2 ≤ moment s w x 0 * moment s w x 2 := by
  have hcs := Finset.sum_mul_sq_le_sq_mul_sq s
    (fun i => Real.sqrt (w i)) (fun i => Real.sqrt (w i) * x i)
  have h1 : (∑ i ∈ s, Real.sqrt (w i) * (Real.sqrt (w i) * x i)) = moment s w x 1 := by
    apply Finset.sum_congr rfl
    intro i hi
    rw [← mul_assoc, Real.mul_self_sqrt (hw i hi)]
    simp
  have h2 : (∑ i ∈ s, Real.sqrt (w i) ^ 2) = moment s w x 0 := by
    apply Finset.sum_congr rfl
    intro i hi
    rw [Real.sq_sqrt (hw i hi)]
    simp
  have h3 : (∑ i ∈ s, (Real.sqrt (w i) * x i) ^ 2) = moment s w x 2 := by
    apply Finset.sum_congr rfl
    intro i hi
    rw [mul_pow, Real.sq_sqrt (hw i hi)]
  rw [h1, h2, h3] at hcs
  exact hcs

/-- 回転対称な場合のグラム行列式。D1 = m0, D2 = m0*m1, D3 = m0*m1*m2。 -/
structure GramData where
  m0 : ℝ
  m1 : ℝ
  m2 : ℝ

namespace GramData

def D1 (g : GramData) : ℝ := g.m0
def D2 (g : GramData) : ℝ := g.m0 * g.m1
def D3 (g : GramData) : ℝ := g.m0 * g.m1 * g.m2

/-- 混合比 R = 2 * D2^(3/2) / (D1^(3/2) * D3^(1/2))。
    D^(3/2) = D * √D と書く。 -/
noncomputable def ratio (g : GramData) : ℝ :=
  2 * (g.D2 * Real.sqrt g.D2) / (g.D1 * Real.sqrt g.D1 * Real.sqrt g.D3)

/-- (2) D2^3 ≤ D1^3 * D3。差は m0^3 * m1 * (m0*m2 - m1^2) に等しい。 -/
theorem D2_cube_le (g : GramData)
    (hm0 : 0 ≤ g.m0) (hm1 : 0 ≤ g.m1)
    (hcs : g.m1 ^ 2 ≤ g.m0 * g.m2) :
    g.D2 ^ 3 ≤ g.D1 ^ 3 * g.D3 := by
  have hdiff : g.D1 ^ 3 * g.D3 - g.D2 ^ 3
      = g.m0 ^ 3 * g.m1 * (g.m0 * g.m2 - g.m1 ^ 2) := by
    simp only [D1, D2, D3]
    ring
  have hnonneg : 0 ≤ g.m0 ^ 3 * g.m1 * (g.m0 * g.m2 - g.m1 ^ 2) := by
    apply mul_nonneg (mul_nonneg (pow_nonneg hm0 3) hm1)
    linarith
  linarith [hdiff ▸ hnonneg]

/-- 混合比の二乗: R^2 = 4 * D2^3 / (D1^3 * D3)。 -/
theorem ratio_sq (g : GramData)
    (hD1 : 0 < g.D1) (hD2 : 0 ≤ g.D2) (hD3 : 0 < g.D3) :
    g.ratio ^ 2 = 4 * g.D2 ^ 3 / (g.D1 ^ 3 * g.D3) := by
  unfold ratio
  rw [div_pow]
  have e1 : (2 * (g.D2 * Real.sqrt g.D2)) ^ 2 = 4 * g.D2 ^ 3 := by
    rw [mul_pow, mul_pow, Real.sq_sqrt hD2]
    ring
  have e2 : (g.D1 * Real.sqrt g.D1 * Real.sqrt g.D3) ^ 2 = g.D1 ^ 3 * g.D3 := by
    rw [mul_pow, mul_pow, Real.sq_sqrt hD1.le, Real.sq_sqrt hD3.le]
    ring
  rw [e1, e2]

theorem ratio_nonneg (g : GramData)
    (hD1 : 0 < g.D1) (hD2 : 0 ≤ g.D2) (_hD3 : 0 < g.D3) :
    0 ≤ g.ratio := by
  unfold ratio
  apply div_nonneg
  · exact mul_nonneg (by norm_num) (mul_nonneg hD2 (Real.sqrt_nonneg _))
  · exact mul_nonneg (mul_nonneg hD1.le (Real.sqrt_nonneg _)) (Real.sqrt_nonneg _)

/-- (3) 主定理: 回転対称な分布では混合比は 2 以下である。 -/
theorem ratio_le_two (g : GramData)
    (hm0 : 0 < g.m0) (hm1 : 0 < g.m1) (hm2 : 0 < g.m2)
    (hcs : g.m1 ^ 2 ≤ g.m0 * g.m2) :
    g.ratio ≤ 2 := by
  have hD1 : 0 < g.D1 := hm0
  have hD2 : 0 ≤ g.D2 := by
    simp only [D2]; positivity
  have hD3 : 0 < g.D3 := by
    simp only [D3]; positivity
  have hcube := g.D2_cube_le hm0.le hm1.le hcs
  have hsq : g.ratio ^ 2 ≤ 4 := by
    rw [g.ratio_sq hD1 hD2 hD3]
    rw [div_le_iff₀ (by positivity : (0:ℝ) < g.D1 ^ 3 * g.D3)]
    linarith
  have hnonneg := g.ratio_nonneg hD1 hD2 hD3
  nlinarith [hsq, hnonneg]

/-- 離散測度版の主定理: 重み非負の任意の離散分布（回転対称性の下で
    モーメントで記述されるもの）に対して混合比は 2 以下。 -/
theorem ratio_le_two_of_discrete {ι : Type*} (s : Finset ι) (w x : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i)
    (hm0 : 0 < moment s w x 0) (hm1 : 0 < moment s w x 1)
    (hm2 : 0 < moment s w x 2) :
    (⟨moment s w x 0, moment s w x 1, moment s w x 2⟩ : GramData).ratio ≤ 2 :=
  ratio_le_two _ hm0 hm1 hm2 (moment_sq_le s w x hw)

/-- (4) ガウス型モーメント (1,1,2) では R^2 = 2。 -/
theorem gaussian_ratio_sq :
    (⟨1, 1, 2⟩ : GramData).ratio ^ 2 = 2 := by
  have h := ratio_sq (⟨1, 1, 2⟩ : GramData) (by norm_num [D1])
    (by norm_num [D2]) (by norm_num [D3])
  rw [h]
  norm_num [D1, D2, D3]

/-- (5) 回転対称性の仮定は本質的である。
    グラム行列式がモーメントの積の形をしていない場合（非回転対称な分布に
    対応しうる場合）、比の公式だけからは上限 2 は従わない。
    反例: D1 = 1, D2 = 2, D3 = 1 なら R = 4√2 > 2。 -/
theorem bound_fails_without_symmetry :
    ∃ D1 D2 D3 : ℝ, 0 < D1 ∧ 0 < D2 ∧ 0 < D3 ∧
      2 < 2 * (D2 * Real.sqrt D2) / (D1 * Real.sqrt D1 * Real.sqrt D3) := by
  refine ⟨1, 2, 1, one_pos, by norm_num, one_pos, ?_⟩
  simp only [Real.sqrt_one, mul_one]
  have h : (1:ℝ) < Real.sqrt 2 := by
    nlinarith [Real.sq_sqrt (show (0:ℝ) ≤ 2 by norm_num), Real.sqrt_nonneg 2]
  linarith

end GramData

end GraviX.NoGo
