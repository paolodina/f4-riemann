#!/usr/bin/env python3
"""Certificato vettoriale di f4(s)>0 su [A,B] con la catena logaritmica.

Per ogni cella [a,b] (centro c, semilarghezza h):
- M_k=sup|1/M_k| sul disco |t-c|<=rho, con i numeratori shiftati N_k
  (coefficienti positivi in x=X0+u, y=Y0+z) e un Taylor model di N_k;
- e_0(r)=sup|delta_0^(r)|/r! sulla cella, dalla serie theta intervallare
  n=2..N piu' la coda n>N;
- H_j=(1/M_k)^(j)(c)/j! puntuali, resi uniformi sulla cella con la
  correzione binomiale e la coda di Cauchy (M_k, rho);
- propagazione vettoriale per-derivata della ricorrenza di delta_k.

È un certificato numerico Arb/acb, non una formalizzazione.
"""

import argparse
import hashlib
import json
import math
import sys
from fractions import Fraction
from math import comb, factorial

from flint import acb, arb, arb_series, ctx

sys.path.insert(0, "scripts")
from certify_f4_local import laguerre_arb, tail_derivative_bounds
from provenance import Logger, code_dirty, code_sha256, git_head

ctx.dps = 220
ctx.cap = 220

PI = arb.pi()
SCHEMA = "f4-vector-cover"
VERSION = "1.1"
DEN = {1: (4, 3), 2: (32, 10), 3: (4096, 24), 4: (2**25, 52)}
AB = [(5, 1), (10, 2), (20, 4), (40, 8), (80, 16)]
CODE_FILES = [
    "scripts/certify_vector_cover.py",
    "scripts/certify_f4_local.py",
    "scripts/check_tail_ratios.py",
    "scripts/provenance.py",
]


def frac_decimal(value, digits):
    """Rappresentazione decimale esatta di una Fraction con `digits` cifre."""
    scale = 10**digits
    scaled = value * scale
    if scaled.denominator != 1:
        raise SystemExit(f"griglia non decimale: {value}")
    n = scaled.numerator
    sign = "-" if n < 0 else ""
    n = abs(n)
    return f"{sign}{n // scale}.{n % scale:0{digits}d}"


def canonical_hash(payload):
    body = {k: v for k, v in payload.items() if k != "sha256"}
    encoded = json.dumps(body, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode()).hexdigest()


def load_shift(path):
    with open(path, encoding="utf-8") as f:
        payload = json.load(f)
    if payload.get("schema") != "f-shift-all":
        raise SystemExit("schema shift inatteso")
    if canonical_hash(payload) != payload.get("sha256"):
        raise SystemExit("hash shift mismatch")
    x0 = arb(payload["x0"]["p"]) / arb(payload["x0"]["q"])
    y0 = PI * (4 * x0).exp()
    data = {}
    for key, poly in payload["polynomials"].items():
        coeffs = []
        for item in poly["coefficients"]:
            value = arb(0)
            for n, q, ay, ap in item["terms"]:
                value += (arb(n) / arb(q)) * y0**ay * PI**ap
            if not (value > 0):
                raise SystemExit(f"coefficiente shift non positivo: k={key}")
            coeffs.append((item["i"], item["j"], value))
        data[int(key)] = coeffs
    return x0, y0, data, payload["sha256"]


def interval(a, b):
    a, b = arb(a), arb(b)
    return arb((a + b) / 2, (b - a) / 2)


def arc_rect(c, r, th0, dth):
    th = arb(th0 + dth / 2, dth / 2)
    return acb(arb(c) + r * th.cos(), r * th.sin())


def point_series(c, length, n_max):
    z = arb_series([arb(c), arb(1)], prec=length)
    x = z.sqrt()
    q = PI * (4 * x).exp()
    s1 = PI * (2 * q - 3) * (5 * x - q).exp()
    G = [s1]
    for _ in range(4):
        G.append(laguerre_arb(G[-1]))
    return z, x, G


def cos_lower(ang):
    """Lower bound of cos on an argument interval (width < pi)."""
    lo, hi = ang.lower(), ang.upper()
    if hi - lo >= arb.pi():
        return arb(-1)
    candidates = [lo, hi]
    for crit in [arb(0), arb.pi(), -arb.pi(), 2 * arb.pi(), -2 * arb.pi()]:
        if lo <= crit <= hi:
            candidates.append(crit)
    return min(c.cos() for c in candidates)


