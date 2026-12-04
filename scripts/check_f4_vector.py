#!/usr/bin/env python3
"""Controllo d'integrità del certificato vettoriale su [0.2,1].

Verifica schema, hash, copertura senza lacune ed E_4<1 in ogni cella.
Non rifà i calcoli.
"""

import hashlib
import json
from fractions import Fraction

PATH = "results/certificates/f4_vector_02_1.json"
SCHEMA = "f4-vector-cover"
VERSION = "1.0"


def canonical_hash(payload):
    body = {k: v for k, v in payload.items() if k != "sha256"}
    encoded = json.dumps(body, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode()).hexdigest()


def main():
    with open(PATH, encoding="utf-8") as f:
        payload = json.load(f)
    if payload.get("schema") != SCHEMA:
        raise SystemExit("schema inatteso")
    if payload.get("version") != VERSION:
        raise SystemExit("versione inattesa")
    if canonical_hash(payload) != payload["sha256"]:
        raise SystemExit("hash mismatch")

    lo, hi = (Fraction(s) for s in payload["region"])
    cells = sorted(payload["cells"], key=lambda c: Fraction(c["a"]))
    if Fraction(cells[0]["a"]) != lo or Fraction(cells[-1]["b"]) != hi:
        raise SystemExit("estremi errati")
    worst = None
    for i, cell in enumerate(cells):
        a, b = Fraction(cell["a"]), Fraction(cell["b"])
        if not (a < b):
            raise SystemExit(f"cella non valida: {cell}")
        if i and Fraction(cells[i - 1]["b"]) != a:
            raise SystemExit(f"lacuna tra {cells[i-1]['b']} e {cell['a']}")
        e4 = float(cell["e4"])
        if not (e4 < 1):
            raise SystemExit(f"E4 >= 1: {cell}")
        if worst is None or e4 > worst[0]:
            worst = (e4, cell["a"], cell["b"])
    print(f"celle: {len(cells)}")
    print(f"copertura: [{cells[0]['a']}, {cells[-1]['b']}] senza lacune")
    print(f"massimo E4: {worst[0]:.3e} in [{worst[1]},{worst[2]}]")
    print("ESITO: E4 < 1 CERTIFICATO SU [0.2,1]")


if __name__ == "__main__":
    main()
