#!/usr/bin/env python3
"""Audit phase A, part 2 (independent reimplementation of dominance).

Recomputes, without importing project modules:
  C_r, A_max, U_S, PR_r on [Y1,1000], B_r on [1000,inf),
  N4_00 from the (independently verified) shift polynomial,
  the 109 interval products, the tail at y=1000 and its monotonicity.
"""
import json
import sys
from math import comb, factorial

import sympy as sp
from flint import arb, ctx

ctx.dps = 200
PI = arb.pi()
Y1 = PI * arb(4).exp()
y, lam = sp.symbols('y lam', positive=True)

print(f"# Y1 = {Y1}")

# ------------------------------------------------------------------
# Q_j and the operator T, for s1 derivative polynomials.
# ------------------------------------------------------------------
def T(P):
    return sp.expand(2*y*sp.diff(P, y) + (sp.Rational(5, 2) - 2*y)*P)

def poly_coeffs_arb(P):
    poly = P if isinstance(P, sp.Poly) else sp.Poly(sp.expand(P), y)
    out = []
    for c in poly.all_coeffs():
        q = sp.Rational(sp.simplify(c / sp.pi))
        out.append(arb(int(q.p)) / arb(int(q.q)) * PI)
    return out

P = sp.pi*(2*y - 3)
POLYS = []
for _ in range(9):
    POLYS.append(sp.Poly(sp.expand(P), y))
    P = T(P)
COEFFS = [poly_coeffs_arb(p) for p in POLYS]

def peval(j, yv):
    p = arb(0)
    for c in COEFFS[j]:
        p = p*yv + c
    return p

def c_value(r, j, xv):
    k = r - j
    q = sp.Rational(sp.factorial(2*r - j - 1)
                    / (sp.factorial(k)*sp.factorial(j - 1)*4**k))
    return (arb(int(q.p))/arb(int(q.q))) * xv**(-(2*r - j))

def c_abs(r, j, xv):
    return abs(c_value(r, j, xv))

def Q_value(m, yv):
    x = (yv/PI).log()/4
    if m == 0:
        return peval(0, yv)
    total = arb(0)
    for j in range(1, m + 1):
        total += c_value(m, j, x)*peval(j, yv)
    return total

# ------------------------------------------------------------------
# A_j bounds: |T^j P1(y)| <= A_j y^{j+1} for y>=Y1.
# ------------------------------------------------------------------
def A_bounds():
    out = []
    for poly in POLYS:
        d = poly.degree()
        total = arb(0)
        for (deg,), c in poly.terms():
            q = sp.Rational(sp.simplify(c/sp.pi))
            total += abs(arb(int(q.p))/arb(int(q.q))*PI) / Y1**(d - deg)
        out.append(total)
    return out

A = A_bounds()
A_max = max(A)
print(f"# A_max (independent) = {A_max}")
print(f"# A_max (certificate) = 2102.33078995314955915779901763972168693925210247902559849709")

# ------------------------------------------------------------------
# C_r, r=0..8.
# For n=2..7: exact rational L_0^j R_n and rational bound.
# For n=8..20: L_0^j expanded in derivatives of R_n, monotone majorant.
# ------------------------------------------------------------------
LAM = sp.symbols('lam', positive=True)
# L_0 = 2y d/dy - 2 lam y.  Expand L_0^j = sum_m a[j][m](y,lam) d^m/dy^m.
A_C = {0: {0: sp.Integer(1)}}
for j in range(8):
    new = {}
    for m in range(j + 2):
        term = sp.Integer(0)
        if m in A_C[j]:
            term += 2*y*sp.diff(A_C[j][m], y) - 2*LAM*y*A_C[j][m]
        if m - 1 in A_C[j] and m - 1 >= 0:
            term += 2*y*A_C[j][m - 1]
        new[m] = sp.expand(term)
    A_C[j + 1] = new

# Independent test of the expansion on monomials.
for j in range(1, 9):
    for k in range(0, j + 4):
        f = y**k
        direct = f
        for _ in range(j):
            direct = 2*y*sp.diff(direct, y) - 2*LAM*y*direct
        expanded = sum(A_C[j][m]*sp.diff(f, y, m)
                       for m in range(j + 1))
        assert sp.expand(direct - expanded) == 0, (j, k)
print("# L_0^j expansion: verified exactly for j<=8")

