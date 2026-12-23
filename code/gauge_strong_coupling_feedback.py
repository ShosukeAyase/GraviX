import numpy as np, json
gs=np.sqrt(4*np.pi*0.118); g=np.sqrt(4*np.pi/29.6); gp=np.sqrt(4*np.pi/98.0)
Mpl=1.22e19; s2=0.231; c2=1-s2; alpha=1/137.036
def phys(Mf,xiL,xic):
    R=Mpl/Mf**2; dL,dc=xiL/R,xic/R; A=R**3/(np.sqrt(3)*np.pi**3)
    C=np.zeros((3,4))
    C[0,0]=A*gs**2*g**2*dL**2/48; C[1,0]=A*g**4*dL**2/6
    C[1,1]=A*gs**2*g**2*dc**2/48; C[2,0]=A*g**2*gp**2*dL**2/144
    C[2,1]=-A*gs**2*gp**2*dc**2/96; C[1,2]=-1/(3*dL**2*R); C[0,3]=-1/(3*dc**2*R)
    vG,vg=C[0],0.5*s2*C[1]+c2*C[2]; nG=np.linalg.norm(vG); a=vG/nG
    fa=gs**2/(16*np.pi**2*nG)
    return fa, 5.7e-6*1e12/fa, 4*np.linalg.norm(vg), 4*np.linalg.norm(vg-(vg@a)*a)

out={}
# Landau pole independent check: b_Y=41/6, N=(pi/2)x^2, int N dlnx=(pi/4)(x^2-1)
for gp1 in [0.38,0.40,0.42]:
    coef=(41/6)/(8*np.pi**2)*(np.pi/4)
    x=np.sqrt(1+(1/gp1**2)/coef)
    print(f"g'(1/R)={gp1}: Landau x={x:.2f}")
    out[f"landau_gp{gp1}"]=x
# loop param at x
for x in [5,9.5,10,17]:
    N=np.pi/2*x*x
    print(f"x={x}: N={N:.0f} N*yt^2/16pi2={N*0.57**2/(16*np.pi**2):.3f} N*g3^2/16pi2(g3=0.7)={N*0.49/(16*np.pi**2):.3f}")

for Mf in [1e14,2e14,3e14,6e14]:
    Rinv=Mf**2/Mpl
    print(f"\nMf={Mf:.0e} 1/R={Rinv:.3e} Lambda_s=9.5/R={9.5*Rinv:.3e} Mf/Lambda_s={Mf/(9.5*Rinv):.3e} MfR={Mpl/Mf:.3e}")
    out[str(Mf)]=dict(Rinv=Rinv,Lambda_s=9.5*Rinv,ratio=Mf/(9.5*Rinv))
    # survival scan xiL in [1.7,5.5], xic capped
    for cap in [10,17,295]:
        best=None; pts=[]
        for xiL in np.linspace(1.7,5.5,77):
            for xic in np.geomspace(6.9,cap,120):
                fa,ma,gtot,gap=phys(Mf,xiL,xic)
                if gtot<6.6e-11 and fa>1e9:
                    pts.append((fa,ma,gtot,gap,xiL,xic))
        if pts:
            fa=[p[0] for p in pts]
            print(f"  cap xic<={cap}: survive pts={len(pts)} fa=[{min(fa):.3e},{max(fa):.3e}] ma=[{5.7e9/max(fa):.2f},{5.7e9/min(fa):.2f}] meV")
            out[str(Mf)][f"cap{cap}"]=dict(n=len(pts),fa_min=min(fa),fa_max=max(fa))
        else:
            print(f"  cap xic<={cap}: no survival pts (fa>1e9 & CAST)")
            out[str(Mf)][f"cap{cap}"]=dict(n=0)
json.dump(out,open('/home/hatch/workspace/gravix/gauge_strong_coupling_feedback_results.json','w'),indent=1)
