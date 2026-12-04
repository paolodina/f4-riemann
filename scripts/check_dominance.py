#!/usr/bin/env python3
"""Verifica del certificato di dominanza [1,inf) (post-REVIEW_05).

Controlla:
- schema, versione, hash canonico e provenienza di costanti e dominanza;
- provenienza/identita' dello shift tramite load_shift;
- copertura esatta [Y1,1000] con D.partition(), senza lacune anche
  infinitesime;
- Y1 = pi e^4;
- ricalcolo di TUTTI i 109 prodotti sui veri estremi della partizione,
  con product_upper/ max_product / tail_upper direzionali e <1;
- monotonia della coda a y=1000;
- costanti C_r, PR_r, A_max, U, U_S, K, N4_00 con direzione
  (upper per C/PR/A/U/U_S/K, lower per N4_00).

Con `--tamper` esegue test negativi aggiuntivi.

Nota: il checker riesegue le funzioni dei generatori (`C_values`,
`product_rule_values`, `M_vector`); non e' una derivazione indipendente,
ma una ri-esecuzione del generatore sui dati e sulla partizione esatti.
La griglia PR usa `math.exp` in float come il generatore: il checker
presuppone la stessa libm e non e' portabile a piattaforme diverse.
"""

import argparse
import hashlib
import json
import os
import sys
import tempfile

from flint import arb, ctx

sys.path.insert(0, "scripts")
import certify_dominance_constants as DC
import certify_dominance_t as D
from certify_vector_cover import load_shift
from provenance import code_sha256, code_sha256_at_commit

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


