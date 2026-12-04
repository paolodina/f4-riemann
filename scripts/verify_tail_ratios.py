#!/usr/bin/env python3
"""Verifica intervallare del bound |rho^(r)| <= TARGET |s1^(r)|.

rho = s - s1 (termini theta n>=2). Si certifica una griglia in x su
[X, X_MAX], X=sqrt(0.2), usando intervalli Arb e split adattivo.

È un certificato parziale: non include ancora (a) la coda theta n>N_THETA,
(b) il passaggio dal rapporto delle derivate al contributo su f4.
"""

import sys

from flint import arb, ctx
from fractions import Fraction

ctx.dps = 300
PI = arb.pi()
MAX_DERIV = 8
N_THETA = 40
X_MAX = 1.0
TARGET = arb("1e-15")
INITIAL_STEP = arb("0.001")
OVERLAP = arb("1e-20")
MIN_RADIUS = arb("1e-7")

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


def abs_lower(z):
    lo, hi = z.lower(), z.upper()
    if lo <= 0 <= hi:
        return None
    return min(abs(lo), abs(hi))


def check_interval(a, b):
    mid = (a + b) / 2
    rad = (b - a) / 2
    xi = arb(mid, rad)
    s1 = s_derivs(xi, 1, 1)
    tail = s_derivs(xi, 2, N_THETA)
    worst = arb(0)
    for r in range(MAX_DERIV + 1):
        denom = abs_lower(s1[r])
        if denom is None:
            return False, None
        ratio = tail[r].abs_upper() / denom
        if not (ratio < TARGET):
            return False, None
        if ratio > worst:
            worst = ratio
    return True, worst


def main():
    X = (arb(1) / arb(5)).sqrt()
    stack = []
    x = X
    while x < X_MAX:
        # sovrapposizione per chiudere i gap di arrotondamento tra gli estremi
        x2 = x + INITIAL_STEP + OVERLAP
        if x2 > X_MAX:
            x2 = X_MAX
        stack.append((x, x2))
        x = x2

    certified = 0
    splits = 0
    worst = arb(0)
    failures = []

    while stack:
        a, b = stack.pop()
        ok, w = check_interval(a, b)
        if ok:
            certified += 1
            if w > worst:
                worst = w
        else:
            rad = (b - a) / 2
            if rad < MIN_RADIUS or splits > 200000:
                failures.append((a, b))
                continue
            mid = (a + b) / 2
            splits += 1
            stack.append((a, mid))
            stack.append((mid, b))

    print(f"intervalli certificati: {certified}")
    print(f"split: {splits}")
    print(f"fallimenti: {len(failures)}")
    print(f"rapporto massimo: {worst}")
    if failures:
        print("primi fallimenti:")
        for a, b in failures[:5]:
            print(f"  [{a}, {b}]")
        sys.exit(1)
    print("ESITO: CERTIFICATO su [X, X_MAX]")


if __name__ == "__main__":
    main()
