# D44 コード再現性監査（2026-12-24）

対象: `~/workspace/gravix-repo/code/` の全スクリプト（Python 25本、C 1本）と結果JSON 16件。
方法: `code/` を `/tmp/d44/run/` に複製し、複製内のJSONを削除したうえで全Pythonスクリプトを
作業ディレクトリ＝複製ディレクトリとして順に実行（タイムアウト900秒/本）。生成JSONを原本と
バイト比較・意味比較した。Cヘルパーは単独でもコンパイル・実行し、`epsilon_c2_enumeration_results.json`
の `nf6` 部門と照合した。環境: Python 3.12.3、numpy 1.26.4、scipy 1.11.4、gcc 13.3.0、4コア。
REPORT.md記載値は見出し数値の抜き取り照合（全数値の網羅照合ではない）。

## 結論

- **全25本が終了コード0で完走**（合計約651秒）。実行不能・タイムアウトはなし。
  最長は `six_gen_yukawa_mc.py` 144.8秒、`gs_budget_enumeration.py` 127.8秒、
  `charge_enumeration.py` 110.7秒、`neutrino_sector_mc.py` 100.9秒。
  stderr出力は全本ゼロ。乱数は全て固定シードで、MC結果も完全再現した。
- **結果JSON 16件中15件がバイト単位で完全一致**（意味比較も一致）。
  残る1件 `mh_threshold_axion_results.json` も内容は一致したが、後述の絶対パス問題がある。
- Cヘルパー単独実行（43.9秒）の出力9項目は全てJSONの `nf6` 部門と一致。
- ただし再現性の記述（REPORT.md §1.4）と実態に3件の齟齬、JSON内容に1件の誤りがある（下記）。

## スクリプト別結果

| スクリプト | 秒 | 出力 | 原本JSONとの一致 |
|---|---:|---|---|
| ac_form1_trajectory.py | 12.2 | JSON | バイト一致 |
| charge_enumeration.py | 110.7 | JSON | バイト一致 |
| critical_surface_trajectory.py | 3.6 | JSON | バイト一致 |
| direction_b_sensitivity.py | 13.7 | JSON | バイト一致 |
| ed03_premises_calc.py | 6.5 | 標準出力のみ | — |
| epsilon_c2_enumeration.py (+.c) | 57.4 | JSON | バイト一致 |
| equivariant_eta.py | 0.2 | 標準出力のみ | — |
| gamma3_eta.py | 0.2 | 標準出力のみ | — |
| gs_budget_enumeration.py | 127.8 | JSON | バイト一致 |
| higgs_lifetime_ratio.py | 6.4 | JSON | バイト一致 |
| mass_hierarchy_mc.py | 53.9 | JSON | バイト一致 |
| mh_threshold_axion.py | 0.1 | JSON（絶対パス） | 内容一致 |
| mixed_torsion_ahss.py | 0.0 | 標準出力のみ | — |
| mutau_geometry_check.py | 0.2 | 標準出力のみ | — |
| neutrino_sector_mc.py | 100.9 | JSON | バイト一致 |
| radion_coupling_suppression.py | 0.1 | 標準出力のみ | — |
| route_a_axion_couplings.py | 8.0 | JSON生成 | **原本がリポジトリに無い** |
| route_b_radion_calc.py | 0.1 | JSON | バイト一致（ただし内容に誤り、下記） |
| route_c_stability_matrix.py | 0.7 | JSON | バイト一致 |
| six_gen_yukawa_mc.py | 144.8 | JSON | バイト一致 |
| stage_a_braun_watari.py | 0.1 | JSON | バイト一致 |
| stage_b_enumerate.py | 1.1 | JSON | バイト一致 |
| verify1_calc.py | 0.0 | 標準出力のみ | — |
| verify2_moduli_volume.py | 2.0 | JSON | バイト一致 |
| z4_anomaly_check.py | 0.1 | JSON生成 | **原本がリポジトリに無い** |
| epsilon_c2_enumeration.c（単独） | 43.9 | 標準出力JSON | 9項目全一致 |

## 齟齬・誤り

