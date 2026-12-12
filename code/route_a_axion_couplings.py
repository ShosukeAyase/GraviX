import numpy as np, json
gs=np.sqrt(4*np.pi*0.118); g=np.sqrt(4*np.pi/29.6); gp=np.sqrt(4*np.pi/98.0)
Mpl=1.22e19; s2=0.231; c2=1-s2; alpha=1/137.036
def phys(Mf,dL,dc):
    R=Mpl/Mf**2; A=R**3/(np.sqrt(3)*np.pi**3)
    C=np.zeros((3,4)) # G,W,Y x bL,bc,cL,cc
    C[0,0]=A*gs**2*g**2*dL**2/48; C[1,0]=A*g**4*dL**2/6
    C[1,1]=A*gs**2*g**2*dc**2/48; C[2,0]=A*g**2*gp**2*dL**2/144
    C[2,1]=-A*gs**2*gp**2*dc**2/96; C[1,2]=-1/(3*dL**2*R); C[0,3]=-1/(3*dc**2*R)
    vG,vg=C[0],0.5*s2*C[1]+c2*C[2]; nG=np.linalg.norm(vG); a=vG/nG
    fa=gs**2/(16*np.pi**2*nG)
    g_dir=4*abs(vg@a); g_ap=4*np.linalg.norm(vg-(vg@a)*a)
    g_mix=alpha/(np.pi*fa)*0.96  # pion-mixing magnitude, standard -1.92 in alpha/(2pi fa) units
    return dict(Mf=Mf,Rinv=1/R,dL=dL,dc=dc,fa=fa,ma_eV=5.7e-6*1e12/fa,
      g_a_direct=g_dir,g_a_mix=g_mix,g_ap=g_ap,g_tot_direct=4*np.linalg.norm(vg),
      ratio_direct=g_ap/g_dir if g_dir else None, C=C.tolist())
out={}
for Mf in [1e14,2e14,3e14]:
    R=Mpl/Mf**2; rows=[]
    for xi in [1,3,10,30]:
        p=phys(Mf,xi/R,xi/R); p['xi']=xi; rows.append(p)
        print(f"Mf={Mf:.0e} xi={xi:>2} fa={p['fa']:.3e} ma={p['ma_eV']:.3e}eV g_dir={p['g_a_direct']:.2e} g_mix={p['g_a_mix']:.2e} g'={p['g_ap']:.2e} gtot={p['g_tot_direct']:.2e}")
    p=phys(Mf,Mf,Mf); print(f"Mf={Mf:.0e} Delta=Mf fa={p['fa']:.3e} ma={p['ma_eV']:.3e}eV gtot={p['g_tot_direct']:.2e}")
    # surviving region: g_tot_direct<6.6e-11 and fa>1e9 (SN-scale) ; scan log10 Delta
    pts=[]
    for ldL in np.linspace(7,13,241):
        for ldc in np.linspace(7,13,241):
            q=phys(Mf,10**ldL,10**ldc)
            if q['g_tot_direct']<6.6e-11 and q['fa']>1e9: pts.append((ldL,ldc,q['fa'],q['g_ap']))
    if pts:
        a=np.array([x[:2] for x in pts])
        print(f"  survive(fa>1e9,g<6.6e-11): logDL [{a[:,0].min():.2f},{a[:,0].max():.2f}] logDc [{a[:,1].min():.2f},{a[:,1].max():.2f}] fa_max={max(x[2] for x in pts):.3e}")
        out[str(Mf)]=dict(rows=rows,survive_logDL=[float(a[:,0].min()),float(a[:,0].max())],
                          survive_logDc=[float(a[:,1].min()),float(a[:,1].max())])
json.dump(out,open('route_a_axion_couplings_results.json','w'),indent=1)