def polar_min(k, c, rho, data, x0, y0, narc):
    """Lower bound of Re N_k on |t-c|=rho, via aritmetica polare.

    Re N_k e' armonica; se e' positiva sul bordo, lo e' nel disco e
    |N_k| >= Re N_k >= questo minimo. Certifica anche l'assenza di zeri.
    """
    best = None
    for j in range(narc):
        tb = arc_rect(c, rho, j * 2 * math.pi / narc, 2 * math.pi / narc)
        x = tb.sqrt()
        y = PI * (4 * x).exp()
        u = x - x0
        z = y - y0
        ua, za = u.arg(), z.arg()
        ul, um = u.abs_lower(), u.abs_upper()
        zl, zm = z.abs_lower(), z.abs_upper()
        lower = arb(0)
        for i, jj, co in data[k]:
            ang = arb(i) * ua + arb(jj) * za
            cmin = cos_lower(ang)
            if cmin >= 0:
                # cos positivo: serve il modulo minimo
                lower += co * ul**i * zl**jj * cmin
            elif cmin < 0:
                # cos negativo: il caso peggiore usa il modulo massimo
                lower += co * um**i * zm**jj * cmin
            else:
                # intervallo a cavallo di zero: uso l'estremo negativo
                lower += co * um**i * zm**jj * arb(cmin.lower())
        best = lower if best is None or lower < best else best
    return best


def model_bounds(ncoef, c, rho, rho2, a_max, J, narc):
    rem = a_max * (rho / rho2) ** (J + 1) / (1 - rho / rho2)
    lo = None
    hi = None
    for j in range(narc):
        tb = arc_rect(c, rho, j * 2 * math.pi / narc, 2 * math.pi / narc)
        z = tb - c
        val = arb(0)
        for q in range(J, -1, -1):
            val = val * z + ncoef[q]
        low = val.abs_lower() - rem
        high = val.abs_upper() + rem
        lo = low if lo is None or low < lo else lo
        hi = high if hi is None or high > hi else hi
    return lo, hi


def M_bounds(c, data, x0, y0, rho, rho2, J, narc):
    _, x, G = point_series(c, J + 20, 1)
    nums = []
    for k in range(5):
        E = (arb(AB[k][0]) * x - arb(AB[k][1]) * (4 * x).exp() * PI).exp()
        P = G[k] / E
        if k == 0:
            nums.append(P)
        else:
            dk, mk = DEN[k]
            nums.append(P * arb(dk) * x**mk)
    xmin = (c - rho2).sqrt()
    xmax = (c + rho2).sqrt()
    ymax = PI * (4 * xmax).exp()
    a_max = [PI * (2 * ymax + 3)]
    for k in [1, 2, 3, 4]:
        umax = xmax + x0
        zmax = ymax + y0
        total = arb(0)
        for i, j, co in data[k]:
            total += co * umax**i * zmax**j
        a_max.append(total)
    bounds = [
        model_bounds(nums[k].coeffs(), c, rho, rho2, a_max[k], J, narc)
        for k in range(5)
    ]
    out = []
    for k in range(4):
        num = bounds[k][1] ** 2
        den = polar_min(k + 1, c, rho, data, x0, y0, narc)
        if not (den > 0):
            raise ArithmeticError(f"Re N_{k+1} non positivo in c={c}")
        if k == 0:
            out.append(num * arb(4) * xmax**3 / den)
        else:
            dk, mk = DEN[k]
            dk1, mk1 = DEN[k + 1]
            out.append(
                num
                * arb(dk1)
                * xmax**mk1
                / (arb(dk) ** 2 * xmin ** (2 * mk) * den)
            )
    return out


def e0_bounds(a, b, n_theta):
    L = 14
    z = arb_series([interval(a, b), arb(1)], prec=L)
    x = z.sqrt()
    s1 = arb_series([arb(0)], prec=L)
    rho = arb_series([arb(0)], prec=L)
    for n in range(1, n_theta + 1):
        q = PI * n**2 * (4 * x).exp()
        term = PI * n**2 * (2 * q - 3) * (5 * x - q).exp()
        if n == 1:
            s1 += term
        else:
            rho += term
    delta = rho / s1
    inv = 1 / s1
    dc = delta.coeffs()
    ic = inv.coeffs()
    T = tail_derivative_bounds(n_theta, str(a), str(b))
    out = []
    for r in range(9):
        value = dc[r].abs_upper()
        # coda n>N: delta=rho/s1, Leibniz; T[i] >= sup|rho^(i)|
        tail = arb(0)
        for i in range(r + 1):
            tail += T[i] * ic[r - i].abs_upper() / arb(factorial(i))
        value += tail
        out.append(value)
    return out


def H_series(c, J):
    _, _, G = point_series(c, J + 20, 1)
    return [(G[k] * G[k] / G[k + 1]).coeffs() for k in range(4)]


def hsup(coeffs, j, h, M, rho, J):
    total = arb(0)
    for m in range(j, min(J, len(coeffs) - 1) + 1):
        total += arb(comb(m, j)) * abs(coeffs[m]) * h ** (m - j)
    # coda: |H_m| <= M/rho^m, C(m,j) <= m^j/j!, m^j q^m decrescente
    q = h / rho
    # sum_{m>J} C(m,j) q^(m-j) <= (J+1)^j/j! * q^(J+1-j)/(1-q)
    # (m^j q^m decrescente per m>=J+1, J=80, q=0.25)
    tail = (
        M
        / rho**j
        * arb((J + 1) ** j)
        / arb(factorial(j))
        * q ** (J + 1 - j)
        / (1 - q)
    )
    return total + tail


