#!/usr/bin/env python3
"""Controllo d'integrità del certificato vettoriale su [0.2,1].

Verifica schema, hash, geometria, parametri, provenienza (code_sha256,
commit, log, hash del certificato shift) e ricontrolla le celle con il
generatore.  `--full` ricontrolla tutte le 800 celle; il default
controlla prima, centrale, peggiore e ultima.

E_4 e' memorizzato come upper endpoint + margine di conversione, non
come midpoint + raggio; il controllo usa `e4_upper + e4_rad < 1`.
"""

import argparse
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
    SCHEMA,
    VERSION,
    cell_certificate,
    load_shift,
)
from provenance import code_sha256, code_sha256_at_commit

PATH = "results/certificates/f4_vector_02_1.json"
EXPECTED_REGION = ("0.2000", "1.0000")
EXPECTED_CELLS = 800
EXPECTED_PARAMS = {
    "h": "0.0005",
    "rho": "0.002",
    "rho2": "0.004",
    "J": 80,
    "narc": 30,
    "n_theta": 40,
}


def canonical_hash(payload):
    body = {k: v for k, v in payload.items() if k != "sha256"}
    encoded = json.dumps(body, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()

    with open(PATH, encoding="utf-8") as f:
        payload = json.load(f)
    if payload.get("schema") != SCHEMA:
        raise SystemExit("schema inatteso")
    if payload.get("version") != VERSION:
        raise SystemExit("versione inattesa")
    if canonical_hash(payload) != payload["sha256"]:
        raise SystemExit("hash mismatch")

    params = payload["parameters"]
    for key, expected in EXPECTED_PARAMS.items():
        if params.get(key) != expected:
            raise SystemExit(
                f"parametro {key}={params.get(key)!r} != {expected!r}"
            )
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
    if f"hash={payload['sha256']}" not in log_text:
        raise SystemExit("il log non contiene l'hash del certificato")
    for token in (
        f"h={params['h']}",
        f"rho={params['rho']}",
        f"rho2={params['rho2']}",
        f"J={params['J']}",
        f"narc={params['narc']}",
        f"n_theta={params['n_theta']}",
    ):
        if token not in log_text:
            raise SystemExit(
                f"il log non contiene il parametro {token!r}"
            )

    if list(payload["region"]) != list(EXPECTED_REGION):
        raise SystemExit(f"regione inattesa: {payload['region']}")
    cells = sorted(payload["cells"], key=lambda c: Fraction(c["a"]))
    if len(cells) != EXPECTED_CELLS:
        raise SystemExit(f"numero di celle inatteso: {len(cells)}")
    if not cells:
        raise SystemExit("nessuna cella")
    lo, hi = (Fraction(s) for s in payload["region"])
    if Fraction(cells[0]["a"]) != lo or Fraction(cells[-1]["b"]) != hi:
        raise SystemExit("estremi errati")

    x0, y0, data, loaded_shift_hash = load_shift(params["shift"])
    if loaded_shift_hash != shift_hash:
        raise SystemExit("shift_sha256 non corrisponde al file")

    worst = None
    for i, cell in enumerate(cells):
        a, b = Fraction(cell["a"]), Fraction(cell["b"])
        if b - a != 2 * h:
            raise SystemExit(f"larghezza errata: {cell}")
        if i and Fraction(cells[i - 1]["b"]) != a:
            raise SystemExit(f"lacuna tra {cells[i-1]['b']} e {cell['a']}")
        e4u = arb(cell["e4_upper"])
        rad = arb(cell["e4_rad"])
        if not (e4u >= 0 and rad >= 0):
            raise SystemExit(f"e4_upper/e4_rad negativi: {cell}")
        if not (e4u + rad < 1):
            raise SystemExit(f"E4 >= 1: {cell}")
        if worst is None or e4u + rad > worst[0]:
            worst = (e4u + rad, cell)

    if args.full:
        samples = cells
    else:
        samples = [cells[0], cells[len(cells) // 2], worst[1], cells[-1]]
    seen = set()
    for cell in samples:
        key = (cell["a"], cell["b"])
        if key in seen:
            continue
        seen.add(key)
        e4, _ = cell_certificate(
            cell["a"], cell["b"], data, x0, y0,
            SimpleNamespace(
                rho=params["rho"],
                rho2=params["rho2"],
                J=params["J"],
                narc=params["narc"],
                n_theta=params["n_theta"],
            ),
        )
        stored_upper = arb(cell["e4_upper"])
        stored_rad = arb(cell["e4_rad"])
        if not (e4.upper() <= stored_upper + stored_rad):
            raise SystemExit(f"e4 ricalcolato sopra il certificato in {cell}")

    print(f"celle: {len(cells)}")
    print(f"copertura: [{cells[0]['a']}, {cells[-1]['b']}] senza lacune")
    print(
        "massimo E4 (upper): "
        f"{float(worst[0].upper()):.3e} "
        f"in [{worst[1]['a']},{worst[1]['b']}]"
    )
    print(f"provenienza: commit {commit[:12]}  code {code_hash[:12]}")
    print(f"shift: {shift_hash[:12]}")
    print(
        f"ricontrollo: {'tutte le celle' if args.full else 'prima/centrale/peggiore/ultima'}"
    )
    print("ESITO: E4 < 1 CERTIFICATO SU [0.2,1]")


if __name__ == "__main__":
    main()
