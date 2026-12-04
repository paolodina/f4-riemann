#!/usr/bin/env python3
"""Costanti certificate per la dominanza t>=1.

- b_r > 0: lower bound di |P_r(y)| per y>=Y1=pi e^4;
- A_r: upper bound dei coefficienti di P_r;
- C_r: eps_r <= C_r e^{-3y};
- K: bound crude della somma dei coefficienti assoluti di f4 nei jet,
  moltiplicata per max A_r^16.
Tutto in Arb, con arrotondamenti diretti.
"""

import sys
from math import comb

import sympy as sp
from flint import arb, ctx

ctx.dps = 200
PI = arb.pi()
Y1 = PI * arb(4).exp()
y, q = sp.symbols("y q", positive=True)
pi = sp.pi


def T(P, n2):
    return sp.expand(2 * y * sp.diff(P, y) + (sp.Rational(5, 2) - 2 * n2 * y) * P)


def coeffs_arb(P):
    p = sp.Poly(sp.expand(P), y)
    out = []
    for c in p.all_coeffs():
        r = sp.Rational(sp.simplify(c / pi))
        out.append((arb(int(r.p)) / arb(int(r.q))) * PI)
    return out


def bounds(P):
    cs = coeffs_arb(P)
    d = len(cs) - 1
    # b = |c0| - sum_{i>=1} |ci| / Y1^i  (lower bound)
    b = abs(cs[0])
    for i, c in enumerate(cs[1:], 1):
        b -= abs(c) / Y1**i
    # A = sum |ci| / Y1^i (upper bound of |P(y)|/y^d)
    A = sum(abs(c) / Y1**i for i, c in enumerate(cs))
    return b.lower(), A.upper()


P1 = pi * (2 * y - 3)
Pq = pi * q * (2 * q * y - 3)
Bvals = []
Cvals = []
for r in range(9):
    b, A = bounds(P1)
    bq, A4 = bounds(Pq.subs(q, 4))
    # S'_r = sum_{n>=2} (n^2/4)^(r+2) e^{-(n^2-4)Y1}; n=2 -> 1
    S = arb(1)
    for n in range(3, 12):
        S += (arb(n) ** 2 / 4) ** (r + 2) * (-(arb(n) ** 2 - 4) * Y1).exp()
    S = S.upper()
    C = A4 / b * S
    Bvals.append(b)
    Cvals.append(C)
    print(f"r={r}  b_r>={b}  A4={A4}  C_r<={C}")
    P1 = T(P1, 1)
    Pq = T(Pq, q)


def laguerre_val(gd):
    m = len(gd) - 2
    h = [arb(0)] * m
    for d in range(m):
        tot = arb(0)
        for i in range(d + 1):
            tot += comb(d, i) * (gd[i + 1] * gd[d - i + 1] - gd[i] * gd[d - i + 2])
        h[d] = tot
    return h


box = [arb(-1, 1) for _ in range(9)]
f = box
for _ in range(4):
    f = laguerre_val(f)
U = f[0].abs_upper()
Amax = max(Cvals)  # placeholder; use A_r upper from bounds
# recompute max A_r
P1 = pi * (2 * y - 3)
Ars = []
for r in range(9):
    _, A = bounds(P1)
    Ars.append(A)
    P1 = T(P1, 1)
K = U * max(Ars) ** 16
print(f"somma coefficienti assoluti (box [-1,1]^9): {U}")
print(f"max A_r: {max(Ars)}")
print(f"K <= {K}")
