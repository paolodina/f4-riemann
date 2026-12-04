#!/usr/bin/env python3
"""Verifica il certificato `f-shift-all` usando solo Arb.

Per ogni k=1..4 controlla che tutti i coefficienti di
N_k(X0+u, Y0+z) in u,z siano positivi valutati a X0,Y0.
Segue N_k(x,y) >= N_k(X0,Y0) > 0 per x>=X0, y>=Y0.
"""

import argparse
import hashlib
import json

from flint import arb, ctx

SCHEMA = "f-shift-all"
VERSION = "1.0"

ctx.dps = 220


def canonical_hash(payload):
    body = {k: v for k, v in payload.items() if k != "sha256"}
    encoded = json.dumps(body, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--input", default="results/certificates/f_shift_all_030.json"
    )
    args = parser.parse_args()

    with open(args.input, encoding="utf-8") as f:
        payload = json.load(f)
    if payload.get("schema") != SCHEMA:
        raise SystemExit(f"schema inatteso: {payload.get('schema')!r}")
    if payload.get("version") != VERSION:
        raise SystemExit(f"versione inattesa: {payload.get('version')!r}")
    if canonical_hash(payload) != payload.get("sha256"):
        raise SystemExit("hash mismatch")

    x0 = arb(payload["x0"]["p"]) / arb(payload["x0"]["q"])
    y0 = arb.pi() * (4 * x0).exp()
    print(f"X0={x0}")
    print(f"Y0={y0}")

    for key in sorted(payload["polynomials"], key=int):
        poly = payload["polynomials"][key]
        min_value = None
        min_arg = None
        bad = 0
        for item in poly["coefficients"]:
            value = arb(0)
            for n, q, ay, ap in item["terms"]:
                value += (arb(n) / arb(q)) * y0**ay * arb.pi() ** ap
            if not (value > 0):
                bad += 1
                print(f"NON POSITIVO: k={key} u^{item['i']}z^{item['j']}")
            if min_value is None or value < min_value:
                min_value = value
                min_arg = (item["i"], item["j"])
        print(
            f"N_{key}: coeff={len(poly['coefficients'])} "
            f"non positivi={bad} min={min_value} "
            f"in u^{min_arg[0]}z^{min_arg[1]}"
        )
        if bad:
            raise SystemExit(f"N_{key} non certificato")

    print("ESITO: N_k(X0,Y0)>0 per k=1..4")


if __name__ == "__main__":
    main()
