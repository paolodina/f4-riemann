#!/usr/bin/env python3
"""Verifica il certificato `f-shift-all` usando Arb.

Controlla, per k=1..4:
- schema, versione, hash canonico e provenienza (commit, code_sha256,
  log dello stesso run);
- chiavi, denominatore, supporto completo e coefficiente (0,0);
- positività di tutti i coefficienti a Y0;
- identità N_k = d_k x^m P_k su un campione di punti.

Segue N_k(x,y) >= N_k(X0,Y0) > 0 per x>=X0, y>=Y0.
"""

import argparse
import hashlib
import json
import sys
from pathlib import Path

from flint import arb, ctx

sys.path.insert(0, "scripts")
from certify_vector_cover import DEN, PI, point_series
from provenance import code_sha256, code_sha256_at_commit

SCHEMA = "f-shift-all"
VERSION = "1.1"
CODE_FILES = [
    "scripts/export_shift_all.py",
    "scripts/provenance.py",
]
EXPECTED_DEN = {
    1: "4*x**3",
    2: "32*x**10",
    3: "4096*x**24",
    4: "33554432*x**52",
}

ctx.dps = 220


def canonical_hash(payload):
    body = {k: v for k, v in payload.items() if k != "sha256"}
    encoded = json.dumps(body, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--input", default="results/certificates/f_shift_all_030.json"
    )
    args = parser.parse_args()

    with open(args.input, encoding="utf-8") as f:
        payload = json.load(f)
    if payload.get("schema") != SCHEMA:
        raise SystemExit(f"schema inatteso: {payload.get('schema')!r}")
    if payload.get("version") != VERSION:
        raise SystemExit(f"versione inattesa: {payload.get('version')!r}")
    if canonical_hash(payload) != payload.get("sha256"):
        raise SystemExit("hash mismatch")

    if payload.get("dirty_code") is not False:
        raise SystemExit("dirty_code non false")
    commit = payload.get("commit")
    code_hash = payload.get("code_sha256")
    if not commit or not code_hash:
        raise SystemExit("provenienza mancante")
    if code_sha256(CODE_FILES) != code_hash:
        raise SystemExit("code_sha256 non corrisponde ai file correnti")
    if code_sha256_at_commit(commit, CODE_FILES) != code_hash:
        raise SystemExit("code_sha256 non corrisponde al commit")
    source = payload.get("source")
    if not source:
        raise SystemExit("source mancante")
    log_path = Path(source)
    if not log_path.exists():
        raise SystemExit(f"log mancante: {log_path}")
    log_text = log_path.read_text(encoding="utf-8")
    if f"code_sha256={code_hash}" not in log_text:
        raise SystemExit("il log non contiene code_sha256")
    if f"commit={commit}" not in log_text:
        raise SystemExit("il log non contiene il commit")
    if f"hash={payload['sha256']}" not in log_text:
        raise SystemExit("il log non contiene l'hash del certificato")

    x0 = arb(payload["x0"]["p"]) / arb(payload["x0"]["q"])
    if not (x0 > 0):
        raise SystemExit("x0 non positivo")
    if not (x0 <= arb("0.2").sqrt()):
        raise SystemExit("x0 fuori dal dominio della copertura")
    y0 = PI * (4 * x0).exp()
    print(f"X0={x0}")
    print(f"Y0={y0}")

    polynomials = payload.get("polynomials", {})
    if set(polynomials) != {"1", "2", "3", "4"}:
        raise SystemExit("chiavi inattese")

    for key in ["1", "2", "3", "4"]:
        k = int(key)
        poly = polynomials[key]
        if poly.get("denominator") != EXPECTED_DEN[k]:
            raise SystemExit(f"denominatore inatteso: k={key}")
        support = set()
        values = {}
        for item in poly["coefficients"]:
            i, j = int(item["i"]), int(item["j"])
            value = arb(0)
            for n, q, ay, ap in item["terms"]:
                value += (arb(n) / arb(q)) * y0**ay * arb.pi() ** ap
            values[(i, j)] = value
            support.add((i, j))
        if not support:
            raise SystemExit(f"N_{key} vuoto")
        imax = max(i for i, _ in support)
        jmax = max(j for _, j in support)
        expected = {(i, j) for i in range(imax + 1) for j in range(jmax + 1)}
        if support != expected:
            raise SystemExit(f"supporto incompleto: k={key}")
        if (0, 0) not in support:
            raise SystemExit(f"coefficiente (0,0) mancante: k={key}")
        bad = [ij for ij, v in values.items() if not (v > 0)]
        if bad:
            raise SystemExit(f"N_{key} non positivo in {bad[:4]}")
        min_arg = min(values, key=lambda ij: values[ij])
        print(
            f"N_{key}: coeff={len(values)} "
            f"non positivi=0 min={values[min_arg]} "
            f"in u^{min_arg[0]}z^{min_arg[1]}"
        )

    # Identità N_k = d_k x^m P_k su un campione (non sostituisce la
    # derivazione simbolica, ma lega il JSON alla serie usata da M_bounds).
    for cstr in ("0.5", "1.0"):
        c = arb(cstr)
        xs = c.sqrt()
        ys = PI * (4 * xs).exp()
        u = xs - x0
        z = ys - y0
        _, xser, G = point_series(c, 20, 1)
        for k in range(1, 5):
            poly = polynomials[str(k)]
            dk, mk = DEN[k]
            E = (
                arb(5 * 2**k) * xser
                - arb(2**k) * (4 * xser).exp() * PI
            ).exp()
            Nser = G[k] / E * arb(dk) * xser**mk
            value = Nser.coeffs()[0]
            polyval = arb(0)
            for item in poly["coefficients"]:
                co = arb(0)
                for n, q, ay, ap in item["terms"]:
                    co += (arb(n) / arb(q)) * y0**ay * arb.pi() ** ap
                polyval += co * u ** int(item["i"]) * z ** int(item["j"])
            scale = max(
                value.abs_upper(), polyval.abs_upper(), arb("1e-300")
            )
            if not ((value - polyval).abs_upper() <= scale * arb("1e-18")):
                raise SystemExit(
                    f"identità N_{k} non verificata in c={cstr}"
                )

    # Controllo nel punto di shift X0: qui il coefficiente (0,0)
    # contribuisce direttamente a N_k(X0,Y0); i campioni a c=0.5/1.0
    # non bastano a rilevare una scala errata di quel coefficiente.
    # c e' t: x0 e' un valore di x, quindi c = x0^2.
    c = x0**2
    _, xser, G = point_series(c, 20, 1)
    for k in range(1, 5):
        poly = polynomials[str(k)]
        dk, mk = DEN[k]
        E = (
            arb(5 * 2**k) * xser
            - arb(2**k) * (4 * xser).exp() * PI
        ).exp()
        Nser = G[k] / E * arb(dk) * xser**mk
        value = Nser.coeffs()[0]
        item00 = next(
            item
            for item in poly["coefficients"]
            if item["i"] == 0 and item["j"] == 0
        )
        polyval = arb(0)
        for n, q, ay, ap in item00["terms"]:
            polyval += (arb(n) / arb(q)) * y0**ay * arb.pi() ** ap
        scale = max(
            value.abs_upper(), polyval.abs_upper(), arb("1e-300")
        )
        if not ((value - polyval).abs_upper() <= scale * arb("1e-18")):
            raise SystemExit(
                f"identità N_{k} non verificata in X0"
            )

    print("ESITO: N_k(X0,Y0)>0 e identità N_k verificata per k=1..4")


if __name__ == "__main__":
    main()
