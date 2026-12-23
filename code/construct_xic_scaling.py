"""C8: xi_c,min N_gen scaling + EFT window at fixed Mf.

Preregistered success: N=6 survival region empty AND N=3 nonempty at both
Mf=2e14 and 3e14 GeV, robust under variants (cooling bound x2,/2; fa threshold
3e8..3e9; b-column normalization x2,/2; xL +-20%; running couplings A/B).
Rejection: any variant flips the verdict -> conditional selector only.

Scaling derivation (see CONSTRUCT_XIC_SCALING.md): I8 = X4 ^ Y4 with
X4 N-independent, Y4 propto N. GS shifts delta B^L=-w2^L/Delta_L^2,
delta B^c=-w2^c/Delta_c^2 fixed. Hence Z_L, Z_c propto N Delta^2:
b-columns of coupling matrix propto N, c-columns (CS mixing 1/Delta^2)
N-independent. Delta held fixed as input parameter across N comparison.
"""
import numpy as np, json

Mpl = 1.22e19; s2 = 0.231; c2 = 1 - s2; alpha = 1/137.036
GS0 = np.sqrt(4*np.pi*0.118); G0 = np.sqrt(4*np.pi/29.6); GP0 = np.sqrt(4*np.pi/98.0)
MZ = 91.1876

def bY(N): return 20/9*N + 1/6
def b2(N): return -22/3 + 4/3*N + 1/6
def b3(N): return -11 + 4/3*N

def couplings_at_Rinv(N, Rinv, scen):
    """Gauge couplings at 1/R, 4D running from MZ. scen A: N gens active
    above MZ; scen B: only 3 active below 1/R. Returns gs,g,gp or None
    if a Landau pole is hit below 1/R."""
    NN = N if scen == 'A' else 3
    a_em = 1/127.95; s22 = 0.23122
    gp2 = 4*np.pi*a_em/(1-s22); g2 = 4*np.pi*a_em/s22; gs2 = 4*np.pi*0.118
    L = np.log(Rinv/MZ)
    inv_gp = 1/gp2 - bY(NN)/(8*np.pi**2)*L
    inv_g  = 1/g2  - b2(NN)/(8*np.pi**2)*L
    inv_gs = 1/gs2 - b3(NN)/(8*np.pi**2)*L
    if min(inv_gp, inv_g, inv_gs) <= 0: return None
    return np.sqrt(1/inv_gs), np.sqrt(1/inv_g), np.sqrt(1/inv_gp)

def xL(N, Mf, scen):
    Rinv = Mf**2/Mpl
    a_em = 1/127.95; s22 = 0.23122
    gp2 = 4*np.pi*a_em/(1-s22)
    NN = N if scen == 'A' else 3
    inv = 1/gp2 - bY(NN)/(8*np.pi**2)*np.log(Rinv/MZ)
    return float(np.sqrt(1 + 32*np.pi*inv/bY(N)))  # gp1^2 = 1/inv