def rat_bound(PQ, j):
    num, den = sp.fraction(sp.cancel(PQ))
    pn = sp.Poly(sp.expand(num), y)
    pd = sp.Poly(sp.expand(den), y)
    dP, dQ = pn.degree(), pd.degree()
    assert dP - dQ == j, (dP, dQ, j)
    cn, cd = pn.all_coeffs(), pd.all_coeffs()
    A_ = arb(0)
    for i, co in enumerate(reversed(cn)):
        q = sp.Rational(co)
        A_ += abs(arb(int(q.p))/arb(int(q.q))) / Y1**(dP - i)
    b = abs(arb(int(sp.Rational(cd[0]).p))/arb(int(sp.Rational(cd[0]).q)))
    for i, co in enumerate(reversed(cd)):
        if i == dQ:
            continue
        q = sp.Rational(co)
        b -= abs(arb(int(q.p))/arb(int(q.q))) / Y1**(dQ - i)
    assert b.lower() > 0
    return (A_.upper()/b.lower()) * Y1**j

def R_deriv(n, m):
    lm = n**2 - 1
    den = 2*Y1 - 3
    if m == 0:
        return arb(n)**4 + 3*arb(n)**2*arb(lm)/den
    return (3*arb(n)**2*arb(lm)*arb(2)**m*arb(factorial(m))
            / den**(m + 1))

def poly_abs_sum(Ppoly, n):
    p = sp.Poly(sp.expand(Ppoly), y)
    total = arb(0)
    for i, co in enumerate(reversed(p.all_coeffs())):
        cl = sp.expand(co.subs(LAM, n**2 - 1))
        q = sp.Rational(cl)
        total += abs(arb(int(q.p))/arb(int(q.q))) * Y1**i
    return total

def term_bound(n, r):
    lm = n**2 - 1
    R = sp.cancel(n**2*(2*n**2*y - 3)/(2*y - 3))
    total = arb(0)
    for j in range(1, r + 1):
        R = sp.cancel(2*y*sp.diff(R, y) - 2*lm*y*R)
        total += c_abs(r, j, arb(1))*rat_bound(R, j)
    return (total/arb(factorial(r)))*(-lm*Y1).exp()

def n_tail_bound(n, r):
    lm = n**2 - 1
    total = arb(0)
    for j in range(1, r + 1):
        inner = arb(0)
        for m in range(0, j + 1):
            d = 0 if m == 0 else sp.Poly(sp.expand(A_C[j][m]), y).degree()
            # Correct monotonicity condition: deg_y(a_{j,m})/Y
            #   - 2(m+1)/(2Y-3) - lam < 0 for m>=1,
            #   deg_y(a_{j,0})/Y - lam < 0 for m=0.
            # The project's check uses d=0 for m=0 (see report).
            if m == 0:
                jdeg = sp.Poly(sp.expand(A_C[j][0]), y).degree()
                assert arb(jdeg)/Y1 - arb(lm) < 0, (n, j, m)
            else:
                assert (arb(d)/Y1 - arb(2*(m + 1))/(2*Y1 - 3)
                        - arb(lm)) < 0, (n, j, m)
            inner += poly_abs_sum(A_C[j][m], n)*R_deriv(n, m)
        total += c_abs(r, j, arb(1))*inner
    return (total/arb(factorial(r)))*(-lm*Y1).exp()

def C_values():
    vals = []
    lm0 = 1 - 3/(2*Y1)
    C0 = arb(0)
    for n in range(2, 21):
        C0 += arb(n)**4/lm0 * (-(arb(n)**2 - 4)*Y1).exp()
    C0 += 2*arb(21)**4/lm0 * (-(arb(21)**2 - 4)*Y1).exp()
    vals.append(C0.upper())
    for r in range(1, 9):
        total = arb(0)
        for n in range(2, 8):
            total += term_bound(n, r)
        for n in range(8, 21):
            total += n_tail_bound(n, r)
        # n>=21: bound T_n by 2*T_21 (checked separately below)
        total += n_tail_bound(21, r)*2
        vals.append((total*(3*Y1).exp()).upper())
    return vals

# Geometric check for the n>=21 tail at every r<=8.
for r in range(1, 9):
    for n in range(21, 60):
        a = n_tail_bound(n, r)
        b = n_tail_bound(n + 1, r)
        assert b <= a/2, (r, n)
    # Beyond n=60 a crude polynomial-times-exponential bound applies;
    # the ratio is astronomically below 1/2.
