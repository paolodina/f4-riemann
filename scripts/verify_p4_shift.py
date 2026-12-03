#!/usr/bin/env python3
"""Certificato computer-assisted per P4>0 su x>=sqrt(0.2).

Il certificato usa i coefficienti esatti dell'espansione

    N(X+u, Y+z) = sum_{i,j} c_{i,j}(X,Y,pi) u^i z^j,

con X=sqrt(1/5), Y=pi*exp(4X). Se tutti i c_{i,j}(X,Y,pi) sono positivi,
allora N(x,y)>0 per x>=X, y>=Y; poiche' y(x)>=Y, segue P4(x,y(x))>0.

Il file JSON contiene i coefficienti esatti, gli indici (i,j), le convenzioni,
lo schema, il generatore e lo SHA-256 del contenuto canonico. Il verificatore
controlla l'hash PRIMA di passare i coefficienti ad Arb.
"""

import argparse
import hashlib
import json
from pathlib import Path

import sympy as sp
from flint import arb, ctx

ctx.dps = 220
PI = arb.pi()

x, y, u, z = sp.symbols("x y u z", positive=True)
X, Y = sp.symbols("X Y", positive=True)
pi = sp.pi

SCHEMA = "p4-shift-coefficients"
VERSION = "1.0"


def Dx(P):
    return sp.diff(P, x) + 4 * y * sp.diff(P, y)


def build_numerator():
    A, B = 5, 1
    P = pi * (2 * y - 3)
    for _ in range(4):
        Q = sp.expand((A - 4 * B * y) * P + Dx(P))
        P = sp.expand(
            (Q**2 - P * ((A - 4 * B * y) * Q + Dx(Q) - Q / x)) / (4 * x**2)
        )
        A, B = 2 * A, 2 * B
    num, _ = sp.together(P).as_numer_denom()
    return sp.expand(num)


def extract_shifted_terms(num):
    """Restituisce i coefficienti c_{i,j} di N(X+u,Y+z) in u^i z^j."""
    shifted = sp.expand(num.subs({x: X + u, y: Y + z}))
    poly = sp.Poly(shifted, u, z)
    items = []
    for (i, j), c in sorted(
        poly.terms(), key=lambda item: (item[0][0], item[0][1])
    ):
        pc = sp.Poly(sp.expand(c), X, Y, pi)
        terms = []
        for (ax, ay, ap), coef in sorted(
            pc.terms(), key=lambda item: (item[0][0], item[0][1], item[0][2])
        ):
            q = sp.Rational(coef)
            terms.append([int(q.p), int(q.q), int(ax), int(ay), int(ap)])
        items.append({"i": int(i), "j": int(j), "terms": terms})
    return items


def canonical_hash(items):
    payload = json.dumps(items, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def make_payload(items):
    return {
        "schema": SCHEMA,
        "version": VERSION,
        "variables": {
            "X": "positive real, X=sqrt(1/5)",
            "Y": "positive real, Y=pi*exp(4X)",
            "pi": "3.141592653589793...",
            "u": ">=0, x=X+u",
            "z": ">=0, y=Y+z",
        },
        "ordering": (
            "coefficients sorted by (i,j) lexicographic; terms sorted by "
            "(power_X, power_Y, power_pi); each term is "
            "[numerator, denominator, power_X, power_Y, power_pi]"
        ),
        "generator": "scripts/verify_p4_shift.py --export-shift",
        "sympy_version": sp.__version__,
        "sha256": canonical_hash(items),
        "coefficients": items,
    }


def load_coefficients(path):
    with open(path, encoding="utf-8") as f:
        payload = json.load(f)
    if payload.get("schema") != SCHEMA:
        raise SystemExit(f"schema inatteso: {payload.get('schema')!r}")
    if payload.get("version") != VERSION:
        raise SystemExit(f"versione inattesa: {payload.get('version')!r}")
    items = payload["coefficients"]
    expected = payload["sha256"]
    actual = canonical_hash(items)
    if expected != actual:
        raise SystemExit(
            f"hash mismatch: file={expected}, ricalcolato={actual}"
        )
    return items, actual


def verify(items, label):
    Xv = (arb(1) / arb(5)).sqrt()
    Yv = PI * (4 * Xv).exp()

    total = 0
    bad = 0
    min_lower = None
    min_arg = None

    for item in items:
        i, j = item["i"], item["j"]
        value = arb(0)
        for n, q, ax, ay, ap in item["terms"]:
            value += (
                (arb(n) / arb(q)) * Xv**ax * Yv**ay * PI**ap
            )
        total += 1
        lo = value.lower()
        if lo > 0:
            if min_lower is None or lo < min_lower:
                min_lower = lo
                min_arg = (i, j)
        else:
            bad += 1
            print(f"NON POSITIVO: u^{i} z^{j}: {value}")

    print(f"sorgente: {label}")
    print(f"coefficienti controllati: {total}")
    print(f"coefficienti non positivi: {bad}")
    if min_lower is not None:
        print(f"minimo lower bound: {min_lower}")
        print(f"al monomio u^{min_arg[0]} z^{min_arg[1]}")
    print("ESITO:", "CERTIFICATO" if bad == 0 else "NON CERTIFICATO")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--export-shift",
        metavar="PATH",
        help="esporta i coefficienti shiftati in JSON ed esce",
    )
    parser.add_argument(
        "--coefficients",
        metavar="PATH",
        help="carica i coefficienti shiftati da JSON",
    )
    args = parser.parse_args()

    if args.export_shift:
        num = build_numerator()
        items = extract_shifted_terms(num)
        payload = make_payload(items)
        path = Path(args.export_shift)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(payload, f, sort_keys=True, separators=(",", ":"))
        print(f"esportati {len(items)} coefficienti in {path}")
        print(f"sha256: {payload['sha256']}")
        return

    if args.coefficients:
        items, digest = load_coefficients(args.coefficients)
        verify(items, f"file {args.coefficients} (sha256 {digest})")
    else:
        num = build_numerator()
        items = extract_shifted_terms(num)
        verify(items, "ricostruzione simbolica (nessun file di coefficienti)")


if __name__ == "__main__":
    main()
