import json, math
# constants
Mpl=2.435e18 # GeV reduced
rhoL=(2.3e-12)**4 # GeV^4 (2.3 meV)
# Earth mean density 5514 kg/m3 -> GeV^4: 1 GeV/c^2=1.7827e-27 kg; (hbar c)=1.973e-16 GeV m
rho_earth_kg=5514
rho_earth=rho_earth_kg/1.7827e-27*(1.973e-16)**3 # GeV^4? check: number density GeV/m3 * (hbarc)^3
print('rhoL',rhoL,'rho_earth GeV4',rho_earth,'ratio',rho_earth/rhoL)
alpha=1/(2*math.sqrt(6))
print('alpha geom',alpha,'2alpha2',2*alpha**2,'suppression to 1e-5',alpha/1e-5)
# V'(lnx)/rhoL max scan
a,b,t=2+4*41,-1-5*41,41
def f(x): return -a/x-2*b/x**2-6*t/x**6
xs=[10**(i/1000) for i in range(-3000,6001)]
xm=max(xs,key=f); print('max Vprime_lnx/rhoL',f(xm),'at x',xm)
# matter derivative coefficient 0.5*ratio*x^-0.5 at xm
print('matter deriv at xm /rhoL',0.5*rho_earth/rhoL*xm**-0.5)
# thin shell required dphi
PhiN=6.67e-11*5.97e24/(6.37e6*3e8**2)
print('PhiN earth',PhiN)
eps_req=1e-5/(3*alpha)
dphi_req=6*alpha*PhiN*eps_req # in Mpl units, eps=dphi/(6 alpha Mpl Phi)
print('eps_req',eps_req,'dphi_req/Mpl',dphi_req)
# feature width bound D<=3
Vmax=1e3*rhoL
Vp_needed=alpha*rho_earth/Mpl # GeV^3, dV/dphi
width=Vmax/Vp_needed # GeV
print('feature width GeV',width,'eV',width*1e9,'dlnR',width/(math.sqrt(6)*Mpl))
# heavy radion feature width
m_req=5e-12 # GeV (5 meV)
print('heavy width eV',math.sqrt(rhoL)/m_req*1e9)
# Vainshtein: rV^3 = M/(Mpl Lambda^3) (natural units GeV^-3), M_sun=1.988e30kg=1.115e57 GeV
Msun=1.988e30/1.7827e-27
Mearth=5.97e24/1.7827e-27
AU_m=1.496e11; GeVm=1/1.973e-16
for name,M,r_m in [('Sun@AU',Msun,AU_m),('Earth@Rearth',Mearth,6.37e6),('Earth@1m lab? source earth',Mearth,6.37e6)]:
    r=r_m*GeVm
    Lam=(M/(Mpl*r**3))**(1/3)
    print(name,'Lambda_req eV',Lam*1e9)
for Lam_GeV in [6e8,1e-12,1.7e-22]:
    rV=(Msun/(Mpl*Lam_GeV**3))**(1/3)/GeVm
    print('Lambda',Lam_GeV,'GeV rV_sun m',rV)
print('Lambda3 DE scale eV',(Mpl*(1.5e-42)**2)**(1/3)*1e9) # H0=1.5e-33 eV=1.5e-42 GeV
# brane kinetic Z
print('Z_req alpha .204',(alpha/1e-5)**2,'alpha1',(1/1e-5)**2)
# symmetron params
mu=1.5e-42 # GeV ~H0
lam=mu**4/(4*rhoL)
phi0=mu/math.sqrt(lam)
M2=Mpl*phi0/alpha
print('symmetron lambda',lam,'phi0/Mpl',phi0/Mpl,'M/Mpl',math.sqrt(M2)/Mpl,'rho_crit/rhoL',mu**2*M2/rhoL)
# K-mouflage scale guess rhoL^1/4
print('rhoL^1/4 meV',rhoL**0.25*1e12)
