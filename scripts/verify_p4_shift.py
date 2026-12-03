#!/usr/bin/env python3
"""Certificato computer-assisted per P4>0 su x>=sqrt(0.2).

Calcola N(x,y), il numeratore di P4, e lo espande in
    x = X + u,  y = Y + z,  X=sqrt(1/5), Y=pi*exp(4X).
Se tutti i coefficienti dell'espansione in u,z sono positivi, allora
N(x,y)>0 per x>=X, y>=Y. Poiche' y(x)=pi*exp(4x)>=Y per x>=X, segue
P4(x,y(x))>0 per ogni x>=X.

I coefficienti sono polinomi in X,Y,pi; vengono valutati in aritmetica
intervallare (Arb). Il documento di riferimento e' docs/ASYMPTOTIC.md.
"""

from flint import arb, ctx
import sympy as sp

ctx.dps = 220
PI = arb.pi()

x, y, u, z = sp.symbols("x y u z", positive=True)
X, Y = sp.symbols("X Y", positive=True)
pi = sp.pi


def Dx(P):
    return sp.diff(P, x) + 4 * y * sp.diff(P, y)


def build_numerator():
    A, B = 5, 1
    P = pi * (2 * y - 3)
    for _ in range(4):
        Q = sp.expand((A - 4 * B * y) * P + Dx(P))
        P = sp.expand(
            (Q**2 - P * ((A - 4 * B * y) * Q + Dx(Q) - Q / x)) / (4 * x**2)
        )
        A, B = 2 * A, 2 * B
    num, _ = sp.together(P).as_numer_denom()
    return sp.expand(num)


def main():
    num = build_numerator()
    shifted = sp.expand(num.subs({x: X + u, y: Y + z}))
    poly = sp.Poly(shifted, u, z)

    Xv = arb(1) / arb(5)
    Xv = Xv.sqrt()
    Yv = PI * (4 * Xv).exp()

    total = 0
    bad = 0
    min_lower = None
    min_arg = None

    for (a, b), c in poly.terms():
        pc = sp.Poly(sp.expand(c), X, Y, pi)
        value = arb(0)
        for (ax, ay, ap), coef in pc.terms():
            q = sp.Rational(coef)
            value += (
                (arb(int(q.p)) / arb(int(q.q)))
                * Xv**ax
                * Yv**ay
                * PI**ap
            )
        total += 1
        lo = value.lower()
        if lo > 0:
            if min_lower is None or lo < min_lower:
                min_lower = lo
                min_arg = (a, b)
        else:
            bad += 1
            print(f"NON POSITIVO: u^{a} z^{b}: {value}")

    print(f"coefficienti controllati: {total}")
    print(f"coefficienti non positivi: {bad}")
    if min_lower is not None:
        print(f"minimo lower bound: {min_lower}")
        print(f"al monomio u^{min_arg[0]} z^{min_arg[1]}")
    print("ESITO:", "CERTIFICATO" if bad == 0 else "NON CERTIFICATO")


if __name__ == "__main__":
    main()
