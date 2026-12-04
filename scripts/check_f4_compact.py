#!/usr/bin/env python3
"""Controllo d'integrità della copertura di [0.01,0.2] con f4(s)>0.

Legge results/certificates/f4_compact_001_02.json, verifica schema, hash,
celle contigue, estremi [0.01,0.2] e lower bound positivo in ogni cella.
Non rifà i calcoli: assembla i 190 certificati locali.
"""

import hashlib
import json
from fractions import Fraction

PATH = "results/certificates/f4_compact_001_02.json"
SCHEMA = "f4-compact-cover"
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
    if canonical_hash(payload) != payload["sha256"]:
        raise SystemExit("hash mismatch")

    lo, hi = (Fraction(s) for s in payload["region"])
    cells = sorted(payload["cells"], key=lambda c: Fraction(c["a"]))
    if not cells:
        raise SystemExit("nessuna cella")
    if Fraction(cells[0]["a"]) != lo:
        raise SystemExit(f"inizio {cells[0]['a']} != {lo}")
    if Fraction(cells[-1]["b"]) != hi:
        raise SystemExit(f"fine {cells[-1]['b']} != {hi}")

    minlower = None
    for i, cell in enumerate(cells):
        a, b = Fraction(cell["a"]), Fraction(cell["b"])
        if not (a < b):
            raise SystemExit(f"cella non valida: {cell}")
        if i and Fraction(cells[i - 1]["b"]) != a:
            raise SystemExit(f"lacuna tra {cells[i-1]} e {cell}")
        # lower e' un endpoint inferiore decimale; rad e' il margine di
        # conversione. Il bound garantito e' lower - rad.
        if not (float(cell["lower"]) - float(cell["rad"]) > 0):
            raise SystemExit(f"lower non positivo: {cell}")
        if minlower is None or float(cell["lower"]) < minlower:
            minlower = float(cell["lower"])

    print(f"celle: {len(cells)}")
    print(f"copertura: [{cells[0]['a']}, {cells[-1]['b']}] senza lacune")
    print(f"minimo lower: {minlower:.6e}")
    print("ESITO: f4(s)>0 CERTIFICATO SU [0.01,0.2]")


if __name__ == "__main__":
    main()
