#!/usr/bin/env python3
"""Stima del bound uniforme di E_0 = max_r |delta_0^(r)|/r! su [0.2,1].

Scrive delta_0 = rho/s1 = sum_{n>=2} R_n(y) e^{-(n^2-1)y}, con
R_n(y)=n^2(2n^2y-3)/(2y-3). Usa l'operatore esatto

    D_t^r = sum_{j=1}^r c_{r,j}(x) L^j,
    c_{r+1,j} = (L c_{r,j} + c_{r,j-1})/x,  L = (1/2) d/dx,

e maggiora ogni T_n^j R_n = P/Q con la somma dei coefficienti a Y.
Per y>=Y vale |P/Q| <= B (y/Y)^d, con d=deg P-deg Q=j; poiche'
j/(n^2-1) <= 8/3 < Y, il massimo di y^d e^{-(n^2-1)y} e' a Y. Il bound e'
quindi uniforme per y>=Y.

È una stima numerica (SymPy esatto + mpmath), non un certificato Arb.
"""

import sys

import mpmath as mp
import sympy as sp

mp.mp.dps = 80

y, x = sp.symbols("y x", positive=True)
X = mp.sqrt(mp.mpf("0.2"))
Y = mp.pi * mp.e ** (4 * X)

# coefficienti dell'operatore D_t^r
c = {1: {1: 1 / x}}
for r in range(1, 8):
    new = {}
    for j in range(1, r + 2):
        term = sp.Rational(0)
        if j in c[r]:
            term += sp.Rational(1, 2) * sp.diff(c[r][j], x)
        if j - 1 in c[r] and j - 1 >= 1:
            term += c[r][j - 1]
        new[j] = sp.cancel(term / x)
    c[r + 1] = new


def rational_bound(poly):
    """B tale che |P/Q| <= B (y/Y)^d per y>=Y, d=degP-degQ."""
    num, den = sp.fraction(poly)
    pn = sp.Poly(sp.expand(num), y)
    pd = sp.Poly(sp.expand(den), y)
    cn = [abs(float(co)) for co in pn.all_coeffs()]
    cd = [abs(float(co)) for co in pd.all_coeffs()]
    bn = sum(co * float(Y) ** (len(cn) - 1 - i) for i, co in enumerate(cn))
    bd = cd[0] * float(Y) ** (len(cd) - 1) - sum(
        co * float(Y) ** (len(cd) - 1 - i)
        for i, co in enumerate(cd[1:], 1)
    )
    if bd <= 0:
        raise ArithmeticError("denominatore non dominante a Y")
    d = pn.degree() - pd.degree()
    return bn / bd, d


def term_bound(n, r):
    """Bound su |D_t^r R_n|/r! * e^{(n^2-1)y}, uniforme per y>=Y."""
    lam = n**2 - 1
    R = sp.cancel(n**2 * (2 * n**2 * y - 3) / (2 * y - 3))
    total = mp.mpf(0)
    for j in range(1, r + 1):
        R = sp.cancel(2 * y * sp.diff(R, y) - 2 * lam * y * R)
        B, d = rational_bound(R)
        if d / lam >= float(Y):
            raise ArithmeticError(
                f"monotonia non valida: n={n}, j={j}, d={d}"
            )
        cj = abs(float(c[r][j].subs(x, X)))
        total += cj * B / mp.factorial(r)
    return total * mp.e ** (-lam * Y)


def check_operator():
    """Confronta D_t^8 f_2 via c_{r,j} con la serie diretta in t."""
    from tail_propagation import analyse

    r = 8
    R = sp.cancel(4 * (8 * y - 3) / (2 * y - 3))
    terms = {}
    for j in range(1, r + 1):
        R = sp.cancel(2 * y * sp.diff(R, y) - 6 * y * R)
        terms[j] = R
    value = sum(
        c[r][j].subs(x, X) * terms[j].subs(y, Y) for j in range(1, r + 1)
    )
    value = abs(complex(sp.N(value, 80))) / mp.factorial(r)
    value *= mp.e ** (-3 * Y)

    rows = analyse("0.2")
    series_coeff = rows[0][3][r]
    series_value = abs(complex(series_coeff))
    rel = abs(value - series_value) / max(series_value, 1e-300)
    print()
    print("controllo operatore vs serie diretta (r=8, t=0.2):")
    print(f"  D_t^8 f_2/8!      = {mp.nstr(value, 12)}")
    print(f"  coefficiente serie = {mp.nstr(series_value, 12)}")
    print(f"  differenza relativa = {mp.nstr(rel, 6)}")


def main():
    print(f"X={mp.nstr(X, 12)}  Y={mp.nstr(Y, 12)}")
    print("r  bound uniforme di |delta_0^(r)|/r! su [0.2,1]")
    worst = mp.mpf(0)
    for r in range(1, 9):
        # termine n=2
        u2 = term_bound(2, r)
        # termini n>=3: n=3..7 bastano, poi decrescono
        u3 = sum(term_bound(n, r) for n in range(3, 8))
        total = u2 + u3
        worst = max(worst, total)
        print(f"{r}  n=2: {mp.nstr(u2, 8):>12}   n>=3: {mp.nstr(u3, 8):>12}   tot: {mp.nstr(total, 8):>12}")
    print(f"E_0 <= {mp.nstr(worst, 10)}")
    print(f"E_4 <= 95 * E_0 = {mp.nstr(95 * worst, 10)}")
    check_operator()


if __name__ == "__main__":
    main()
