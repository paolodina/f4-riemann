#!/usr/bin/env python3
"""Certificato locale diretto di f4(s)>0 con Taylor + Cauchy.

Su una cella [t0-h,t0+h]:
- serie di Taylor di f4(s) in t0, ordine K, dalla serie theta n<=N;
- Horner intervallare del polinomio su delta in [-h,h];
- resto di Cauchy su un disco complesso di raggio r>h:
      |R| <= M (h/r)^(K+1) / (1-h/r),
  con M=sup|f4| sul disco, valutato con acb.

La coda theta n>N è maggiorata per le derivate 0..8 (T_r) e propagata a
f4 con il gradiente intervallare sulla box s_r +/- T_r. Un fattore di
sicurezza 100 copre la variazione sulla cella.
È un certificato numerico Arb/acb, non una formalizzazione.
"""

import argparse
import sys
from math import factorial

from flint import acb, arb, arb_series, ctx

sys.path.insert(0, "scripts")
from certify_local import Series, laguerre
from check_tail_ratios import A as COMPOSITE_A, Q as THETA_Q
from perturbation_bound import laguerre_ad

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


def tail_derivative_bounds(n_theta, t_min="0.01", t_max="0.2"):
    """T_r >= sup_{t in [t_min,t_max]} |rho_N^(r)(t)|, r=0..8.

    Usa Phi^(l)(x)=sum_n pi n^2 P_l(n^2 y) e^{5x-n^2 y},
    |P_l| <= CPOLY_l (n^2 y)^(l+1), e somma geometrica per n>N.
    """
    cpoly = [sum(abs(v) for v in p) for p in THETA_Q]
    m0 = n_theta + 1
    xmin = arb(t_min).sqrt()
    xmax = arb(t_max).sqrt()
    ymin = PI * (4 * xmin).exp()
    ymax = PI * (4 * xmax).exp()
    phi = []
    for l in range(9):
        p = 2 * l + 4
        ratio = (arb(m0 + 1) / m0) ** p * (-ymin * (2 * m0 + 1)).exp()
        first = arb(m0) ** p * (-ymin * m0**2).exp()
        const = PI * arb(cpoly[l]) * ymax ** (l + 1) * (5 * xmax).exp()
        phi.append(const * first / (1 - ratio))
    out = []
    for r in range(9):
        total = arb(0)
        for l in range(r + 1):
            e = l - 2 * r
            xpow = xmax**e if e >= 0 else xmin**e
            a = COMPOSITE_A[r][l]
            total += (
                (arb(a.numerator) / arb(a.denominator)) * phi[l] * xpow
            )
        out.append(total)
    return out


def tail_f4_bound(t0, n_theta, T):
    """Maggiorante di |f4(s_trunc+rho)-f4(s_trunc)| sulla cella.

    Usa la box s_r +/- T_r e il gradiente intervallare di f4 rispetto
    alle 9 derivate iniziali: |Delta f4| <= sum_r |df4/ds_r| T_r.
    """
    f = s_series(t0, 8, n_theta)
    cs = f.coeffs()
    sd = [
        (cs[r] if r < len(cs) else arb(0)) * factorial(r)
        for r in range(9)
    ]
    n = 9
    J = [[arb(1) if i == j else arb(0) for j in range(n)] for i in range(n)]
    H = [[[arb(0)] * n for _ in range(n)] for _ in range(n)]
    box = [sd[r] + arb(0, T[r]) for r in range(n)]
    _, Jg, _ = laguerre_ad(box, J, H)
    grad = Jg[0]
    return sum(grad[r].abs_upper() * T[r] for r in range(n))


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

    T = tail_derivative_bounds(args.n_theta)
    for tr in T:
        if not (tr < arb("1e-1000")):
            raise ArithmeticError("coda derivata non trascurabile")
    # fattore 100 per la variazione della coda sulla cella
    tail = arb(100) * tail_f4_bound(t0, args.n_theta, T)

    lower = lower_poly - remainder - tail
    print(f"t0={t0}  h={h}  r={r}  K={args.k}  N_theta={args.n_theta}")
    print(f"c0 = {coeffs[0]}")
    print(f"lower polinomio = {lower_poly}")
    print(f"M disco = {M}")
    print(f"resto Cauchy = {remainder}")
    print(f"T_r < 1e-1000 per r<=8")
    print(f"coda theta propagata (x100) = {tail}")
    print(f"lower finale = {lower}")
    if not (lower > 0):
        raise SystemExit("f4 non certificato positivo")
    print("ESITO: f4(s) > 0 certificato sulla cella")


if __name__ == "__main__":
    main()
