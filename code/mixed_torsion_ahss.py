import itertools
# variables with degrees; represent monomial tuple exponents
def monomials(vars_deg, deg):
    res=[]
    def rec(i, rem, cur):
        if i==len(vars_deg):
            if rem==0: res.append(tuple(cur))
            return
        d=vars_deg[i]
        e=0
        while e*d<=rem:
            cur.append(e); rec(i+1, rem-e*d, cur); cur.pop(); e+=1
    rec(0,deg,[])
    return res

def rank_mod2(mat, ncols):
    # mat list of rows as bitmask ints
    rows=mat[:]; r=0
    for c in range(ncols):
        piv=None
        for i in range(r,len(rows)):
            if rows[i]>>c & 1: piv=i; break
        if piv is None: continue
        rows[r],rows[piv]=rows[piv],rows[r]
        for i in range(len(rows)):
            if i!=r and (rows[i]>>c & 1): rows[i]^=rows[r]
        r+=1
    return r

def analyze(name, vars_deg, sq2_gen):
    # sq2_gen[i] = dict monomial(tuple exponents in vars, total deg = deg_i+2) -> coeff mod2, for generator i
    # Sq2 on monomial via Cartan: Sq2(prod x_i^{e_i}) ; need Sq^k of powers: Sq(x^e) from Sq(x)=sum_k Sq^k(x); we only know Sq0,Sq1=0? generators even deg, Sq1=0 for polynomial classes? Sq1 c_n =? c1 mod2 for odd? For Chern classes Sq1 c_k = (k+1?)... assume Sq1=0 on even integral classes (Bockstein of integral class zero). Sq2 given, Sq^{>2} not needed for Sq2 of product? Cartan: Sq2(ab)=Sq2a b + Sq1a Sq1b + a Sq2b = Sq2a b + a Sq2b.
    # For power x^e: Sq2(x^e)= e * x^{e-1} Sq2(x) mod2 if e odd? plus terms Sq1... = (e mod2) x^{e-1}Sq2x ... also pairs Sq? Cartan iterated: coefficient e choose1 for one factor Sq2 rest Sq0; terms with two Sq1 vanish. So formula holds.
    def add_mon(m1,m2): return tuple(a+b for a,b in zip(m1,m2))
    def sq2_mon(m):
        out={}
        for i,e in enumerate(m):
            if e%2==1:
                base=list(m); base[i]-=1; base=tuple(base)
                for mon,coef in sq2_gen[i].items():
                    key=add_mon(base,mon)
                    out[key]=out.get(key,0)^coef
        return {k:v for k,v in out.items() if v}
    res={}
    for deg in (4,6,8):
        res[deg]=monomials(vars_deg,deg)
    def sq2_matrix(din):
        cols=res[din]; rows=res[din+2]; ridx={m:i for i,m in enumerate(rows)}
        mat=[]
        for m in cols:
            mask=0
            for mon in sq2_mon(m):
                if mon in ridx: mask|=1<<ridx[mon]
                else: print(name,'missing',mon)
            mat.append(mask)
        return mat
    m46=sq2_matrix(4); m68=sq2_matrix(6)
    r46=rank_mod2(m46,len(res[6])); r68=rank_mod2(m68,len(res[8]))
    print(name, 'dimH4,H6,H8=',len(res[4]),len(res[6]),len(res[8]),
          'rank Sq2:H4->H6=',r46,'rank Sq2:H6->H8=',r68,
          'E3(6,1) dim = ker(d2 out)-im(d2 in) =', (len(res[6])-r46)-r68)
    print(' H6 basis',res[6])

# Gamma1: vars xY(2),xX(2),a3=c2 SU3(4),a2=c2 SU2(4),c3(6)
# Sq2 x = x^2 ; Sq2 a3 = c3 ; Sq2 a2 = 0 ; Sq2 c3 = 0
analyze('Gamma1',[2,2,4,4,6],[
 {(2,0,0,0,0):1},{(0,2,0,0,0):1},{(0,0,0,0,1):1},{},{ }])
# Gamma2: vars u=c1 U2(2),xX(2),a3(4),b=c2 U2(4),c3(6); Sq2 b = u*b
analyze('Gamma2',[2,2,4,4,6],[
 {(2,0,0,0,0):1},{(0,2,0,0,0):1},{(0,0,0,0,1):1},{(1,0,0,1,0):1},{ }])
# Gamma6: (SU3xSU2xU1)/Z6 ; mod2 cohomology? quotient by Z6: 2-part like Gamma2 but SU3 also quotiented by Z3 (odd, invisible mod2) => same mod2 ring as Gamma2? u generator degree2 exists (w2 correlation). Assume same.
analyze('Gamma6(mod2 as Gamma2)',[2,2,4,4,6],[
 {(2,0,0,0,0):1},{(0,2,0,0,0):1},{(0,0,0,0,1):1},{(1,0,0,1,0):1},{ }])
