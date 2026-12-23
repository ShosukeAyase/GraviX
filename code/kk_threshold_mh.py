#!/usr/bin/env python3
"""D51: KK tower threshold correction to m_H in form 2 (order estimate).

Method 1: power-law RG integral of per-level beta_lambda coefficient,
          truncated at X = mu*R = 2,3,5 (well inside perturbativity).
Method 2: finite threshold shell sum over lattice modes |n| <= 3.
SM couplings at 1/R from 1-loop RG running up from EW inputs.
Damping of delta_lambda from 1/R down to EW via linearized SM RG.
"""
import json, math

# EW inputs (approx): yt, g2, g' at mu = 173 GeV
yt0, g20, gp0 = 0.94, 0.65, 0.357
lam_ew, mH = 0.13, 125.0
Mpl = 1.22e19

def run_up(mu_target):
    """1-loop SM running of yt, g2, g' (g3 fixed-ish for yt beta)."""
    yt, g2, gp, g3 = yt0, g20, gp0, 1.17
    t, dt = math.log(173.0), 0.01
    while t < math.log(mu_target):
        b_yt = yt/(16*math.pi**2)*(4.5*yt**2 - 8*g3**2 - 2.25*g2**2 - 1.25*gp**2)
        b_g2 = g2**3/(16*math.pi**2)*(-19/6)
        b_gp = gp**3/(16*math.pi**2)*(41/6)
        b_g3 = g3**3/(16*math.pi**2)*(-7)
        yt += b_yt*dt; g2 += b_g2*dt; gp += b_gp*dt; g3 += b_g3*dt
        t += dt
    return yt, g2, gp, g3

def damping(mu_high):
    """Factor by which delta_lambda at mu_high shrinks running down to EW.
    Linearized: d(delta)/dt = c(t) delta, c = d beta_lambda/d lambda.
    lambda(t) approximated: 0.13 at EW -> 0 at 1e10 GeV, linear in t (clipped)."""
    t_hi, t_lo = math.log(mu_high), math.log(173.0)
    yt, g2, gp = yt0, g20, gp0
    # integrate c(t) from EW up using running couplings; factor = exp(-int c dt)
    g3 = 1.17; t = t_lo; dt = 0.01; integ = 0.0
    while t < t_hi:
        lam = max(0.0, lam_ew*(1 - (t-t_lo)/(math.log(1e10)-t_lo)))
        c = (48*lam + 12*yt**2 - 9*g2**2 - 3*gp**2)/(16*math.pi**2)
        integ += c*dt
        b_yt = yt/(16*math.pi**2)*(4.5*yt**2 - 8*g3**2 - 2.25*g2**2 - 1.25*gp**2)
        yt += b_yt*dt; g2 += g2**3/(16*math.pi**2)*(-19/6)*dt
        gp += gp**3/(16*math.pi**2)*(41/6)*dt; g3 += g3**3/(16*math.pi**2)*(-7)*dt
        t += dt
    return math.exp(-integ)

