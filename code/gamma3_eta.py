from fractions import Fraction
from itertools import product
# fields per generation: (name, dim, s, a=6Y mod3, q=3(B-L) mod3)
fields=[("Q",6,1,1,1),("U",3,-1,2,2),("D",3,-1,2,2),("L",2,1,0,0),("E",1,-1,0,0),("N",1,-1,0,0)]
# eta on lens L^{2m-1}(3;w) coupled to flat bundle eigenvalue zeta^a:
# eta = -(1/3) sum_{k=1,2} zeta^{ak} / prod_i (1-zeta^{w_i k})
# computed in Q(zeta), zeta^2+zeta+1=0, represented as pair (u,v)=u+v*zeta
def mul(p,q):
    u,v=p; s,t=q
    # (u+vz)(s+tz)=us+(ut+vs)z+vt z^2, z^2=-1-z
    return (u*s-v*t, u*t+v*s-v*t)
def inv(p):
    u,v=p; d=u*u-u*v+v*v  # norm
    # inverse = conj/d, conj of u+vz is u+vz^2=(u-v)-vz
    return (Fraction(u-v,d), Fraction(-v,d))
def eta_lens(weights,a):
    total=(Fraction(0),Fraction(0))
    for k in (1,2):
        denom=(Fraction(1),Fraction(0))
        for w in weights:
            e=(w*k)%3
            term=(Fraction(1),Fraction(0)) if e==0 else ((Fraction(1),Fraction(-1)) if e==1 else (Fraction(2),Fraction(1)))  # 1-zeta, 1-zeta^2=2+zeta? check: zeta^2=-1-zeta =>1-zeta^2=2+zeta
            denom=mul(denom,term)
        num=(Fraction(1),Fraction(0)) if (a*k)%3==0 else ((Fraction(0),Fraction(1)) if (a*k)%3==1 else (Fraction(-1),Fraction(-1)))
        contrib=mul(num,inv(denom))
        total=(total[0]+contrib[0],total[1]+contrib[1])
    return (-total[0]/3,-total[1]/3)
for m,weights_list in [(2,product([1,2],repeat=2)),(4,product([1,2],repeat=4))]:
    for w in weights_list:
        for b in range(3):  # U1X holonomy zeta^b, phase exponent a+b*q
            tot=Fraction(0)
            for name,dim,s,a,q in fields:
                e=eta_lens(w,(a+b*q)%3)
                assert e[1]==0, (w,b,name,e)
                tot+=s*dim*e[0]
            print(f"L{2*m-1} w={w} b={b} eta_per_gen={tot} eta_Ngen3={3*tot}")
