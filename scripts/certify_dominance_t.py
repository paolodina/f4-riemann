#!/usr/bin/env python3
"""Certificato della dominanza |f4(s)-f4(s1)| < f4(s1) per t>=1.

Usa:
- l'operatore completo D_t^r = sum_j c_{r,j} T^j per i jet di s1,
  con T[P]=2yP'+(5/2-2y)P;
- finestre y centrate correttamente;
- le costanti C_max, K e il lower N4_00 dal certificato
  `dominance_constants.json`;
- il lower f4(s1) >= e^{80x-16y} N4_00/(2^25 x^52).

Per y in [Y1,1000] partiziona e verifica
    16 eps (1+eps)^15 A / base < 1,   eps=C_max e^{-3 y_lo},
dove A e' la somma dei monomiali assoluti di f4 sui jet di s1.
Per y>=1000 usa il bound polinomiale con K e la monotonia.
"""

import argparse
import hashlib
import json
import sys
from math import comb

import sympy as sp
from flint import arb, ctx

sys.path.insert(0, "scripts")
from provenance import Logger, code_dirty, code_sha256, git_head

ctx.dps = 200

PI = arb.pi()
Y1 = PI * arb(4).exp()
SCHEMA = "f4-dominance"
VERSION = "1.0"
CODE_FILES = [
    "scripts/certify_dominance_t.py",
    "scripts/provenance.py",
]

y = sp.symbols("y", positive=True)
spi = sp.pi


def canonical_hash(payload):
    body = {k: v for k, v in payload.items() if k != "sha256"}
    encoded = json.dumps(body, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode()).hexdigest()


def T(P):
    return sp.expand(2 * y * sp.diff(P, y) + (sp.Rational(5, 2) - 2 * y) * P)


P = spi * (2 * y - 3)
POLYS = []
for _ in range(9):
    POLYS.append(sp.Poly(sp.expand(P), y))
    P = T(P)


def poly_coeffs(poly):
    out = []
    for c in poly.all_coeffs():
        q = sp.Rational(sp.simplify(c / spi))
        out.append((arb(int(q.p)) / arb(int(q.q))) * PI)
    return out


COEFFS = [poly_coeffs(p) for p in POLYS]


def peval(j, yv):
    p = arb(0)
    for c in COEFFS[j]:
        p = p * yv + c
    return p


def c_abs(r, j, xlo):
    k = r - j
    coeff = (
        sp.factorial(2 * r - j - 1)
        / (sp.factorial(k) * sp.factorial(j - 1) * 4**k)
    )
    q = sp.Rational(coeff)
    return (arb(int(q.p)) / arb(int(q.q))) * xlo ** (-(2 * r - j))


def M_vector(ylo, yhi):
    """M_r >= sup_{y in [ylo,yhi]} |s1^(r)|, operatore completo."""
    yi = arb((ylo + yhi) / 2, (yhi - ylo) / 2)
    xi = (yi / PI).log() / 4
    ex = (5 * xi - yi).exp()
    xlo = (ylo / PI).log() / 4
    M = [abs(ex * peval(0, yi)).abs_upper()]
    for r in range(1, 9):
        total = arb(0)
        for j in range(1, r + 1):
            total += c_abs(r, j, xlo) * abs(peval(j, yi))
        M.append((ex * total).abs_upper())
    return M


def laguerre_majorant(M):
    out = []
    for d in range(len(M) - 2):
        total = arb(0)
        for i in range(d + 1):
            total += arb(comb(d, i)) * (
                M[i + 1] * M[d - i + 1] + M[i] * M[d - i + 2]
            )
        out.append(total)
    return out


