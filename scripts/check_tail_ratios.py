#!/usr/bin/env python3
"""Rapporti numerici |rho^(r)| / |s1^(r)| per la coda s-s1.

rho = somma dei termini theta con n>=2; s1 = termine n=1.
È un controllo numerico, non un certificato: non include una maggiorazione
rigorosa della coda. Serve a dimensionare il lemma della coda in
docs/ASYMPTOTIC.md.

Uso:
    .venv/bin/python scripts/check_tail_ratios.py [t1 t2 ...]
"""

import sys
from fractions import Fraction

from flint import arb, ctx

ctx.dps = 300
PI = arb.pi()
MAX_DERIV = 8
N_THETA = 40

Q = [[-3, 2]]
for _ in range(MAX_DERIV):
    old = Q[-1]
    new = [0] * (len(old) + 1)
    for j, v in enumerate(old):
        new[j] += (4 * j + 5) * v
        new[j + 1] -= 4 * v
    Q.append(new)


def eval_poly(coeffs, z):
    value = arb(0)
    for c in reversed(coeffs):
        value = value * z + c
    return value


def phi_derivs(x, n_min, n_max):
    out = []
    for l in range(MAX_DERIV + 1):
        total = arb(0)
        for n in range(n_min, n_max + 1):
            y = PI * n**2 * (4 * x).exp()
            total += PI * n**2 * eval_poly(Q[l], y) * (5 * x - y).exp()
        out.append(total)
    return out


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


def s_derivs(x, n_min, n_max):
    ph = phi_derivs(x, n_min, n_max)
    out = []
    for r in range(MAX_DERIV + 1):
        total = arb(0)
        for l in range(r + 1):
            c = arb(A[r][l].numerator) / arb(A[r][l].denominator)
            total += c * ph[l] * x**(l - 2 * r)
        out.append(total)
    return out


def main(points):
    print("# |rho^(r)| / |s1^(r)|, rho = somma n>=2")
    for t in points:
        x = arb(t).sqrt()
        s1 = s_derivs(x, 1, 1)
        tail = s_derivs(x, 2, N_THETA)
        print(f"\nt = {t}")
        print("r\tratio")
        for r in range(MAX_DERIV + 1):
            ratio = (tail[r].abs_upper() / s1[r].abs_upper()).upper()
            print(f"{r}\t{ratio}")


if __name__ == "__main__":
    main(sys.argv[1:] or ["0.2"])
