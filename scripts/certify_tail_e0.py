#!/usr/bin/env python3
"""Certificato Arb del bound uniforme di E_0 su [0.2,1].

Per ogni n,j costruisce T_n^j R_n = P_{n,j}/Q_{n,j} con coefficienti
razionali esatti (SymPy), poi verifica in Arb:

1. deg P - deg Q = j;
2. b_{n,j} = |q_d| - sum_{i<d} |q_i| / Y^{d-i} > 0;
3. il maggiorante B_{n,j} = (A/b) Y^j, con
   A = sum_i |p_i| / Y^{d_P-i}, soddisfa |P/Q| <= B (y/Y)^j per y>=Y.

L'implicazione del punto 3 è algebrica: |P(y)| <= A y^{d_P} e
|Q(y)| >= b y^{d_Q} per y>=Y, quindi |P/Q| <= (A/b) y^j. Non si campiona y.

Il bound finale usa l'operatore esatto D_t^r = sum_j c_{r,j} L^j con
c_{r,j} in forma chiusa. È un certificato numerico Arb, non una
formalizzazione dell'aritmetica intervallare.
"""

from flint import arb, ctx
import sympy as sp

ctx.dps = 250

y, x = sp.symbols("y x", positive=True)
X = (arb(1) / arb(5)).sqrt()
Y = arb.pi() * (4 * X).exp()
N_MAX = 7
R_MAX = 8


def to_arb(q):
    q = sp.Rational(q)
    return arb(int(q.p)) / arb(int(q.q))


def poly_data(poly):
    num, den = sp.fraction(poly)
    pn = sp.Poly(sp.expand(num), y)
    pd = sp.Poly(sp.expand(den), y)
    return pn.all_coeffs(), pd.all_coeffs(), pn.degree(), pd.degree()


def rational_bound(poly, j):
    """Restituisce (B_upper, d) con |P/Q| <= B (y/Y)^d per y>=Y."""
    cn, cd, dP, dQ = poly_data(poly)
    d = dP - dQ
    if d != j:
        raise ArithmeticError(f"grado relativo {d}, atteso {j}")

    A = arb(0)
    for i, co in enumerate(reversed(cn)):
        A += abs(to_arb(co)) / Y ** (dP - i)

    b = abs(to_arb(cd[0]))
    for i, co in enumerate(reversed(cd)):
        if i == dQ:
            continue
        b -= abs(to_arb(co)) / Y ** (dQ - i)

    if not (b.lower() > 0):
        raise ArithmeticError("denominatore non separato da zero")

    B = (A.upper() / b.lower()) * (Y**j).upper()
    return B


def c_abs_upper(r, j):
    k = r - j
    coeff = (
        sp.factorial(2 * r - j - 1)
        / (sp.factorial(k) * sp.factorial(j - 1) * 4**k)
    )
    return (
        to_arb(coeff) * (X ** (-(2 * r - j))).upper()
    )


def term_bound(n, r):
    lam = n**2 - 1
    R = sp.cancel(n**2 * (2 * n**2 * y - 3) / (2 * y - 3))
    total = arb(0)
    for j in range(1, r + 1):
        R = sp.cancel(2 * y * sp.diff(R, y) - 2 * lam * y * R)
        B = rational_bound(R, j)
        total += c_abs_upper(r, j) * B
    total = total / arb(int(sp.factorial(r)))
    total *= (-lam * Y).exp().upper()
    return total


def n_tail_bound(n, r):
    """Maggiorante di |T_n^r R_n| per y>=Y (n grande), via Cauchy.

    Sul disco |z-y|<=1 il polo z=3/2 e' escluso. Con
    M_n = max |R_n| sul disco, |L_0^j R_n| <= [2(y+1)(1+lambda)]^j M_n.
    Poiche' j/lambda <= 8/3 < Y, il massimo di (y+1)^j e^{-lambda y}
    su y>=Y e' a Y. Il bound e' uniforme in y e in n.
    """
    lam = n**2 - 1
    M = (
        arb(n) ** 2
        * (arb(2) * arb(n) ** 2 * (Y + 1) + 3)
        / (arb(2) * Y - 5)
    )
    M = M.upper()
    base = (arb(2) * (Y + 1) * (1 + lam)).upper()
    total = arb(0)
    for j in range(1, r + 1):
        total += c_abs_upper(r, j) * (base**j) * M
    total = total / arb(int(sp.factorial(r)))
    total *= (-lam * Y).exp().upper()
    return total


def main():
    print(f"X = {X}")
    print(f"Y = {Y}")
    print("r  bound Arb uniforme")
    worst = arb(0)
    for r in range(1, R_MAX + 1):
        u = sum(term_bound(n, r) for n in range(2, N_MAX + 1))
        tail = sum(n_tail_bound(n, r) for n in range(N_MAX + 1, 21))
        tail += n_tail_bound(21, r) * 2  # coda geometrica n>=21
        if tail > arb("1e-300"):
            raise ArithmeticError("coda n>N_MAX non trascurabile")
        u += tail
        if u > worst:
            worst = u
        print(f"{r}  {u}")
    print(f"E_0 <= {worst}")
    print("ESITO: CERTIFICATO (n=2..%d; coda n>%d < 1e-300)" % (N_MAX, N_MAX))


if __name__ == "__main__":
    main()
