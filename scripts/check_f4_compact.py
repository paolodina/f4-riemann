#!/usr/bin/env python3
"""Controllo d'integrità del certificato compatto [0.01,0.2].

Verifica schema, hash canonico, geometria, parametri, provenienza
(code_sha256 + commit + log) e ricontrolla le celle con il generatore.
Il default controlla prima, centrale, peggiore e ultima cella; `--full`
ricontrolla tutte le 190 celle. La positività e' controllata in Arb.
"""

import argparse
import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path

from flint import arb

sys.path.insert(0, "scripts")
from certify_f4_compact import CODE_FILES, SCHEMA, VERSION, cell_lower
from certify_f4_local import tail_derivative_bounds
from provenance import code_sha256, code_sha256_at_commit

PATH = "results/certificates/f4_compact_001_02.json"
EXPECTED_REGION = ("0.0100", "0.2000")
EXPECTED_CELLS = 190
EXPECTED_PARAMS = {
    "h": "0.0005",
    "r": "0.002",
    "k": 160,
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
    if f"hash={payload['sha256']}" not in log_text:
        raise SystemExit("il log non contiene l'hash del certificato")
    for token in (
        f"h={params['h']}",
        f"r={params['r']}",
        f"k={params['k']}",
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
        if not (rad >= 0):
            raise SystemExit(f"rad negativo: {cell}")
        if not (low - rad > 0):
            raise SystemExit(f"lower non positivo: {cell}")
        if worst is None or low - rad < worst[0]:
            worst = (low - rad, cell)

    T = tail_derivative_bounds(
        n_theta, payload["region"][0], payload["region"][1]
    )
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
        stored = arb(cell["lower"]) - arb(cell["rad"])
        recalc = cell_lower(
            arb(cell["t0"]), arb(params["h"]), r, k, n_theta, T
        )
        endpoint = recalc.lower()
        if not (endpoint >= stored):
            raise SystemExit(f"ricalcolo sotto il lower in {cell['t0']}")
        scale = max(
            endpoint.abs_upper(),
            stored.abs_upper(),
            arb("1e-100"),
        )
        if not ((endpoint - stored).abs_upper() <= scale * arb("1e-30")):
            raise SystemExit(f"ricalcolo non coerente in {cell['t0']}")

    min_lower = worst[0]
    print(f"celle: {len(cells)}")
    print(f"copertura: [{cells[0]['a']}, {cells[-1]['b']}] senza lacune")
    print(f"minimo lower garantito: {float(min_lower.lower()):.6e}")
    print(f"provenienza: commit {commit[:12]}  code {code_hash[:12]}")
    print(
        f"ricontrollo: {'tutte le celle' if args.full else 'prima/centrale/peggiore/ultima'}"
    )
    print("ESITO: f4(s)>0 CERTIFICATO SU [0.01,0.2]")


if __name__ == "__main__":
    main()
