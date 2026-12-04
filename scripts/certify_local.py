#!/usr/bin/env python3
"""Certificato locale della catena E_0 -> ... -> E_4 su una cella.

Per una cella [T_MIN,T_MAX] (default [0.5,1]) si usa:
- il bound locale E_0(T_MIN) di certify_tail_e0.py;
- una serie di Taylor complessa in t, ordine 8, per G_k=f_k(s1) e
  M_k=-(log G_k)'';
- una copertura a dischi acb, con Cauchy per H_j=(1/M_k)^(j)/j!;
- la propagazione con termini lineari, quadratici e resto.

È un certificato numerico Arb/acb, non una formalizzazione.
"""

import sys

from flint import acb, arb, ctx

sys.path.insert(0, "scripts")
from certify_tail_e0 import e0_bound

ctx.dps = 120

ORDER = 8
LEN = ORDER + 1

T_MIN = arb("0.5")
T_MAX = arb("1")
STEP = arb("0.05")
R_EFF = arb("0.1")
R_BIG = arb("0.13")


class Series:
    """Serie di Taylor troncata all'ordine ORDER, coefficienti acb."""

    def __init__(self, coeffs):
        c = [acb(x) for x in coeffs]
        c = c[:LEN] + [acb(0)] * (LEN - len(c))
        self.c = c

    def __add__(self, o):
        o = to_series(o)
        return Series([a + b for a, b in zip(self.c, o.c)])

    __radd__ = __add__

    def __neg__(self):
        return Series([-a for a in self.c])

    def __sub__(self, o):
        return self + (-to_series(o))

    def __rsub__(self, o):
        return to_series(o) + (-self)

    def __mul__(self, o):
        o = to_series(o)
        out = [acb(0)] * LEN
        for r in range(LEN):
            out[r] = sum(
                (self.c[i] * o.c[r - i] for i in range(r + 1)),
                acb(0),
            )
        return Series(out)

    __rmul__ = __mul__

    def inv(self):
        out = [acb(0)] * LEN
        out[0] = 1 / self.c[0]
        for r in range(1, LEN):
            out[r] = -sum(
                (self.c[i] * out[r - i] for i in range(1, r + 1)),
                acb(0),
            ) / self.c[0]
        return Series(out)

    def __truediv__(self, o):
        return self * to_series(o).inv()

    def __rtruediv__(self, o):
        return to_series(o) * self.inv()

    def exp(self):
        out = [acb(0)] * LEN
        out[0] = self.c[0].exp()
        for r in range(1, LEN):
            out[r] = sum(
                (i * self.c[i] * out[r - i] for i in range(1, r + 1)),
                acb(0),
            ) / r
        return Series(out)

    def log(self):
        out = [acb(0)] * LEN
        out[0] = self.c[0].log()
        for r in range(1, LEN):
            acc = self.c[r]
            for i in range(1, r):
                acc -= self.c[i] * (r - i) * out[r - i] / r
            out[r] = acc / self.c[0]
        return Series(out)

    def sqrt(self):
        out = [acb(0)] * LEN
        out[0] = self.c[0].sqrt()
        for r in range(1, LEN):
            acc = self.c[r]
            for i in range(1, r):
                acc -= out[i] * out[r - i]
            out[r] = acc / (2 * out[0])
        return Series(out)

    def deriv(self):
        return Series(
            [(r + 1) * self.c[r + 1] for r in range(ORDER)]
            + [acb(0)]
        )


def to_series(x):
    if isinstance(x, Series):
        return x
    return Series([acb(x)])


def laguerre(g):
    gp = g.deriv()
    return gp * gp - g * gp.deriv()


def m0_to_m3(t_ball):
    t = Series([acb(t_ball), acb(1)])
    x = t.sqrt()
    y = (4 * x).exp() * acb.pi()
    s1 = (2 * y - 3) * (5 * x - y).exp() * acb.pi()

    g = s1
    out = []
    for _ in range(4):
        log_g = g.log()
        out.append(-2 * log_g.c[2])  # M_k = -(log G_k)''
        g = laguerre(g)
    return out


def centers():
    if float(T_MAX - T_MIN) <= float(STEP):
        return [(T_MIN + T_MAX) / 2]
    out = []
    c = T_MIN + STEP / 2
    while c < T_MAX:
        out.append(c)
        c += STEP
    out.append(T_MAX)
    return out


