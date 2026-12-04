#!/usr/bin/env python3
"""Bound perturbativo di f4 sotto s = s1 + rho, con |rho^(j)| <= eps |s1^(j)|.

Calcola f4(s1), il gradiente e la Hessiana di f4 rispetto alle derivate
iniziali s^(0),...,s^(8), tramite differenziazione automatica delle iterazioni
di L[g]=(g')^2-g g''.

Il bound del primo ordine è
    sum_j |df4/ds^(j)| eps |s1^(j)|
e quello del secondo ordine
    1/2 sum_jk |d2f4/ds^(j)ds^(k)| eps^2 |s1^(j)||s1^(k)|.

È uno strumento diagnostico: il valore di EPS deve venire da un certificato
(scripts/verify_tail_ratios.py usa TARGET=1e-15 su [0.2,1]). La valutazione
usa una box intervallare, quindi copre il segmento s1 + theta*rho.
"""

import sys
from math import comb

from flint import arb, ctx

from check_tail_ratios import s_derivs

ctx.dps = 300
EPS = arb("1e-15")
MAX_DERIV = 8


def mul(u, Ju, Hu, v, Jv, Hv):
    """Prodotto uv con Jacobiana e Hessiana rispetto alle 9 variabili iniziali."""
    n = len(Ju)
    w = u * v
    Jw = [Ju[j] * v + u * Jv[j] for j in range(n)]
    Hw = [[None] * n for _ in range(n)]
    for j in range(n):
        for k in range(n):
            Hw[j][k] = (
                Hu[j][k] * v
                + Ju[j] * Jv[k]
                + Jv[j] * Ju[k]
                + u * Hv[j][k]
            )
    return w, Jw, Hw


def laguerre_ad(gd, J, H):
    """Applica L e propaga valore, Jacobiana e Hessiana."""
    nvars = len(J[0])
    m = len(gd) - 2
    h = [arb(0)] * m
    Jh = [[arb(0)] * nvars for _ in range(m)]
    Hh = [[[arb(0)] * nvars for _ in range(nvars)] for _ in range(m)]

    for d in range(m):
        total = arb(0)
        Jtot = [arb(0)] * nvars
        Htot = [[arb(0)] * nvars for _ in range(nvars)]
        for i in range(d + 1):
            c = comb(d, i)
            # termine g^(i+1) * g^(d-i+1)
            w, Jw, Hw = mul(
                gd[i + 1], J[i + 1], H[i + 1],
                gd[d - i + 1], J[d - i + 1], H[d - i + 1],
            )
            total += c * w
            for j in range(nvars):
                Jtot[j] += c * Jw[j]
                for k in range(nvars):
                    Htot[j][k] += c * Hw[j][k]
            # termine - g^(i) * g^(d-i+2)
            w, Jw, Hw = mul(
                gd[i], J[i], H[i],
                gd[d - i + 2], J[d - i + 2], H[d - i + 2],
            )
            total -= c * w
            for j in range(nvars):
                Jtot[j] -= c * Jw[j]
                for k in range(nvars):
                    Htot[j][k] -= c * Hw[j][k]
        h[d] = total
        Jh[d] = Jtot
        Hh[d] = Htot
    return h, Jh, Hh


def evaluate(t):
    x = arb(t).sqrt()
    sd = s_derivs(x, 1, 1)          # derivate di s1
    n = len(sd)
    # Box intervallare che copre il segmento s1 + theta*rho, theta in [0,1]:
    # ogni derivata e' perturbata al piu' di EPS in valore relativo.
    sd_box = [v * (arb(1) + arb(0, EPS)) for v in sd]
    J = [[arb(1) if i == j else arb(0) for j in range(n)] for i in range(n)]
    H = [[[arb(0)] * n for _ in range(n)] for _ in range(n)]

    gd, Jg, Hg = sd_box, J, H
    for _ in range(4):
        gd, Jg, Hg = laguerre_ad(gd, Jg, Hg)

    f4 = gd[0]
    grad = Jg[0]
    Hess = Hg[0]

    first = arb(0)
    for j in range(n):
        first += grad[j].abs_upper() * EPS * sd[j].abs_upper()

    second = arb(0)
    for j in range(n):
        for k in range(n):
            second += (
                Hess[j][k].abs_upper()
                * EPS**2
                * sd[j].abs_upper()
                * sd[k].abs_upper()
            )
    second = second / 2

    lo = f4.lower()
    if lo <= 0:
        return None
    return (
        f4,
        (first / lo).upper(),
        (second / lo).upper(),
    )


if __name__ == "__main__":
    points = sys.argv[1:] or ["0.2", "0.36", "1"]
    for t in points:
        result = evaluate(t)
        if result is None:
            print(f"t={t}: f4(s1) non positivo o non racchiuso")
            continue
        f4, first, second = result
        print(f"t={t}")
        print(f"  f4(s1) = {f4}")
        print(f"  bound primo ordine relativo:  {first}")
        print(f"  bound secondo ordine relativo: {second}")
