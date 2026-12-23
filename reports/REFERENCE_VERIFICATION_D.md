# D36 Dシリーズ引用照合（2026-12-24）

## 結論

Dシリーズ（D1–D35）のソースレポートとREPORT.md参考文献節に現れるarXiv ID
53件をarXiv APIで照合し、全件が実在し著者・タイトルが解決した。解決不能は
0件である。うちREPORT.md既載は25件、ソースレポートのみに現れREPORT.md
参考文献節に未収載なのは28件である。

## 未照合と明記されていたもの

REPORT.md参考文献節末尾の明記は3点である。

1. DESI+CMB $\sum m_\nu$ 制限（§10.2）: 検索要約によるもので原典未読、
   arXiv IDの主張なし。**本照合でも照合不能**（IDが特定されていないため）。
   数値0.064–0.12 eVの裏付けは未検証のままである。
2. [KZ24] 2406.11438、[CAST24] 2406.16840、[IAXO12] 1201.3849、
   [NuFIT6] 2410.05380: D32の検索裏付け値として引用。今回arXiv APIで
   実在・著者・タイトルを確認した（下表）。ただし本文中の数値
   （$T_{1/2}>3.8\times10^{26}$ yr等）が各論文の値と一致するかは
   アブストラクト水準の確認に留め、本文精読はしていない。
3. §§9.3・12.3の本文中IDは「使用箇所に記載」とあるが、実際には
   §9.3・§12.3内にarXiv ID形式の記載はほぼ存在しない（§12.2の
   1311.2898、1510.07018のみ）。未照合分はソースレポート側にあるため、
   本照合ではDシリーズ全ソースレポートからIDを抽出して照合した。
   REPORT.mdの当該文は実態とずれており、修正が望ましい。

## 照合結果（53件全件解決）

