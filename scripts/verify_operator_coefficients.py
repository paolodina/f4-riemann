#!/usr/bin/env python3
"""Verifica simbolica esatta dei coefficienti c_{r,j} di D_t^r.

D_t = (1/x) L, L = 2y d/dy = (1/2) d/dx. Si verifica che la ricorrenza

    c_{r+1,j} = (L c_{r,j} + c_{r,j-1}) / x,   c_{1,1} = 1/x,

produca la forma chiusa

    c_{r,j} = (-1)^(r-j) (2r-j-1)! / ((r-j)! (j-1)!)
              * 4^{-(r-j)} x^{-(2r-j)}

per r=1..8, j=1..r. Il controllo è exact in SymPy.
"""

import sympy as sp

x = sp.symbols("x", positive=True)
R_MAX = 8

# ricorrenza
c = {1: {1: 1 / x}}
for r in range(1, R_MAX):
    new = {}
    for j in range(1, r + 2):
        term = sp.Rational(0)
        if j in c[r]:
            term += sp.Rational(1, 2) * sp.diff(c[r][j], x)
        if j - 1 in c[r] and j - 1 >= 1:
            term += c[r][j - 1]
        new[j] = sp.cancel(term / x)
    c[r + 1] = new


def closed_form(r, j):
    k = r - j
    coeff = sp.factorial(2 * r - j - 1) / (
        sp.factorial(k) * sp.factorial(j - 1) * 4**k
    )
    return sp.Integer(-1) ** k * coeff * x ** (-(2 * r - j))


ok = True
for r in range(1, R_MAX + 1):
    for j in range(1, r + 1):
        diff = sp.cancel(c[r][j] - closed_form(r, j))
        if diff != 0:
            ok = False
            print(f"FALLITO r={r} j={j}: {diff}")
if not ok:
    raise SystemExit(1)
print(f"forma chiusa verificata per r=1..{R_MAX}, j=1..r")

# controllo della ricorrenza a partire dalla forma chiusa
for r in range(1, R_MAX):
    for j in range(1, r + 2):
        rhs = sp.Rational(0)
        if j <= r:
            rhs += sp.Rational(1, 2) * sp.diff(closed_form(r, j), x)
        if j - 1 >= 1:
            rhs += closed_form(r, j - 1)
        rhs = sp.cancel(rhs / x)
        if sp.cancel(rhs - closed_form(r + 1, j)) != 0:
            raise SystemExit(f"ricorrenza fallita r={r} j={j}")
print("ricorrenza verificata a partire dalla forma chiusa")
