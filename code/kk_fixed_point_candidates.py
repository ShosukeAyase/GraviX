import json, math
out={}
# DEP bound (type II): ND < 31/2+2NV-NS/2 ; form2 (10,24,13)
bound=15.5+2*13-10/2
out['DEP_bound_form2']=bound
# effective KK multiplicity N(x)=(pi/2)x^2 ; ND_eff = 24*N(x) if each level a copy (4D counting, illustrative)
for x in [1,1.5,2,3,5,9.5]:
    N=math.pi/2*x*x
    out[f'x={x}']={'N_modes':N,'ND_eff':24*N,'ratio_to_bound':24*N/bound}
# x where ND_eff = bound
out['x_bound_crossing']=math.sqrt(bound/24*2/math.pi)
# f_g needed to cancel U(1) KK beta: beta_g'/g' = -f_g + N*bY*g'^2/(16pi^2), bY=41/6
for x,g in [(3,0.45),(5,0.55),(8,0.9),(9.5,2.0)]:
    N=math.pi/2*x*x
    out[f'fg_needed_x={x}']=N*(41/6)*g*g/(16*math.pi**2)
# benchmark f_g from D1: lambda=f_g/41=2.37e-4
out['fg_benchmark']=41*2.37e-4
out['fg_ratio_x5']=out['fg_needed_x=5']/out['fg_benchmark']
# nu suppression eigenvalue needed vs actual
out['nu_eigenvalue_needed']=28.9/38.44
out['nu_eigenvalue_actual']=2.37e-4
out['nu_ratio']=out['nu_eigenvalue_needed']/out['nu_eigenvalue_actual']
# Higgs localization suppression s (KK Yukawa = s*y): delta mH ~ s^4 * 15 GeV (X=5) ; to reach Mf, modes ~ (MfR)^2 huge
out['s_needed_X5_10GeV']=(10/15)**0.25
out['s_needed_X5_3GeV']=(3/15)**0.25
# if s constant to X=MfR=6e4, delta scales integral ~ X^2 s^4 ; require < X=5 value
out['s_needed_to_Mf']=(5/6e4)**0.5
print(json.dumps(out,indent=1))
json.dump(out,open('/home/hatch/workspace/gravix/kk_fixed_point_candidates_results.json','w'),indent=1)
