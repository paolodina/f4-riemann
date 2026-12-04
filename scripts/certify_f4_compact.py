#!/usr/bin/env python3
"""Genera il certificato locale f4(s)>0 su [A,B] a celle di larghezza 2h.

Per ogni cella [t0-h,t0+h]:
- serie di Taylor di f4(s_N) in t0, ordine K;
- Horner intervallare su delta in [-h,h];
- resto di Cauchy con M maggiorante sul rettangolo [t0-r,t0+r]x[-r,r];
- coda theta n>N propagata con il gradiente della quarta iterata di
  Laguerre sulla box dei jet.

Scrive un JSON con schema, parametri, commit, celle e hash canonico.
È un certificato numerico Arb/acb, non una formalizzazione.
"""

import argparse
import hashlib
import json
import subprocess
import sys
from fractions import Fraction

from flint import arb, ctx

sys.path.insert(0, "scripts")
from certify_f4_local import (
    f4_series,
    complex_bound,
    tail_derivative_bounds,
    tail_f4_bound,
)

ctx.dps = 220
ctx.cap = 400

SCHEMA = "f4-compact-cover"
VERSION = "1.0"


def canonical_hash(payload):
    body = {k: v for k, v in payload.items() if k != "sha256"}
    encoded = json.dumps(body, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode()).hexdigest()


def cell_lower(t0, h, r, K, N, T):
    coeffs = f4_series(t0, K, N)
    delta = arb(0, h)
    poly = arb(0)
    for c in reversed(coeffs):
        poly = poly * delta + c
    M = complex_bound(t0, r, N)
    remainder = M * (h / r) ** (K + 1) / (1 - h / r)
    tail = tail_f4_bound(t0, h, r, N, T, K)
    return poly - remainder - tail


def git_commit():
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "HEAD"], text=True
        ).strip()
    except Exception:
        return None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("a", nargs="?", default="0.01")
    parser.add_argument("b", nargs="?", default="0.2")
    parser.add_argument("--h", default="0.0005")
    parser.add_argument("--r", default="0.002")
    parser.add_argument("--k", type=int, default=160)
    parser.add_argument("--n-theta", type=int, default=40)
    parser.add_argument(
        "--out", default="results/certificates/f4_compact_001_02.json"
    )
    parser.add_argument(
        "--log", default="results/logs/2026-12-04_certify_f4_compact_001_02.log"
    )
    args = parser.parse_args()

    a0, b0 = Fraction(args.a), Fraction(args.b)
    h, r = arb(args.h), arb(args.r)
    hf = Fraction(args.h)
    if not (r > h):
        raise SystemExit("serve r > h")

    T = tail_derivative_bounds(args.n_theta, args.a, args.b)
    for tr in T:
        if not (tr < arb("1e-1000")):
            raise ArithmeticError("coda derivata non trascurabile")

    cells = []
    t = a0
    while t < b0:
        b = min(t + 2 * hf, b0)
        if b - t != 2 * hf:
            raise SystemExit(f"cella finale di larghezza anomala: {t}, {b}")
        t0 = (t + b) / 2
        t0a = arb(f"{float(t0):.5f}")
        low = cell_lower(t0a, h, r, args.k, args.n_theta, T)
        if not (low > 0):
            raise SystemExit(f"cella non certificata: t0={t0}, lower={low}")
        endpoint = low.lower()
        # Margine per la conversione decimale (60 cifre, errore < 1e-59
        # relativo): il valore scritto resta sotto l'endpoint rigoroso.
        allowance = endpoint.abs_upper() * arb("1e-50") + endpoint.rad()
        cells.append(
            {
                "a": f"{float(t):.4f}",
                "b": f"{float(b):.4f}",
                "t0": f"{float(t0):.5f}",
                "lower": endpoint.str(60, radius=False),
                "rad": allowance.str(10, radius=False),
            }
        )
        print(
            f"t0={float(t0):.4f}  lower={low.mid()}  rad={low.rad()}",
            flush=True,
        )
        t = b

    payload = {
        "schema": SCHEMA,
        "version": VERSION,
        "region": [f"{float(a0):.4f}", f"{float(b0):.4f}"],
        "parameters": {
            "h": str(h),
            "r": str(r),
            "k": args.k,
            "n_theta": args.n_theta,
            "dps": ctx.dps,
        },
        "source": args.log,
        "commit": git_commit(),
        "lower_semantics": (
            "lower is the lower endpoint of the rigorous interval; "
            "the guaranteed bound is lower - rad"
        ),
        "cells": cells,
    }
    payload["sha256"] = canonical_hash(payload)

    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, sort_keys=True)
        f.write("\n")
    print(f"celle={len(cells)}  hash={payload['sha256']}", flush=True)


if __name__ == "__main__":
    main()
