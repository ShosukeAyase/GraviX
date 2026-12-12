#!/usr/bin/env python3
"""ED-03前提(ii)閾値計算: 生存選択が効く追加世代スペクトルの条件。
higgs_lifetime_ratio.py のRGを再利用。"""
import math
import higgs_lifetime_ratio as H

def show(label, extra, threshold=200.0):
    r = H.run({'threshold': threshold, 'extra_yuk': extra})
    print(label, 'lambda_min=%.4f' % r['lambda_min'],
          'cross=', r['mu_cross_GeV'],
          'log10Ndec=', r['log10_expected_decays_in_hubble_volume'])

# 階層複製を一様にスケール
for s in [0.5, 0.7, 0.8, 0.85, 0.9, 1.0]:
    show(f'replica x{s}', [(t, y*s) for t, y in H.SM_YUK])
# 追加世代が一様な湯川 y
for y in [0.1, 0.2, 0.3, 0.35, 0.38, 0.4]:
    extra = []
    for _ in range(3):
        extra += [('u', y), ('d', y), ('l', y)]
    show(f'uniform y={y}', extra, H.MZ)
# 単一階層の延長: 追加3世代が第2世代型に軽い
extra = []
for _ in range(3):
    extra += [('u', 0.0036), ('d', 0.00055), ('l', 0.00060)]
show('extra light (gen2-like x3)', extra, H.MZ)
# トップ型が合計2つになる場合
extra = [('u', 0.9369), ('d', 0.016), ('l', 0.010)] + \
        [('u', 0.0036), ('d', 0.00055), ('l', 0.00060)]*2
show('one extra top-like (total 2 tops)', extra)
