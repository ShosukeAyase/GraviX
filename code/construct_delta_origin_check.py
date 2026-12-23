import json, math
# SM beta coefficients dg/dlnmu = b g^3/(16pi^2)
b={'U1':41/6,'SU2':-19/6,'SU3':-7.0}
g_low={'U1':0.358,'SU2':0.652,'SU3':math.sqrt(4*math.pi*0.118)}
mu_low=91.1876
out={}
for Mf in [1e14,2e14,3e14]:
    invR=Mf**2/1.22e19
    row={'invR_GeV':invR}
    for k in b:
        inv=1/g_low[k]**2 - b[k]/(8*math.pi**2)*math.log(invR/mu_low)
        g1=1/math.sqrt(inv)
        def g_at(x):
            invx=inv - b[k]/(8*math.pi**2)*(math.pi/4)*(x*x-1)
            return None if invx<=0 else 1/math.sqrt(invx)
        def loop(x):
            g=g_at(x); return None if g is None else (math.pi/2*x*x)*g*g/(16*math.pi**2)
        # Landau pole for U1
        pole=None
        if b[k]>0:
            pole=math.sqrt(1+inv*8*math.pi**2/b[k]*4/math.pi)
        asym = None
        if b[k]<0:
            # N g^2/(16pi^2) -> (pi/2)/[16pi^2 * |b|/(8pi^2)*pi/4]
            asym=(math.pi/2)/(16*math.pi**2*abs(b[k])/(8*math.pi**2)*math.pi/4)
        row[k]={'g_at_invR':g1,'g_at_9p5':g_at(9.5),'loop_5':loop(5),'loop_9p5':loop(9.5),
                'loop_17':loop(17),'loop_asymptote':asym,'landau_x':pole}
    out[str(Mf)]=row
# K ranges if Delta = Lambda_s/sqrt(K), Lambda_s=9.5/R
out['K_ranges']={'K_L_xi_1.7_5.5':[(9.5/5.5)**2,(9.5/1.7)**2],
                 'K_c_xi_6.9_17':[(9.5/17)**2,(9.5/6.9)**2]}
# Z bounds: gamma <= loop asymptote, intervals
for name,gamma in [('SU2',out['100000000000000.0']['SU2']['loop_asymptote']),
                   ('SU3',out['100000000000000.0']['SU3']['loop_asymptote'])]:
    out[f'Z_bound_{name}']={'gamma_max':gamma,
      'Z_Lambda_s_to_invR':math.exp(gamma*math.log(9.5)),
      'Z_Mf_to_invR_MfR_1e5':math.exp(gamma*math.log(1e5)),
      'Delta_reduction_Mf':math.exp(gamma*math.log(1e5)/4)}
print(json.dumps(out,indent=2))
with open('/home/hatch/workspace/gravix/construct_delta_origin_results.json','w') as f:
    json.dump(out,f,indent=2)
