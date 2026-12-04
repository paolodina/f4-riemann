#!/usr/bin/env python3
"""Audit phase B, part 3: direct evaluation of f4(s(t)) at sample points,
compared with the independent Taylor polynomial and the global remainder."""
import json
from math import comb

from flint import arb, ctx

ctx.dps = 800
PI = arb.pi()
T = arb("0.01")
K = 160
R_IN = arb("0.04")
RHO_IN = arb("0.20")
RHO_OUT = arb("0.30")
R_OUT = arb("0.09")

raw_s = json.load(open("/tmp/audit-work/coeff_s.json", encoding="utf-8"))
raw_f = json.load(open("/tmp/audit-work/coeff_f.json", encoding="utf-8"))
coeff_s = [arb((arb(lo) + arb(hi))/2, (arb(hi) - arb(lo))/2)
           for lo, hi in raw_s]
f_coeff = [arb((arb(lo) + arb(hi))/2, (arb(hi) - arb(lo))/2)
           for lo, hi in raw_f]
cert = json.load(open(
    "/tmp/audit-f4/results/certificates/f4_near_zero_cover.json",
    encoding="utf-8"))
M4 = arb(cert["M4"])
remainder = (M4*(T/R_IN)**(K + 1)/(1 - T/R_IN)).upper()
print("# M4 cert =", M4)
print("# remainder =", remainder)

def c_value(r, j, xv):
    from fractions import Fraction
    from math import factorial
    k = r - j
    q = Fraction(factorial(2*r - j - 1),
                 factorial(k)*factorial(j - 1)*4**k)
    return arb((-1)**k * q.numerator)/arb(q.denominator) * xv**(-(2*r - j))

def T_apply(coeffs, n, yv):
    """T_n on a polynomial in y given by ascending Arb coefficients."""
    out = [arb(0)]*(len(coeffs) + 1)
    lam = n*n
    for k, c in enumerate(coeffs):
        out[k] += (arb(5)/2 + arb(2*k))*c
        out[k + 1] -= arb(2*lam)*c
    return out

def poly_eval(coeffs, yv):
    p = arb(0)
    for c in reversed(coeffs):
        p = p*yv + c
    return p

def s_derivatives(tv, N=80):
    xv = arb(tv).sqrt()
    yv = PI*(4*xv).exp()
    vals = []
    for r in range(9):
        total = arb(0)
        for n in range(1, N + 1):
            yn = n*n*yv
            # P_n(y) = pi n^2 (2 n^2 y - 3)
            P = [ -3*PI*n**2, 2*PI*n**4 ]
            Tj = [list(P)]
            for _ in range(r):
                Tj.append(T_apply(Tj[-1], n, yv))
            inner = arb(0)
            if r == 0:
                inner = poly_eval(Tj[0], yv)
            else:
                # c_{r,0}=0; only j=1..r contribute.
                for j in range(1, r + 1):
                    inner += c_value(r, j, xv)*poly_eval(Tj[j], yv)
            total += (5*xv - yn).exp()*inner
        vals.append(total)
    return vals, xv, yv

def lag_val(gd):
    out = []
    for d in range(len(gd) - 2):
        s = arb(0)
        for i in range(d + 1):
            s += arb(comb(d, i))*(gd[i+1]*gd[d-i+1] - gd[i]*gd[d-i+2])
        out.append(s)
    return out

def taylor(tv):
    p = arb(0)
    for c in reversed(f_coeff):
        p = p*tv + c
    return p

print("# sample direct evaluations")
for ts in ["0.0005", "0.0025", "0.005", "0.0075", "0.0099"]:
    tv = arb(ts)
    jet, xv, yv = s_derivatives(tv)
    vv = jet
    for _ in range(4):
        vv = lag_val(vv)
    direct = vv[0]
    poly = taylor(tv)
    diff = (direct - poly).abs_upper()
    ok = diff <= remainder
    print(f"\nt = {tv}")
    print(f"  f4 direct        = {direct}")
    print(f"  Taylor P_160     = {poly}")
    print(f"  |direct - P|     = {diff}")
    print(f"  remainder        = {remainder}")
    print(f"  within remainder = {ok}")
    print(f"  direct > 0       = {direct > 0}")
    assert ok and direct > 0
print("# all sample points consistent")
