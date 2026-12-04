#!/usr/bin/env python3
"""Esporta i coefficienti di uno shift locale N(X0+u,Y0+z), X0 razionale.

Schema `p4-shift-local` v1.0: X0 razionale, Y0=pi*exp(4X0), termini in
Y0 e pi. Il verificatore `verify_p4_shift_local.py` usa solo Arb.

Uso:
    .venv/bin/python scripts/export_p4_shift_local.py --x0 27/100 \
        --output results/certificates/p4_shift_local_027.json
"""

import argparse
import hashlib
import json
from pathlib import Path

import sympy as sp

from export_p4_shift import build_numerator, pi, u, x, y, z, Y

SCHEMA = "p4-shift-local"
VERSION = "1.0"


def extract(num, x0):
    shifted = sp.expand(num.subs({x: x0 + u, y: Y + z}))
    poly = sp.Poly(shifted, u, z)
    items = []
    for (i, j), c in sorted(
        poly.terms(), key=lambda item: (item[0][0], item[0][1])
    ):
        pc = sp.Poly(sp.expand(c), Y, pi)
        terms = []
        for (ay, ap), coef in sorted(
            pc.terms(), key=lambda item: (item[0][0], item[0][1])
        ):
            q = sp.Rational(coef)
            terms.append([int(q.p), int(q.q), int(ay), int(ap)])
        items.append({"i": int(i), "j": int(j), "terms": terms})
    return items


def canonical_hash(items):
    payload = json.dumps(items, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--x0", default="27/100")
    parser.add_argument(
        "--output",
        default="results/certificates/p4_shift_local_027.json",
    )
    args = parser.parse_args()

    x0 = sp.Rational(args.x0)
    num = build_numerator()
    items = extract(num, x0)
    payload = {
        "schema": SCHEMA,
        "version": VERSION,
        "x0": {"p": int(x0.p), "q": int(x0.q)},
        "variables": {
            "X0": "rational x0=p/q",
            "Y0": "positive real, Y0=pi*exp(4X0)",
            "u": ">=0, x=X0+u",
            "z": ">=0, y=Y0+z",
        },
        "ordering": (
            "coefficients sorted by (i,j); each term is "
            "[numerator, denominator, power_Y0, power_pi]"
        ),
        "generator": (
            f"scripts/export_p4_shift_local.py --x0 {args.x0}"
        ),
        "sympy_version": sp.__version__,
        "sha256": canonical_hash(items),
        "coefficients": items,
    }
    path = Path(args.output)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=1) + "\n")
    print(f"esportati {len(items)} coefficienti in {path}")
    print(f"sha256: {payload['sha256']}")


if __name__ == "__main__":
    main()
