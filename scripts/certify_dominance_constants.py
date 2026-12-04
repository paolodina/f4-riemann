#!/usr/bin/env python3
"""Costanti certificate per la dominanza t>=1 (operatore completo).

- C_r: bound di |delta_0^(r)|/r! per delta_0=rho/s1, nella forma
  <= C_r e^{-3y}, con l'operatore esatto D_t^r (certify_tail_e0).
  Per r=0 il rapporto diretto e' n^2(2n^2y-3)/(2y-3)e^{-(n^2-1)y}.
- Regola del prodotto: per eps_r=|rho^(r)|/|s1^(r)| vale
  eps_r <= sum_{k=0}^r C(r,k) k! C_k |s1^(r-k)/s1^(r)|.
  Il certificato maggiora questa somma su [Y1,1000] con 300 intervalli
  log e valutazione intervallare di Q_m, e su [1000,inf) con un bound
  polinomiale uniforme (A_j, B_j, U_m, L_r); il massimo e' a Y1 ed e'
  molto sotto C_max.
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


_POLYS = None
_POLY_COEFFS = None


def poly_objects():
    global _POLYS
    if _POLYS is not None:
        return _POLYS
    y = sp.symbols("y", positive=True)
    pi = sp.pi

    def T(P):
        return sp.expand(
            2 * y * sp.diff(P, y) + (sp.Rational(5, 2) - 2 * y) * P
        )

    P = pi * (2 * y - 3)
    out = []
    for _ in range(9):
        out.append(sp.Poly(sp.expand(P), y))
        P = T(P)
    _POLYS = out
    return out


def poly_coeffs():
    global _POLY_COEFFS
    if _POLY_COEFFS is not None:
        return _POLY_COEFFS
    out = []
    for poly in poly_objects():
        cs = []
        for c in poly.all_coeffs():
            q = sp.Rational(sp.simplify(c / sp.pi))
            cs.append((arb(int(q.p)) / arb(int(q.q))) * PI)
        out.append(cs)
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


def A_bounds_list():
    """A_j: |L^j P_1(y)| <= A_j y^{j+1} per y >= Y1."""
    out = []
    for poly in poly_objects():
        d = poly.degree()
        total = arb(0)
        for (deg,), c in poly.terms():
            q = sp.Rational(sp.simplify(c / sp.pi))
            total += (
                abs((arb(int(q.p)) / arb(int(q.q))) * PI)
                / Y1 ** (d - deg)
            )
        out.append(total)
    return out


def B_bounds_list():
    """B_j: |L^j P_1(y) - lead_j y^{j+1}| <= B_j y^j per y >= Y1."""
    out = []
    for poly in poly_objects():
        d = poly.degree()
        total = arb(0)
        for (deg,), c in poly.terms():
            if deg == d:
                continue
            q = sp.Rational(sp.simplify(c / sp.pi))
            total += (
                abs((arb(int(q.p)) / arb(int(q.q))) * PI)
                / Y1 ** (d - 1 - deg)
            )
        out.append(total)
    return out


def c_coeff(m, j):
    q = sp.Rational(
        sp.factorial(2 * m - j - 1)
        / (sp.factorial(m - j) * sp.factorial(j - 1) * 4 ** (m - j))
    )
    return arb(int(q.p)) / arb(int(q.q))


def product_rule_finite(C, intervals=300):
    """PR_r su [Y1,1000] con suddivisione log e valutazione intervallare."""
    lo = math.log(float(Y1))
    hi = math.log(1000.0)
    ends = [Y1]
    for i in range(1, intervals):
        ends.append(arb(str(math.exp(lo + (hi - lo) * i / intervals))))
    ends.append(arb(1000))
    PR = [arb(0)] * 9
    for i in range(intervals):
        a, b = ends[i], ends[i + 1]
        yv = arb((a + b) / 2, (b - a) / 2)
        Q = [Q_value(m, yv) for m in range(9)]
        for r in range(9):
            qr = Q[r]
            if qr.contains(0):
                raise ArithmeticError(f"Q_{r} contiene 0 in [{a},{b}]")
            total = arb(0)
            for k in range(r + 1):
                total += (
                    arb(comb(r, k))
                    * arb(factorial(k))
                    * C[k]
                    * (Q[r - k].abs_upper() / qr.abs_lower())
                )
            total = total.upper()
            if total > PR[r]:
                PR[r] = total
    return PR


def product_rule_tail(C):
    """PR_r per y>=1000 con bound polinomiale uniforme.

    Q_m(y) = sum_j c_{m,j}(x) L^j P_1(y), x>=x0. Con
    |L^j P_1| <= A_j y^{j+1} e
    |L^r P_1| >= (|lead_r| - B_r/y) y^{r+1},
    si ottiene |Q_{r-k}/Q_r| <= (U_{r-k}/L_r)(x0/1000)^k.
    """
    x0 = (arb(1000) / PI).log() / 4
    A = A_bounds_list()
    B = B_bounds_list()
    U = []
    for m in range(9):
        total = A[m]
        for j in range(1, m):
            total += c_coeff(m, j) * x0 ** (-(m - j)) * A[j]
        U.append(total)
    L = []
    for r in range(1, 9):
        lead = arb(2) ** r * arb(2) * PI
        S = arb(0)
        for j in range(1, r):
            S += c_coeff(r, j) * x0 ** (-(r - j)) * A[j]
        lower = lead - (B[r] + S) / arb(1000)
        if not (lower > 0):
            raise ArithmeticError(f"L_{r} non positivo")
        L.append(lower.upper())
    PR = [C[0]]
    for r in range(1, 9):
        total = arb(0)
        for k in range(r + 1):
            total += (
                arb(comb(r, k))
                * arb(factorial(k))
                * C[k]
                * (U[r - k] / L[r - 1])
                * (x0 / arb(1000)) ** k
            )
        PR.append(total.upper())
    return PR


def product_rule_values(C):
    """PR_r = max(bound su [Y1,1000], bound su [1000,inf))."""
    PR_finite = product_rule_finite(C)
    PR_tail = product_rule_tail(C)
    PR = [max(a, b) for a, b in zip(PR_finite, PR_tail)]
    return PR, max(PR), max(PR_finite), max(PR_tail)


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
    PR, PR_max, PR_finite_max, PR_tail_max = product_rule_values(C)
    if PR_max > Cmax:
        Cmax = PR_max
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
    log(f"PR_finite_max <= {PR_finite_max}")
    log(f"PR_tail_max <= {PR_tail_max}")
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
        "PR_finite_max": PR_finite_max.str(60, radius=False),
        "PR_tail_max": PR_tail_max.str(60, radius=False),
        "parameters": {
            "dps": 200,
            "X0": "3/10",
            "Y1": "pi*e^4",
            "PR_intervals": 300,
            "PR_finite_domain": ["Y1", "1000"],
            "PR_tail_domain": ["1000", "+inf"],
        },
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
