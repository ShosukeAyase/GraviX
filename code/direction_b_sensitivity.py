#!/usr/bin/env python3
"""方向B感度解析: 段B列挙(SU5, F_r)に重み族を適用し P(N'=3) を覆す条件を測る。
重み族は測度候補の代理であり、測度そのものの主張ではない。"""
import json, math
from collections import Counter
from fractions import Fraction as F

def bundles():
    rows=[]
    n=5
    for r in range(13):
        for a in range(25):
            for b in range(12*(r+2)+1):
                if b<r*a or a<2*n or b<n*(r+2): continue
                I=2*a*b-2*n*a-2*n*b+n*r*a-r*a*a
                if I==0: continue
                rhs=0 if r<3 else 96+a*r-2*a-2*b
                m=0
                while True:
                    lam=F(2*m+1,2)
                    af=92+F(n**3-n,3)-F(n,2)*(lam*lam-F(1,4))*I  # a_f (5brane fiber coeff)
                    if af>=rhs:
                        # dim |eta| proxy: h0(F_r, aS+bE), b>=ra: sum_{i=0}^a (b-ri+1)
                        dim_eta=sum(b-r*i+1 for i in range(a+1))
                        rows.append(dict(r=r,a=a,b=b,lam=float(lam),I=I,N=int(lam*I),
                                         af=float(af),dim_eta=dim_eta))
                        m+=1
                    else: break
    return rows

def P3(rows, logw):
    mx=max(logw); ws=[math.exp(x-mx) for x in logw]
    tot=sum(ws); p3=sum(w for w,x in zip(ws,rows) if x['N']==3)/tot
    dist=Counter()
    for w,x in zip(ws,rows): dist[x['N']]+=w
    mode=max(dist,key=dist.get)
    return p3, mode, dist[mode]/tot

def find_param(rows, f, target, lo, hi):
    # f(param)->logw list; assume P3 monotone increasing in param
    for _ in range(80):
        mid=(lo+hi)/2
        if P3(rows,f(mid))[0]<target: lo=mid
        else: hi=mid
    return (lo+hi)/2

rows=bundles()
assert 2*len(rows)==4228 and 2*sum(1 for x in rows if x['N']==3)==4
out={'total_x2':2*len(rows),'P3_equal':P3(rows,[0]*len(rows))[0]}
families={
 'N^-p': lambda p:[ -p*math.log(x['N']) for x in rows],
 'exp(-gamma*N)': lambda g:[ -g*x['N'] for x in rows],
 'exp(beta*a_f)': lambda be:[ be*x['af'] for x in rows],
 '(a_f+1)^q': lambda q:[ q*math.log(x['af']+1) for x in rows],
 'exp(alpha*dim_eta)': lambda al:[ al*x['dim_eta'] for x in rows],
 'exp(-delta*|lam|)': lambda d:[ -d*x['lam'] for x in rows],
}
for name,f in families.items():
    entry={}
    grid=[i/2000 for i in range(-400,401)]+[i/100 for i in range(-200,201)]
    vals=[(P3(rows,f(t))[0],t) for t in grid]
    entry['max_P3_over_grid']=max(vals)[0]
    entry['param_at_max']=max(vals)[1]
    for target in (0.05,0.2,0.5):
        cand=[t for p,t in vals if p>=target]
        entry[f'param_range_for_P3>={target}']=[min(cand),max(cand)] if cand else None
    entry['P3_at_param_1']=P3(rows,f(1.0))[0]
    entry['P3_at_param_0.01']=P3(rows,f(0.01))[0]
    entry['P3_at_param_-0.01']=P3(rows,f(-0.01))[0]
    out[name]=entry

# feature means: N=3 vs all
for k in ('af','dim_eta','lam','a','b','r'):
    out[f'mean_{k}_N3']=sum(x[k] for x in rows if x['N']==3)/2
    out[f'mean_{k}_all']=sum(x[k] for x in rows)/len(rows)
# observer step likelihoods
out['P3_given_Nge3']=sum(1 for x in rows if x['N']==3)/sum(1 for x in rows if x['N']>=3)
out['P3_given_Nle10']=sum(1 for x in rows if x['N']==3)/sum(1 for x in rows if x['N']<=10)
print(json.dumps(out,indent=2))
with open('direction_b_sensitivity.json','w') as fh:
    json.dump(out,fh,indent=2)
