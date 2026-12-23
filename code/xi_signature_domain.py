import numpy as np, json
gs=np.sqrt(4*np.pi*0.118); g=np.sqrt(4*np.pi/29.6); gp=np.sqrt(4*np.pi/98.0)
Mpl=1.22e19; s2=0.231; c2=1-s2; alpha=1/137.036
def phys(Mf,xiL,xic):
    R=Mpl/Mf**2; dL,dc=xiL/R,xic/R; A=R**3/(np.sqrt(3)*np.pi**3)
    C=np.zeros((3,4))
    C[0,0]=A*gs**2*g**2*dL**2/48; C[1,0]=A*g**4*dL**2/6
    C[1,1]=A*gs**2*g**2*dc**2/48; C[2,0]=A*g**2*gp**2*dL**2/144
    C[2,1]=-A*gs**2*gp**2*dc**2/96; C[1,2]=-1/(3*dL**2*R); C[0,3]=-1/(3*dc**2*R)
    vG,vg=C[0],0.5*s2*C[1]+c2*C[2]; nG=np.linalg.norm(vG)
    fa=gs**2/(16*np.pi**2*nG); gmix=alpha/(np.pi*fa)*0.96
    geff=np.hypot(4*np.linalg.norm(vg),gmix)
    return fa,5.7e9/fa,geff  # fa GeV, ma meV, geff /GeV
out={}
for Mf in [1e14,2e14,3e14]:
    xis=np.logspace(-1,2,20001)
    eq=[(xi,)+phys(Mf,xi,xi) for xi in xis]
    sn=[e for e in eq if e[3]<6.6e-11 and e[1]>=1e9]
    cap=[e for e in sn if e[0]<=10]
    rect=[e for e in eq if 3<=e[0]<=10]
    grid=np.logspace(-1,1,601); pts=[]
    for xiL in grid:
        for xic in grid:
            fa,ma,ge=phys(Mf,xiL,xic)
            if ge<6.6e-11 and fa>=1e9: pts.append((xiL,xic,fa,ma))
    a=np.array(pts)
    out[f"{Mf:.0e}"]=dict(
      equal_SN_xi=[sn[0][0],sn[-1][0]] if sn else None,
      equal_SN_cap10_xi=[cap[0][0],cap[-1][0]] if cap else None,
      equal_SN_cap10_fa=[min(e[1] for e in cap),max(e[1] for e in cap)] if cap else None,
      equal_SN_cap10_ma_meV=[min(e[2] for e in cap),max(e[2] for e in cap)] if cap else None,
      rect_xi_3_10_fa=[min(e[1] for e in rect),max(e[1] for e in rect)],
      rect_xi_3_10_ma_meV=[min(e[2] for e in rect),max(e[2] for e in rect)],
      proj2D_cap10=dict(xiL=[float(a[:,0].min()),float(a[:,0].max())],
        xic=[float(a[:,1].min()),float(a[:,1].max())],
        fa=[float(a[:,2].min()),float(a[:,2].max())],
        ma_meV=[float(a[:,3].min()),float(a[:,3].max())]))
    print(Mf, json.dumps(out[f"{Mf:.0e}"],indent=1))
json.dump(out,open('/home/hatch/workspace/gravix/xi_signature_domain_results.json','w'),indent=1)
