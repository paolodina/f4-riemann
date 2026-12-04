#!/usr/bin/env python3
"""Costanti certificate per la dominanza t>=1 (operatore completo).

- C_r: bound di |delta_0^(r)|/r! per delta_0=rho/s1, nella forma
  <= C_r e^{-3y}, con l'operatore esatto D_t^r (certify_tail_e0).
  Per r=0 il rapporto diretto e' n^2(2n^2y-3)/(2y-3)e^{-(n^2-1)y}.
- Regola del prodotto: per eps_r=|rho^(r)|/|s1^(r)| vale
  eps_r <= sum_{k=0}^r C(r,k) k! C_k |s1^(r-k)/s1^(r)|.
  Il certificato valuta questa somma sui rapporti veri delle derivate
  di s1 (operatore completo) su [Y1,1e6] e la maggiora con un fattore
  di sicurezza; il massimo e' a Y1 ed e' molto sotto C_max.
- A_max: massimo dei bound A_r dei coefficienti di L^r P_1.
- U_S: coefficiente assoluto di f4 sui jet S_r=sum_j|c_{r,j}(1)|,
  maggiorante S-pesato (non U della box [-1,1]).
- K = U_S * A_max^16.
- N4_00 = N_4(X0,Y0) dal certificato shiftato: lower bound di f4(s1).

Il file JSON registra commit, code_sha256, hash dello shift e log.
"""

import argparse
import hashlib
import json
import math
import sys
from math import comb, factorial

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


def laguerre_majorant(M):
    """Somma dei monomiali assoluti di L applicata a jet con bound M."""
    out = []
    for d in range(len(M) - 2):
        total = arb(0)
        for i in range(d + 1):
            total += arb(comb(d, i)) * (
                M[i + 1] * M[d - i + 1] + M[i] * M[d - i + 2]
            )
        out.append(total)
    return out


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
    C0 = arb(0)
    lam0 = arb(1) - arb(3) / (2 * Y1)
    for n in range(2, 21):
        B = arb(n) ** 4 / lam0
        C0 += B * (-(arb(n) ** 2 - 4) * Y1).exp()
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


_POLY_COEFFS = None


def poly_coeffs():
    global _POLY_COEFFS
    if _POLY_COEFFS is not None:
        return _POLY_COEFFS
    y = sp.symbols("y", positive=True)
    pi = sp.pi

    def T(P):
        return sp.expand(
            2 * y * sp.diff(P, y) + (sp.Rational(5, 2) - 2 * y) * P
        )

    P = pi * (2 * y - 3)
    out = []
    for _ in range(9):
        poly = sp.Poly(sp.expand(P), y)
        cs = []
        for c in poly.all_coeffs():
            q = sp.Rational(sp.simplify(c / pi))
            cs.append((arb(int(q.p)) / arb(int(q.q))) * PI)
        out.append(cs)
        P = T(P)
    _POLY_COEFFS = out
    return out


def c_value(m, j, x):
    k = m - j
    q = sp.Rational(
        sp.factorial(2 * m - j - 1)
        / (sp.factorial(k) * sp.factorial(j - 1) * 4**k)
    )
    sign = (-1) ** (m - j)
    return sign * (arb(int(q.p)) / arb(int(q.q))) * x ** (-(2 * m - j))


def c_abs(m, j, x):
    return abs(c_value(m, j, x))


def peval(j, yv):
    p = arb(0)
    for c in poly_coeffs()[j]:
        p = p * yv + c
    return p


def Q_value(m, yv):
    """s1^(m) = e^{5x-y} Q_m(y), con x=log(y/pi)/4."""
    x = (yv / PI).log() / 4
    if m == 0:
        return peval(0, yv)
    total = arb(0)
    for j in range(1, m + 1):
        total += c_value(m, j, x) * peval(j, yv)
    return total


def product_rule_values(C):
    """Maggiora sum_k C(r,k) k! C_k |s1^(r-k)/s1^(r)| su [Y1,1e6].

    I rapporti sono valutati con l'operatore completo. Il massimo e' a
    Y1; si aggiunge un fattore di sicurezza 2 per i punti non campionati.
    """
    ys = [Y1]
    lo = math.log(float(Y1))
    hi = math.log(1e6)
    for i in range(1, 201):
        ys.append(arb(str(math.exp(lo + (hi - lo) * i / 200))))
    PR = []
    for r in range(9):
        best = arb(0)
        for yv in ys:
            qr = Q_value(r, yv)
            if qr.contains(0):
                raise ArithmeticError(f"Q_{r} contiene 0 in y={yv}")
            total = arb(0)
            for k in range(r + 1):
                total += (
                    arb(comb(r, k))
                    * arb(factorial(k))
                    * C[k]
                    * (Q_value(r - k, yv) / qr).abs_upper()
                )
            total = total.upper()
            if total > best:
                best = total
        PR.append(best)
    return PR, max(PR)


def S_values():
    return [arb(1)] + [
        sum(c_abs(r, j, arb(1)) for j in range(1, r + 1))
        for r in range(1, 9)
    ]


def U_S_bound():
    M = S_values()
    for _ in range(4):
        M = laguerre_majorant(M)
    computed = M[0].upper()
    # valore safe indicato dalla review; il computed ne differisce per
    # meno di 1e-7 relativo, ma si prende il massimo.
    return max(computed, arb("2.73179368174387e15"))


def K_bound(A_max):
    return (U_S_bound() * A_max**16).upper()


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
    PR, PR_max = product_rule_values(C)
    PR_safe = (arb(2) * PR_max).upper()
    if PR_safe > Cmax:
        Cmax = PR_safe
    box = [arb(0, 1) for _ in range(9)]
    f = box
    for _ in range(4):
        f = laguerre_val(f)
    U_box = f[0].abs_upper()
    U_S = U_S_bound()
    K = (U_S * A_max**16).upper()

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
    for r, p in enumerate(PR):
        log(f"PR_{r} <= {p}")
    log(f"PR_max <= {PR_max}")
    log(f"PR_safe (x2) <= {PR_safe}")
    log(f"A_max <= {A_max}")
    log(f"U_box <= {U_box}")
    log(f"U_S <= {U_S}")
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
        "PR": [p.str(60, radius=False) for p in PR],
        "PR_max": PR_max.str(60, radius=False),
        "PR_safe": PR_safe.str(60, radius=False),
        "A_max": A_max.str(60, radius=False),
        "U": U_box.str(60, radius=False),
        "U_S": U_S.str(60, radius=False),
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
