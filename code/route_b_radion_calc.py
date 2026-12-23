import json, math
# units eV / GeV
rho_eV4 = (2.3e-3)**4
rho_GeV4 = rho_eV4*1e-36
Mpl_GeV = 2.435e18
H0_eV = 1.44e-33
digits_M5_R5 = digits_bulkCC_R5 = None
for R_um in [1,5,13,30]:
    mKK_eV = 0.1973269804 / R_um  # hbar c =0.197 eV um
    M5_GeV = (Mpl_GeV**2 * mKK_eV*1e-9)**(1/3)
    cas = 5e-4*mKK_eV**4
    if R_um == 5:
        digits_M5_R5 = round(math.log10(M5_GeV**4/rho_GeV4),1)
        digits_bulkCC_R5 = round(math.log10(M5_GeV**2*Mpl_GeV**2/rho_GeV4),1)
    print(f"R={R_um}um mKK={mKK_eV:.4f}eV M5={M5_GeV:.3e}GeV Casimir(5e-4)={cas:.3e}eV4 ratio_rho={cas/rho_eV4:.3e} M5^4/rho={M5_GeV**4/rho_GeV4:.3e} digits={math.log10(M5_GeV**4/rho_GeV4):.1f} bulkCC_digits={math.log10(M5_GeV**2*Mpl_GeV**2/rho_GeV4):.1f}")
print("rho",rho_eV4,rho_GeV4)
print("EW^4 digits",math.log10((100)**4/rho_GeV4))
# three-term potential V/rho = a x^-1 + b x^-2 + t x^-6, min at x=1, V=rho
for t in [0.2,1,10,41,100,1e5]:
    a=2+4*t; b=-1-5*t; curv=-2+20*t
    m_eV=math.sqrt(max(curv,0)/2)*H0_eV
    print(f"t={t:g} a={a:g} b={b:g} maxterm/rho={max(abs(a),abs(b),t):g} digits={math.log10(max(abs(a),abs(b),t)):.2f} m_phi={m_eV:.3e} eV range_um={0.197/m_eV if m_eV else 0:.3e}")
# required t for radion range < 38 um, alpha~1/3
m_req=0.197/38
curv_req=2*(m_req/H0_eV)**2
t_req=(curv_req+2)/20
print(f"m_req={m_req:.3e} eV t_req={t_req:.3e} digits={math.log10(5*t_req):.1f}")
# natural M5 term radion mass
M5=6e8
print("m_phi max natural GeV", M5**2/Mpl_GeV)
json.dump({"rho_eV4":rho_eV4,"t_casimir_R5":41,"digits_M5":digits_M5_R5,"digits_bulkCC":digits_bulkCC_R5,"digits_EW":round(math.log10((100)**4/rho_GeV4),1),"t_req_range38um":t_req},open('route_b_radion_results.json','w'),indent=1)