def survival(Mf, N, cap, gs=GS0, g=G0, gp=GP0, ge_max=6.6e-11,
             fa_min=1e9, bnorm=1.0, ngrid=1200):
    """Vectorized 2D scan xiL,xic in [0.05,cap]. Returns dict."""
    R = Mpl/Mf**2; f = (N/3)*bnorm
    xi = np.logspace(np.log10(0.05), np.log10(cap), ngrid)
    XL, XC = np.meshgrid(xi, xi, indexing='ij')
    k = 1/(np.sqrt(3)*np.pi**3)
    # vG / R components (bL, cc); vg / R components (bL, bc, cL)
    vG_bL = f*gs**2*g**2*XL**2*k/48
    vG_cc = -1/(3*XC**2)
    nG = R*np.hypot(vG_bL, vG_cc)
    fa = gs**2/(16*np.pi**2*nG)
    vg_bL = f*XL**2*k*(0.5*s2*g**4/6 + c2*g**2*gp**2/144)
    vg_bc = f*XC**2*k*(0.5*s2*gs**2*g**2/48 - c2*gs**2*gp**2/96)
    vg_cL = 0.5*s2*(-1/(3*XL**2))
    vg = R*np.sqrt(vg_bL**2 + vg_bc**2 + vg_cL**2)
    gmix = alpha/(np.pi*fa)*0.96
    geff = np.hypot(4*vg, gmix)
    ok = (geff < ge_max) & (fa >= fa_min)
    if not ok.any():
        # diagnostics: best (max fa subject to cooling; min geff subject to fa)
        return dict(nonempty=False, cap=float(cap))
    idx = np.argwhere(ok)
    return dict(nonempty=True, cap=float(cap),
                xiL=[float(xi[idx[:,0].min()]), float(xi[idx[:,0].max()])],
                xic=[float(xi[idx[:,1].min()]), float(xi[idx[:,1].max()])],
                fa_max=float(fa[ok].max()),
                geff_min=float(geff[ok].min()))

out = {}
for Mf in [1e14, 2e14, 3e14]:
    for N in [3, 6]:
        for scen in ['A', 'B']:
            cap = xL(N, Mf, scen)
            r = survival(Mf, N, cap)
            out[f"base_Mf{Mf:.0e}_N{N}_{scen}"] = r
            print(f"base Mf={Mf:.0e} N={N} {scen} xL={cap:.2f} {r}")

# xi_c,min scaling: projection lower edge at fixed Mf, cap=10 (D57 convention)
for Mf in [1e14, 2e14, 3e14]:
    for N in [3, 6]:
        r = survival(Mf, N, 10.0)
        out[f"proj_cap10_Mf{Mf:.0e}_N{N}"] = r
        print(f"proj10 Mf={Mf:.0e} N={N} {r}")

# Robustness variants at signature Mf, scenario A cap
variants = {
    'ge_x2': dict(ge_max=1.32e-10), 'ge_half': dict(ge_max=3.3e-11),
    'fa_3e8': dict(fa_min=3e8), 'fa_3e9': dict(fa_min=3e9),
    'bnorm_x2': dict(bnorm=2.0), 'bnorm_half': dict(bnorm=0.5),
}
for Mf in [2e14, 3e14]:
    for N in [3, 6]:
        cap = xL(N, Mf, 'A')
        for name, kw in variants.items():
            r = survival(Mf, N, cap, **kw)
            out[f"var_{name}_Mf{Mf:.0e}_N{N}"] = r
            print(f"var {name} Mf={Mf:.0e} N={N} nonempty={r['nonempty']}")
        for name, cf in [('cap_x1.2', 1.2), ('cap_x0.8', 0.8)]:
            r = survival(Mf, N, cap*cf)
            out[f"var_{name}_Mf{Mf:.0e}_N{N}"] = r
            print(f"var {name} Mf={Mf:.0e} N={N} nonempty={r['nonempty']}")
        for scen in ['A', 'B']:
            cc = couplings_at_Rinv(N, Mf**2/Mpl, scen)
            if cc is None:
                out[f"var_run{scen}_Mf{Mf:.0e}_N{N}"] = dict(nonempty=False, note='Landau pole below 1/R')
                print(f"var run{scen} Mf={Mf:.0e} N={N} Landau pole below 1/R")
            else:
                r = survival(Mf, N, cap, gs=cc[0], g=cc[1], gp=cc[2])
                r['couplings'] = [float(x) for x in cc]
                out[f"var_run{scen}_Mf{Mf:.0e}_N{N}"] = r
                print(f"var run{scen} Mf={Mf:.0e} N={N} couplings={cc} nonempty={r['nonempty']}")

json.dump(out, open('/home/hatch/workspace/gravix/construct_xic_scaling_results.json', 'w'), indent=1)
print("saved")
