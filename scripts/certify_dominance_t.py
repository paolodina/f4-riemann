#!/usr/bin/env python3
"""Certificato della dominanza |f4(s)-f4(s1)| < f4(s1) per t>=1.

Per y in [Y1,1000] (Y1=pi e^4), con x=log(y/pi)/4:
- M_r = upper bound di |s1^(r)| sull'intervallo;
- A = somma dei monomiali assoluti di f4, calcolata con la ricorrenza
  maggiorante di L (non valutando f4 sulla box);
- base = lower bound di f4(s1) da N>=1492 e dalla forma esplicita;
- eps <= C e^{-3y}, C=1.6206331708e6 (certify_dominance_constants.py);
- prodotto 16 eps (1+eps)^15 A/base < 1.

Per y>=1000 si usa il bound crude con K=1.313e68 e la monotonia di
y^144 (log y)^52 e^{-3y}.
"""

import sys
from math import comb

import sympy as sp
from flint import arb, ctx

ctx.dps = 200

PI = arb.pi()
Y1 = PI * arb(4).exp()
C = arb("1.6206331708e6")
K = arb("1.313e68")
C00 = arb("1492")

y = sp.symbols("y", positive=True)
spi = sp.pi


def T(P, n2):
    return sp.expand(
        2 * y * sp.diff(P, y) + (sp.Rational(5, 2) - 2 * n2 * y) * P
    )


P = spi * (2 * y - 3)
POLYS = []
for _ in range(9):
    POLYS.append(sp.Poly(sp.expand(P), y))
    P = T(P, 1)


def poly_coeffs(poly):
    out = []
    for c in poly.all_coeffs():
        q = sp.Rational(sp.simplify(c / spi))
        out.append(arb(int(q.p)) / arb(int(q.q)) * PI)
    return out


COEFFS = [poly_coeffs(p) for p in POLYS]


def laguerre_majorant(M):
    m = len(M) - 2
    out = []
    for d in range(m):
        tot = arb(0)
        for i in range(d + 1):
            tot += arb(comb(d, i)) * (
                M[i + 1] * M[d - i + 1] + M[i] * M[d - i + 2]
            )
        out.append(tot)
    return out


def interval_product(lo, hi):
    ylo, yhi = arb(lo), arb(hi)
    yi = arb(ylo, (yhi - ylo) / 2)
    xi = (yi / PI).log() / 4
    ex = (5 * xi - yi).exp()

    M = []
    for r in range(9):
        p = arb(0)
        for c in COEFFS[r]:
            p = p * yi + c
        M.append(abs(xi ** (-r) * p * ex).upper())

    MM = M[:]
    for _ in range(4):
        MM = laguerre_majorant(MM)
    A = MM[0].upper()

    xhi = (yhi / PI).log() / 4
    base = (
        (arb(80) * xhi - arb(16) * yhi).exp()
        * C00
        / (arb(2) ** 25 * xhi**52)
    )
    eps = C * (-3 * ylo).exp()
    binom = arb(16) * eps * (1 + eps) ** 15
    return binom * A / base


def partition():
    out = []
    a = Y1
    while a < arb(200):
        b = min(a + 1, arb(200))
        out.append((a, b))
        a = b
    while a < arb(500):
        b = min(a + 10, arb(500))
        out.append((a, b))
        a = b
    while a < arb(1000):
        b = min(a + 10, arb(1000))
        out.append((a, b))
        a = b
    return out


def main():
    worst = arb(0)
    pieces = partition()
    for a, b in pieces:
        p = interval_product(a, b)
        if not (p < 1):
            raise SystemExit(f"prodotto >= 1 in [{a}, {b}]: {p}")
        if p > worst:
            worst = p
    print(f"intervalli: {len(pieces)}")
    print(f"massimo prodotto su [Y1,1000]: {worst}")

    # coda y>=1000: bound crude, monotonia del log-derivata
    y0 = arb(1000)
    logy = y0.log()
    deriv = arb(144) / y0 + arb(52) / (y0 * logy) - 3
    if not (deriv < 0):
        raise SystemExit("il prodotto non e' decrescente da y=1000")
    tail = (
        K
        * arb(2) ** 25
        / C00
        * y0**144
        * logy**52
        * arb(16)
        * C
        * (-3 * y0).exp()
    )
    print(f"coda y>=1000 (bound a 1000): {tail}")
    if not (tail < 1):
        raise SystemExit("coda non dominata")
    print("ESITO: |f4(s)-f4(s1)| < f4(s1) per t>=1")


if __name__ == "__main__":
    main()
