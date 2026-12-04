#!/usr/bin/env python3
"""Verifica del certificato di dominanza [1,inf).

Controlla:
- schema, hash canonico, provenienza di costanti e dominanza;
- coerenza degli hash (shift, costanti) e copertura [Y1,1000] senza lacune;
- prodotto < 1 in ogni intervallo e coda y>=1000 < 1;
- ricalcolo delle costanti C_r, A_max, U, K, N4_00 dal codice e dallo
  shift, senza fidarsi dei valori memorizzati;
- ricalcolo di un campione di intervalli (primo, massimo, ultimo) e
  della coda.

Con `--tamper` esegue test negativi su copie in memoria: prodotto,
coda, lacuna, hash delle costanti o dello shift alterati devono essere
rifiutati.
"""

import argparse
import hashlib
import json
import sys
from math import comb

from flint import arb

sys.path.insert(0, "scripts")
import certify_dominance_constants as DC
import certify_dominance_t as D
from provenance import code_sha256, code_sha256_at_commit

CONST_PATH = "results/certificates/dominance_constants.json"
DOM_PATH = "results/certificates/dominance_cover.json"
SHIFT_PATH = "results/certificates/f_shift_all_030.json"
CONST_FILES = [
    "scripts/certify_dominance_constants.py",
    "scripts/certify_tail_e0.py",
    "scripts/provenance.py",
]
DOM_FILES = [
    "scripts/certify_dominance_t.py",
    "scripts/provenance.py",
]


def canonical_hash(payload):
    body = {k: v for k, v in payload.items() if k != "sha256"}
    encoded = json.dumps(body, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode()).hexdigest()


def close(a, b, rel="1e-40"):
    return (a - b).abs_upper() <= max(
        a.abs_upper(), b.abs_upper(), arb("1e-300")
    ) * arb(rel)


def check_provenance(payload, files, label):
    if payload.get("dirty_code") is not False:
        raise SystemExit(f"{label}: dirty_code non false")
    commit = payload["commit"]
    code_hash = payload["code_sha256"]
    if code_sha256(files) != code_hash:
        raise SystemExit(f"{label}: code_sha256 non corrisponde ai file")
    if code_sha256_at_commit(commit, files) != code_hash:
        raise SystemExit(f"{label}: code_sha256 non corrisponde al commit")
    with open(payload["source"], encoding="utf-8") as f:
        log = f.read()
    for token in (
        f"code_sha256={code_hash}",
        f"commit={commit}",
        f"hash={payload['sha256']}",
    ):
        if token not in log:
            raise SystemExit(f"{label}: log senza {token!r}")


def recompute_constants(shift):
    C = DC.C_values()
    Cmax = max(C).upper()
    A_max = DC.A_r_bounds().upper()
    box = [arb(0, 1) for _ in range(9)]
    f = box
    for _ in range(4):
        f = DC.laguerre_val(f)
    U = f[0].abs_upper()
    K = (U * A_max**16).upper()
    x0 = arb(3) / arb(10)
    y0 = arb.pi() * (4 * x0).exp()
    coeff00 = None
    for item in shift["polynomials"]["4"]["coefficients"]:
        if item["i"] == 0 and item["j"] == 0:
            coeff00 = item
            break
    N400 = arb(0)
    for n, q, ay, ap in coeff00["terms"]:
        N400 += (arb(n) / arb(q)) * y0**ay * arb.pi() ** ap
    return C, Cmax, A_max, U, K, N400


def product_for(a, b, Cmax, N400):
    M = D.M_vector(a, b)
    MM = M[:]
    for _ in range(4):
        MM = D.laguerre_majorant(MM)
    A = MM[0].upper()
    xhi = (b / arb.pi()).log() / 4
    base = (
        (arb(80) * xhi - arb(16) * b).exp()
        * N400
        / (arb(2) ** 25 * xhi**52)
    )
    eps = Cmax * (-3 * a).exp()
    return arb(16) * eps * (1 + eps) ** 15 * A / base


