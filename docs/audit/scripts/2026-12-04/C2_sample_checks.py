#!/usr/bin/env python3
"""Audit phase C: independent sample checks of the compact and vector cells.

For selected cells we evaluate f4(s(t)) directly from the theta series
and compare with the certified compact lower; for the vector region we
also evaluate f4(s1) and delta_4 = f4(s)/f4(s1)-1 and compare with E4.
"""
import json
from fractions import Fraction
from math import comb, factorial

from flint import arb, ctx

ctx.dps = 400
PI = arb.pi()

def c_value(r, j, xv):
    k = r - j
    q = Fraction(factorial(2*r - j - 1),
                 factorial(k)*factorial(j - 1)*4**k)
    return arb((-1)**k*q.numerator)/arb(q.denominator)*xv**(-(2*r - j))

def T_apply(coeffs, n):
    out = [arb(0)]*(len(coeffs) + 1)
    for k, c in enumerate(coeffs):
        out[k] += (arb(5)/2 + arb(2*k))*c
        out[k + 1] -= arb(2*n*n)*c
    return out

def poly_eval(c, yv):
    p = arb(0)
    for x in reversed(c):
        p = p*yv + x
    return p

def jet(tv, N, nmin=1, nmax=None):
    xv = arb(tv).sqrt()
    yv = PI*(4*xv).exp()
    if nmax is None:
        nmax = N
    vals = []
    for r in range(9):
        total = arb(0)
        for n in range(nmin, nmax + 1):
            yn = n*n*yv
            P = [-3*PI*n**2, 2*PI*n**4]
            Tj = [list(P)]
            for _ in range(r):
                Tj.append(T_apply(Tj[-1], n))
            if r == 0:
                inner = poly_eval(Tj[0], yv)
            else:
                inner = sum(c_value(r, j, xv)*poly_eval(Tj[j], yv)
                            for j in range(1, r + 1))
            total += (5*xv - yn).exp()*inner
        vals.append(total)
    return vals

def lag_val(gd):
    out = []
    for d in range(len(gd) - 2):
        out.append(sum(arb(comb(d, i))*(gd[i+1]*gd[d-i+1]
                                       - gd[i]*gd[d-i+2])
                    for i in range(d + 1)))
    return out

def f4_of(gd):
    for _ in range(4):
        gd = lag_val(gd)
    return gd[0]

# ---------------------------------------------------------------
# Compact cells.
# ---------------------------------------------------------------
comp = json.load(open(
    "/tmp/audit-f4/results/certificates/f4_compact_001_02.json",
    encoding="utf-8"))
ccells = sorted(comp["cells"], key=lambda c: Fraction(c["a"]))
samples = [ccells[0], ccells[len(ccells)//2], ccells[-1],
           min(ccells, key=lambda c: arb(c["lower"]) - arb(c["rad"]))]
print("# compact sample direct evaluations")
for cell in samples:
    t0 = arb(cell["t0"])
    gd = jet(t0, 40)
    val = f4_of(gd)
    bound = arb(cell["lower"]) - arb(cell["rad"])
    print(f"  cell [{cell['a']},{cell['b']}] t0={cell['t0']}")
    print(f"    direct f4 = {val}")
    print(f"    certified lower - rad = {bound}")
    print(f"    direct >= bound: {val >= bound}  direct > 0: {val > 0}")
    assert val > 0 and val >= bound

# ---------------------------------------------------------------
# Vector cells: direct delta_4 at the cell centre.
# ---------------------------------------------------------------
vec = json.load(open(
    "/tmp/audit-f4/results/certificates/f4_vector_02_1.json",
    encoding="utf-8"))
vcells = sorted(vec["cells"], key=lambda c: Fraction(c["a"]))
def find_cell(tv):
    for c in vcells:
        if Fraction(c["a"]) <= tv < Fraction(c["b"]) or \
           (tv == Fraction("1") and Fraction(c["b"]) == 1):
            return c
    raise KeyError(tv)

print("# vector sample direct delta_4 evaluations")
for ts in ["0.2005", "0.4", "0.6005", "0.8", "0.9995"]:
    tv = Fraction(ts)
    cell = find_cell(tv)
    gd = jet(arb(ts), 40)
    G = jet(arb(ts), 40, nmin=1, nmax=1)
    v = f4_of(gd)
    V = f4_of(G)
    delta = (v/V - 1).abs_upper()
    e4 = arb(cell["e4_upper"]) + arb(cell["e4_rad"])
    print(f"  t={ts} cell [{cell['a']},{cell['b']}]")
    print(f"    f4(s)  = {v}")
    print(f"    f4(s1) = {V}")
    print(f"    |delta_4| direct = {delta}")
    print(f"    E4 upper + rad   = {e4}")
    print(f"    delta <= E4: {delta <= e4}  f4(s) > 0: {v > 0}")
    assert v > 0 and V > 0 and delta <= e4
print("# all sample checks passed")
