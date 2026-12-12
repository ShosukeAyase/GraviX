import math
MZ=91.1876; Mpl=1.2209e19; MGUT=1e16
# alpha^-1 at MZ: a_em^-1=127.95, sin2=0.23122, alpha_s=0.1180
aem_inv=127.95; s2=0.23122
a2_inv=aem_inv*s2
aY_inv=aem_inv*(1-s2); a1_inv=0.6*aY_inv
a3_inv=1/0.1180
print(f"alpha_inv MZ: a1={a1_inv:.2f} a2={a2_inv:.2f} a3={a3_inv:.2f}")
for Nf in [3,6,9,12]:
    b1=4/3*Nf+0.1; b2=-22/3+4/3*Nf+1/6; b3=-11+4/3*Nf
    print(f"\nNf={Nf} b=({b1:.3f},{b2:.3f},{b3:.3f}) QCD b0={-b3:.3f} SU2 b0={-b2:.3f}")
    for name,mu in [('GUT1e16',MGUT),('Planck',Mpl)]:
        L=math.log(mu/MZ)
        ai=[a-b/(2*math.pi)*L for a,b in [(a1_inv,b1),(a2_inv,b2),(a3_inv,b3)]]
        print(f"  {name}: alpha_inv={[round(x,2) for x in ai]} alpha={[round(1/x,4) if x>0 else None for x in ai]}")
    for i,(a,b) in enumerate([(a1_inv,b1),(a2_inv,b2),(a3_inv,b3)],1):
        if b>0:
            Lpole=a*2*math.pi/b; print(f"  Landau pole a{i}: log10(mu/GeV)={math.log10(MZ)+Lpole/math.log(10):.2f}")
    # MSSM variant: b=(33/5,1,-3) at Nf=3, +2 per extra gen
    bm=[33/5+2*(Nf-3),1+2*(Nf-3),-3+2*(Nf-3)]
    L=math.log(MGUT/MZ); ai=[a-b/(2*math.pi)*L for a,b in zip([a1_inv,a2_inv,a3_inv],bm)]
    print(f"  MSSM b={bm} alpha_inv@1e16={[round(x,2) for x in ai]}")
print("\nS per extra degenerate gen",2/(3*math.pi),"3 extra",3*2/(3*math.pi))
# Higgs quartic initial slope scenarios
lam=125.25**2/(2*246.22**2); yt=math.sqrt(2)*172.5/246.22
print(f"\nlambda={lam:.4f} yt={yt:.3f}")
def slope(extra_masses):
    # 16pi^2 dlam/dt approx 24lam^2+12 lam sum Nc y^2? use top-only known approx + fermion -2 sum Nc y^4
    val=24*lam**2+12*lam*yt**2-6*yt**4
    for m in extra_masses:
        y=math.sqrt(2)*m/246.22
        val += 12*lam*y*y - 12*y**4  # two quark species Nc=3: -2*3*y^4 each; lambda y^2 term approx
    return val/(16*math.pi**2)
print("dlambda/dt Nf3 approx",slope([]))
for m in [50,100,200,300,500]:
    print(f"  +3 extra gens m_q={m} GeV degenerate: dlambda/dt={slope([m]*3):.4f}, y={math.sqrt(2)*m/246.22:.2f}")
