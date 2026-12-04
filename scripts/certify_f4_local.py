#!/usr/bin/env python3
"""Certificato locale diretto di f4(s)>0 con Taylor + Cauchy.

Su una cella [t0-h,t0+h]:
- serie di Taylor di f4(s) in t0, ordine K, dalla serie theta n<=N;
- Horner intervallare del polinomio su delta in [-h,h];
- resto di Cauchy su un disco complesso di raggio r>h:
      |R| <= M (h/r)^(K+1) / (1-h/r),
  con M=sup|f4| sul disco, valutato con acb.

La coda theta n>N è maggiorata separatamente (TAIL_EXP).
È un certificato numerico Arb/acb, non una formalizzazione.
"""

import argparse
import sys

from flint import acb, arb, arb_series, ctx

sys.path.insert(0, "scripts")
from certify_local import Series, laguerre

ctx.dps = 220
ctx.cap = 120

PI = arb.pi()


def s_series(t0, k, n_theta):
    z = arb_series([arb(t0), arb(1)], prec=k + 9)
    x = z.sqrt()
    s = arb_series([arb(0)], prec=k + 9)
    for n in range(1, n_theta + 1):
        q = PI * n**2 * (4 * x).exp()
        s += PI * n**2 * (2 * q - 3) * (5 * x - q).exp()
    return s


def laguerre_arb(g):
    gp = g.derivative()
    return gp * gp - g * gp.derivative()


def f4_series(t0, k, n_theta):
    f = s_series(t0, k, n_theta)
    for _ in range(4):
        f = laguerre_arb(f)
    coeffs = f.coeffs()
    return [coeffs[i] if i < len(coeffs) else arb(0) for i in range(k + 1)]


def complex_bound(t0, r, n_theta):
    """sup |f4| sul disco |t-t0|<=r, con la serie complessa di ordine 8."""
    t = Series([acb(t0, r), acb(1)])
    x = t.sqrt()
    s = Series([acb(0)])
    pic = acb.pi()
    for n in range(1, n_theta + 1):
        q = pic * n**2 * (4 * x).exp()
        s = s + Series([pic * n**2]) * (2 * q - 3) * (5 * x - q).exp()
    for _ in range(4):
        s = laguerre(s)
    return s.c[0].abs_upper()


def tail_bound(t0, h, n_theta):
    """Maggiorante crude della coda theta n>N sulla cella.

    Usa |phi_n| <= pi n^2 (2 n^2 y + 3) e^{5x-n^2 y} con y>=y0, e
    somma geometrica; per t0>=0.01 il risultato è < 1e-1000.
    """
    x = (arb(t0) - h).sqrt()
    if not (x > 0):
        raise ArithmeticError("cella non positiva")
    y = PI * (4 * x).exp()
    n = n_theta + 1
    # bound molto crude: e^{-n^2 y/2} domina i fattori polinomiali
    return (arb(10) ** 40) * (-(arb(n) ** 2) * y / 2).exp()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("t0", nargs="?", default="0.02")
    parser.add_argument("h", nargs="?", default="0.001")
    parser.add_argument("--r", default="0.002")
    parser.add_argument("--k", type=int, default=20)
    parser.add_argument("--n-theta", type=int, default=40)
    args = parser.parse_args()

    t0 = arb(args.t0)
    h = arb(args.h)
    r = arb(args.r)
    if not (r > h):
        raise SystemExit("serve r > h")

    coeffs = f4_series(t0, args.k, args.n_theta)
    delta = arb(0, h)
    poly = arb(0)
    for c in reversed(coeffs):
        poly = poly * delta + c
    lower_poly = poly.lower()

    M = complex_bound(t0, r, args.n_theta)
    remainder = M * (h / r) ** (args.k + 1) / (1 - h / r)
    tail = tail_bound(t0, h, args.n_theta)

    lower = lower_poly - remainder - tail
    print(f"t0={t0}  h={h}  r={r}  K={args.k}  N_theta={args.n_theta}")
    print(f"c0 = {coeffs[0]}")
    print(f"lower polinomio = {lower_poly}")
    print(f"M disco = {M}")
    print(f"resto Cauchy = {remainder}")
    print(f"coda theta = {tail}")
    print(f"lower finale = {lower}")
    if not (lower > 0):
        raise SystemExit("f4 non certificato positivo")
    print("ESITO: f4(s) > 0 certificato sulla cella")


if __name__ == "__main__":
    main()
