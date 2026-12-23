from fractions import Fraction
from math import gcd
def denom(fr): return fr.denominator
def lcm(a,b): return a*b//gcd(a,b)
# period quanta per Gamma_n: a = min |int_Sigma fY|, t3, t2 quanta
data={
 'Gamma1': dict(a=Fraction(6), t3=Fraction(2), t2=Fraction(2)),
 'Gamma2': dict(a=Fraction(3), t3=Fraction(2), t2=Fraction(1)),
 'Gamma3': dict(a=Fraction(2), t3=Fraction(2,3), t2=Fraction(2)),
 'Gamma6': dict(a=Fraction(1), t3=Fraction(2,3), t2=Fraction(1)),
}
for name,d in data.items():
    a,t3,t2=d['a'],d['t3'],d['t2']
    terms={
      'fY*(3/4 t3)': a*Fraction(3,4)*t3,
      'fY*(1/4 t2)': a*Fraction(1,4)*t2,
      '(3/8) fY^3 (6 a^3)': Fraction(3,8)*6*a**3,
      'fY*(-1/4 p1), p1=48': a*Fraction(-1,4)*48,
      '3 fY^2 fX (2 a^2*1)': 3*2*a*a*1,
      '9 fY fX^2 (2 a*1*1)': 9*2*a,
    }
    L=1
    for v in terms.values(): L=lcm(L,denom(v))
    print(name, {k:str(v) for k,v in terms.items()}, 'denominator ignoring correlations =',L)
# theta counterexample
print('theta example: (3/4)*3*1*(-2)=',Fraction(3,4)*3*1*(-2))
# gravity p1 term denominators
for p1 in [48,24,2]:
    print('p1 period',p1,'Y4 p1 term',Fraction(-1,4)*p1)
# Phi defect coupling phase vs m
for m in [1,2,4,8]:
    print('m',m,'(3/4)m integer?', (Fraction(3,4)*m).denominator==1)
