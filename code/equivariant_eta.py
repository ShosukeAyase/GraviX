from fractions import Fraction
# SU(2) doublets among 4D zero modes per generation: Q (3 colors) + L (1)
n_d_per_gen = 3 + 1
kappa = Fraction(1,4)  # fixed-point allocation, D15
for ngen in (1,3,6):
    n_d = n_d_per_gen*ngen
    eta_zero = Fraction(n_d,2)          # Witten mod-2 eta: eta = n_d/2 mod 1
    eta_fp = kappa*eta_zero             # equivariant fixed-point allocation
    print(f"Ngen={ngen}: n_d={n_d}, eta_zero={eta_zero} (mod1={eta_zero%1}), "
          f"eta_fp={eta_fp} (mod1={eta_fp%1}), phase_fp={-1 if eta_fp%1==Fraction(1,2) else 1}, "
          f"product_4fp={(-1 if eta_fp%1==Fraction(1,2) else 1)**4}")
