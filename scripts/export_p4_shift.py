#!/usr/bin/env python3
"""Genera i coefficienti shiftati esatti di P4 (richiede SymPy).

Produce il file JSON usato da `verify_p4_shift.py`. La verifica da file non
importa SymPy: questo script e il verificatore sono separati per il trust model.
"""

import argparse
import hashlib
import json
from pathlib import Path

import sympy as sp

SCHEMA = "p4-shift-coefficients"
VERSION = "1.0"

x, y, u, z = sp.symbols("x y u z", positive=True)
X, Y = sp.symbols("X Y", positive=True)
pi = sp.pi


def Dx(P):
    return sp.diff(P, x) + 4 * y * sp.diff(P, y)


def build_numerator():
    A, B = 5, 1
    P = pi * (2 * y - 3)
    for _ in range(4):
        Q = sp.expand((A - 4 * B * y) * P + Dx(P))
        P = sp.expand(
            (Q**2 - P * ((A - 4 * B * y) * Q + Dx(Q) - Q / x)) / (4 * x**2)
        )
        A, B = 2 * A, 2 * B
    num, _ = sp.together(P).as_numer_denom()
    return sp.expand(num)


def extract_shifted_terms(num):
    """Restituisce i coefficienti c_{i,j} di N(X+u,Y+z) in u^i z^j."""
    shifted = sp.expand(num.subs({x: X + u, y: Y + z}))
    poly = sp.Poly(shifted, u, z)
    items = []
    for (i, j), c in sorted(
        poly.terms(), key=lambda item: (item[0][0], item[0][1])
    ):
        pc = sp.Poly(sp.expand(c), X, Y, pi)
        terms = []
        for (ax, ay, ap), coef in sorted(
            pc.terms(), key=lambda item: (item[0][0], item[0][1], item[0][2])
        ):
            q = sp.Rational(coef)
            terms.append([int(q.p), int(q.q), int(ax), int(ay), int(ap)])
        items.append({"i": int(i), "j": int(j), "terms": terms})
    return items


def canonical_hash(items):
    payload = json.dumps(items, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def make_payload(items):
    return {
        "schema": SCHEMA,
        "version": VERSION,
        "variables": {
            "X": "positive real, X=sqrt(1/5)",
            "Y": "positive real, Y=pi*exp(4X)",
            "pi": "3.141592653589793...",
            "u": ">=0, x=X+u",
            "z": ">=0, y=Y+z",
        },
        "ordering": (
            "coefficients sorted by (i,j) lexicographic; terms sorted by "
            "(power_X, power_Y, power_pi); each term is "
            "[numerator, denominator, power_X, power_Y, power_pi]"
        ),
        "generator": "scripts/export_p4_shift.py --export-shift",
        "sympy_version": sp.__version__,
        "sha256": canonical_hash(items),
        "coefficients": items,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--export-shift",
        metavar="PATH",
        default="results/certificates/p4_shift_coefficients.json",
    )
    args = parser.parse_args()

    num = build_numerator()
    items = extract_shifted_terms(num)
    payload = make_payload(items)
    path = Path(args.export_shift)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(payload, f, sort_keys=True, separators=(",", ":"))
    print(f"esportati {len(items)} coefficienti in {path}")
    print(f"sha256: {payload['sha256']}")


if __name__ == "__main__":
    main()
