import mpmath as mp, json
mp.mp.dps=30
def betas(d,NS,ND,NV,G,L):
    prefG=4*mp.pi/(3*d*(4*mp.pi)**(d/2)*mp.gamma(d/2))
    grav=d*(5*d-7)*d+4*(d+6)*d
    matter=-2*NS*d-ND*(2**(d/2))*d+2*NV*d*(8-d)
    bracket=grav/(1-2*L)+matter
    bG=(d-2)*G-prefG*G**2*bracket
    prefL=8*mp.pi/((4*mp.pi)**(d/2)*d*(d+2)*mp.gamma(d/2))
    inside=d*(d+1)*(d+2)/(1-2*L)-4*d*(d+2)+2*NS*(2+d)-2*ND*(2**(d/2))*(2+d)+2*NV*(d**2-4)
    return bG,-2*L+prefL*G*inside-prefG*G*L*bracket
def scan(d,NS,ND,NV):
    prefG=4*mp.pi/(3*d*(4*mp.pi)**(d/2)*mp.gamma(d/2))
    grav=d*(5*d-7)*d+4*(d+6)*d
    matter=-2*NS*d-ND*(2**(d/2))*d+2*NV*d*(8-d)
    GL=lambda L:(d-2)/(prefG*(grav/(1-2*L)+matter))
    roots=[];prev=None
    for i in range(-20000,20001):
        L=mp.mpf(i)/1000
        if abs(1-2*L)<0.01: prev=None;continue
        val=betas(d,NS,ND,NV,GL(L),L)[1]
        if prev and prev[1]*val<0 and abs(val)<100 and abs(prev[1])<100:
            r=mp.findroot(lambda x:betas(d,NS,ND,NV,GL(x),x)[1],(prev[0],L))
            roots.append([float(GL(r)),float(r)])
        prev=(L,val)
    return roots
def perturbative(d,NS,ND,NV):
    # eta=0, expand to G^2, GL, G in beta_L; solve linearised system exactly as quadratic
    prefG=float(4*mp.pi/(3*d*(4*mp.pi)**(d/2)*mp.gamma(d/2)))
    grav=d*(5*d-7)*d+4*(d+6)*d
    matter=-2*NS*d-ND*(2**(d/2))*d+2*NV*d*(8-d)
    prefL=float(8*mp.pi/((4*mp.pi)**(d/2)*d*(d+2)*mp.gamma(d/2)))
    inside0=d*(d+1)*(d+2)-4*d*(d+2)+2*NS*(2+d)-2*ND*(2**(d/2))*(2+d)+2*NV*(d**2-4)
    # beta_G=(d-2)G-prefG*G^2*(grav+matter+2*grav*L); beta_L=-2L+prefL*G*(inside0+2*d*(d+1)*(d+2)*L)-prefG*G*L*(grav+matter)
    # solve via scan on L with G from beta_G
    import numpy as np
    sols=[]
    for L in np.linspace(-50,50,200001):
        pass
    # analytic: use mp findroot seeds
    for G0,L0 in [(1,0),(10,-1),(100,-10),(0.5,0.2)]:
        try:
            f=lambda G,L:((d-2)*G-prefG*G**2*(grav+matter+2*grav*L),
                          -2*L+prefL*G*(inside0+2*d*(d+1)*(d+2)*L)-prefG*G*L*(grav+matter))
            s=mp.findroot(lambda a,b:f(a,b)[0],lambda a,b:f(a,b)[1],(G0,L0))
            cand=[float(s[0]),float(s[1])]
            if abs(cand[0])>1e-6 and all(abs(cand[0]-x[0])>1e-4 for x in sols):sols.append(cand)
        except Exception:pass
    return {'prefG':prefG,'grav':grav,'matter':matter,'bracket0':grav+matter,'prefL':prefL,'inside0':inside0,'formal_FP':sols}
out={}
for label,args in [('d6_bulk_6_24_13',(6,6,24,13)),('d6_transplant_10_24_13',(6,10,24,13)),
 ('d6_tensor_as_scalars_18_24_13',(6,18,24,13)),('d6_Ngen6_6_48_13',(6,6,48,13)),
 ('d6_pure_gravity',(6,0,0,0)),('d6_SMlike_4_24_12',(6,4,24,12)),('d4_pure',(4,0,0,0))]:
    out[label]={'eta0_scan_roots_GL':scan(*args),'perturbative':perturbative(*args)}
    print(label,out[label])
json.dump(out,open('/home/hatch/workspace/gravix/construct_d6_frg_results.json','w'),indent=1)
