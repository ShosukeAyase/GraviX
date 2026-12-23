#!/usr/bin/env python3
"""D1: finite-interval trajectory of y_nu on/near the critical surface.

Setup identical to ac_form1_trajectory.py (Route C, Eichhorn-Held form):
one-loop SM Yukawa betas + universal gravity -f_y Y; gauge beta
b0 g^3/(16pi^2)-f_g g. Diagonal 3rd-generation approximation.

Questions:
 (1) Exactly on critical surface (y_nu(M_Pl)=0): y_nu at M_f, EW.
 (2) Small/O(1) deviation at M_Pl: suppression factor to M_f in
     [1e14,6e14] GeV and to EW (246.22 GeV), variants const/decpl/SM-only.
 (3) Sensitivity: f_g, r, branch. Required f_g / interval length for
     ln suppression 28.9 (y_nu: 1 -> 2.9e-13).
Analytic: lambda_phys(y_nu)=G/(16pi^2)*(1/6)=f_g/41 (benchmark branch).
"""
import json, os
import numpy as np
from scipy.integrate import solve_ivp

M_PL=1.22e19; MU_EW=246.22; V_SQ2=246.22/np.sqrt(2)
B0=np.array([-7.0,-19/6,41/6])
GC={"u":(8,9/4,17/12),"d":(8,9/4,5/12),"e":(0,9/4,15/4),"nu":(0,9/4,3/4)}
LN_REQ=28.9

def fp(f_g,r,with_down):
    G=16*np.pi**2*f_g*6/41
    if with_down:
        xd=(r-1/12)/6; xu=xd+1/3
    else:
        xu=(r+17/12)/4.5; xd=0.0
    return G,xu,xd

def rhs_factory(f_g,r,variant):
    f_y=r*6*f_g/41
    def rhs(t,v):
        g=v[:3]; yt,yb,ytau,ynu=v[3:]
        if variant=="const": scale=1.0
        elif variant=="decpl": scale=np.exp(2*t)  # (mu/M_Pl)^2
        elif variant=="sm": scale=0.0
        fg,fy=f_g*scale,f_y*scale
        dg=B0*g**3/(16*np.pi**2)-fg*g
        tau=3*(yt**2+yb**2)+ytau**2+ynu**2
        out=list(dg)
        for y,s,yp in [(yt,"u",yb),(yb,"d",yt),(ytau,"e",ynu),(ynu,"nu",ytau)]:
            gauge=sum(c*gi**2 for c,gi in zip(GC[s],g))
            bracket=1.5*(y**2-yp**2)+tau-gauge
            out.append(y*bracket/(16*np.pi**2)-fy*y)
        return out
    return rhs

def run(f_g,r,with_down,variant,mu_end,ynu0):
    G,xu,xd=fp(f_g,r,with_down)
    v0=[0,0,np.sqrt(G),np.sqrt(G*xu),np.sqrt(G*max(xd,0)),0,ynu0]
    sol=solve_ivp(rhs_factory(f_g,r,variant),(0,np.log(mu_end/M_PL)),v0,
                  rtol=1e-10,atol=1e-14)
    v=sol.y[:,-1]
    return {"ynu":float(v[6]),"yt":float(v[3]),"yb":float(v[4]),
            "g":[float(x) for x in v[:3]]}

def main():
    res={"inputs":{"M_Pl_GeV":M_PL,"mu_EW_GeV":MU_EW,
                   "M_f_GeV":[1e14,3e14,6e14],"ln_suppression_required":LN_REQ,
                   "y_nu_target":float(np.exp(-LN_REQ)),
                   "benchmark":{"f_g":9.7e-3,"r":0.2,"with_down":True}},
         "cases":[],"required":{}}
    cases=[]
    for variant in ["const","decpl","sm"]:
        for f_g in [1e-3,9.7e-3,5e-2,0.1,0.5,1.0]:
            cases.append((variant,f_g,0.2,True))
    cases+=[("const",9.7e-3,r,r>1/12) for r in [-0.5,0.0,0.5,1.0,2.0]]
    cases+=[("const",9.7e-3,0.2,False)]
    for variant,f_g,r,wd in cases:
        row={"variant":variant,"f_g":f_g,"r":r,"with_down":wd}
        for label,mu in [("Mf1e14",1e14),("Mf3e14",3e14),("Mf6e14",6e14),("EW",MU_EW)]:
            exact=run(f_g,r,wd,variant,mu,0.0)["ynu"]
            small=run(f_g,r,wd,variant,mu,1e-3)["ynu"]/1e-3
            one=run(f_g,r,wd,variant,mu,1.0)["ynu"]
            row[label]={"efolds":float(np.log(M_PL/mu)),
                        "ynu_exact_critical":exact,
                        "suppression_linear":float(small),
                        "ln_suppression_linear":float(-np.log(small)) if small>0 else None,
                        "ynu_from_1":float(one)}
        res["cases"].append(row)
        print(variant,f_g,r,wd,
              "suppMf1e14=%.5f suppEW=%.5f lnEW=%.4f"%(
              row["Mf1e14"]["suppression_linear"],row["EW"]["suppression_linear"],
              row["EW"]["ln_suppression_linear"]))
    # analytic requirements: lambda=f_g/41 per e-fold (linear, const variant)
    for label,mu in [("Mf1e14",1e14),("Mf6e14",6e14),("EW",MU_EW)]:
        dt=np.log(M_PL/mu)
        res["required"][label]={"efolds":float(dt),
            "lambda_required_per_efold":float(LN_REQ/dt),
            "f_g_required_linear":float(41*LN_REQ/dt),
            "G_at_required_f_g":float(16*np.pi**2*(41*LN_REQ/dt)*6/41)}
    lam_bench=9.7e-3/41
    res["required"]["benchmark_lambda_per_efold"]=float(lam_bench)
    res["required"]["efolds_needed_at_benchmark"]=float(LN_REQ/lam_bench)
    res["required"]["orders_of_scale_needed_at_benchmark"]=float(LN_REQ/lam_bench/np.log(10))
    res["required"]["shortfall_factor_lambda_EW"]=float((LN_REQ/np.log(M_PL/MU_EW))/lam_bench)
    print(json.dumps(res["required"],indent=1))
    out=os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     "critical_surface_trajectory_results.json")
    json.dump(res,open(out,"w"),indent=1); print("wrote",out)

if __name__=="__main__":
    main()
