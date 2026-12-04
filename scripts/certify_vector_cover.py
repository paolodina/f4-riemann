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
from pathlib import Path

from flint import acb, arb, arb_series, ctx

sys.path.insert(0, "scripts")
from certify_f4_local import laguerre_arb, tail_derivative_bounds
from provenance import (
    Logger,
    code_dirty,
    code_sha256,
    code_sha256_at_commit,
    git_head,
)

ctx.dps = 220
ctx.cap = 220

PI = arb.pi()
SCHEMA = "f4-vector-cover"
VERSION = "1.2"
SHIFT_SCHEMA = "f-shift-all"
SHIFT_VERSION = "1.1"
DEN = {1: (4, 3), 2: (32, 10), 3: (4096, 24), 4: (2**25, 52)}
DEN_STR = {
    1: "4*x**3",
    2: "32*x**10",
    3: "4096*x**24",
    4: "33554432*x**52",
}
AB = [(5, 1), (10, 2), (20, 4), (40, 8), (80, 16)]
CODE_FILES = [
    "scripts/certify_vector_cover.py",
    "scripts/certify_f4_local.py",
    "scripts/certify_local.py",
    "scripts/certify_tail_e0.py",
    "scripts/check_tail_ratios.py",
    "scripts/perturbation_bound.py",
    "scripts/export_shift_all.py",
    "scripts/verify_shift_all.py",
    "scripts/provenance.py",
]
SHIFT_CODE_FILES = [
    "scripts/export_shift_all.py",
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
    if payload.get("schema") != SHIFT_SCHEMA:
        raise SystemExit("schema shift inatteso")
    if payload.get("version") != SHIFT_VERSION:
        raise SystemExit("versione shift inattesa")
    if canonical_hash(payload) != payload.get("sha256"):
        raise SystemExit("hash shift mismatch")
    if payload.get("dirty_code") is not False:
        raise SystemExit("shift generato con codice dirty")
    commit = payload.get("commit")
    code_hash = payload.get("code_sha256")
    if not commit or not code_hash:
        raise SystemExit("provenienza shift mancante")
    if code_sha256(SHIFT_CODE_FILES) != code_hash:
        raise SystemExit("shift code_sha256 non corrisponde ai file correnti")
    if code_sha256_at_commit(commit, SHIFT_CODE_FILES) != code_hash:
        raise SystemExit("shift code_sha256 non corrisponde al commit")
    source = payload.get("source")
    if not source:
        raise SystemExit("source shift mancante")
    log_path = Path(source)
    if not log_path.exists():
        raise SystemExit(f"log shift mancante: {log_path}")
    log_text = log_path.read_text(encoding="utf-8")
    if f"code_sha256={code_hash}" not in log_text:
        raise SystemExit("il log shift non contiene code_sha256")
    if f"commit={commit}" not in log_text:
        raise SystemExit("il log shift non contiene il commit")

    x0 = arb(payload["x0"]["p"]) / arb(payload["x0"]["q"])
    if not (x0 > 0):
        raise SystemExit("x0 shift non positivo")
    if not (x0 <= arb("0.2").sqrt()):
        raise SystemExit("x0 shift fuori dal dominio della copertura")
    y0 = PI * (4 * x0).exp()

    polynomials = payload.get("polynomials", {})
    if set(polynomials) != {"1", "2", "3", "4"}:
        raise SystemExit("chiavi shift inattese")
    data = {}
    for key in ["1", "2", "3", "4"]:
        poly = polynomials[key]
        k = int(key)
        if poly.get("denominator") != DEN_STR[k]:
            raise SystemExit(f"denominatore shift inatteso per k={key}")
        coeffs = []
        support = set()
        for item in poly["coefficients"]:
            i, j = int(item["i"]), int(item["j"])
            value = arb(0)
            for n, q, ay, ap in item["terms"]:
                value += (arb(n) / arb(q)) * y0**ay * PI**ap
            if not (value > 0):
                raise SystemExit(f"coefficiente shift non positivo: k={key}")
            coeffs.append((i, j, value))
            support.add((i, j))
        if not coeffs:
            raise SystemExit(f"polinomio shift vuoto: k={key}")
        imax = max(i for i, _ in support)
        jmax = max(j for _, j in support)
        expected = {(i, j) for i in range(imax + 1) for j in range(jmax + 1)}
        if support != expected:
            raise SystemExit(f"supporto shift incompleto: k={key}")
        if (0, 0) not in support:
            raise SystemExit(f"coefficiente (0,0) mancante: k={key}")
        data[k] = coeffs

    # Controllo campione dell'identita' N_k = d_k x^m P_k, che e' quella
    # usata da M_bounds.  Non sostituisce la derivazione simbolica, ma
    # impedisce che un JSON shiftato con coefficienti arbitrari entri
    # silenziosamente nei bound.
    for cstr in ("0.5", "1.0"):
        c = arb(cstr)
        xs = c.sqrt()
        ys = PI * (4 * xs).exp()
        u = xs - x0
        z = ys - y0
        _, xser, G = point_series(c, 20, 1)
        for k in range(1, 5):
            dk, mk = DEN[k]
            E = (
                arb(AB[k][0]) * xser
                - arb(AB[k][1]) * (4 * xser).exp() * PI
            ).exp()
            Nser = G[k] / E * arb(dk) * xser**mk
            value = Nser.coeffs()[0]
            polyval = arb(0)
            for i, j, co in data[k]:
                polyval += co * u**i * z**j
            scale = max(
                value.abs_upper(),
                polyval.abs_upper(),
                arb("1e-300"),
            )
            if not (
                (value - polyval).abs_upper() <= scale * arb("1e-18")
            ):
                raise SystemExit(
                    f"identita' N_{k} non verificata in c={cstr}"
                )

    # Controllo nel punto di shift X0: il coefficiente (0,0) e' quello
    # usato per N_k(X0,Y0); un campione a c=0.5/1.0 non lo vede.
    # c e' t: x0 e' un valore di x, quindi c = x0^2.
    c = x0**2
    _, xser, G = point_series(c, 20, 1)
    for k in range(1, 5):
        dk, mk = DEN[k]
        E = (
            arb(AB[k][0]) * xser
            - arb(AB[k][1]) * (4 * xser).exp() * PI
        ).exp()
        Nser = G[k] / E * arb(dk) * xser**mk
        value = Nser.coeffs()[0]
        polyval = next(
            co for i, j, co in data[k] if i == 0 and j == 0
        )
        scale = max(
            value.abs_upper(), polyval.abs_upper(), arb("1e-300")
        )
        if not ((value - polyval).abs_upper() <= scale * arb("1e-18")):
            raise SystemExit(
                f"identita' N_{k} non verificata in X0"
            )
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
    """Lower bound of cos on an argument interval.

    Usa l'enclosure di Arb su tutto l'intervallo: e' valida per ogni
    ampiezza e non dipende dall'elenco finito di punti critici.
    """
    return ang.cos().lower()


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
    # Coda: |H_m| <= M/rho^m.  Il rapporto tra i termini
    # C(m,j) q^(m-j) e' q*(m+1)/(m+1-j), massimo in m=J+1 e
    # decrescente per m>=J+1 quando q<1.  Il bound con 1/(1-q)
    # e' quindi insufficiente (fallisce gia' per j=1).
    q = h / rho
    rmax = q * arb(J + 2) / arb(J + 2 - j)
    if not (rmax < 1):
        raise ArithmeticError("coda H non convergente")
    tail = (
        M
        / rho**j
        * arb(comb(J + 1, j))
        * q ** (J + 1 - j)
        / (1 - rmax)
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
        e4_upper = e4.upper()
        e4_allow = e4_upper.abs_upper() * arb("1e-50") + e4_upper.rad()
        m_upper = []
        m_rad = []
        for m in M:
            mu = m.upper()
            m_upper.append(mu.str(60, radius=False))
            m_rad.append(
                (mu.abs_upper() * arb("1e-50") + mu.rad()).str(5, radius=False)
            )
        cells.append(
            {
                "a": a_str,
                "b": b_str,
                "e4_upper": e4_upper.str(60, radius=False),
                "e4_rad": e4_allow.str(5, radius=False),
                "M_upper": m_upper,
                "M_rad": m_rad,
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
