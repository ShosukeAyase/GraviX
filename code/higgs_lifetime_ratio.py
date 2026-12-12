#!/usr/bin/env python3
"""
GraviX: N_f=3 vs 6 Higgs vacuum lifetime ratio
Preregistration draft: MONOTONE_PREFERENCE.md (scenarios/judgement fixed there)
1-loop RG for SM + 3 extra sequential generations, threshold decoupling.
Potential convention: V = -m^2 H^dag H + lambda (H^dag H)^2, m_H^2 = 2 lambda v^2.
Fermion mass m = y v/sqrt(2). Extra neutrinos have y=0 (as in draft's -42 coeff).
"""
import json, math
from dataclasses import dataclass, field

MZ = 172.5  # initial scale mu0 = m_t, MSbar matching values (see initial_state)
V = 246.22
MPLANCK = 1.22e19
T_UNIV_GEVINV = 4.35e17 / 6.582119569e-25  # 13.8 Gyr in GeV^-1
SQRT4PI = math.sqrt(4*math.pi)

# SM Yukawas at MZ (approx, running): (type, y) type in u,d,l
SM_YUK = [
    ('u', 0.936), ('d', 0.016), ('l', 0.010),      # gen3 (t,b,tau)
    ('u', 0.0036), ('d', 0.00055), ('l', 0.00060),  # gen2 (c,s,mu)
    ('u', 0.000012), ('d', 0.000027), ('l', 0.0000029),  # gen1
]

@dataclass
class Inputs:
    mt_pole: float = 172.5
    mH: float = 125.25
    alphas: float = 0.1179
    alpha_em_inv: float = 127.95
    sin2w: float = 0.23122

def initial_state(inp: Inputs):
    # MSbar matching values at mu0=m_t (literature approx., Buttazzo et al. style):
    # lambda=0.1260, yt=0.9369, g3=1.1666, g2=0.6483, g'=0.3587 for central inputs.
    # Variations scale these approximately. Tree-level values at MZ would give
    # lambda_min=+0.032 (1-loop), failing validation; matching is essential.
    g2 = 0.6483
    gp = 0.3587
    g3 = 1.1666*math.sqrt(inp.alphas/0.1179)
    lam = 0.1260*(inp.mH/125.25)**2
    yuk = [(t, y*(inp.mt_pole/172.5 if i == 0 else 1.0)) for i, (t, y) in enumerate(SM_YUK)]
    yuk[0] = ('u', 0.9369*inp.mt_pole/172.5)
    return {'gp': gp, 'g2': g2, 'g3': g3, 'lam': lam, 'yuk': yuk}

