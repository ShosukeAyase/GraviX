import math, json, os
out={}
# 1) lambda running difference Planck vs M_f boundary
Mpl=1.22e19
for Mf in [1e14,3e14,6e14]:
    L=math.log(Mpl/Mf)
    out[f'ln_Mpl_Mf_{Mf:.0e}']=L
# beta_lambda at high scale, lambda~0
def beta_lam(yt,g2,gY,lam=0.0,yv=0.0,nv=3):
    # 1-loop SM approx + RHN Yukawa contribution -2*sum yv^4? order estimate coefficient 2-6
    return (24*lam**2+12*lam*yt**2-6*yt**4+0.375*(2*g2**4+(g2**2+gY**2)**2)-3*lam*(3*g2**2+gY**2)-2*nv*yv**4)/(16*math.pi**2)
for name,args in [('bench',(0.4,0.5,0.45)),('yt0.3',(0.3,0.5,0.45)),('yt0.5',(0.5,0.5,0.45)),('bench+yv0.5',(0.4,0.5,0.45,0,0.5)),('bench+yv0.7',(0.4,0.5,0.45,0,0.7))]:
    b=beta_lam(*args); out[f'beta_lambda_{name}']=b
    for Mf in [1e14,6e14]:
        dl=b*math.log(Mpl/Mf)
        out[f'dlambda_{name}_{Mf:.0e}']=dl
        out[f'dmH_GeV_{name}_{Mf:.0e}']=125*abs(dl)/(2*0.13)
# portal threshold matching
for k in [0.01,0.1,0.3,1.0]:
    dl=k*k/(16*math.pi**2)
    out[f'portal_k{k}_dlambda']=dl; out[f'portal_k{k}_dmH']=125*dl/(2*0.13)
# 2) axion couplings
alpha=1/137.036
for fa in [1e8,8.3e8,1e9,2.8e9,1e10]:
    out[f'gB_C1_fa{fa:.0e}']=alpha/(2*math.pi*fa)  # C=1
    out[f'gA_mix_fa{fa:.0e}']=0.96*alpha/(math.pi*fa)
    out[f'ma_meV_fa{fa:.0e}']=5.7e-3*(1e12/fa)*1e3/1e3*1000/1000  # 5.7ueV*(1e12/fa) in meV: 5.7e-3 meV *1e12/fa /1000? redo below
for fa in [1e8,1e9,2.8e9,1e10]:
    out[f'ma_meV_fa{fa:.0e}']=5.7*(1e9/fa)  # fa=1e9 ->5.7 meV
print(json.dumps(out,indent=1))
json.dump(out,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'mh_threshold_axion_results.json'),'w'),indent=1)
