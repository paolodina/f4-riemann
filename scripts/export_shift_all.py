#!/usr/bin/env python3
"""Esporta i numeratori shiftati N_k(X0+u, Y0+z), k=1..4.

Per x >= X0 e y >= Y0 i coefficienti in u,z sono positivi, quindi
N_k(x,y) >= N_k(X0,Y0) > 0.  È un lower bound per G_k = f_k(s1)
sull'asse reale x >= X0.

Schema `f-shift-all` v1.0: X0 razionale, Y0=pi*exp(4X0), termini in
Y0 e pi. Il verificatore usa solo Arb.
"""

import argparse
import hashlib
import json
import sys
from fractions import Fraction

import sympy as sp

sys.path.insert(0, "scripts")
from provenance import Logger, code_dirty, code_sha256, git_head

x, y, u, z = sp.symbols("x y u z", positive=True)
Y = sp.symbols("Y", positive=True)
pi = sp.pi

SCHEMA = "f-shift-all"
VERSION = "1.1"
CODE_FILES = [
    "scripts/export_shift_all.py",
    "scripts/provenance.py",
]


def Dx(P):
    return sp.diff(P, x) + 4 * y * sp.diff(P, y)


def build_polynomials():
    """P_0..P_4 ridotti: f_k(s1) = exp(a_k x - b_k y) P_k(x,y)."""
    A, B = 5, 1
    P = pi * (2 * y - 3)
    out = [sp.expand(P)]
    for _ in range(4):
        Q = sp.expand((A - 4 * B * y) * P + Dx(P))
        P = sp.expand(
            (Q**2 - P * ((A - 4 * B * y) * Q + Dx(Q) - Q / x)) / (4 * x**2)
        )
        out.append(P)
        A, B = 2 * A, 2 * B
    return out


def extract_shifted_terms(num, x0):
    shifted = sp.expand(num.subs({x: x0 + u, y: Y + z}))
    poly = sp.Poly(shifted, u, z)
    items = []
    for (i, j), c in sorted(
        poly.terms(), key=lambda item: (item[0][0], item[0][1])
    ):
        pc = sp.Poly(sp.expand(c), Y, pi)
        terms = []
        for (ay, ap), coef in sorted(
            pc.terms(), key=lambda item: (item[0][0], item[0][1])
        ):
            q = sp.Rational(coef)
            terms.append([int(q.p), int(q.q), int(ay), int(ap)])
        items.append({"i": int(i), "j": int(j), "terms": terms})
    return items


def canonical_hash(payload):
    body = {k: v for k, v in payload.items() if k != "sha256"}
    encoded = json.dumps(body, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--x0", default="3/10")
    parser.add_argument(
        "--output", default="results/certificates/f_shift_all_030.json"
    )
    parser.add_argument(
        "--log", default="results/logs/2026-12-04_export_shift_all_030.log"
    )
    args = parser.parse_args()

    if code_dirty(CODE_FILES):
        raise SystemExit(
            "codice non committato o modificato: committa prima di generare"
        )
    commit = git_head()
    code_hash = code_sha256(CODE_FILES)
    log = Logger(args.log)
    log(f"# {SCHEMA} v{VERSION}")
    log(f"# commit={commit}")
    log(f"# code_sha256={code_hash}")
    log(f"# x0={args.x0}")

    x0 = sp.Rational(args.x0)
    polynomials = {}
    for k, Pk in enumerate(build_polynomials()[1:], start=1):
        num, den = sp.fraction(sp.together(Pk))
        polynomials[str(k)] = {
            "denominator": str(den),
            "coefficients": extract_shifted_terms(sp.expand(num), x0),
        }
        log(f"N_{k}: {len(polynomials[str(k)]['coefficients'])} coeff")

    payload = {
        "schema": SCHEMA,
        "version": VERSION,
        "x0": {"p": int(x0.p), "q": int(x0.q)},
        "variables": {
            "X0": "rational x0=p/q",
            "Y0": "positive real, Y0=pi*exp(4X0)",
            "u": ">=0, x=X0+u",
            "z": ">=0, y=Y0+z",
        },
        "ordering": (
            "per k: coefficients sorted by (i,j); each term is "
            "[numerator, denominator, power_Y0, power_pi]"
        ),
        "generator": f"scripts/export_shift_all.py --x0 {args.x0}",
        "source": args.log,
        "commit": commit,
        "dirty_code": False,
        "code_sha256": code_hash,
        "polynomials": polynomials,
    }
    payload["sha256"] = canonical_hash(payload)

    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=1, sort_keys=True)
        f.write("\n")
    log(f"hash={payload['sha256']}")
    log.close()
    print(f"hash={payload['sha256']}")


if __name__ == "__main__":
    main()