def validate_dominance(payload, const_hash, shift_hash):
    if payload.get("constants_sha256") != const_hash:
        raise SystemExit("constants_sha256 non corrisponde")
    if payload.get("shift_sha256") != shift_hash:
        raise SystemExit("shift_sha256 non corrisponde")
    intervals = payload["intervals"]
    if len(intervals) != 109:
        raise SystemExit("numero di intervalli inatteso")
    for i, cell in enumerate(intervals):
        if not (arb(cell["product_upper"]) < 1):
            raise SystemExit(f"prodotto >= 1 in {i}")
        if i and arb(intervals[i - 1]["b"]) != arb(cell["a"]):
            raise SystemExit(f"lacuna tra {i-1} e {i}")
    if not (arb(payload["max_product"]) < 1):
        raise SystemExit("max_product >= 1")
    if not (arb(payload["tail_upper"]) < 1):
        raise SystemExit("tail >= 1")
    if arb(intervals[-1]["b"]) != arb(1000):
        raise SystemExit("la copertura non arriva a y=1000")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--tamper", action="store_true")
    args = parser.parse_args()

    with open(CONST_PATH, encoding="utf-8") as f:
        const = json.load(f)
    with open(DOM_PATH, encoding="utf-8") as f:
        dom = json.load(f)
    with open(SHIFT_PATH, encoding="utf-8") as f:
        shift = json.load(f)

    if const.get("schema") != "f4-dominance-constants":
        raise SystemExit("schema costanti inatteso")
    if dom.get("schema") != "f4-dominance":
        raise SystemExit("schema dominanza inatteso")
    if canonical_hash(const) != const["sha256"]:
        raise SystemExit("hash costanti mismatch")
    if canonical_hash(dom) != dom["sha256"]:
        raise SystemExit("hash dominanza mismatch")
    if canonical_hash(shift) != shift["sha256"]:
        raise SystemExit("hash shift mismatch")
    check_provenance(const, CONST_FILES, "costanti")
    check_provenance(dom, DOM_FILES, "dominanza")
    if const.get("shift_sha256") != shift["sha256"]:
        raise SystemExit("shift_sha256 delle costanti errato")

    C, Cmax, A_max, U, K, N400 = recompute_constants(shift)
    for i, value in enumerate(C):
        if not close(arb(const["C"][i]), value):
            raise SystemExit(f"C_{i} non riproduce il certificato")
    for key, value in (
        ("C_max", Cmax),
        ("A_max", A_max),
        ("U", U),
        ("K", K),
        ("N4_00", N400),
    ):
        if not close(arb(const[key]), value):
            raise SystemExit(f"{key} non riproduce il certificato")

    validate_dominance(dom, const["sha256"], shift["sha256"])

    cells = dom["intervals"]
    worst = max(cells, key=lambda c: arb(c["product_upper"]))
    samples = [cells[0], worst, cells[-1]]
    Cmax_json = arb(const["C_max"])
    N400_json = arb(const["N4_00"])
    for cell in samples:
        a, b = arb(cell["a"]), arb(cell["b"])
        prod = product_for(a, b, Cmax_json, N400_json)
        stored = arb(cell["product_upper"])
        if not close(prod, stored, "1e-20"):
            raise SystemExit(f"prodotto non riprodotto in [{a},{b}]")

    tail = (
        arb(const["K"])
        * arb(2) ** 25
        / N400_json
        * arb(1000) ** 144
        * arb(1000).log() ** 52
        * arb(16)
        * Cmax_json
        * (-3 * arb(1000)).exp()
    )
    if not close(tail, arb(dom["tail_upper"]), "1e-20"):
        raise SystemExit("coda non riprodotta")

    if args.tamper:
        bad = json.loads(json.dumps(dom))
        bad["intervals"][0]["product_upper"] = "2"
        try:
            validate_dominance(bad, const["sha256"], shift["sha256"])
        except SystemExit:
            pass
        else:
            raise SystemExit("tamper prodotto non rilevato")
        bad = json.loads(json.dumps(dom))
        bad["tail_upper"] = "2"
        try:
            validate_dominance(bad, const["sha256"], shift["sha256"])
        except SystemExit:
            pass
        else:
            raise SystemExit("tamper coda non rilevato")
        bad = json.loads(json.dumps(dom))
        bad["intervals"].pop(5)
        try:
            validate_dominance(bad, const["sha256"], shift["sha256"])
        except SystemExit:
            pass
        else:
            raise SystemExit("tamper lacuna non rilevato")
        try:
            validate_dominance(dom, "00" * 32, shift["sha256"])
        except SystemExit:
            pass
        else:
            raise SystemExit("tamper hash costanti non rilevato")
        try:
            validate_dominance(dom, const["sha256"], "00" * 32)
        except SystemExit:
            pass
        else:
            raise SystemExit("tamper hash shift non rilevato")
        print("tamper test: ok")

    print(f"intervalli: {len(cells)}")
    print(f"massimo prodotto: {dom['max_product']}")
    print(f"coda y>=1000: {dom['tail']}")
    print(f"provenienza: costanti {const['sha256'][:12]}  dominanza {dom['sha256'][:12]}")
    print("ESITO: DOMINANZA CERTIFICATA SU [1,+inf)")


if __name__ == "__main__":
    main()
