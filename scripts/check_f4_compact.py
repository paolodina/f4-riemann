#!/usr/bin/env python3
"""Controllo d'integrità del certificato compatto [0.01,0.2].

Verifica schema, hash canonico, geometria delle celle, parametri,
provenienza (code_sha256 + commit + log) e ricalcola un campione di
celle con il generatore. La positività è controllata in Arb.
"""

import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path

from flint import arb

sys.path.insert(0, "scripts")
from certify_f4_compact import CODE_FILES, cell_lower
from certify_f4_local import tail_derivative_bounds
from provenance import code_sha256, code_sha256_at_commit

PATH = "results/certificates/f4_compact_001_02.json"
SCHEMA = "f4-compact-cover"
VERSION = "1.1"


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

    params = payload["parameters"]
    h = Fraction(params["h"])
    r = arb(params["r"])
    k = params["k"]
    n_theta = params["n_theta"]

    commit = payload["commit"]
    code_hash = payload["code_sha256"]
    if payload.get("dirty_code") is not False:
        raise SystemExit("dirty_code non false")
    if code_sha256(CODE_FILES) != code_hash:
        raise SystemExit("code_sha256 non corrisponde ai file correnti")
    if code_sha256_at_commit(commit, CODE_FILES) != code_hash:
        raise SystemExit("code_sha256 non corrisponde al commit dichiarato")
    log_path = Path(payload["source"])
    if not log_path.exists():
        raise SystemExit(f"log mancante: {log_path}")
    log_text = log_path.read_text(encoding="utf-8")
    if f"code_sha256={code_hash}" not in log_text:
        raise SystemExit("il log non contiene code_sha256")
    if f"commit={commit}" not in log_text:
        raise SystemExit("il log non contiene il commit")

    lo, hi = (Fraction(s) for s in payload["region"])
    cells = sorted(payload["cells"], key=lambda c: Fraction(c["a"]))
    if not cells:
        raise SystemExit("nessuna cella")
    if Fraction(cells[0]["a"]) != lo or Fraction(cells[-1]["b"]) != hi:
        raise SystemExit("estremi errati")
    worst = None
    for i, cell in enumerate(cells):
        a, b = Fraction(cell["a"]), Fraction(cell["b"])
        t0 = Fraction(cell["t0"])
        if b - a != 2 * h:
            raise SystemExit(f"larghezza errata: {cell}")
        if t0 != (a + b) / 2:
            raise SystemExit(f"t0 non centrato: {cell}")
        if i and Fraction(cells[i - 1]["b"]) != a:
            raise SystemExit(f"lacuna tra {cells[i-1]['b']} e {cell['a']}")
        low = arb(cell["lower"])
        rad = arb(cell["rad"])
        if not (low - rad > 0):
            raise SystemExit(f"lower non positivo: {cell}")
        if worst is None or low - rad < worst[0]:
            worst = (low - rad, cell)

    T = tail_derivative_bounds(n_theta, payload["region"][0], payload["region"][1])
    samples = [cells[0], worst[1]]
    for cell in samples:
        stored = arb(cell["lower"]) - arb(cell["rad"])
        recalc = cell_lower(arb(cell["t0"]), arb(params["h"]), r, k, n_theta, T)
        endpoint = recalc.lower()
        if not (endpoint >= stored):
            raise SystemExit(f"ricalcolo sotto il lower in {cell['t0']}")
        if not (
            (endpoint - stored).abs_upper()
            <= max(endpoint.abs_upper(), arb(1)) * arb("1e-30")
        ):
            raise SystemExit(f"ricalcolo non coerente in {cell['t0']}")

    print(f"celle: {len(cells)}")
    print(f"copertura: [{cells[0]['a']}, {cells[-1]['b']}] senza lacune")
    print(f"minimo lower: {min(float(c['lower']) for c in cells):.6e}")
    print(f"provenienza: commit {commit[:12]}  code {code_hash[:12]}")
    print("ESITO: f4(s)>0 CERTIFICATO SU [0.01,0.2]")


if __name__ == "__main__":
    main()
