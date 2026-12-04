#!/usr/bin/env python3
"""Costanti certificate per la dominanza t>=1 (operatore completo).

- C_r: bound di eps_r = sup |rho^(r)|/|s1^(r)| nella forma
  eps_r <= C_r e^{-3y}, usando l'operatore esatto
  D_t^r = sum_j c_{r,j} L^j (certify_tail_e0.term_bound/n_tail_bound).
  Per r=0 il rapporto e' n^2(2n^2y-3)/(2y-3) e^{-(n^2-1)y}.
- U: somma dei valori assoluti dei coefficienti di f4 sui jet in [-1,1],
  con la ricorrenza di Laguerre e la box corretta arb(0,1) = [-1,1].
- A_max: massimo dei bound A_r dei coefficienti di L^r P_1.
- K = U * A_max^16.
- N4_00 = N_4(X0,Y0) dal certificato shiftato: lower bound di f4(s1).

Il file JSON registra commit, code_sha256, hash dello shift e log.
"""

import argparse
import hashlib
import json
import sys
from math import comb
from pathlib import Path

import sympy as sp
from flint import arb, ctx

sys.path.insert(0, "scripts")
import certify_tail_e0 as E
from provenance import Logger, code_dirty, code_sha256, git_head

ctx.dps = 200

PI = arb.pi()
Y1 = PI * arb(4).exp()
SCHEMA = "f4-dominance-constants"
VERSION = "1.0"
CODE_FILES = [
    "scripts/certify_dominance_constants.py",
    "scripts/certify_tail_e0.py",
    "scripts/provenance.py",
]
SHIFT_PATH = "results/certificates/f_shift_all_030.json"
X0 = arb(3) / arb(10)


def canonical_hash(payload):
    body = {k: v for k, v in payload.items() if k != "sha256"}
    encoded = json.dumps(body, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode()).hexdigest()


def laguerre_val(gd):
    m = len(gd) - 2
    h = [arb(0)] * m
    for d in range(m):
        total = arb(0)
        for i in range(d + 1):
            total += arb(comb(d, i)) * (
                gd[i + 1] * gd[d - i + 1] - gd[i] * gd[d - i + 2]
            )
        h[d] = total
    return h


def A_r_bounds():
    y = sp.symbols("y", positive=True)
    pi = sp.pi

    def T(P):
        return sp.expand(
            2 * y * sp.diff(P, y) + (sp.Rational(5, 2) - 2 * y) * P
        )

    def coeffs_arb(P):
        poly = sp.Poly(sp.expand(P), y)
        out = []
        for c in poly.all_coeffs():
            q = sp.Rational(sp.simplify(c / pi))
            out.append((arb(int(q.p)) / arb(int(q.q))) * PI)
        return out

    P = pi * (2 * y - 3)
    out = []
    for _ in range(9):
        cs = coeffs_arb(P)
        A = sum(abs(c) / Y1**i for i, c in enumerate(cs))
        out.append(A.upper())
        P = T(P)
    return max(out)


def C_values():
    """C_r per r=0..8, con l'operatore completo per r>=1."""
    E.X = arb(1)
    E.Y = Y1
    values = []
    # r=0: rapporto diretto, bound razionale monotono
    C0 = arb(0)
    lam0 = arb(1) - arb(3) / (2 * Y1)  # 1 - 3/(2Y1)
    for n in range(2, 21):
        B = arb(n) ** 4 / lam0
        C0 += B * (-(arb(n) ** 2 - 4) * Y1).exp()
    # coda n>=21: B_n e^{-(n^2-4)Y1}, maggiorata dal primo termine * 2
    B21 = arb(21) ** 4 / lam0
    C0 += 2 * B21 * (-(arb(21) ** 2 - 4) * Y1).exp()
    values.append(C0.upper())
    for r in range(1, 9):
        total = arb(0)
        for n in range(2, 8):
            total += E.term_bound(n, r)
        for n in range(8, 21):
            total += E.n_tail_bound(n, r)
        total += E.n_tail_bound(21, r) * 2
        values.append((total * (3 * Y1).exp()).upper())
    return values


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--shift", default=SHIFT_PATH)
    parser.add_argument(
        "--out", default="results/certificates/dominance_constants.json"
    )
    parser.add_argument(
        "--log", default="results/logs/2026-12-04_certify_dominance_constants.log"
    )
    args = parser.parse_args()

    if code_dirty(CODE_FILES):
        raise SystemExit(
            "codice non committato o modificato: committa prima di generare"
        )
    with open(args.shift, encoding="utf-8") as f:
        shift = json.load(f)
    shift_hash = shift.get("sha256")
    if not shift_hash:
        raise SystemExit("hash shift mancante")
    y0 = PI * (4 * X0).exp()
    coeff00 = None
    for item in shift["polynomials"]["4"]["coefficients"]:
        if item["i"] == 0 and item["j"] == 0:
            coeff00 = item
            break
    if coeff00 is None:
        raise SystemExit("coefficiente (0,0) di N_4 mancante")
    N400 = arb(0)
    for n, q, ay, ap in coeff00["terms"]:
        N400 += (arb(n) / arb(q)) * y0**ay * PI**ap
    if not (N400 > 0):
        raise SystemExit("N4(X0,Y0) non positivo")

    C = C_values()
    Cmax = max(C)
    A_max = A_r_bounds()
    box = [arb(0, 1) for _ in range(9)]  # [-1,1]
    f = box
    for _ in range(4):
        f = laguerre_val(f)
    U = f[0].abs_upper()
    K = (U * A_max**16).upper()

    commit = git_head()
    code_hash = code_sha256(CODE_FILES)
    log = Logger(args.log)
    log(f"# {SCHEMA} v{VERSION}")
    log(f"# commit={commit}")
    log(f"# code_sha256={code_hash}")
    log(f"# shift={args.shift} sha256={shift_hash}")
    log(f"# Y1={Y1}")
    for r, c in enumerate(C):
        log(f"C_{r} <= {c}")
    log(f"C_max <= {Cmax}")
    log(f"A_max <= {A_max}")
    log(f"U <= {U}")
    log(f"K <= {K}")
    log(f"N4_00 >= {N400}")

    payload = {
        "schema": SCHEMA,
        "version": VERSION,
        "commit": commit,
        "dirty_code": False,
        "code_sha256": code_hash,
        "source": args.log,
        "shift": args.shift,
        "shift_sha256": shift_hash,
        "Y1": Y1.str(60, radius=False),
        "C": [c.str(60, radius=False) for c in C],
        "C_max": Cmax.str(60, radius=False),
        "A_max": A_max.str(60, radius=False),
        "U": U.str(60, radius=False),
        "K": K.str(60, radius=False),
        "N4_00": N400.str(60, radius=False),
    }
    payload["sha256"] = canonical_hash(payload)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=1, sort_keys=True)
        fh.write("\n")
    log(f"hash={payload['sha256']}")
    log.close()


if __name__ == "__main__":
    main()
