#!/usr/bin/env python3
"""Calcolo simbolico di f4 per il termine n=1 della serie theta.

Rappresenta g = exp(A*x - B*y) * P(x,y), con y = pi*exp(4x), e applica
L[g] = (g')^2 - g g'' quattro volte, fattorizzando l'esponenziale.

Risultato: f4(s1) = exp(80x - 16y) * P4(x,y), con P4 = N/(2^25 x^52)
e N polinomio in y. Il segno di f4(s1) e' il segno di N.

Il documento di riferimento e' docs/ASYMPTOTIC.md.
"""

import math

import sympy as sp

x, y = sp.symbols("x y", positive=True)
PI = sp.pi


def Dx(P):
    """Derivata totale rispetto a x lungo y = pi exp(4x)."""
    return sp.diff(P, x) + 4 * y * sp.diff(P, y)


def build_p4():
    A, B = 5, 1
    P = PI * (2 * y - 3)
    for _ in range(4):
        Q = sp.expand((A - 4 * B * y) * P + Dx(P))
        P = sp.expand(
            (Q**2 - P * ((A - 4 * B * y) * Q + Dx(Q) - Q / x)) / (4 * x**2)
        )
        A, B = 2 * A, 2 * B
    return P


def main():
    P4 = build_p4()
    num, den = sp.together(P4).as_numer_denom()
    poly = sp.Poly(sp.expand(num), y)
    coeffs = poly.all_coeffs()
    lead = coeffs[0]
    deg = poly.degree()

    print("f4(s1) = exp(80x - 16y) * P4(x,y)")
    print("denominatore:", den)
    print("grado del numeratore in y:", deg)
    print("numero di termini:", len(sp.Add.make_args(sp.expand(num))))
    print("coefficiente leader:", sp.factor(lead))
    print()
    print("x\tt=x^2\ty\tP4\tlower/lead")
    for xv in [
        math.sqrt(0.2), 0.47, 0.48, 0.50, 0.55, 0.60, 0.70, 1.0, 2.0,
    ]:
        yv = math.pi * math.exp(4 * xv)
        lower = 0.0
        for j, c in enumerate(coeffs[1:], start=1):
            d = deg - j
            lower += abs(float(sp.N(c.subs(x, xv), 40))) * yv**d
        lead_val = float(sp.N(lead.subs(x, xv), 40)) * yv**deg
        num_val = float(sp.N(num.subs({x: xv, y: yv}), 40))
        den_val = float(sp.N(den.subs(x, xv), 40))
        print(f"{xv:.6f}\t{xv*xv:.6f}\t{yv:.4e}\t{num_val/den_val:.4e}\t{lower/lead_val:.4e}")


if __name__ == "__main__":
    main()
