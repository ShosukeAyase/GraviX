from fractions import Fraction as F

# I8 X-dependent part: N * fX*(fY+3 fX) * X4, N=3
N = F(3)
# Localization: fX = f0 + (1/4) eta, eta transverse Poincare dual, eta^2=0
# Coefficient of eta in N*(fY*fX + 3 fX^2):
#   fY term: N * (1/4)
#   f0 term: N * 3 * 2 * (1/4)   (cross term of square)
c_fY = N * F(1,4)
c_fX = N * 3 * 2 * F(1,4)
print("inflow/defect coefficients: c_fY =", c_fY, " c_fX =", c_fX)
print("form: (3/4)*(fY +", c_fX/c_fY, "fX)")
# Old D18/C1 form (3/4)*(fY+3fX):
print("old coefficients:", F(3,4), F(9,4))

# Well-definedness under large gauge shift delta b = m*u, u integral 2-class on Sigma4.
# Phase exponent = m * (c_fY * PhiY + c_fX * PhiX), PhiY in (6/n)Z, PhiX in Z.
# Worst case over independent fluxes (correlations only help):
for n in [1,2,3,6]:
    for m in [1,2,4,8]:
        eY = m * c_fY * F(6,n)
        eX = m * c_fX
        ok = (eY.denominator==1 and eX.denominator==1)
        print(f"Gamma_{n} m={m}: expY={eY} expX={eX} integer={ok}")
print()
print("old form:")
for n in [1,2,3,6]:
    for m in [1,2,4,8]:
        eY = m * F(3,4) * F(6,n)
        eX = m * F(9,4)
        ok = (eY.denominator==1 and eX.denominator==1)
        print(f"Gamma_{n} m={m}: expY={eY} expX={eX} integer={ok}")
