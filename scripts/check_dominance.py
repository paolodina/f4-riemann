#!/usr/bin/env python3
"""Verifica del certificato di dominanza [1,inf).

Controlla:
- schema, versione, hash canonico e provenienza di costanti e dominanza;
- provenienza/identita' dello shift tramite load_shift;
- copertura esatta [Y1,1000] con gli intervalli di D.partition();
- Y1 = pi e^4 (con margine di arrotondamento diretto);
- ricalcolo di TUTTI i 109 prodotti e della coda, con positività,
  product_upper coerente e <1;
- coerenza di max_product e tail_upper con il ricalcolo;
- ricalcolo delle costanti C_r, PR_r, A_max, U, U_S, K, N4_00 dal
  codice e dallo shift.

Con `--tamper` esegue test negativi aggiuntivi in memoria.
"""

import argparse
import hashlib
import json
import sys
from math import comb

from flint import arb, ctx

sys.path.insert(0, "scripts")
import certify_dominance_constants as DC
import certify_dominance_t as D
from certify_vector_cover import load_shift
from provenance import code_sha256, code_sha256_at_commit

# I certificati di dominanza sono stati generati a dps=200; il checker
# deve usare la stessa precisione per riprodurre i bound memorizzati.
ctx.dps = 200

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


def recompute_constants(shift_data, x0, y0):
    C = DC.C_values()
    Cmax = max(C).upper()
    A_max = DC.A_r_bounds().upper()
    box = [arb(0, 1) for _ in range(9)]
    f = box
    for _ in range(4):
        f = DC.laguerre_val(f)
    U = f[0].abs_upper()
    U_S = DC.U_S_bound().upper()
    K = (U_S * A_max**16).upper()
    PR, PR_max, PR_finite_max, PR_tail_max = DC.product_rule_values(C)
    if PR_max > Cmax:
        Cmax = PR_max
    coeff00 = next(
        co for i, j, co in shift_data[4] if i == 0 and j == 0
    )
    N400 = coeff00
    return (
        C, Cmax, A_max, U, U_S, K, N400,
        PR, PR_max, PR_finite_max, PR_tail_max,
    )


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


def tail_for(Cmax, K, N400):
    y0 = arb(1000)
    logy = y0.log()
    eps = Cmax * (-3 * y0).exp()
    return (
        K
        * arb(2) ** 25
        / N400
        * y0**144
        * logy**52
        * arb(16)
        * eps
        * (1 + eps) ** 15
    )