def partition():
    out = []
    a = Y1
    while a < arb(200):
        b = min(a + 1, arb(200))
        out.append((a, b))
        a = b
    while a < arb(500):
        b = min(a + 10, arb(500))
        out.append((a, b))
        a = b
    while a < arb(1000):
        b = min(a + 10, arb(1000))
        out.append((a, b))
        a = b
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--constants", default="results/certificates/dominance_constants.json"
    )
    parser.add_argument(
        "--out", default="results/certificates/dominance_cover.json"
    )
    parser.add_argument(
        "--log", default="results/logs/2026-12-04_certify_dominance_t.log"
    )
    args = parser.parse_args()

    if code_dirty(CODE_FILES):
        raise SystemExit(
            "codice non committato o modificato: committa prima di generare"
        )
    with open(args.constants, encoding="utf-8") as f:
        const = json.load(f)
    if const.get("schema") != "f4-dominance-constants":
        raise SystemExit("schema costanti inatteso")
    if canonical_hash(const) != const.get("sha256"):
        raise SystemExit("hash costanti mismatch")
    Cmax = arb(const["C_max"])
    K = arb(const["K"])
    N400 = arb(const["N4_00"])
    Bmax = arb(const["PR_tail_uniform"])
    log_power = int(
        const.get("parameters", {}).get("PR_tail_log_power", 60)
    )
    if not (Cmax > 0 and K > 0 and N400 > 0 and Bmax > 0):
        raise SystemExit("costanti non positive")

    commit = git_head()
    code_hash = code_sha256(CODE_FILES)
    log = Logger(args.log)
    log(f"# {SCHEMA} v{VERSION}")
    log(f"# commit={commit}")
    log(f"# code_sha256={code_hash}")
    log(f"# constants={args.constants} sha256={const['sha256']}")
    log(f"# shift_sha256={const.get('shift_sha256')}")
    log(f"# PR_tail_uniform={Bmax}  log_power={log_power}")
    log(f"# Y1={Y1}")

    intervals = []
    worst = None
    for a, b in partition():
        M = M_vector(a, b)
        MM = M[:]
        for _ in range(4):
            MM = laguerre_majorant(MM)
        A = MM[0].upper()
        xhi = (b / PI).log() / 4
        base = (
            (arb(80) * xhi - arb(16) * b).exp()
            * N400
            / (arb(2) ** 25 * xhi**52)
        )
        eps = Cmax * (-3 * a).exp()
        product = arb(16) * eps * (1 + eps) ** 15 * A / base
        if not (product < 1):
            raise SystemExit(f"prodotto >= 1 in [{a},{b}]: {product}")
        # arrotonda verso l'alto: il decimale memorizzato deve superare
        # l'upper endpoint, non solo approssimarlo al più vicino.
        product_upper = (product.upper() * (1 + arb("1e-25"))).str(
            30, radius=False
        )
        intervals.append(
            {
                "a": a.str(60, radius=False),
                "b": b.str(60, radius=False),
                "product": product.mid().str(30, radius=False),
                "product_upper": product_upper,
            }
        )
        if worst is None or product > worst[0]:
            worst = (product, a, b)
        log(f"[{a},{b}]  prodotto={product}")

    y0 = arb(1000)
    logy = y0.log()
    deriv = arb(144) / y0 + arb(log_power) / (y0 * logy) - 3
    if not (deriv < 0):
        raise SystemExit("il prodotto non decresce da y=1000")
    eps0 = Bmax * (-3 * y0).exp()
    eps_max = eps0 * logy**8
    tail = (
        K
        * arb(2) ** 25
        / N400
        * y0**144
        * logy**log_power
        * arb(16)
        * eps0
        * (1 + eps_max) ** 15
    )
    if not (tail < 1):
        raise SystemExit(f"coda y>=1000 non dominata: {tail}")
    tail_upper = (tail.upper() * (1 + arb("1e-25"))).str(
        30, radius=False
    )
    log(f"coda y>=1000 <= {tail}")

    payload = {
        "schema": SCHEMA,
        "version": VERSION,
        "commit": commit,
        "dirty_code": False,
        "code_sha256": code_hash,
        "source": args.log,
        "constants": args.constants,
        "constants_sha256": const["sha256"],
        "shift": const.get("shift"),
        "shift_sha256": const.get("shift_sha256"),
        "parameters": {
            "dps": 200,
            "partition": "1 on [Y1,200], 10 on [200,1000]",
            "tail_start": "1000",
            "Y1": "pi*e^4",
            "tail_log_power": log_power,
            "PR_tail_uniform": const.get("PR_tail_uniform"),
        },
        "Y1": Y1.str(60, radius=False),
        "intervals": intervals,
        "tail": tail.mid().str(30, radius=False),
        "tail_upper": tail_upper,
        "max_product": (
            worst[0].upper() * (1 + arb("1e-25"))
        ).str(30, radius=False),
    }
    payload["sha256"] = canonical_hash(payload)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=1, sort_keys=True)
        fh.write("\n")
    log(
        f"intervalli={len(intervals)}  massimo prodotto={worst[0]} "
        f"in [{worst[1]},{worst[2]}]"
    )
    log(f"hash={payload['sha256']}")
    log.close()


if __name__ == "__main__":
    main()
