#!/usr/bin/env python3
"""Diagnostica di M_0 e delle costanti S_r^(0) per la propagazione E_0->E_1.

M_0 = -(log s1)'' ha la forma esplicita
    M_0 = G/(2x^3) + 4y/x^2 + 24y/(x^2 (2y-3)^2),
    G = 5/2 - 2y + 4y/(2y-3),
con x=sqrt(t), y=pi e^{4x}. Lo script calcola 1/M_0 come serie di Taylor
in t e le costanti
    S_r = sum_i (i+2)(i+1) |(1/M_0)^(r-i)/(r-i)!|.

È un controllo numerico, non un certificato uniforme.
"""

import sys

from flint import arb, arb_series, ctx

ctx.dps = 300
ctx.cap = 40

PI = arb.pi()
PREC = 14


def m0_series(t):
    z = arb_series([arb(t), arb(1)], prec=PREC)
    x = z.sqrt()
    y = PI * (4 * x).exp()
    G = arb(5) / 2 - 2 * y + 4 * y / (2 * y - 3)
    M0 = (
        G / (2 * x**3)
        + 4 * y / x**2
        + 24 * y / (x**2 * (2 * y - 3) ** 2)
    )
    return M0, 1 / M0


def main(points):
    print("# M_0 e S_r^(0), r=4,6")
    print("t\tM0\tS4\tS6")
    for t in points:
        M0, inv = m0_series(t)
        H = [inv.coeffs()[j] for j in range(7)]

        def S(r):
            return sum(
                (i + 2) * (i + 1) * abs(H[r - i])
                for i in range(r + 1)
            )

        print(
            f"{t}\t{float(M0.coeffs()[0]): .6e}"
            f"\t{float(S(4)): .6e}\t{float(S(6)): .6e}"
        )


if __name__ == "__main__":
    main(sys.argv[1:] or ["0.2", "0.25", "0.3", "0.36", "0.5", "0.7", "1"])