def betas(state, extra_yuk, nf_active):
    gp, g2, g3, lam = state['gp'], state['g2'], state['g3'], state['lam']
    all_yuk = state['yuk'] + extra_yuk
    T = sum((3 if t in 'ud' else 1)*y*y for t, y in all_yuk)
    sum_y4 = sum((3 if t in 'ud' else 1)*y**4 for t, y in all_yuk)
    c = 1.0/(16*math.pi**2)
    b_gp = 20.0/9*nf_active + 1.0/6
    b_g2 = -43.0/6 + 4.0/3*nf_active
    b_g3 = -11.0 + 4.0/3*nf_active
    d = {}
    d['gp'] = c*b_gp*gp**3
    d['g2'] = c*b_g2*g2**3
    d['g3'] = c*b_g3*g3**3
    d['lam'] = c*(24*lam**2 + 4*lam*T - 2*sum_y4
                  - 3*lam*(3*g2**2 + gp**2)
                  + 0.75*(2*g2**4 + (g2**2 + gp**2)**2))
    def dy(t, y, partner_y):
        if t == 'u':
            gauge = -8*g3**2 - 9/4*g2**2 - 17/12*gp**2
            selft = 1.5*(y*y - partner_y**2)
        elif t == 'd':
            gauge = -8*g3**2 - 9/4*g2**2 - 5/12*gp**2
            selft = 1.5*(y*y - partner_y**2)
        else:
            gauge = -9/4*g2**2 - 15/4*gp**2
            selft = 1.5*y*y
        return c*y*(selft + T + gauge)
    # partner: within each generation triplet (u,d,l) in list order
    def partner(lst, i):
        base = (i//3)*3
        t = lst[i][0]
        if t == 'u': return lst[base+1][1]
        if t == 'd': return lst[base][1]
        return 0.0
    d['yuk'] = [dy(t, y, partner(state['yuk'], i)) for i, (t, y) in enumerate(state['yuk'])]
    d['extra'] = [dy(t, y, partner(extra_yuk, i)) for i, (t, y) in enumerate(extra_yuk)]
    return d

def rk4_step(state, extra_yuk, nf, h):
    def deriv(s, e):
        d = betas(s, e, nf)
        return d
    def add(s, e, d, f):
        s2 = {k: s[k] + f*d[k] for k in ('gp', 'g2', 'g3', 'lam')}
        s2['yuk'] = [(t, y + f*dy) for (t, y), dy in zip(s['yuk'], d['yuk'])]
        e2 = [(t, y + f*dy) for (t, y), dy in zip(e, d['extra'])]
        return s2, e2
    k1 = deriv(state, extra_yuk)
    s2, e2 = add(state, extra_yuk, k1, h/2); k2 = deriv(s2, e2)
    s3, e3 = add(state, extra_yuk, k2, h/2); k3 = deriv(s3, e3)
    s4, e4 = add(state, extra_yuk, k3, h);   k4 = deriv(s4, e4)
    out = {k: state[k] + h/6*(k1[k] + 2*k2[k] + 2*k3[k] + k4[k]) for k in ('gp', 'g2', 'g3', 'lam')}
    out['yuk'] = [(t, y + h/6*(a + 2*b + 2*cc + dd))
                  for (t, y), a, b, cc, dd in zip(state['yuk'], k1['yuk'], k2['yuk'], k3['yuk'], k4['yuk'])]
    extra_out = [(t, y + h/6*(a + 2*b + 2*cc + dd))
                 for (t, y), a, b, cc, dd in zip(extra_yuk, k1['extra'], k2['extra'], k3['extra'], k4['extra'])]
    return out, extra_out

def run(scenario, inp=Inputs(), mu_max=MPLANCK):
    """
    scenario: None (Nf=3) or dict(threshold_GeV, extra_yuk list)
    Returns summary dict.
    """
    state = initial_state(inp)
    extra = []
    active = False
    mu = MZ
    h = 0.02  # d ln mu
    lam_min, mu_lam_min = state['lam'], mu
    mu_cross = None
    breakdown = None
    y_at_threshold = None
    while mu < mu_max:
        if scenario and not active and mu >= scenario['threshold']:
            extra = list(scenario['extra_yuk'])
            active = True
            y_at_threshold = max(y for _, y in extra)
        nf = 6 if active else 3
        state, extra = rk4_step(state, extra, nf, h)
        mu *= math.exp(h)
        lam = state['lam']
        if lam < lam_min:
            lam_min, mu_lam_min = lam, mu
        if mu_cross is None and lam < 0:
            mu_cross = mu
        ymax = max([y for _, y in state['yuk']] + [y for _, y in extra] + [0])
        if ymax > SQRT4PI:
            breakdown = ('yukawa_nonperturbative', mu, ymax); break
        if abs(lam) > 1.0:
            breakdown = ('lambda_large', mu, lam); break
        if max(state['gp'], state['g2'], state['g3']) > SQRT4PI:
            breakdown = ('gauge_nonperturbative', mu, max(state['gp'], state['g2'], state['g3'])); break
    # bounce / lifetime estimate
    res = {
        'mu_cross_GeV': mu_cross,
        'lambda_min': lam_min,
        'mu_lambda_min_GeV': mu_lam_min,
        'breakdown': breakdown,
        'y_at_threshold': y_at_threshold,
        'lambda_at_end': state['lam'],
        'mu_end_GeV': mu,
    }
    if lam_min < 0:
        S = 8*math.pi**2/(3*abs(lam_min))
        # expected decays in past light-cone ~ (Gamma/V) t_U^4, Gamma/V ~ mu_b^4 e^-S
        log10_Ndec = -S/math.log(10) + 4*math.log10(mu_lam_min*T_UNIV_GEVINV)
        res['bounce_action_S'] = S
        res['log10_expected_decays_in_hubble_volume'] = log10_Ndec
        # lifetime tau ~ 1/(mu_b e^{-S/4}) rough: log10(tau / t_U)
        res['log10_tau_over_t_universe_rough'] = -log10_Ndec/4
    else:
        res['bounce_action_S'] = None
        res['log10_expected_decays_in_hubble_volume'] = None
    return res

def scenarios():
    sc = {}
    for M in (500.0, 1000.0, 2000.0):
        y = math.sqrt(2)*M/V
        extra = []
        for _ in range(3):
            extra += [('u', y), ('d', y), ('l', y)]
        sc[f'A_degenerate_M{int(M)}GeV'] = {'threshold': M, 'extra_yuk': extra}
    # B: replica of SM Yukawa spectrum, activate at 200 GeV
    sc['B_top_hierarchy_replica'] = {'threshold': 200.0, 'extra_yuk': list(SM_YUK)}
    # C: light control y=0.01
    extra = []
    for _ in range(3):
        extra += [('u', 0.01), ('d', 0.01), ('l', 0.01)]
    sc['C_light_y0.01'] = {'threshold': MZ, 'extra_yuk': extra}
    return sc

def main():
    out = {}
    base = run(None)
    out['Nf3_SM'] = base
    print('Nf=3 SM:', json.dumps(base, indent=1, default=str))
    for name, sc in scenarios().items():
        r = run(sc)
        out[name] = r
        print(name, json.dumps(r, indent=1, default=str))
    # sensitivity: Nf=3 and B with input variations
    sens = {}
    for label, inp in [
        ('mt+1GeV', Inputs(mt_pole=173.5)), ('mt-1GeV', Inputs(mt_pole=171.5)),
        ('mH+0.17', Inputs(mH=125.42)), ('mH-0.17', Inputs(mH=125.08)),
        ('alphas+0.001', Inputs(alphas=0.1189)), ('alphas-0.001', Inputs(alphas=0.1169)),
    ]:
        sens[label] = {
            'Nf3': run(None, inp),
            'B': run(scenarios()['B_top_hierarchy_replica'], inp),
        }
        print('sens', label,
              'Nf3 cross', sens[label]['Nf3']['mu_cross_GeV'],
              'lam_min', sens[label]['Nf3']['lambda_min'],
              '| B cross', sens[label]['B']['mu_cross_GeV'],
              'lam_min', sens[label]['B']['lambda_min'],
              'log10Ndec', sens[label]['B']['log10_expected_decays_in_hubble_volume'])
    out['sensitivity'] = sens
    with open('higgs_lifetime_results.json', 'w') as f:
        json.dump(out, f, indent=2, default=str)

if __name__ == '__main__':
    main()
