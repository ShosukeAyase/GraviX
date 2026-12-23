import numpy as np, json
# New inputs since DIRECTION_A/VERIFY1: adopted form2 6D orbifold minimal branch,
# Lambda_s ~ 9.5/R (D51/D53), xi survival, AS matter bound (D2), B2 gerbe 4|m (C1).
# Question: do model-internal consistency windows distinguish N=3 from N=6?
MZ=91.1876; Mpl=1.22e19
# g'(MZ) from alpha_em, sin2
alpha=1/127.95; s2=0.23122
gp_MZ=np.sqrt(4*np.pi*alpha/(1-s2))
def bY(N): return 20/9*N+1/6      # per-gen 20/9, Higgs 1/6; N=3 -> 41/6
def b2(N): return -22/3+4/3*N+1/6
def b3(N): return -11+4/3*N
out={}
for N in [3,6,9]:
    for Mf in [2e14,3e14]:
        Rinv=Mf**2/Mpl
        # 4D running MZ->1/R, extra generations active above MZ (scenario A)
        inv=1/gp_MZ**2 - bY(N)/(8*np.pi**2)*np.log(Rinv/MZ)
        gp1=1/np.sqrt(inv) if inv>0 else float('nan')
        # KK power-law Landau pole x_L: 1/gp^2 - bY/(8pi^2)*(pi/4)(x^2-1)=0
        xL=np.sqrt(1+32*np.pi/(bY(N)*gp1**2))
        # scenario B: extra gens inactive below 1/R (g'(1/R) as N=3), KK levels have N gens
        inv3=1/gp_MZ**2 - bY(3)/(8*np.pi**2)*np.log(Rinv/MZ)
        gp1B=1/np.sqrt(inv3)
        xLB=np.sqrt(1+32*np.pi/(bY(N)*gp1B**2))
        print(f"N={N} Mf={Mf:.0e} 1/R={Rinv:.2e} bY={bY(N):.2f} b2={b2(N):+.2f} b3={b3(N):+.2f} "
              f"g'(1/R)A={gp1:.3f} xL_A={xL:.2f} xL_B={xLB:.2f} marginA_vs_xicmin6.9={xL/6.9:.3f}")
        out[f"N{N}_Mf{Mf:.0e}"]=dict(Rinv=Rinv,bY=bY(N),b2=b2(N),b3=b3(N),gp1_A=gp1,xL_A=xL,xL_B=xLB)
# AS matter bound (DEP eq40 typeII / typeIa), form2 content: NS=10, NV=13, ND=8N
for N in [3,6,9]:
    ND=8*N; boundII=31/2+2*13-0.5*10; boundIa=7/2+2*13-0.5*10
    print(f"AS N={N}: ND={ND} typeII bound={boundII} margin={boundII-ND:+.1f} typeIa bound={boundIa} margin={boundIa-ND:+.1f}")
    out[f"AS_N{N}"]=dict(ND=ND,boundII=boundII,boundIa=boundIa)
# xi_c,min scaling scenarios vs xL_A (Mf=2e14)
for N in [3,6,9]:
    xL=out[f"N{N}_Mf2e+14"]["xL_A"]
    for name,ximin in [("fixed",6.9),("sqrtN",6.9*np.sqrt(N/3)),("linearN",6.9*N/3)]:
        print(f"window N={N} {name}: xi_c,min={ximin:.2f} xL={xL:.2f} nonempty={ximin<xL} margin={xL/ximin:.3f}")
json.dump(out,open('/home/hatch/workspace/gravix/construct_gen3_forcing_results.json','w'),indent=1)
