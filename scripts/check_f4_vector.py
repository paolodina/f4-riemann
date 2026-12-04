#!/usr/bin/env python3
"""Controllo d'integrità del certificato vettoriale su [0.2,1].

Verifica schema, hash, geometria, parametri, provenienza (code_sha256,
commit, log, hash del certificato shift) e ricalcola un campione di
celle con il generatore. E_4<1 è controllato in Arb.
"""

import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path
from types import SimpleNamespace

from flint import arb

sys.path.insert(0, "scripts")
from certify_vector_cover import (
    CODE_FILES,
    cell_certificate,
    load_shift,
)
from provenance import code_sha256, code_sha256_at_commit

PATH = "results/certificates/f4_vector_02_1.json"
SCHEMA = "f4-vector-cover"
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
    commit = payload["commit"]
    code_hash = payload["code_sha256"]
    shift_hash = payload["shift_sha256"]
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
    if f"sha256={shift_hash}" not in log_text:
        raise SystemExit("il log non contiene l'hash dello shift")

    x0, y0, data, loaded_shift_hash = load_shift(params["shift"])
    if loaded_shift_hash != shift_hash:
        raise SystemExit("shift_sha256 non corrisponde al file")

    lo, hi = (Fraction(s) for s in payload["region"])
    cells = sorted(payload["cells"], key=lambda c: Fraction(c["a"]))
    if not cells:
        raise SystemExit("nessuna cella")
    if Fraction(cells[0]["a"]) != lo or Fraction(cells[-1]["b"]) != hi:
        raise SystemExit("estremi errati")
    worst = None
    for i, cell in enumerate(cells):
        a, b = Fraction(cell["a"]), Fraction(cell["b"])
        if b - a != 2 * h:
            raise SystemExit(f"larghezza errata: {cell}")
        if i and Fraction(cells[i - 1]["b"]) != a:
            raise SystemExit(f"lacuna tra {cells[i-1]['b']} e {cell['a']}")
        e4 = arb(cell["e4"])
        rad = arb(cell["e4_rad"])
        if not (e4 + rad < 1):
            raise SystemExit(f"E4 >= 1: {cell}")
        if worst is None or e4 > worst[0]:
            worst = (e4, cell)

    args = SimpleNamespace(
        rho=params["rho"],
        rho2=params["rho2"],
        J=params["J"],
        narc=params["narc"],
        n_theta=params["n_theta"],
    )
    for cell in [cells[0], cells[-1]]:
        e4, _ = cell_certificate(
            cell["a"], cell["b"], data, x0, y0, args
        )
        stored = arb(cell["e4"])
        if not (
            (e4 - stored).abs_upper()
            <= max(e4.abs_upper(), arb(1)) * arb("1e-20")
        ):
            raise SystemExit(f"ricalcolo non coerente in {cell['a']}")

    print(f"celle: {len(cells)}")
    print(f"copertura: [{cells[0]['a']}, {cells[-1]['b']}] senza lacune")
    print(f"massimo E4: {float(worst[0]):.3e} in [{worst[1]['a']},{worst[1]['b']}]")
    print(f"provenienza: commit {commit[:12]}  code {code_hash[:12]}")
    print(f"shift: {shift_hash[:12]}")
    print("ESITO: E4 < 1 CERTIFICATO SU [0.2,1]")


if __name__ == "__main__":
    main()
