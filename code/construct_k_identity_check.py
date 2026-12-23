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
    return fa, np.hypot(4*np.linalg.norm(vg),gmix)
out={}
for Mf in [1e14,2e14,3e14]:
    grid=np.logspace(-1,1,801); pts=[]
    for xiL in grid:
        for xic in grid:
            fa,ge=phys(Mf,xiL,xic)
            if ge<6.6e-11 and fa>=1e9: pts.append((xiL,xic))
    a=np.array(pts); ratio=(a[:,1]/a[:,0])**2  # K_L/K_c
    KL=(9.5/a[:,0])**2; Kc=(9.5/a[:,1])**2
    out[f"{Mf:.0e}"]=dict(xiL=[float(a[:,0].min()),float(a[:,0].max())],
      xic=[float(a[:,1].min()),float(a[:,1].max())],
      KL=[float(KL.min()),float(KL.max())],Kc=[float(Kc.min()),float(Kc.max())],
      Kratio_joint=[float(ratio.min()),float(ratio.max())],
      frac_ratio_gt1=float((ratio>1).mean()))
    print(Mf,out[f"{Mf:.0e}"])
# candidate identities: (K_L,K_c) with no free normalization
bL,bC=-19/6,-7; C2L,C2C=2,3; dimL,dimC=3,8
cands={
 "K=dim":(dimL,dimC),"K=1/C2":(1/C2L,1/C2C),"K=C2":(C2L,C2C),
 "K=|b|":(abs(bL),abs(bC)),"K=1/|b|":(1/abs(bL),1/abs(bC)),
 "K=eps_sat=2/|b|":(2/abs(bL),2/abs(bC)),
 "K=1/eps_sat":(abs(bL)/2,abs(bC)/2),
 "K=4pi/g_i^2(low)":(4*np.pi/g**2,4*np.pi/gs**2),
 "K=g_i^2(low)":(g**2,gs**2),
 "K=1/g_i^2(low)":(1/g**2,1/gs**2),
 "K=dim/C2":(dimL/C2L,dimC/C2C),
 "K=Ngen*dim/C2? Ng=3":(3*dimL/C2L,3*dimC/C2C),
}
for name,(kl,kc) in cands.items():
    xiL,xic=9.5/np.sqrt(kl),9.5/np.sqrt(kc)
    row={}
    for Mf in [1e14,2e14,3e14]:
        fa,ge=phys(Mf,xiL,xic); row[f"{Mf:.0e}"]=dict(fa=fa,geff=ge,survives=bool(ge<6.6e-11 and fa>=1e9 and xiL<=10 and xic<=10))
    print(name,"KL,Kc=",kl,kc,"ratio=",kl/kc,"xi=",xiL,xic,row)
    out[name]=dict(KL=kl,Kc=kc,ratio=kl/kc,xiL=xiL,xic=xic,check=row)
json.dump(out,open('/home/hatch/workspace/gravix/construct_k_identity_results.json','w'),indent=1)
