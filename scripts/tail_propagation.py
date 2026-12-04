#!/usr/bin/env python3
"""Diagnostica della propagazione logaritmica della coda s-s1.

Scrive f_k(s) = f_k(s1)(1 + delta_k). Dalla formula

    L[G(1+d)] = (1+d)^2 L[G] + G^2 ((d')^2 - (1+d) d'')

segue, con M_k = -(log f_k(s1))'' > 0,

    delta_{k+1} = 2 delta_k + delta_k^2
                  + ((delta_k')^2 - (1+delta_k) delta_k'') / M_k.

Lo script calcola le serie di Taylor in t di delta_k e M_k con Arb, e
stampa le norme

    E_k = max_{0 <= r <= 8-2k} |delta_k^(r)(t)| / r!

sul grid richiesto. È un controllo numerico, non un certificato: la coda
theta n>40 non è maggiorata e non c'è copertura uniforme in t.

Uso:
    .venv/bin/python scripts/tail_propagation.py [t1 t2 ...]
"""

import sys

from flint import arb, arb_series, ctx

ctx.dps = 300
ctx.cap = 40

PI = arb.pi()
N_THETA = 40
PREC = 16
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


def analyse(t):
    s = theta_series(t, 1, N_THETA)
    s1 = theta_series(t, 1, 1)

    f = s
    g = s1
    rows = []

    delta = f / g - 1
    m_0 = -2 * g.log().coeffs()[2]
    c = coeffs(delta, MAX_DERIV + 1)
    e_0 = max(abs(c[r]) for r in range(MAX_DERIV + 1))
    rows.append((0, m_0, e_0, c))

    for k in range(1, 5):
        f = laguerre(f)
        g = laguerre(g)
        delta = f / g - 1
        log_g = g.log()
        m_k = -2 * log_g.coeffs()[2]
        # delta_k deve essere controllato solo fino all'ordine 8-2k:
        # le due derivate consumate da ogni applicazione di L non servono.
        order = MAX_DERIV - 2 * k
        c = coeffs(delta, order + 1)
        e_k = max(abs(c[r]) for r in range(order + 1))
        rows.append((k, m_k, e_k, c))
    return rows


def main(points):
    print(f"# dps={ctx.dps}, N_THETA={N_THETA}, PREC={PREC}")
    print("# E_k = max_{r<=8-2k} |delta_k^(r)/r!|")
    print("t\tk\tM_k\tE_k")
    for t in points:
        for k, m_k, e_k, _ in analyse(t):
            print(f"{t}\t{k}\t{float(m_k): .6e}\t{float(e_k): .3e}")


if __name__ == "__main__":
    main(sys.argv[1:] or ["0.2", "0.25", "0.3", "0.36", "0.5", "0.7", "1"])