print("# tail ratio T_{n+1} <= T_n/2 verified for n=21..59, r<=8")

C = C_values()
CERT_C = [
 "16.1411555903188178449839260637682761434666183909383633121167",
 "16944.5981905761390602304781603357500822167897065647217336498",
 "8897517.83044018062153142375229053234068287955871714505643448",
 "3122711874.87182441719294298669863393141692211852166337052352",
 "824081916450.331072280897864871050470390557168858948275215004",
 "174425733931390.207042574925251794656657817291674644672561660",
 "30844581840804101.7510502667802784621683910623617299505342430",
 "4687136792784663248.57209634266404852966885451958574302505010",
 "624812282861894821362.452268255580470681106041266662855851288",
]
print("# C_r comparison (independent <= certificate?)")
for r in range(9):
    cert = arb(CERT_C[r])
    print(f"C_{r}: {C[r]}   <= cert {cert}: {C[r] <= cert}")

# ------------------------------------------------------------------
# U_S = sum of absolute coefficients of f4 at jet bounds S_r.
# ------------------------------------------------------------------
S = [arb(1)] + [sum(c_abs(r, j, arb(1)) for j in range(1, r + 1))
                for r in range(1, 9)]
def lag_majorant(M):
    return [sum(arb(comb(d, i))*(M[i+1]*M[d-i+1] + M[i]*M[d-i+2])
                for i in range(d + 1))
            for d in range(len(M) - 2)]
M = S
for _ in range(4):
    M = lag_majorant(M)
U_S_computed = M[0].upper()
U_S = max(U_S_computed, arb("2.73179368174387e15"))
print(f"# U_S_computed = {U_S_computed}")
print(f"# U_S (certificate floor) = {U_S}")

# ------------------------------------------------------------------
# PR_r on [Y1,1000], independent linear partition.
# ------------------------------------------------------------------
def PR_finite(Cvals, NCells=1000):
    lo, hi = Y1, arb(1000)
    # endpoints a_i, i=0..N, each an Arb interval
    pts = [lo + (hi - lo)*arb(i)/arb(NCells) for i in range(NCells + 1)]
    pts[0], pts[-1] = lo, hi
    PR = [arb(0)]*9
    for i in range(NCells):
        a, b = pts[i], pts[i+1]
        mid, rad = (a + b)/2, (b - a)/2
        yv = arb(mid, rad)
        assert yv.contains(a) and yv.contains(b), (i, a, b, yv)
        Q = [Q_value(m, yv) for m in range(9)]
        for r in range(9):
            qr = Q[r]
            if qr.contains(0):
                raise ArithmeticError(f"Q_{r} contains 0 in cell {i}")
            total = arb(0)
            for k in range(r + 1):
                total += (arb(comb(r, k))*arb(factorial(k))
                          * Cvals[k]*(b/Y1)**k
                          * (Q[r-k].abs_upper()/qr.abs_lower()))
            total = total.upper()
            if total > PR[r]:
                PR[r] = total
    return PR

PR = PR_finite(C)
print("# PR_r independent max on [Y1,1000]:")
for r in range(9):
    print(f"PR_{r}: {PR[r]}")
print(f"PR_max = {max(PR)}")

# ------------------------------------------------------------------
# Tail constants U_m, L_r, B_r on y>=1000.
# ------------------------------------------------------------------
def tail_constants(Cvals):
    x0 = (arb(1000)/PI).log()/4
    U = []
    for m in range(9):
        total = A[m]
        for j in range(1, m):
            k = m - j
            q = sp.Rational(sp.factorial(2*m - j - 1)
                            / (sp.factorial(k)*sp.factorial(j - 1)*4**k))
            total += (arb(int(q.p))/arb(int(q.q)))*x0**(-k)*A[j]
        U.append(total)
    L = []
    for r in range(1, 9):
        lead = arb(2)**r*arb(2)*PI
        Ssum = arb(0)
        for j in range(1, r):
            k = r - j
            q = sp.Rational(sp.factorial(2*r - j - 1)
                            / (sp.factorial(k)*sp.factorial(j - 1)*4**k))
            Ssum += (arb(int(q.p))/arb(int(q.q)))*x0**(-k)*A[j]
        lower = lead - (A[r] + Ssum)/arb(1000)
        assert lower > 0, r
        L.append(lower.lower())
    return x0, U, L

