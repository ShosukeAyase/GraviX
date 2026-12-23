from fractions import Fraction
from itertools import product

# Exact correlation formulas derived in CONSTRUCT_PERIOD_ARITHMETIC.md
# E = associated rank-2 bundle of L doublet, c1(E)^2 = fY^2, t2 = fY^2/2 - 2 c2(E)
# Gamma6: F = rank-3 bundle of D^c, c1(F)^2 = u^2 (u=fY), t3 = 2u^2/3 - 2c2(F)
# Gamma2: fY=3u, t3 = -2c2(V3)
# Spin ambient: p1 pairing divisible by 4 (term integer); abstract oriented: p1=3*sigma

def Y4_gamma6(u2, c2E, c2F, p1):
    fY2 = u2
    t2 = Fraction(fY2,2) - 2*c2E
    t3 = Fraction(2*u2,3) - 2*c2F
    return Fraction(3,4)*t3 + Fraction(1,4)*t2 + Fraction(3,8)*fY2 - Fraction(1,4)*p1

def Y4_gamma2(u2, c2E, c2V3, p1):
    fY2 = 9*u2
    t2 = Fraction(fY2,2) - 2*c2E
    t3 = -2*c2V3
    return Fraction(3,4)*t3 + Fraction(1,4)*t2 + Fraction(3,8)*fY2 - Fraction(1,4)*p1

def X4(fY2, c2E):
    t2 = Fraction(fY2,2) - 2*c2E
    return t2 - Fraction(1,2)*fY2

# 1) X4 = -2c2(E) identically; Y4 closed forms
for u2,c2E,c2F,p1 in product(range(-3,4),repeat=4):
    assert X4(u2,c2E) == -2*c2E
    assert Y4_gamma6(u2,c2E,c2F,p1) == u2 - Fraction(3*c2F+c2E,2) - Fraction(p1,4)
    assert Y4_gamma2(u2,c2E,c2V3:=c2F,p1) == Fraction(9*u2,2) - Fraction(3*c2F+c2E,2) - Fraction(p1,4)
print("closed forms OK: X4=-2c2(E); Gamma6 Y4=u2-(3c2F+c2E)/2-p1/4; Gamma2 Y4=9u2/2-(3c2V3+c2E)/2-p1/4 (mod integer X terms)")

# 2) spin ambient p1 = 4k: Y4 half-integer, 2Y4 integer; oriented p1=3sigma: 4Y4 integer
for u2,c2E,c2F,k in product(range(-4,5),repeat=4):
    assert (2*Y4_gamma6(u2,c2E,c2F,4*k)).denominator == 1
    assert (2*Y4_gamma2(u2,c2E,c2F,4*k)).denominator == 1
for u2,c2E,c2F,sig in product(range(-4,5),repeat=4):
    assert (4*Y4_gamma6(u2,c2E,c2F,3*sig)).denominator == 1
    assert (4*Y4_gamma2(u2,c2E,c2F,3*sig)).denominator == 1
print("spin ambient: 2Y4 integer; abstract oriented: 4Y4 integer (both Gamma2, Gamma6)")

# 3) sharpness examples
print("S4 SU3 instanton c2=1, trivial else: Y4 =", Y4_gamma6(0,0,1,0), Y4_gamma2(0,0,1,0), "-> m=1 fails, m=2 sharp (spin)")
print("CP2 trivial bundle sigma=1 p1=3: Y4 =", Y4_gamma6(0,0,0,3), "-> m=2 fails abstract oriented, m=4 sharp")
print("stack [S4/Z2] instanton: Y4 =", Y4_gamma6(0,0,1,0)/2, "-> m=4 sharp (spin stack)")
print("stack [CP2/Z2] trivial: Y4 =", Y4_gamma6(0,0,0,3)/2, "-> m=8 sharp (abstract non-spin stack)")

# 4) uncorrelated tuples excluded by correlation
# Gamma6 tuple u2=2,t2=0,t3=0 satisfies individual quanta (t2 in Z) but correlation forces t2 odd
u2=2; t2_uncorr=0
print("Gamma6 uncorrelated tuple u2=2,t2=0: gauge part of Y4 =", Fraction(1,4)*t2_uncorr+Fraction(3,8)*u2,
      "; correlation t2 = u2/2-2c2(E) is odd, excluded")
# Gamma2 tuple u2=2,t2=0
print("Gamma2 uncorrelated tuple u2=2,t2=0: gauge part =", Fraction(3,8)*9*u2,
      "; correlation t2 = 9u2/2-2c2(E) is odd, excluded")

# 5) defect condition (conditional on 3/4 normalisation, C13)
for m in [1,2,4,8]:
    print("m",m,"(3/4)m integer:", (Fraction(3,4)*m).denominator==1)
