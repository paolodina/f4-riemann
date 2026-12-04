#!/usr/bin/env python3
"""Verifica uno shift locale N(X0+u,Y0+z) con soli Arb.

Controlla schema, versione e SHA-256, poi valuta ogni coefficiente in
Y0=pi*exp(4X0) e pi. Se tutti i lower bound sono positivi, N>0 per
x>=X0, y>=Y0.
"""

import argparse
import hashlib
import json

from flint import arb, ctx

SCHEMA = "p4-shift-local"
VERSION = "1.0"
ctx.dps = 200


def canonical_hash(items):
    payload = json.dumps(items, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--coefficients",
        default="results/certificates/p4_shift_local_027.json",
    )
    args = parser.parse_args()

    with open(args.coefficients, encoding="utf-8") as f:
        payload = json.load(f)
    if payload.get("schema") != SCHEMA:
        raise SystemExit(f"schema inatteso: {payload.get('schema')!r}")
    if payload.get("version") != VERSION:
        raise SystemExit(f"versione inattesa: {payload.get('version')!r}")
    items = payload["coefficients"]
    if canonical_hash(items) != payload["sha256"]:
        raise SystemExit("hash mismatch")

    p, q = payload["x0"]["p"], payload["x0"]["q"]
    X0 = arb(p) / arb(q)
    Y0 = arb.pi() * (4 * X0).exp()

    bad = 0
    minlo = None
    for item in items:
        i, j = item["i"], item["j"]
        val = arb(0)
        for n, d, ay, ap in item["terms"]:
            val += (arb(n) / arb(d)) * Y0**ay * arb.pi() ** ap
        if not (val.lower() > 0):
            bad += 1
            if bad <= 5:
                print(f"NON POSITIVO u^{i} z^{j}: {val}")
        elif minlo is None or val.lower() < minlo:
            minlo = val.lower()

    print(f"sorgente: {args.coefficients}")
    print(f"X0 = {X0}")
    print(f"Y0 = {Y0}")
    print(f"coefficienti: {len(items)}")
    print(f"non positivi: {bad}")
    if minlo is not None:
        print(f"minimo lower bound: {minlo}")
    print("ESITO:", "CERTIFICATO" if bad == 0 else "NON CERTIFICATO")
    if bad:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
