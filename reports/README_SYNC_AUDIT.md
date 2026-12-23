# README同期監査（D34、2026-12-24）

対象: `~/workspace/gravix-repo/README.md`（現行）と `REPORT.md` D33時点
（3,767行）および `NEXT_TASKS.md` の判断記録。README自体は変更していない。

## 結論

READMEの既存主張に誤りはないが、2026-12-14時点の内容で止まっており、
D1–D33（2026-12-24）の決定的計算・判断・会計精密化が一切反映されて
いない。特に「Headline results」がPart Iのみで、Part IIの主形採用と
反証条件という現在の到達点が読者に伝わらない。数値の誤り1件
（行数）と、陳腐化による誤読リスク3件がある。

## 不整合一覧

### 1. 行数（数値誤り）
README「the full report (~2,950 lines)」に対し現行REPORT.mdは3,767行。
→ 「(~3,770 lines)」へ修正。

### 2. 主形採用の不在（誤読リスク・大）
REPORT §0・§12.5は形2（C優先・Dirac）を2026-12-24に主形として採用
（委譲権限・覆せる判断）、μ–τ反射を条件付き層として採用と明記。
READMEは「three resolutions」と並列記述のままで、判断済みであることが
伝わらない。
→ Part II紹介文に次を追加:
「As of 2026-12-24, form 2 (C priority, Dirac neutrinos) is adopted as
the main form under decision authority delegated by the project owner
and reversible by them; μ–τ reflection is adopted as a conditional
layer on top of the main accounting (§12.3, §12.5).」

### 3. Headline resultsにPart II/D1–D33がない（陳腐化・大）
現行6項目は全てPart I。以下を「Part II / decisive calculations
(2026-12-24)」として追加すべき（いずれもREPORT §0.1・§12.3・§12.5に
裏付けあり）:
- 有限区間抑制不足: ln抑制0.0091対必要28.9、約3178倍不足。救済候補
  10件全て不合格（D1・D21）。形2の質量3個は約10^5 e-fold区間を条件
  とする条件付き予測。
- Z4成立条件: アノマリー多項式が厳密因数分解し、判定可能なDai–Freed
  成分は全て合格、残部は入力未指定・外部数学整備待ち（D4・D7・D12・
  D13・D15–D18・D20）。
- Δ~1/R起源: 候補9件全て棄却、起源未構築の必須入力として確定
  （D8・D9）。
- ラディオン: 事前登録基準C1–C3で既存機構全不合格、結合抑制も現行
  模型内で閉鎖（D11・D25）。
- 会計: 形2は12予測（3条件付き）・11入力・4未解決。ただし吸収仮定
  明示の下であり、無吸収では入力14、「11個」の精度は11–14
  （D29・D30、§12.5）。構造的入力台帳7項目＋μ–τ層1個。
- 反証可能性は0νββ不在とμ–τ反射の2条件に集中（D32）。

### 4. 残債務文の陳腐化（誤読リスク・中）
README末尾「generation number unresolved..., mass hierarchy
unresolved」は正しいが、Part II債務（Φ動力学、B2定式化、Δ起源、
ラディオン3点、抑制不足）が欠落し、債務が2件だけに見える。
→ 「Part II debts (§13.3): Δ origin, Φ dynamics, B2 formulation,
radion cancellation/coupling/sign, and the ×3178 suppression
shortfall.」を追加。

### 5. Repository contentsの陳腐化（中）
- `reports/` は現在62ファイル。READMEの例示は古い。
- `code/` の列挙にD1–D27のスクリプト（critical_surface_trajectory.py,
  z4_anomaly_check.py, mh_threshold_axion.py, mixed_torsion_ahss.py,
  gamma3_eta.py, equivariant_eta.py, mutau_geometry_check.py,
  radion_coupling_suppression.py等）が欠落。
→ 列挙をやめ「computation scripts and result JSONs for each numbered
test (Part I audits and D-series decisive calculations)」と総称化する
のが保守コスト最小。

### 6. 整合している点（変更不要）
- Braun–Watari、0 of 137、P=0.00095、生存選択、GS予算0.052、Leanの
  6項目はREPORT §0.1の主張1–6と数値一致。
- 「no theory of everything is claimed」、AI開示、批判募集は現行方針と
  一致。
- タイトルはREPORTと同一。

## 修正案の適用順序

1・2・4は短文修正で即時適用可。3はHeadline resultsへの節追加。
5は総称化。いずれも主張の追加ではなくREPORT既載内容の反映であり、
新しい判定は含まない。