def close(a, b, rel="1e-50"):
    # Confronto relativo puro: nessun floor assoluto, altrimenti i
    # prodotti molto piccoli (fino a ~1e-1280) passerebbero sempre.
    return (a - b).abs_upper() <= max(
        a.abs_upper(), b.abs_upper()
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
    Cmax = max(C)
    A_max = DC.A_r_bounds()
    box = [arb(0, 1) for _ in range(9)]
    f = box
    for _ in range(4):
        f = DC.laguerre_val(f)
    U = f[0].abs_upper()
    U_S_c = DC.U_S_computed()
    U_S = DC.U_S_bound()
    K = (U_S * A_max**16).upper()
    PR, PR_max, PR_finite_max, PR_tail_max, Bmax = (
        DC.product_rule_values(C)
    )
    if PR_max > Cmax:
        Cmax = PR_max
    coeff00 = next(
        co for i, j, co in shift_data[4] if i == 0 and j == 0
    )
    N400 = coeff00
    return (
        C, Cmax, A_max, U, U_S_c, U_S, K, N400,
        PR, PR_max, PR_finite_max, PR_tail_max, Bmax,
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


def tail_for(Bmax, K, N400, log_power):
    y0 = arb(1000)
    logy = y0.log()
    eps0 = Bmax * (-3 * y0).exp()
    # eps(y) <= Bmax e^{-3y}(log y)^8 <= eps0 (log y0)^8 = eps_max;
    # il fattore (1+eps)^15 va quindi maggiorato con eps_max, non con
    # eps0. La differenza e' ~1e-1272 relativa, ma il conto sia esplicito.
    eps_max = eps0 * logy**8
    return (
        K
        * arb(2) ** 25
        / N400
        * y0**144
        * logy**log_power
        * arb(16)
        * eps0
        * (1 + eps_max) ** 15
    )


def validate_dominance(
    payload, const, shift_hash, Cmax, K, Bmax, N400, log_power
):
    if payload.get("schema") != "f4-dominance":
        raise SystemExit("schema dominanza inatteso")
    if payload.get("version") != "1.0":
        raise SystemExit("versione dominanza inattesa")
    if payload.get("constants") != CONST_PATH:
        raise SystemExit("path delle costanti inatteso")
    if payload.get("constants_sha256") != const["sha256"]:
        raise SystemExit("constants_sha256 non corrisponde")
    if payload.get("shift") != const.get("shift"):
        raise SystemExit("path dello shift non corrisponde")
    if payload.get("shift_sha256") != shift_hash:
        raise SystemExit("shift_sha256 non corrisponde")
    params = payload.get("parameters", {})
    if params.get("dps") != 200:
        raise SystemExit("dps del certificato inatteso")
    if params.get("tail_log_power") != log_power:
        raise SystemExit("tail_log_power non corrisponde alle costanti")
    if params.get("PR_tail_uniform") != const.get("PR_tail_uniform"):
        raise SystemExit("PR_tail_uniform non corrisponde alle costanti")

    y1 = D.Y1
    if not close(arb(payload["Y1"]), y1):
        raise SystemExit("Y1 della dominanza non corrisponde a pi e^4")
    if not close(arb(const["Y1"]), y1):
        raise SystemExit("Y1 delle costanti non corrisponde a pi e^4")

    intervals = payload["intervals"]
    partition = D.partition()
    if len(intervals) != len(partition) or len(intervals) != 109:
        raise SystemExit("numero di intervalli inatteso")
    max_recalc = None
    max_stored_cell = None
    for i, (cell, (pa, pb)) in enumerate(zip(intervals, partition)):
        a = arb(cell["a"])
        b = arb(cell["b"])
        if not (a < b):
            raise SystemExit(f"intervallo non valido in {i}: {cell}")
        if not close(a, pa, "1e-55"):
            raise SystemExit(f"estremo a inatteso in {i}: {cell}")
        if not close(b, pb, "1e-55"):
            raise SystemExit(f"estremo b inatteso in {i}: {cell}")
        # Contiguita' direzionale: nessun buco, nemmeno infinitesimo.
        # Gli estremi condivisi sono lo stesso decimale (close), non un
        # intervallo sovrapposto; una lacuna >=1e-53 relativa fallisce.
        if i:
            prev_b = arb(intervals[i - 1]["b"])
            if not (
                prev_b >= a or close(prev_b, a, "1e-55")
            ):
                raise SystemExit(f"lacuna tra {i-1} e {i}")
        if i == 0 and not (a <= y1):
            raise SystemExit("il primo intervallo non copre Y1")
        if i == len(intervals) - 1 and not (b >= arb(1000)):
            raise SystemExit("la copertura non arriva a y=1000")

        # Ricalcolo sui veri estremi della partizione.
        prod = product_for(pa, pb, Cmax, N400)
        if not (prod > 0):
            raise SystemExit(f"prodotto non positivo in {i}")
        if not (prod < 1):
            raise SystemExit(f"prodotto >= 1 in {i}")
        stored = arb(cell["product_upper"])
        if not (stored > 0 and stored < 1):
            raise SystemExit(f"product_upper non in (0,1) in {i}")
        if not (stored >= prod):
            raise SystemExit(f"product_upper sotto il ricalcolo in {i}")
        if "product" in cell and not close(
            arb(cell["product"]), prod.mid(), "1e-20"
        ):
            raise SystemExit(f"product mid inatteso in {i}")
        if max_recalc is None or prod > max_recalc:
            max_recalc = prod
        if max_stored_cell is None or stored > max_stored_cell:
            max_stored_cell = stored

    max_stored = arb(payload["max_product"])
    if not (max_stored > 0 and max_stored < 1):
        raise SystemExit("max_product non in (0,1)")
    if not (max_stored >= max_recalc):
        raise SystemExit("max_product sotto il ricalcolo")
    if not (
        max_stored >= max_stored_cell
        or close(max_stored, max_stored_cell)
    ):
        raise SystemExit("max_product sotto un product_upper")

    tail = tail_for(Bmax, K, N400, log_power)
    if not (tail > 0 and tail < 1):
        raise SystemExit("coda non positiva o >= 1")
    tail_stored = arb(payload["tail_upper"])
    if not (tail_stored > 0 and tail_stored < 1):
        raise SystemExit("tail_upper non in (0,1)")
    if not (tail_stored >= tail):
        raise SystemExit("tail_upper sotto il ricalcolo")
    if "tail" in payload and not close(
        arb(payload["tail"]), tail.mid(), "1e-20"
    ):
        raise SystemExit("tail mid inatteso")

    # La coda e' un bound su [1000,inf) solo se decresce.
    y0 = arb(1000)
    deriv = (
        arb(144) / y0
        + arb(log_power) / (y0 * y0.log())
        - 3
    )
    if not (deriv < 0):
        raise SystemExit("coda non monotona a y=1000")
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
    if dom.get("schema") != "f4-dominance":
        raise SystemExit("schema dominanza inatteso")
    if dom.get("version") != "1.0":
        raise SystemExit("versione dominanza inattesa")
    if canonical_hash(const) != const["sha256"]:
        raise SystemExit("hash costanti mismatch")
    if canonical_hash(dom) != dom["sha256"]:
        raise SystemExit("hash dominanza mismatch")
    if canonical_hash(shift) != shift["sha256"]:
        raise SystemExit("hash shift mismatch")
    check_provenance(const, CONST_FILES, "costanti")
    check_provenance(dom, DOM_FILES, "dominanza")

    if const.get("shift") != SHIFT_PATH:
        raise SystemExit("path dello shift nelle costanti inatteso")
    x0, y0, shift_data, shift_hash = load_shift(SHIFT_PATH)
    if const.get("shift_sha256") != shift_hash:
        raise SystemExit("shift_sha256 delle costanti errato")

    (
        C, Cmax, A_max, U, U_S_c, U_S, K, N400,
        PR, PR_max, PR_finite_max, PR_tail_max, Bmax,
    ) = recompute_constants(shift_data, x0, y0)

    def upper_ok(stored, value, name):
        # Confronto intervallare: vero solo se stored.lower >= value.upper.
        if not (stored >= value):
            raise SystemExit(f"{name} sotto il suo upper endpoint")

    if len(const["C"]) != len(C) or len(const["PR"]) != len(PR):
        raise SystemExit("lunghezza di C o PR inattesa")
    for i, value in enumerate(C):
        upper_ok(arb(const["C"][i]), value, f"C_{i}")
    for i, value in enumerate(PR):
        upper_ok(arb(const["PR"][i]), value, f"PR_{i}")
    for key, value in (
        ("C_max", Cmax),
        ("PR_max", PR_max),
        ("PR_finite_max", PR_finite_max),
        ("PR_tail_max", PR_tail_max),
        ("PR_tail_uniform", Bmax),
        ("A_max", A_max),
        ("U", U),
        ("U_S_computed", U_S_c),
        ("U_S", U_S),
        ("K", K),
    ):
        upper_ok(arb(const[key]), value, key)
    if not (arb(const["N4_00"]) <= N400.lower()):
        raise SystemExit("N4_00 sopra il suo lower endpoint")
    if not (arb(const["K"]) >= U_S * A_max**16):
        raise SystemExit("K non e' U_S A_max^16")

    log_power = int(
        const.get("parameters", {}).get("PR_tail_log_power", 60)
    )
    max_prod, tail = validate_dominance(
        dom, const, shift_hash, Cmax, K, Bmax, N400, log_power
    )

    if args.tamper:
        bad = json.loads(json.dumps(dom))
        bad["intervals"][0]["a"] = "500." + "0" * 59
        try:
            validate_dominance(
                bad, const, shift_hash, Cmax, K, Bmax, N400, log_power
            )
        except SystemExit:
            pass
        else:
            raise SystemExit("tamper copertura iniziale non rilevato")

        # micro-lacuna: a_55 = b_54 + 1e-48; gli estremi non
        # corrispondono alla partizione e la contiguita' non e' esatta.
        bad = json.loads(json.dumps(dom))
        bad["intervals"][55]["a"] = (
            arb(dom["intervals"][54]["b"]) + arb("1e-48")
        ).str(60, radius=False)
        try:
            validate_dominance(
                bad, const, shift_hash, Cmax, K, Bmax, N400, log_power
            )
        except SystemExit:
            pass
        else:
            raise SystemExit("tamper micro-lacuna non rilevato")

        bad = json.loads(json.dumps(dom))
        bad["intervals"][50]["product_upper"] = "0"
        try:
            validate_dominance(
                bad, const, shift_hash, Cmax, K, Bmax, N400, log_power
            )
        except SystemExit:
            pass
        else:
            raise SystemExit("tamper prodotto intermedio non rilevato")

        bad = json.loads(json.dumps(dom))
        bad["intervals"][50]["product_upper"] = "1.5"
        try:
            validate_dominance(
                bad, const, shift_hash, Cmax, K, Bmax, N400, log_power
            )
        except SystemExit:
            pass
        else:
            raise SystemExit("tamper prodotto >1 non rilevato")

        bad = json.loads(json.dumps(dom))
        bad["intervals"][50]["product_upper"] = "-1"
        try:
            validate_dominance(
                bad, const, shift_hash, Cmax, K, Bmax, N400, log_power
            )
        except SystemExit:
            pass
        else:
            raise SystemExit("tamper prodotto negativo non rilevato")

        bad = json.loads(json.dumps(dom))
        bad["max_product"] = "1e-80"
        try:
            validate_dominance(
                bad, const, shift_hash, Cmax, K, Bmax, N400, log_power
            )
        except SystemExit:
            pass
        else:
            raise SystemExit("tamper max_product non rilevato")

        bad = json.loads(json.dumps(dom))
        bad["tail_upper"] = "2"
        try:
            validate_dominance(
                bad, const, shift_hash, Cmax, K, Bmax, N400, log_power
            )
        except SystemExit:
            pass
        else:
            raise SystemExit("tamper coda non rilevato")

        bad = json.loads(json.dumps(dom))
        bad["intervals"].pop(5)
        try:
            validate_dominance(
                bad, const, shift_hash, Cmax, K, Bmax, N400, log_power
            )
        except SystemExit:
            pass
        else:
            raise SystemExit("tamper lacuna non rilevato")

        try:
            validate_dominance(
                dom, const, "00" * 32, Cmax, K, Bmax, N400, log_power
            )
        except SystemExit:
            pass
        else:
            raise SystemExit("tamper hash shift non rilevato")

        # Margine direzionale: abbassare product_upper di 1e-21 lo porta
        # sotto il ricalcolo (il margine vero e' 1e-25).
        bad = json.loads(json.dumps(dom))
        cell = bad["intervals"][50]
        cell["product_upper"] = (
            arb(cell["product_upper"]) * (1 - arb("1e-21"))
        ).str(60, radius=False)
        try:
            validate_dominance(
                bad, const, shift_hash, Cmax, K, Bmax, N400, log_power
            )
        except SystemExit:
            pass
        else:
            raise SystemExit("tamper margine direzionale non rilevato")

        bad = json.loads(json.dumps(dom))
        bad["intervals"][50]["product"] = "0"
        try:
            validate_dominance(
                bad, const, shift_hash, Cmax, K, Bmax, N400, log_power
            )
        except SystemExit:
            pass
        else:
            raise SystemExit("tamper product midpoint non rilevato")

        bad = json.loads(json.dumps(dom))
        bad["tail"] = "0"
        try:
            validate_dominance(
                bad, const, shift_hash, Cmax, K, Bmax, N400, log_power
            )
        except SystemExit:
            pass
        else:
            raise SystemExit("tamper tail midpoint non rilevato")

        bad = json.loads(json.dumps(dom))
        bad["constants"] = "results/certificates/other.json"
        try:
            validate_dominance(
                bad, const, shift_hash, Cmax, K, Bmax, N400, log_power
            )
        except SystemExit:
            pass
        else:
            raise SystemExit("tamper path costanti non rilevato")

        bad = json.loads(json.dumps(dom))
        bad["shift"] = "results/certificates/other.json"
        try:
            validate_dominance(
                bad, const, shift_hash, Cmax, K, Bmax, N400, log_power
            )
        except SystemExit:
            pass
        else:
            raise SystemExit("tamper path shift non rilevato")

        bad = json.loads(json.dumps(dom))
        bad["parameters"]["tail_log_power"] = 52
        try:
            validate_dominance(
                bad, const, shift_hash, Cmax, K, Bmax, N400, log_power
            )
        except SystemExit:
            pass
        else:
            raise SystemExit("tamper parametri non rilevato")

        # Shift con X0 moltiplicato per 10: hash ricalcolato, ma
        # load_shift deve rifiutare x0 fuori dal dominio della copertura.
        tampered_shift = json.loads(json.dumps(shift))
        tampered_shift["x0"] = {
            "p": int(shift["x0"]["p"]) * 10,
            "q": int(shift["x0"]["q"]),
        }
        tampered_shift["sha256"] = canonical_hash(tampered_shift)
        tmp = None
        try:
            with tempfile.NamedTemporaryFile(
                "w", suffix=".json", delete=False, encoding="utf-8"
            ) as fh:
                tmp = fh.name
                json.dump(tampered_shift, fh, indent=1, sort_keys=True)
                fh.write("\n")
            try:
                load_shift(tmp)
            except SystemExit:
                pass
            else:
                raise SystemExit("tamper X0 x10 non rilevato")
        finally:
            if tmp:
                os.unlink(tmp)
        print("tamper test: ok")

    print(f"intervalli: {len(dom['intervals'])}")
    print(f"massimo prodotto ricalcolato: {max_prod}")
    print(f"coda ricalcolata: {tail}")
    print(
        f"provenienza: costanti {const['sha256'][:12]}  "
        f"dominanza {dom['sha256'][:12]}"
    )
    print(
        f"code: costanti {const['code_sha256'][:12]}  "
        f"dominanza {dom['code_sha256'][:12]}  "
        f"shift {shift_hash[:12]}"
    )
    print("ESITO: DOMINANZA CERTIFICATA SU [1,+inf)")


if __name__ == "__main__":
    main()
