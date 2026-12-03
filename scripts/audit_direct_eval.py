#!/usr/bin/env python3
"""Valutazione diretta di f_k = L^k(s) e dei Wronskiani in un punto t > 0.

Indipendente dalla serie di Taylor in 0: valuta Phi^(l)(sqrt(t)) dalla serie
theta, applica la regola della catena e poi L[g] = (g')^2 - g g''.

Uso:
    .venv/bin/python scripts/audit_direct_eval.py [t1 t2 ...]

Senza argomenti usa una griglia di punti. La precisione e il numero di termini
theta sono fissi (dps=300, N_THETA=30); la coda theta è trascurabile per i
punti della griglia, ma il risultato non è un certificato formale: è un
controllo numerico indipendente.
"""

import sys
from fractions import Fraction
from math import comb

from flint import arb, ctx

ctx.dps = 300

N_THETA = 30
MAX_DERIV = 8
PI = arb.pi()


def build_q(max_degree):
    Q = [[-3, 2]]
    for _ in range(max_degree):
        old = Q[-1]
        new = [0] * (len(old) + 1)
        for j, v in enumerate(old):
            new[j] += (4 * j + 5) * v
            new[j + 1] -= 4 * v
        Q.append(new)
    return Q


Q = build_q(MAX_DERIV)


def eval_poly(coeffs, x):
    value = arb(0)
    for c in reversed(coeffs):
        value = value * x + c
    return value


def phi_deriv(l, x):
    total = arb(0)
    for n in range(1, N_THETA + 1):
        y = PI * n**2 * (4 * x).exp()
        total += PI * n**2 * eval_poly(Q[l], y) * (5 * x - y).exp()
    return total


# Coefficienti a[k][ell]: s^(k)(t) = sum_ell a[k][ell] Phi^(ell)(r) r^(ell-2k)
A = [[Fraction(1)]]
for k in range(MAX_DERIV):
    row = []
    for ell in range(k + 2):
        value = Fraction(0)
        if ell <= k:
            value += (ell - 2 * k) * A[k][ell]
        if ell > 0:
            value += A[k][ell - 1]
        row.append(value / 2)
    A.append(row)


def s_derivatives(t):
    T = arb(t)
    r = T.sqrt()
    out = []
    for k in range(MAX_DERIV + 1):
        total = arb(0)
        for ell in range(k + 1):
            c = arb(A[k][ell].numerator) / arb(A[k][ell].denominator)
            total += c * phi_deriv(ell, r) * r**(ell - 2 * k)
        out.append(total)
    return T, out


def laguerre_derivs(gd):
    """Data gd[r] = g^(r) per r=0..d, restituisce (Lg)^(n) per n=0..d-2."""
    h = []
    for n in range(len(gd) - 2):
        total = arb(0)
        for i in range(n + 1):
            c = comb(n, i)
            total += c * (
                gd[i + 1] * gd[n - i + 1] - gd[i] * gd[n - i + 2]
            )
        h.append(total)
    return h


def det(mat):
    n = len(mat)
    if n == 1:
        return mat[0][0]
    total = arb(0)
    for j in range(n):
        minor = [[mat[i][k] for k in range(n) if k != j] for i in range(1, n)]
        term = mat[0][j] * det(minor)
        total += term if j % 2 == 0 else -term
    return total


def wronskians(sd):
    return [None] + [
        det([[sd[i + j] for j in range(m)] for i in range(m)])
        for m in range(1, 6)
    ]


def sign(x):
    if x.lower() > 0:
        return "POS"
    if x.upper() < 0:
        return "NEG"
    return "UNK"


def short(x, maxlen=48):
    s = str(x)
    return s if len(s) <= maxlen else s[: maxlen - 3] + "..."


def evaluate(t):
    _, sd = s_derivatives(t)
    f = []
    gd = sd
    for _ in range(4):
        gd = laguerre_derivs(gd)
        f.append(gd[0])
    return f, wronskians(sd)


DEFAULT_POINTS = [
    "0.0005", "0.001", "0.005", "0.01", "0.02", "0.05",
    "0.1", "0.15", "0.2", "0.3", "0.5", "1", "2", "5", "10",
]

if __name__ == "__main__":
    points = sys.argv[1:] or DEFAULT_POINTS
    print(f"# dps={ctx.dps}, N_THETA={N_THETA}, MAX_DERIV={MAX_DERIV}")
    print("t\tf1\tf2\tf3\tf4_sign\tf4\tW5_sign")
    for p in points:
        try:
            f, W = evaluate(p)
            print(
                f"{p}\t{short(f[0])}\t{short(f[1])}\t{short(f[2])}\t"
                f"{sign(f[3])}\t{short(f[3])}\t{sign(W[5])}"
            )
        except Exception as exc:  # noqa: BLE001
            print(f"{p}\tERROR: {type(exc).__name__}: {exc}")