1. **§1.4の記述が実態より強い。** 「Every quantitative claim … with its output in a JSON file
   of the corresponding name」とあるが、25本中7本（`ed03_premises_calc.py`、`equivariant_eta.py`、
   `gamma3_eta.py`、`mixed_torsion_ahss.py`、`mutau_geometry_check.py`、
   `radion_coupling_suppression.py`、`verify1_calc.py`）は標準出力のみでJSONを書かず、
   2本（`route_a_axion_couplings.py`、`z4_anomaly_check.py`）はJSONを生成するが
   その原本がリポジトリ `code/` に収載されていない。数値自体は再実行で再現するが、
   「対応するJSONがある」は9本について不正確。修正案: 欠落JSON 2件を収載し、
   標準出力のみの7本はその旨を§1.4に明記する（またはJSON出力を追加する）。
2. **`mh_threshold_axion.py` の出力先が絶対パス** `/home/hatch/workspace/gravix/mh_threshold_axion_results.json`
   で、リポジトリ外へ書く。他の環境ではそのパスが無ければ失敗し、リポジトリ内JSONは更新されない。
   内容自体は原本と一致（SHA-256同一）。修正案: スクリプト相対パスに直す。
3. **作業ディレクトリ依存。** JSONを書く18本のうちスクリプト位置基準なのは4本
   （`ac_form1_trajectory.py`、`critical_surface_trajectory.py`、`epsilon_c2_enumeration.py`、
   `route_c_stability_matrix.py`）のみで、他はカレントディレクトリ相対。
   リポジトリ直下から `python code/charge_enumeration.py` と実行するとJSONが直下に生成され、
   `code/` 内の原本は更新されない。`ed03_premises_calc.py` は `higgs_lifetime_ratio` を
   importするため、スクリプトのあるディレクトリがパスに入る実行方法が必要。
   修正案: §1.4に「`code/` 内で実行する」旨を明記するか、出力先を統一する。
4. **`route_b_radion_results.json` の `digits_bulkCC: 101.9` は誤り。**
   スクリプトが計算して標準出力に出す値は100.9（R=5μm）でREPORT.mdの100.9と一致するが、
   JSONへは定数101.9がハードコードされている。再実行でバイト一致するのは誤りごと再現するためで、
   JSON単体を読むとREPORT.mdと1桁食い違う。修正案: 計算値を使うよう直し、JSONを再生成する。
   同JSONの `digits_M5: 81.7`、`digits_EW: 54.6` もハードコードだが計算値と一致している。

## REPORT.md記載値の抜き取り照合

以下は再実行出力・JSONとREPORT.md本文の一致を確認した（不一致なし）。

- 抑制 $\ln$ 0.0091対必要28.9、不足3178倍（`critical_surface_trajectory.py`、REPORT §12.3他）
- 非超対称2/1,507、最良RMS 0.432 dex（`charge_enumeration.py`、タイトル・§3）
- $\epsilon=0.22$ 固定の超過数154,954,582、$f=0.052$／0.0522（§6）
- ラディオン $D=81.7$–$100.9$（`route_b_radion_calc.py` 標準出力、§9.3。JSONの101.9は上記誤り）
- $\mu$–$\tau$ 違反ノルム6.71（`mutau_geometry_check.py` 標準出力6.7123、§12.3）
- 結合抑制 $\simeq2\times10^4$ 倍（`radion_coupling_suppression.py` 標準出力20412、§9.3）
- 混合ねじれ階数 $\Gamma_1$: 2と7、$\Gamma_2$: 3と6、$E_3$ 次元0（`mixed_torsion_ahss.py`）
- 同変 $\eta$: $N_{\rm gen}=3$ で固定点ごと位相 $-1$、積 $+1$（`equivariant_eta.py`）
- $L^7$ 型 $\eta$ 1世代 $\pm2/3$（`gamma3_eta.py`）

限界: REPORT.mdの全数値の網羅照合ではなく、見出し数値と標準出力のみのスクリプトの
主要値に限る。JSONがバイト一致した15件については、JSON経由の数値は再現が保証されるが、
REPORT.mdへの転記誤りまでは本監査では排除できない（D38/D40で別途点検済みの範囲を除く）。

## 判定

計算の再現性そのものは高い（全完走、MC含めバイト一致）。直すべきは記述と収載の齟齬3件と
JSON定数1件で、いずれも結論・会計には影響しない。修正は次チャンク候補。