def validate_dominance(payload, const, shift_hash, Cmax, N400):
    if payload.get("schema") != "f4-dominance":
        raise SystemExit("schema dominanza inatteso")
    if payload.get("version") != "1.0":
        raise SystemExit("versione dominanza inattesa")
    if payload.get("constants_sha256") != const["sha256"]:
        raise SystemExit("constants_sha256 non corrisponde")
    if payload.get("shift") != const.get("shift"):
        raise SystemExit("path dello shift non corrisponde")
    if payload.get("shift_sha256") != shift_hash:
        raise SystemExit("shift_sha256 non corrisponde")

    # Y1 e partizione esatta.
    y1 = D.Y1
    if not close(arb(payload["Y1"]), y1, "1e-50"):
        raise SystemExit("Y1 della dominanza non corrisponde a pi e^4")
    if not close(arb(const["Y1"]), y1, "1e-50"):
        raise SystemExit("Y1 delle costanti non corrisponde a pi e^4")
    intervals = payload["intervals"]
    partition = D.partition()
    if len(intervals) != len(partition) or len(intervals) != 109:
        raise SystemExit("numero di intervalli inatteso")
    for i, (cell, (pa, pb)) in enumerate(zip(intervals, partition)):
        a = arb(cell["a"])
        b = arb(cell["b"])
        if not (a < b):
            raise SystemExit(f"intervallo non valido in {i}: {cell}")
        if not close(a, pa, "1e-50"):
            raise SystemExit(f"estremo a inatteso in {i}: {cell}")
        if not close(b, pb, "1e-50"):
            raise SystemExit(f"estremo b inatteso in {i}: {cell}")
        if i and not close(arb(intervals[i - 1]["b"]), a, "1e-50"):
            raise SystemExit(f"lacuna tra {i-1} e {i}")
        if i == 0 and not (a <= y1):
            raise SystemExit("il primo intervallo non copre Y1")
        if i == len(intervals) - 1 and not (b >= arb(1000)):
            raise SystemExit("la copertura non arriva a y=1000")

    max_recalc = None
    for i, cell in enumerate(intervals):
        a = arb(cell["a"])
        b = arb(cell["b"])
        prod = product_for(a, b, Cmax, N400)
        if not (prod > 0):
            raise SystemExit(f"prodotto non positivo in {i}")
        if not (prod.upper() < 1):
            raise SystemExit(f"prodotto >= 1 in {i}")
        stored = arb(cell["product_upper"])
        if not (stored > 0):
            raise SystemExit(f"product_upper non positivo in {i}")
        if not (stored >= prod.upper() * (1 - arb("1e-20"))):
            raise SystemExit(f"product_upper sotto il ricalcolo in {i}")
        if max_recalc is None or prod.upper() > max_recalc:
            max_recalc = prod.upper()

    max_stored = arb(payload["max_product"])
    if not (max_stored > 0 and max_stored < 1):
        raise SystemExit("max_product non positivo o >= 1")
    if not close(max_stored, max_recalc, "1e-20"):
        raise SystemExit("max_product non corrisponde al ricalcolo")

    tail = tail_for(Cmax, arb(const["K"]), N400)
    if not (tail > 0 and tail.upper() < 1):
        raise SystemExit("coda non positiva o >= 1")
    tail_stored = arb(payload["tail_upper"])
    if not (tail_stored > 0 and tail_stored < 1):
        raise SystemExit("tail_upper non positivo o >= 1")
    if not close(tail_stored, tail.upper(), "1e-20"):
        raise SystemExit("tail_upper non corrisponde al ricalcolo")
    return max_recalc, tail.upper()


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
    if const.get("version") != "1.0":
        raise SystemExit("versione costanti inattesa")
    if canonical_hash(const) != const["sha256"]:
        raise SystemExit("hash costanti mismatch")
    if canonical_hash(dom) != dom["sha256"]:
        raise SystemExit("hash dominanza mismatch")
    if canonical_hash(shift) != shift["sha256"]:
        raise SystemExit("hash shift mismatch")
    check_provenance(const, CONST_FILES, "costanti")
    check_provenance(dom, DOM_FILES, "dominanza")

    # load_shift verifica schema/versione/provenienza/identita' dello
    # shift, inclusa l'identita' in X0.
    x0, y0, shift_data, shift_hash = load_shift(SHIFT_PATH)
    if const.get("shift_sha256") != shift_hash:
        raise SystemExit("shift_sha256 delle costanti errato")

    (C, Cmax, A_max, U, U_S, K, N400,
     PR, PR_max, PR_finite_max, PR_tail_max) = recompute_constants(
        shift_data, x0, y0
    )
    for i, value in enumerate(C):
        if not close(arb(const["C"][i]), value):
            raise SystemExit(f"C_{i} non riproduce il certificato")
    for i, value in enumerate(PR):
        if not close(arb(const["PR"][i]), value):
            raise SystemExit(f"PR_{i} non riproduce il certificato")
    for key, value in (
        ("C_max", Cmax),
        ("A_max", A_max),
        ("U", U),
        ("U_S", U_S),
        ("K", K),
        ("N4_00", N400),
        ("PR_max", PR_max),
        ("PR_finite_max", PR_finite_max),
        ("PR_tail_max", PR_tail_max),
    ):
        stored = arb(const[key])
        if not (stored > 0):
            raise SystemExit(f"{key} non positivo")
        if not close(stored, value):
            raise SystemExit(f"{key} non riproduce il certificato")
    if not close(arb(const["K"]), (arb(const["U_S"]) * A_max**16).upper()):
        raise SystemExit("K non e' U_S A_max^16")

    max_prod, tail = validate_dominance(
        dom, const, shift_hash, Cmax, N400
    )

    if args.tamper:
        bad = json.loads(json.dumps(dom))
        bad["intervals"][0]["a"] = "500." + "0" * 59
        try:
            validate_dominance(bad, const, shift_hash, Cmax, N400)
        except SystemExit:
            pass
        else:
            raise SystemExit("tamper copertura iniziale non rilevato")

        bad = json.loads(json.dumps(dom))
        bad["intervals"][50]["product_upper"] = "0"
        try:
            validate_dominance(bad, const, shift_hash, Cmax, N400)
        except SystemExit:
            pass
        else:
            raise SystemExit("tamper prodotto intermedio non rilevato")

        bad = json.loads(json.dumps(dom))
        bad["intervals"][50]["product_upper"] = "-1"
        try:
            validate_dominance(bad, const, shift_hash, Cmax, N400)
        except SystemExit:
            pass
        else:
            raise SystemExit("tamper prodotto negativo non rilevato")

        bad = json.loads(json.dumps(dom))
        bad["max_product"] = "0.5"
        try:
            validate_dominance(bad, const, shift_hash, Cmax, N400)
        except SystemExit:
            pass
        else:
            raise SystemExit("tamper max_product non rilevato")

        bad = json.loads(json.dumps(dom))
        bad["tail_upper"] = "2"
        try:
            validate_dominance(bad, const, shift_hash, Cmax, N400)
        except SystemExit:
            pass
        else:
            raise SystemExit("tamper coda non rilevato")

        bad = json.loads(json.dumps(dom))
        bad["intervals"].pop(5)
        try:
            validate_dominance(bad, const, shift_hash, Cmax, N400)
        except SystemExit:
            pass
        else:
            raise SystemExit("tamper lacuna non rilevato")

        try:
            validate_dominance(
                dom, const, "00" * 32, Cmax, N400
            )
        except SystemExit:
            pass
        else:
            raise SystemExit("tamper hash shift non rilevato")
        print("tamper test: ok")

    print(f"intervalli: {len(dom['intervals'])}")
    print(f"massimo prodotto ricalcolato: {max_prod}")
    print(f"coda ricalcolata: {tail}")
    print(
        f"provenienza: costanti {const['sha256'][:12]}  "
        f"dominanza {dom['sha256'][:12]}"
    )
    print("ESITO: DOMINANZA CERTIFICATA SU [1,+inf)")


if __name__ == "__main__":
    main()
