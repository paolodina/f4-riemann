#!/usr/bin/env python3
"""Verifica il certificato P4>0 caricando i coefficienti shiftati da JSON.

Questo script usa solo python-flint (Arb): non importa SymPy. Il file JSON e'
prodotto da `scripts/export_p4_shift.py`, separato per il trust model.
Controlla schema, versione e SHA-256 prima di valutare i coefficienti.
"""

import argparse
import hashlib
import json

from flint import arb, ctx

SCHEMA = "p4-shift-coefficients"
VERSION = "1.0"

ctx.dps = 220
PI = arb.pi()


def canonical_hash(items):
    payload = json.dumps(items, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def load_coefficients(path):
    with open(path, encoding="utf-8") as f:
        payload = json.load(f)
    if payload.get("schema") != SCHEMA:
        raise SystemExit(f"schema inatteso: {payload.get('schema')!r}")
    if payload.get("version") != VERSION:
        raise SystemExit(f"versione inattesa: {payload.get('version')!r}")
    items = payload["coefficients"]
    expected = payload["sha256"]
    actual = canonical_hash(items)
    if expected != actual:
        raise SystemExit(
            f"hash mismatch: file={expected}, ricalcolato={actual}"
        )
    return items, actual


def verify(items, label):
    Xv = (arb(1) / arb(5)).sqrt()
    Yv = PI * (4 * Xv).exp()

    total = 0
    bad = 0
    min_lower = None
    min_arg = None

    for item in items:
        i, j = item["i"], item["j"]
        value = arb(0)
        for n, q, ax, ay, ap in item["terms"]:
            value += (arb(n) / arb(q)) * Xv**ax * Yv**ay * PI**ap
        total += 1
        lo = value.lower()
        if lo > 0:
            if min_lower is None or lo < min_lower:
                min_lower = lo
                min_arg = (i, j)
        else:
            bad += 1
            print(f"NON POSITIVO: u^{i} z^{j}: {value}")

    print(f"sorgente: {label}")
    print(f"coefficienti controllati: {total}")
    print(f"coefficienti non positivi: {bad}")
    if min_lower is not None:
        print(f"minimo lower bound: {min_lower}")
        print(f"al monomio u^{min_arg[0]} z^{min_arg[1]}")
    print("ESITO:", "CERTIFICATO" if bad == 0 else "NON CERTIFICATO")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--coefficients",
        metavar="PATH",
        default="results/certificates/p4_shift_coefficients.json",
    )
    args = parser.parse_args()
    items, digest = load_coefficients(args.coefficients)
    verify(items, f"file {args.coefficients} (sha256 {digest})")


if __name__ == "__main__":
    main()