results = {}
for Mf in [1e14, 2e14, 3e14, 6e14]:
    invR = Mf**2/Mpl
    yt, g2, gp, g3 = run_up(invR)
    # per-KK-level beta_lambda numerator (top Dirac + gauge), D3 formula
    top = -6*yt**4
    gauge = 0.375*(2*g2**4 + (g2**2+gp**2)**2)
    b_level = (top + gauge)/(16*math.pi**2)  # per e-fold per mode
    damp = damping(invR)
    entry = dict(Mf=Mf, invR=invR, yt=yt, g2=g2, gp=gp,
                 top_term=top, gauge_term=gauge, b_level=b_level,
                 damping=damp, MfR=Mpl/Mf)
    for X in [2, 3, 5, 10]:
        # N(x) = (pi/2) x^2 modes (orbifold half-lattice);
        # integral_1^X N dlnx = (pi/4)(X^2-1)
        integ = (math.pi/4)*(X**2-1)
        dlam_R = abs(b_level)*integ          # shift at 1/R (sign: + when running down)
        dlam_ew = dlam_R*damp
        dmH = mH*dlam_ew/(2*lam_ew)          # linear approx
        loop_param = (math.pi/2)*X**2 * yt**2/(16*math.pi**2)
        entry[f"X{X}"] = dict(integral=integ, dlam_R=dlam_R, dlam_ew=dlam_ew,
                              dmH_GeV=dmH, loop_param=loop_param)
    # Method 2: shell sum |n|<=3, modes modulo n->-n, per-mode finite matching
    modes = []
    for n1 in range(-3, 4):
        for n2 in range(-3, 4):
            if n1 == 0 and n2 == 0: continue
            if (n1, n2) < (-n1, -n2): continue  # orbifold identification
            if n1**2 + n2**2 <= 9:
                modes.append((n1, n2))
    dlam_shell = len(modes)*abs(b_level)  # per-mode |c|/(16pi^2), O(1) log omitted
    entry["shell"] = dict(n_modes=len(modes), dlam_R=dlam_shell,
                          dmH_GeV=mH*dlam_shell*damp/(2*lam_ew))
    # perturbativity scale: N(x) yt^2/(16pi^2)=1
    entry["x_strong"] = math.sqrt(16*math.pi**2/((math.pi/2)*yt**2))
    # Method 3: coupled power-law RG. Couplings run up from x=1 with
    # per-level coefficients x N(x); lambda integrated down from lam(X)=0.
    entry["coupled"] = {}
    for scale_yt in [0.5, 1.0, 1.5]:
        ytc, g2c, gpc, g3c = yt, g2, gp, g3
        t, dt, traj = 0.0, 0.0005, []
        while t < math.log(12) and gpc < 2.0:
            x = math.exp(t); N = (math.pi/2)*x*x
            traj.append((t, ytc, g2c, gpc, N))
            ytc += scale_yt*N*ytc/(16*math.pi**2)*(4.5*ytc**2-8*g3c**2-2.25*g2c**2-1.25*gpc**2)*dt
            g3c += N*g3c**3/(16*math.pi**2)*(-8)*dt
            g2c += N*g2c**3/(16*math.pi**2)*(-3)*dt
            gpc += N*gpc**3/(16*math.pi**2)*(41/6)*dt
            t += dt
        pole_x = math.exp(traj[-1][0])
        res = {"pole_x_gp2": pole_x}
        for X in [3, 5, 6, 7, 8]:
            lam = 0.0
            for (tt, ytc2, g2c2, gpc2, N) in reversed([p for p in traj if p[0] <= math.log(X)]):
                b = N/(16*math.pi**2)*(24*lam**2 + lam*(12*ytc2**2-9*g2c2**2-3*gpc2**2)
                    - 6*ytc2**4 + 0.375*(2*g2c2**4+(g2c2**2+gpc2**2)**2))
                lam -= b*dt
            res[f"X{X}"] = dict(lam_R=lam, dmH_GeV=mH*lam*damp/(2*lam_ew))
        entry["coupled"][f"scale_yt_{scale_yt}"] = res
        print(f"  coupled scale_yt={scale_yt}: gp pole x~{pole_x:.1f}, " +
              ", ".join(f"X{X}: dmH={res[f'X{X}']['dmH_GeV']:.1f}" for X in [3,5,6,7,8]))
    results[f"Mf_{Mf:.0e}"] = entry
    print(f"Mf={Mf:.0e} 1/R={invR:.2e} yt={yt:.3f} g2={g2:.3f} gp={gp:.3f} "
          f"b_level={b_level:.2e} damp={damp:.3f} x_strong={entry['x_strong']:.1f}")
    for X in [2, 3, 5, 10]:
        e = entry[f"X{X}"]
        print(f"  X={X}: dlam_R={e['dlam_R']:.4f} dmH={e['dmH_GeV']:.1f} GeV "
              f"loop_param={e['loop_param']:.3f}")
    print(f"  shell |n|<=3: modes={entry['shell']['n_modes']} "
          f"dlam_R={dlam_shell:.4f} dmH={entry['shell']['dmH_GeV']:.1f} GeV")

with open("kk_threshold_mh_results.json", "w") as f:
    json.dump(results, f, indent=1)
