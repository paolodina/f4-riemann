#!/usr/bin/env python3
"""Verifica uno shift locale di N: N(X0+u,Y0+z) con coefficienti positivi.

Se tutti i coefficienti sono positivi, N>0 per x>=X0, y>=Y0, quindi
f4(s1)>0 per x>=X0. X0 è un razionale; Y0=pi*exp(4X0) è valutato in Arb.

Uso:
    .venv/bin/python scripts/check_p4_shift_local.py 27/100
"""

import argparse
import sys

import sympy as sp
from flint import arb, ctx

sys.path.insert(0, "scripts")
from export_p4_shift import build_numerator, pi, u, x, y, z, Y

ctx.dps = 200


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("x0", nargs="?", default="27/100")
    args = parser.parse_args()

    X0 = sp.Rational(args.x0)
    num = build_numerator()
    shifted = sp.expand(num.subs({x: X0 + u, y: Y + z}))
    poly = sp.Poly(shifted, u, z)
    Y0 = arb.pi() * (arb(int(X0.p)) / arb(int(X0.q)) * 4).exp()

    bad = 0
    total = 0
    minlo = None
    for (i, j), c in poly.terms():
        pc = sp.Poly(sp.expand(c), Y, pi)
        val = arb(0)
        for (ay, ap), co in pc.terms():
            q = sp.Rational(co)
            val += (
                arb(int(q.p)) / arb(int(q.q))
                * Y0**ay
                * arb.pi()**ap
            )
        total += 1
        if not (val.lower() > 0):
            bad += 1
        elif minlo is None or val.lower() < minlo:
            minlo = val.lower()

    print(f"X0 = {X0}")
    print(f"Y0 = {Y0}")
    print(f"coefficienti: {total}")
    print(f"non positivi: {bad}")
    if minlo is not None:
        print(f"minimo lower bound: {minlo}")
    print("ESITO:", "CERTIFICATO" if bad == 0 else "NON CERTIFICATO")
    if bad:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