def disk_data(c):
    vals = m0_to_m3(acb(c, R_BIG))
    out = []
    for k, m in enumerate(vals):
        if not (m.abs_lower() > 0):
            raise ArithmeticError(
                f"M_{k} contiene 0 nel disco centrato in {c}"
            )
        out.append((m, (1 / m).abs_upper()))
    return out


def coverage_ok(cs):
    t = T_MIN
    while t <= T_MAX:
        if min(abs(t - c) for c in cs) > STEP / 2:
            return False
        t += arb("0.001")
    return True


def propagate(E, S, Mbound, rmax):
    best = arb(0)
    terms = []
    for r in range(rmax + 1):
        lin = (arb(2) + S[r]) * E
        quad = arb(r + 1) * E**2
        quad += arb(
            sum((i + 1) * (r - i + 1) for i in range(r + 1))
        ) * E**2
        extra = arb(0)
        for i in range(r + 1):
            for j in range(r - i + 1):
                extra += (
                    (j + 2) * (j + 1) * Mbound ** (r - i - j)
                )
        quad += E**2 * extra
        total = lin + quad
        terms.append((r, lin, quad, total))
        if total > best:
            best = total
    return best, terms


def versions():
    import subprocess

    import flint
    import sympy

    print(f"python: {sys.version.split()[0]}")
    print(f"python-flint: {flint.__version__}")
    print(f"sympy: {sympy.__version__}")
    try:
        commit = subprocess.check_output(
            ["git", "rev-parse", "HEAD"], text=True
        ).strip()
        print(f"git: {commit}")
    except Exception:
        print("git: non disponibile")


def main():
    global T_MIN, T_MAX, STEP, R_EFF, R_BIG
    versions()
    t_min = arb(sys.argv[1]) if len(sys.argv) > 1 else T_MIN
    t_max = arb(sys.argv[2]) if len(sys.argv) > 2 else T_MAX
    step = arb(sys.argv[3]) if len(sys.argv) > 3 else STEP
    r_eff = arb(sys.argv[4]) if len(sys.argv) > 4 else R_EFF
    r_big = arb(sys.argv[5]) if len(sys.argv) > 5 else R_BIG
    T_MIN, T_MAX, STEP, R_EFF, R_BIG = t_min, t_max, step, r_eff, r_big

    print(f"cella [{T_MIN}, {T_MAX}]  step={STEP}  r_eff={R_EFF}  r_big={R_BIG}")
    E0 = e0_bound(str(T_MIN))
    print(f"E_0(I) <= {E0}")

    cs = centers()
    if not coverage_ok(cs):
        raise ArithmeticError("copertura incompleta")
    half = (T_MAX - T_MIN) / 2
    for c in cs:
        if not (c - R_BIG > 0):
            raise ArithmeticError("disco fuori dal semipiano destro")
        if not (R_BIG >= R_EFF + half):
            raise ArithmeticError("disco grande troppo piccolo")
    print(f"dischi: {len(cs)}")

    Mmax = [arb(0)] * 4
    S = [[arb(0)] * 7 for _ in range(4)]
    for c in cs:
        data = disk_data(c)
        lo, hi = c - R_EFF, c + R_EFF
        print(f"  disco c={c}  copre [{lo}, {hi}]")
        for k in range(4):
            m_k, M = data[k]
            print(f"    M_{k} = {m_k}")
            print(f"    1/M_{k} sup = {M}")
            if M > Mmax[k]:
                Mmax[k] = M
            for r in range(7):
                sr = sum(
                    (j + 2) * (j + 1) * M / R_EFF ** (r - j)
                    for j in range(r + 1)
                )
                if sr > S[k][r]:
                    S[k][r] = sr

    E = E0
    print(f"E_0 <= {E}")
    for k in range(4):
        rmax = 6 - 2 * k
        E_next, terms = propagate(E, S[k], Mmax[k], rmax)
        print(f"stadio {k}->{k+1}: M_{k} sup|1/M|={Mmax[k]}")
        for r, lin, quad, total in terms:
            print(
                f"  r={r}  lineare={float(lin): .6e}  "
                f"quadratico={float(quad): .6e}  tot={float(total): .6e}"
            )
        print(f"E_{k+1} <= {E_next}")
        E = E_next
    print(f"ESITO: E_4 <= {E}")
    if not (E < 1):
        raise ArithmeticError("E_4 >= 1")


if __name__ == "__main__":
    main()
