#!/usr/bin/env python3
"""Controllo d'integrità della copertura certificata di [0.2,1].

Legge results/certificates/tail_cover_02_1.json, verifica schema, hash,
celle ordinate, copertura senza lacune o sovrapposizioni, ed E_4<1.
Non rifà i calcoli: è un assemblatore/audit dei certificati locali.
"""

import hashlib
import json
from fractions import Fraction

PATH = "results/certificates/tail_cover_02_1.json"
SCHEMA = "tail-cover"
VERSION = "1.0"


def canonical_hash(payload):
    body = {k: v for k, v in payload.items() if k != "sha256"}
    encoded = json.dumps(body, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode()).hexdigest()


def main():
    with open(PATH, encoding="utf-8") as f:
        payload = json.load(f)

    if payload.get("schema") != SCHEMA:
        raise SystemExit(f"schema inatteso: {payload.get('schema')!r}")
    if payload.get("version") != VERSION:
        raise SystemExit(f"versione inattesa: {payload.get('version')!r}")

    expected = payload["sha256"]
    actual = canonical_hash(payload)
    if expected != actual:
        raise SystemExit(f"hash mismatch: {expected} != {actual}")

    lo, hi = (Fraction(s) for s in payload["region"])
    cells = sorted(payload["cells"], key=lambda c: Fraction(c["a"]))

    if not cells:
        raise SystemExit("nessuna cella")

    if Fraction(cells[0]["a"]) != lo:
        raise SystemExit(f"inizio copertura {cells[0]['a']} != {lo}")
    if Fraction(cells[-1]["b"]) != hi:
        raise SystemExit(f"fine copertura {cells[-1]['b']} != {hi}")

    worst = Fraction(0)
    for i, cell in enumerate(cells):
        a, b = Fraction(cell["a"]), Fraction(cell["b"])
        if not (a < b):
            raise SystemExit(f"cella non valida: {cell}")
        if i and Fraction(cells[i - 1]["b"]) != a:
            raise SystemExit(
                f"lacuna o sovrapposizione tra {cells[i - 1]} e {cell}"
            )
        e4 = Fraction(cell["e4_upper"])
        if not (e4 < 1):
            raise SystemExit(f"E_4 >= 1 nella cella {cell}")
        if e4 > worst:
            worst = e4

    print(f"celle: {len(cells)}")
    print(f"copertura: [{cells[0]['a']}, {cells[-1]['b']}] senza lacune")
    print(f"massimo E_4: {worst} = {float(worst):.6e}")
    print("ESITO: COPERTURA CERTIFICATA")


if __name__ == "__main__":
    main()