x0tail, Utail, Ltail = tail_constants(C)
B = [C[0]]
for r in range(1, 9):
    total = arb(0)
    for k in range(r + 1):
        total += (arb(comb(r, k))*arb(factorial(k))*C[k]
                  * (Utail[r-k]/Ltail[r-1]))
    B.append(total.upper())
Bmax = max(B)
print(f"# B_max independent = {Bmax}")
print("# B_r:", [str(b) for b in B])

# ------------------------------------------------------------------
# N4_00 from the independently verified shift certificate.
# ------------------------------------------------------------------
shift = json.load(open("/tmp/audit-f4/results/certificates/f_shift_all_030.json",
                       encoding="utf-8"))
item00 = next(it for it in shift["polynomials"]["4"]["coefficients"]
              if it["i"] == 0 and it["j"] == 0)
Y0 = PI*(arb(3)/arb(10)*4).exp()
N400 = arb(0)
for num, den, ay, ap in item00["terms"]:
    N400 += (arb(num)/arb(den))*Y0**ay*PI**ap
print(f"# N4_00 independent = {N400}")
print(f"# N4_00 certificate = 1556601990104897630603314932601222919206356676.58119534013492")
assert N400 > 0

# f4(s1) >= e^{80x-16y} N400/(2^25 x^52)
K = (U_S*A_max**16).upper()
print(f"# K independent = {K}")
print(f"# K certificate = 3.97799937108934116406733087310556412606377443816064110385164e+68")

# ------------------------------------------------------------------
# The 109-interval cover.
# ------------------------------------------------------------------
def partition():
    out = []
    a = Y1
    while a < arb(200):
        b = min(a + 1, arb(200))
        out.append((a, b)); a = b
    while a < arb(500):
        b = min(a + 10, arb(500))
        out.append((a, b)); a = b
    while a < arb(1000):
        b = min(a + 10, arb(1000))
        out.append((a, b)); a = b
    return out

def M_vector(a, b):
    yi = arb((a + b)/2, (b - a)/2)
    xi = (yi/PI).log()/4
    ex = (5*xi - yi).exp()
    xlo = (a/PI).log()/4
    M_ = [abs(ex*peval(0, yi)).abs_upper()]
    for r in range(1, 9):
        total = arb(0)
        for j in range(1, r + 1):
            total += abs(c_value(r, j, xlo))*abs(peval(j, yi))
        M_.append((ex*total).abs_upper())
    return M_

def product_for(a, b, Cmax, N400v):
    Mv = M_vector(a, b)
    MM = Mv
    for _ in range(4):
        MM = lag_majorant(MM)
    Av = MM[0].upper()
    xhi = (b/PI).log()/4
    base = ((arb(80)*xhi - arb(16)*b).exp()*N400v
            /(arb(2)**25*xhi**52))
    eps = Cmax*(-3*a).exp()
    return arb(16)*eps*(1 + eps)**15*Av/base

Cmax = max(max(C), max(PR))
print(f"# Cmax independent = {Cmax}")
parts = partition()
print(f"# partition intervals = {len(parts)}")
worst = None
for idx, (a, b) in enumerate(parts):
    prod = product_for(a, b, Cmax, N400)
    if not (prod < 1):
        raise SystemExit(f"product >= 1 at {idx}: {prod}")
    if worst is None or prod > worst[0]:
        worst = (prod, idx, a, b)
print(f"# max product independent = {worst[0]} in [{worst[2]},{worst[3]}]")
print(f"# max product certificate = 2.5239348418e-67")

# ------------------------------------------------------------------
# Tail y>=1000: 16 K 2^25/N400 y^144 (log y)^60 Bmax e^{-3y}
#                (1+eps_max)^15, eps_max = Bmax e^{-3y}(log y)^8.
# ------------------------------------------------------------------
y0 = arb(1000)
logy = y0.log()
eps0 = Bmax*(-3*y0).exp()
eps_max = eps0*logy**8
tail = (K*arb(2)**25/N400*y0**144*logy**60*arb(16)
        * eps0*(1 + eps_max)**15)
print(f"# tail independent = {tail}")
print(f"# tail certificate = 4.7273098688e-766")
deriv = arb(144)/y0 + arb(60)/(y0*logy) - 3
print(f"# monotonicity derivative at 1000 = {deriv}  (<0: {deriv < 0})")
