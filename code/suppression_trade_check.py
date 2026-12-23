import math
Mpl = 1.22e19
print("target ln suppression", -math.log(2.9e-13))
print("gaussian separation sigma", math.sqrt(2*28.9))
eps = 0.225
print("FN n for eps=0.225", 28.9/-math.log(eps), "eps^19", eps**19, "eps^20", eps**20)
print("clockwork N q=2,3", 28.9/math.log(2), 28.9/math.log(3))
print("m2/m3 from dm2", math.sqrt(7.5e-5/2.5e-3))
for Mf in [1e14, 2e14, 3e14, 6e14]:
    r = Mf/Mpl
    print(f"Mf={Mf:.0e} (Mf/Mpl)^2.5={r**2.5:.3e} ln={-2.5*math.log(r):.2f} "
          f"bulk y~1/(2pi R Mf)={Mf/(2*math.pi*Mpl):.3e}")
print("accounting strict trade: pred 12-3=9, input 11+1+2=14, unres 4, total", 9+14+4)
print("accounting loose trade: pred 12, input 12, unres 4, total", 12+12+4)