def propagate(e, H, rmax):
    out = []
    for r in range(rmax + 1):
        value = arb(2) * e[r]
        value += sum(e[i] * e[r - i] for i in range(r + 1))
        value += sum(
            (i + 1) * (j + 1) * e[i + 1] * e[j + 1] * H[r - i - j]
            for i in range(r + 1)
            for j in range(r + 1 - i)
        )
        value += sum(
            (j + 2) * (j + 1) * e[j + 2] * H[r - j]
            for j in range(r + 1)
        )
        value += sum(
            e[i] * (j + 2) * (j + 1) * e[j + 2] * H[r - i - j]
            for i in range(r + 1)
            for j in range(r + 1 - i)
        )
        out.append(value)
    return out


def cell_certificate(a, b, data, x0, y0, args):
    h = (arb(b) - arb(a)) / 2
    c = (arb(a) + arb(b)) / 2
    rho = arb(args.rho)
    rho2 = arb(args.rho2)
    M = M_bounds(c, data, x0, y0, rho, rho2, args.J, args.narc)
    e = e0_bounds(a, b, args.n_theta)
    coeffs = H_series(c, args.J)
    for k in range(4):
        rmax = 6 - 2 * k
        H = [hsup(coeffs[k], j, h, M[k], rho, args.J) for j in range(rmax + 1)]
        e = propagate(e, H, rmax)
    return e[0], M


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("a", nargs="?", default="0.2")
    parser.add_argument("b", nargs="?", default="1")
    parser.add_argument("--h", default="0.0005")
    parser.add_argument("--rho", default="0.002")
    parser.add_argument("--rho2", default="0.004")
    parser.add_argument("--J", type=int, default=80)
    parser.add_argument("--narc", type=int, default=30)
    parser.add_argument("--n-theta", type=int, default=40)
    parser.add_argument(
        "--shift", default="results/certificates/f_shift_all_030.json"
    )
    parser.add_argument(
        "--out", default="results/certificates/f4_vector_02_1.json"
    )
    parser.add_argument(
        "--log", default="results/logs/2026-12-04_certify_vector_02_1.log"
    )
    args = parser.parse_args()

    if code_dirty(CODE_FILES):
        raise SystemExit(
            "codice non committato o modificato: committa prima di generare"
        )

    x0, y0, data, shift_hash = load_shift(args.shift)
    commit = git_head()
    code_hash = code_sha256(CODE_FILES)
    log = Logger(args.log)
    log(f"# {SCHEMA} v{VERSION}")
    log(f"# commit={commit}")
    log(f"# code_sha256={code_hash}")
    log(f"# shift={args.shift} sha256={shift_hash}")
    log(
        f"# a={args.a} b={args.b} h={args.h} rho={args.rho} "
        f"rho2={args.rho2} J={args.J} narc={args.narc} "
        f"n_theta={args.n_theta}"
    )

    a0, b0 = Fraction(args.a), Fraction(args.b)
    hf = Fraction(args.h)
    cells = []
    t = a0
    worst = None
    while t < b0:
        b = min(t + 2 * hf, b0)
        if b - t != 2 * hf:
            raise SystemExit("cella finale di larghezza anomala")
        a_str = frac_decimal(t, 4)
        b_str = frac_decimal(b, 4)
        e4, M = cell_certificate(a_str, b_str, data, x0, y0, args)
        if not (e4 < 1):
            raise SystemExit(f"E_4 >= 1 in [{t},{b}]: {e4}")
        cells.append(
            {
                "a": a_str,
                "b": b_str,
                "e4": e4.mid().str(40, radius=False),
                "e4_rad": e4.rad().str(5, radius=False),
                "M": [m.mid().str(20, radius=False) for m in M],
            }
        )
        if worst is None or e4 > worst[0]:
            worst = (e4, t, b)
        log(f"[{a_str},{b_str}]  E4={e4}")
        t = b

    payload = {
        "schema": SCHEMA,
        "version": VERSION,
        "region": [frac_decimal(a0, 4), frac_decimal(b0, 4)],
        "parameters": {
            "h": args.h,
            "rho": args.rho,
            "rho2": args.rho2,
            "J": args.J,
            "narc": args.narc,
            "n_theta": args.n_theta,
            "dps": ctx.dps,
            "shift": args.shift,
        },
        "source": args.log,
        "commit": commit,
        "dirty_code": False,
        "code_sha256": code_hash,
        "shift_sha256": shift_hash,
        "cells": cells,
    }
    payload["sha256"] = canonical_hash(payload)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=1, sort_keys=True)
        f.write("\n")
    log(
        f"celle={len(cells)}  massimo E4={worst[0]} in "
        f"[{frac_decimal(worst[1], 4)},{frac_decimal(worst[2], 4)}]"
    )
    log(f"hash={payload['sha256']}")
    log.close()


if __name__ == "__main__":
    main()
