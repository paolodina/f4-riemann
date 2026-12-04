#!/usr/bin/env python3
"""Controllo del certificato di copertura adattiva su [0,0.01].

Verifica schema, hash canonico, provenienza (code_sha256, commit, log),
parametri, foglie ordinate e contigue, lower positivi e copertura di
[0,T]. Non ricontrolla la matematica delle foglie: quella dipende dal
generatore e dal maggiorante M4 (vedi docs/TRUSTED_CORE.md).
"""

import argparse
import hashlib
import json
import sys

from flint import arb, ctx

sys.path.insert(0, "scripts")
from provenance import code_sha256, code_sha256_at_commit

ctx.dps = 200

PATH = "results/certificates/f4_near_zero_cover.json"
CODE_FILES = [
    "scripts/certify_f4_near_zero_cover.py",
    "scripts/provenance.py",
]
SCHEMA = "f4-near-zero-cover"
VERSION = "1.0"
T_EXPECTED = arb("0.01")
EXPECTED_PARAMS = {
    "dps": 800,
    "K": 160,
    "N_THETA": 50,
    "N_CAUCHY": 100,
    "MAX_DEPTH": 20,
}


def canonical_hash(payload):
    body = {k: v for k, v in payload.items() if k != "sha256"}
    encoded = json.dumps(body, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode()).hexdigest()


def close(a, b, rel="1e-50"):
    return (a - b).abs_upper() <= max(
        a.abs_upper(), b.abs_upper()
    ) * arb(rel)


def check_provenance(payload):
    if payload.get("dirty_code") is not False:
        raise SystemExit("dirty_code non false")
    commit = payload["commit"]
    code_hash = payload["code_sha256"]
    if code_sha256(CODE_FILES) != code_hash:
        raise SystemExit("code_sha256 non corrisponde ai file")
    if code_sha256_at_commit(commit, CODE_FILES) != code_hash:
        raise SystemExit("code_sha256 non corrisponde al commit")
    with open(payload["source"], encoding="utf-8") as f:
        log = f.read()
    for token in (
        f"code_sha256={code_hash}",
        f"commit={commit}",
        f"hash={payload['sha256']}",
    ):
        if token not in log:
            raise SystemExit(f"log senza {token!r}")


def validate(payload):
    if payload.get("schema") != SCHEMA:
        raise SystemExit("schema inatteso")
    if payload.get("version") != VERSION:
        raise SystemExit("versione inattesa")
    if canonical_hash(payload) != payload["sha256"]:
        raise SystemExit("hash canonico mismatch")

    params = payload.get("parameters", {})
    for key, expected in EXPECTED_PARAMS.items():
        if params.get(key) != expected:
            raise SystemExit(f"parametro {key} inatteso")
    if not close(arb(params["T"]), T_EXPECTED):
        raise SystemExit("T inatteso")

    M_s = arb(payload["M_s"])
    M4 = arb(payload["M4"])
    if not (M_s > 0 and M4 > 0):
        raise SystemExit("M_s o M4 non positivi")
    stages = payload.get("M4_stages", [])
    if len(stages) != 4:
        raise SystemExit("numero di stadi M4 inatteso")
    for j, item in enumerate(stages, start=1):
        if item.get("stage") != j:
            raise SystemExit("stadio M4 fuori ordine")
        if not (arb(item["bound"]) > 0):
            raise SystemExit("bound di stadio non positivo")
    if not close(arb(stages[-1]["bound"]), M4, "1e-40"):
        raise SystemExit("M4 non corrisponde all'ultimo stadio")

    leaves = payload["leaves"]
    if len(leaves) != payload["count"]:
        raise SystemExit("count non corrisponde alle foglie")
    if not leaves:
        raise SystemExit("nessuna foglia")

    prev_b = None
    min_stored = None
    for i, leaf in enumerate(leaves):
        a = arb(leaf["a"])
        b = arb(leaf["b"])
        lower = arb(leaf["lower"])
        if not (a < b):
            raise SystemExit(f"foglia non valida in {i}")
        if not (lower > 0):
            raise SystemExit(f"lower non positivo in {i}")
        if i == 0 and not (a <= 0):
            raise SystemExit("la prima foglia non copre 0")
        if i and not (prev_b >= a):
            raise SystemExit(f"lacuna tra {i-1} e {i}")
        prev_b = b
        if min_stored is None or lower < min_stored:
            min_stored = lower

    if not (prev_b >= T_EXPECTED):
        raise SystemExit("la copertura non arriva a T")
    stored_min = arb(payload["min_lower"])
    if not close(stored_min, min_stored, "1e-40"):
        raise SystemExit("min_lower non corrisponde al minimo")
    return len(leaves), min_stored


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--tamper", action="store_true")
    args = parser.parse_args()

    with open(PATH, encoding="utf-8") as f:
        payload = json.load(f)
    check_provenance(payload)
    count, minimum = validate(payload)

    if args.tamper:
        bad = json.loads(json.dumps(payload))
        bad["leaves"][0]["lower"] = "-1"
        try:
            validate(bad)
        except SystemExit:
            pass
        else:
            raise SystemExit("tamper lower negativo non rilevato")

        bad = json.loads(json.dumps(payload))
        bad["leaves"].pop()
        try:
            validate(bad)
        except SystemExit:
            pass
        else:
            raise SystemExit("tamper foglia mancante non rilevato")

        bad = json.loads(json.dumps(payload))
        if len(bad["leaves"]) > 1:
            a = arb(bad["leaves"][0]["b"]) + arb("1e-20")
            bad["leaves"][1]["a"] = a.str(60, radius=False)
        try:
            validate(bad)
        except SystemExit:
            pass
        else:
            raise SystemExit("tamper lacuna non rilevato")

        bad = json.loads(json.dumps(payload))
        bad["min_lower"] = "0"
        try:
            validate(bad)
        except SystemExit:
            pass
        else:
            raise SystemExit("tamper min_lower non rilevato")

        bad = json.loads(json.dumps(payload))
        bad["parameters"]["dps"] = 200
        try:
            validate(bad)
        except SystemExit:
            pass
        else:
            raise SystemExit("tamper parametri non rilevato")

        bad = json.loads(json.dumps(payload))
        bad["sha256"] = "00" * 32
        try:
            validate(bad)
        except SystemExit:
            pass
        else:
            raise SystemExit("tamper hash non rilevato")
        print("tamper test: ok")

    print(f"foglie: {count}")
    print(f"copertura: [0, {payload['parameters']['T']}]")
    print(f"minimo lower: {minimum}")
    print(
        f"provenienza: commit {payload['commit'][:12]}  "
        f"code {payload['code_sha256'][:12]}"
    )
    print(f"ESITO: COPERTURA ADATTIVA CERTIFICATA SU [0,0.01]")


if __name__ == "__main__":
    main()
