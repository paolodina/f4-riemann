#!/usr/bin/env python3
"""Verifica simbolico-numerica della ricorrenza per delta_k.

Con g_k=f_k(s), G_k=f_k(s1), delta_k=g_k/G_k-1, M_k=-(log G_k)'', si
confronta coefficiente per coefficiente

    delta_{k+1} = 2 delta_k + delta_k^2
                  + ((delta_k')^2 - (1+delta_k) delta_k'') / M_k

sulle serie di Taylor in t. M_k è trattato come serie, non come costante:
è il punto in cui un controllo affrettato può fallire.

Uso:
    .venv/bin/python scripts/verify_tail_recurrence.py [t]
"""

import sys

from flint import arb, arb_series, ctx

ctx.dps = 300
ctx.cap = 50

PI = arb.pi()
N_THETA = 40
PREC = 20
MAX_DERIV = 8


def theta_series(t, n_min, n_max):
    z = arb_series([arb(t), arb(1)], prec=PREC)
    x = z.sqrt()
    s = arb_series([arb(0)], prec=PREC)
    for n in range(n_min, n_max + 1):
        q = PI * n**2 * (4 * x).exp()
        s += PI * n**2 * (2 * q - 3) * (5 * x - q).exp()
    return s


def laguerre(g):
    gp = g.derivative()
    return gp**2 - g * gp.derivative()


def coeffs(series, count):
    c = series.coeffs()
    return [c[i] if i < len(c) else arb(0) for i in range(count)]


def main(t):
    s = theta_series(t, 1, N_THETA)
    s1 = theta_series(t, 1, 1)

    f = s
    g = s1
    worst = None
    worst_info = None

    for k in range(4):
        delta = f / g - 1
        m_k = -g.log().derivative().derivative()

        rhs = (
            2 * delta
            + delta**2
            + (delta.derivative()**2 - (1 + delta) * delta.derivative().derivative())
            / m_k
        )

        f = laguerre(f)
        g = laguerre(g)
        delta_next = f / g - 1

        order = MAX_DERIV - 2 * (k + 1)
        if order < 0:
            break
        lhs = coeffs(delta_next, order + 1)
        right = coeffs(rhs, order + 1)
        for r in range(order + 1):
            diff = abs(lhs[r] - right[r])
            scale = max(abs(lhs[r]), abs(right[r]), arb(1))
            rel = diff / scale
            if worst is None or rel > worst:
                worst = rel
                worst_info = (k, r, lhs[r], right[r])

    if worst_info is None:
        print("nessun coefficiente controllato")
        return
    k, r, lhs, right = worst_info
    print(f"t={t}: ricorrenza verificata fino all'ordine 8-2(k+1)")
    print(f"  massima discrepanza relativa: {worst}")
    print(f"  caso peggiore: k={k}, r={r}")
    print(f"  lhs={lhs}")
    print(f"  rhs={right}")
    if worst > arb("1e-100"):
        raise SystemExit("discrepanza troppo grande")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "0.2")