| ID | 収載 | 著者（先頭3名） | タイトル | 出現レポート |
|---|---|---|---|---|
| 0710.3851 | ソースのみ | Ernest Ma | A(4) Symmetry and Neutrinos | PMNS_STRUCTURE_CANDIDATES |
| 0902.4512 | ソースのみ | Wilfried Buchmuller, Riccardo Catena, Kai Schmidt-Hoberg | Enhanced Symmetries of Orbifolds from Moduli Stabilization | TAU_STABILIZATION_SCOPE, VERIFICATION_D21D26 |
| 1001.4525 | ソースのみ | Kurt Hinterbichler, Justin Khoury | Symmetron Fields: Screening Long-Range Forces Through Local Symmetry Restoration | RADION_COUPLING_SUPPRESSION |
| 1001.5146 | ソースのみ | E. M. Cioroianu, S. C. Sararu, O. Balus | First-Class Approaches to Massive 2-Forms | B2_FORMULATION_SCOPE |
| 1011.5909 | ソースのみ | Justin Khoury | Theories of Dark Energy with Screening Mechanisms | RADION_COUPLING_SUPPRESSION |
| 1110.4639 | ソースのみ | Samuel Monnier | The global gravitational anomaly of the self-dual field theory | B2_FORMULATION_SCOPE |
| 1201.3849 | REPORT既載 | I. G. Irastorza, F. T. Avignone, G. Cantatore et al. | The International Axion Observatory (IAXO) | REPORT_REFS |
| 1204.1249 | ソースのみ | Andre de Gouvea, Hitoshi Murayama | Neutrino Mixing Anarchy: Alive and Kicking | PMNS_STRUCTURE_CANDIDATES |
| 1311.2898 | REPORT既載 | Pietro Donà, Astrid Eichhorn, Roberto Percacci | Matter matters in asymptotically safe quantum gravity | FIXED_POINT_MATTER_CONTENT, REPORT_REFS |
| 1409.8600 | REPORT既載 | Ye-Ling Zhou | $μ$-$τ$ reflection symmetry and radiative corrections | MUTAU_GEOMETRY_ORIGIN, PMNS_STRUCTURE_CANDIDATES, REPORT_REFS, VERIFICATION_D21D26 |
| 1410.4411 | REPORT既載 | P. Donà, Astrid Eichhorn, Roberto Percacci | Consistency of matter models with asymptotically safe quantum gravity | FIXED_POINT_MATTER_CONTENT, REPORT_REFS |
| 1412.6996 | ソースのみ | Fredrik Björkeroth, Stephen F. King | Testing constrained sequential dominance models of neutrinos | PMNS_STRUCTURE_CANDIDATES |
| 1502.03604 | REPORT既載 | Stefan Groot Nibbelink | Model building with the non-supersymmetric heterotic SO(16)xSO(16) string | REPORT_REFS, UV_COMPLETION_MATCHING |
| 1510.07018 | REPORT既載 | Jan Meibohm, Jan M. Pawlowski, Manuel Reichert | Asymptotic safety of gravity-matter systems | FIXED_POINT_MATTER_CONTENT, REPORT_REFS |
| 1611.03798 | ソースのみ | Wilfried Buchmuller, Markus Dierigl, Emilian Dudas et al. | Effective field theory for magnetic compactifications | DELTA_ORIGIN_CANDIDATES, FLUX_QUANTIZATION_TEST |
| 1705.02290 | REPORT既載 |  CAST collaboration, V. Anastassopoulos, S. Aune et al. | New CAST Limit on the Axion-Photon Interaction | FLUX_QUANTIZATION_TEST, FORM2_COSMOLOGY_CONSTRAINTS |
| 1706.08749 | ソースのみ | Ferruccio Feruglio | Are neutrino masses modular forms? | PMNS_STRUCTURE_CANDIDATES, TAU_STABILIZATION_SCOPE |
| 1711.04777 | ソースのみ | Samuel Monnier, Gregory W. Moore, Daniel S. Park | Quantization of anomaly coefficients in 6D $\mathcal{N}=(1,0)$ supergravity | DAI_FREED_SCOPE, MODEL_INPUT_CHOICES |
| 1803.04027 | REPORT既載 | Astrid Eichhorn, Aaron Held | Mass difference for charged quarks from asymptotically safe quantum gravity | CRITICAL_SURFACE_TRAJECTORY |
| 1807.01125 | ソースのみ | Juan Carlos Criado, Ferruccio Feruglio | Modular Invariance Faces Precision Neutrino Data | PMNS_STRUCTURE_CANDIDATES, TAU_STABILIZATION_SCOPE |
| 1808.00009 | REPORT既載 | Iñaki García-Etxebarria, Miguel Montero | Dai-Freed anomalies in particle physics | DAI_FREED_SCOPE |
| 1808.01334 | ソースのみ | Samuel Monnier, Gregory W. Moore | Remarks on the Green-Schwarz terms of six-dimensional supergravity theories | B2_FORMULATION_SCOPE, DAI_FREED_SCOPE, GS_QUANTIZATION_PAIRS, MODEL_INPUT_CHOICES |
| 1908.06071 | ソースのみ | Fuminobu Takahashi, Wen Yin | QCD Axion on Hilltop by a Phase Shift of $π$ | FORM2_COSMOLOGY_CONSTRAINTS |
| 1909.05139 | ソースのみ | Tatsuo Kobayashi, Yusuke Shimizu, Kenta Takagi et al. | $A_4$ lepton flavor model and modulus stabilization from $S_4$ modular symmetry | TAU_STABILIZATION_SCOPE |
| 1910.11277 | ソースのみ | Joe Davighi, Ben Gripaios, Nakarin Lohitsiri | Global anomalies in the Standard Model(s) and Beyond | DAI_FREED_SCOPE, GS_QUANTIZATION_PAIRS, MIXED_TORSION_CHECK, MODEL_INPUT_CHOICES |
| 2002.11761 | REPORT既載 | J. G. Lee, E. G. Adelberger, T. S. Cook et al. | New Test of the Gravitational $1/r^2$ Law at Separations down to 52 $μ$m | RADION_PREREG_TEST |
| 2008.08100 | ソースのみ | Gautham Adamane Pallathadka, Francesca Calore, Pierluca Carenza et al. | Reconciling hints on axion-like-particles from high-energy gamma rays with stellar bounds | FORM2_COSMOLOGY_CONSTRAINTS |
| 2011.10102 | ソースのみ | Joe Davighi, Nakarin Lohitsiri | The algebra of anomaly interplay | MIXED_TORSION_CHECK |
| 2012.11622 | REPORT既載 | Yasunori Lee, Yuji Tachikawa | Some comments on 6d global gauge anomalies | DAI_FREED_SCOPE, GS_QUANTIZATION_PAIRS |
| 2012.11693 | REPORT既載 | Joe Davighi, Nakarin Lohitsiri | Omega vs. pi, and 6d anomaly cancellation | DAI_FREED_SCOPE, MIXED_TORSION_CHECK |
| 2104.03981 | ソースのみ | Alexander Baur, Moritz Kade, Hans Peter Nilles et al. | Completing the eclectic flavor scheme of the $\boldsymbol{\mathbb Z_2}$ orbifold | TAU_STABILIZATION_SCOPE |
| 2201.02020 | ソースのみ | P. P. Novichkov, J. T. Penedo, S. T. Petcov | Modular Flavour Symmetries and Modulus Stabilisation | TAU_STABILIZATION_SCOPE |
| 2204.09008 | REPORT既載 | Astrid Eichhorn, Aaron Held | Dynamically vanishing Dirac neutrino mass from quantum scale symmetry | CRITICAL_SURFACE_TRAJECTORY |
| 2205.12293 | REPORT既載 | Miguel Montero, Cumrun Vafa, Irene Valenzuela | The Dark Dimension and the Swampland | RADION_COUPLING_SUPPRESSION |
| 2310.19592 | ソースのみ | Chuanxin Cui, Sirui Ning | Casimir Energy Stabilization of Standard Model Landscape in Dark Dimension | RADION_COUPLING_SUPPRESSION, RADION_PREREG_TEST |
| 2310.20480 | REPORT既載 | Ivano Basile, Giorgio Leone | Anomaly constraints for heterotic strings and supergravity in six dimensions | REPORT_REFS, UV_COMPLETION_MATCHING |
| 2311.00868 | REPORT既載 | Yuta Hamada, Gregory J. Loges | Towards a complete classification of 6D supergravities | REPORT_REFS, UV_COMPLETION_MATCHING |
| 2402.02071 | ソースのみ | Tetsutaro Higaki, Junichiro Kawamura, Tatsuo Kobayashi | Finite modular axion and radiative moduli stabilization | TAU_STABILIZATION_SCOPE |
| 2404.02705 | REPORT既載 | Jun'ya Kume, Mark Hindmarsh | Revised bounds on local cosmic strings from NANOGrav observations | FORM2_COSMOLOGY_CONSTRAINTS, REPORT_REFS, VERIFICATION_D21D26 |
| 2404.06113 | ソースのみ | Killian Bouzoud, Jacopo Ghiglieri | Thermal axion production at hard and soft momenta | FORM2_COSMOLOGY_CONSTRAINTS |
| 2406.00185 | REPORT既載 | Zihni Kaan Baykara, Houri-Christina Tarazi, Cumrun Vafa | New Non-Supersymmetric Tachyon-Free Strings | REPORT_REFS, UV_COMPLETION_MATCHING |
| 2406.11438 | REPORT既載 | S. Abe, T. Araki, K. Chiba et al. | Search for Majorana Neutrinos with the Complete KamLAND-Zen Dataset | REPORT_REFS |
| 2406.16840 | REPORT既載 |  CAST Collaboration, K. Altenmüller, V. Anastassopoulos et al. | A new upper limit on the axion-photon coupling with an extended CAST run with a Xe-based Micromegas detector | REPORT_REFS |
| 2410.05380 | REPORT既載 | Ivan Esteban, M. C. Gonzalez-Garcia, Michele Maltoni et al. | NuFit-6.0: Updated global analysis of three-flavor neutrino oscillations | REPORT_REFS |
| 2507.18304 | REPORT既載 | Astrid Eichhorn, Zois Gyftopoulos, Aaron Held | Quark and lepton mixing in the asymptotically safe Standard Model | PMNS_STRUCTURE_CANDIDATES, REPORT_REFS, VERIFICATION_D21D26 |
| 2511.09631 | ソースのみ | Christopher Dessert, Soubhik Kumar, Joshua T. Ruderman | Freezing-in the Axiverse | FORM2_COSMOLOGY_CONSTRAINTS |
| 2602.11100 | ソースのみ | Nicola Barbieri, Luca Caloni, Martina Gerbino et al. | Beyond thermal approximations: Precise cosmological bounds on Axion-Like Particles | FORM2_COSMOLOGY_CONSTRAINTS |
| 2603.19819 | REPORT既載 | Tomoki Katayama, Hiroki Matsui, Yuri Michinobu et al. | Casimir-Induced Quintessence in Dark Dimension | RADION_PREREG_TEST |
| hep-ph/0102010 | REPORT既載 | Bogdan A. Dobrescu, Erich Poppitz | Number of Fermion Generations Derived from Anomaly Cancellation | DELTA_ORIGIN_CANDIDATES, FIXED_POINT_INFLOW, FLUX_QUANTIZATION_TEST, UV_COMPLETION_MATCHING |
| hep-ph/0108039 | REPORT既載 | M. Fabbrichesi, M. Piai, G. Tasinato | Axion and neutrino physics from anomaly cancellation | DELTA_ORIGIN_CANDIDATES, FLUX_QUANTIZATION_TEST |
| hep-th/0305024 | ソースのみ | Gero von Gersdorff, Mariano Quiros | Localized anomalies in orbifold gauge theories | DELTA_ORIGIN_CANDIDATES |
| hep-th/0605256 | ソースのみ | Ian-Woo Kim, Jihn E. Kim | Modification of Decay Constants of Superstring Axions: Effects of Flux Compactification and Axion Mixing | DELTA_ORIGIN_CANDIDATES |
| hep-th/9910246 | ソースのみ | Fabio Riccioni | Abelian Vectors and Self-Dual Tensors in Six-Dimensional Supergravity | DELTA_ORIGIN_CANDIDATES |
## 留保

- 照合は実在・著者・タイトルの水準であり、本文中の主張・数値が各論文の
  内容と一致することの検証ではない（D27で原典照合済みのEGH25・Zhou14・
  KH24を除く）。
- 2026年日付ID（2511.09631、2602.11100、2603.19819）も解決した。
- DESI制限のみID未特定のため照合不能として残る。
