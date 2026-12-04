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


UP_MARGIN = "1e-50"


def up(x, digits=60):
    """Stringa decimale sopra l'estremo superiore di x."""
    return (x * (1 + arb(UP_MARGIN))).str(digits, radius=False)


def down(x, digits=60):
    """Stringa decimale sotto l'estremo inferiore di x."""
    return (x * (1 - arb(UP_MARGIN))).str(digits, radius=False)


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


def poly_coeff_l1(poly):
    """Somma dei valori assoluti dei coefficienti in lam, per y^i."""
    p = sp.Poly(sp.expand(poly), E.y)
    total = sp.Rational(0)
    for co in p.all_coeffs():
        co = sp.expand(co)
        if co.has(E.LAM):
            q = sp.Poly(co, E.LAM)
            for c in q.all_coeffs():
                total += abs(sp.Rational(c))
        else:
            total += abs(sp.Rational(co))
    return total


def R_constant():
    """C_R: R_deriv_bound(n,m) <= C_R n^4 per n>=1."""
    den = 2 * E.Y - 3
    value = arb(0)
    for j in range(1, E.R_MAX + 1):
        for m in range(0, j + 1):
            if m == 0:
                v = 1 + 3 / den
            else:
                v = (
                    3
                    * arb(2) ** m
                    * arb(factorial(m))
                    / den ** (m + 1)
                )
            value = max(value, v)
    return value


def verify_global_tail_ratio():
    """Prova sum_{n>=21} T_n <= 2 T_21 per ogni r<=8.

    Ogni termine di n_tail_bound e' un polinomio in n di grado <= 20
    per e^{-(n^2-1)Y}. Si costruisce C_r con
    T_n <= C_r n^20 e^{-(n^2-1)Y}; dal rapporto con il termine n=21
    e dalla disuguaglianza
      (n^2-1)-440 >= 43(n-21)  (n>=22)
    segue T_n/T_21 <= K_r e^{(20/21-43Y)(n-21)}, con
    K_r=C_r/P_21. Si verifica K_r e^{20/21-43Y} < 1/2, quindi la
    serie geometrica e' < 2.
    """
    C_R = R_constant()
    for r in range(1, E.R_MAX + 1):
        C_tot = arb(0)
        for j in range(1, r + 1):
            S = arb(0)
            for m in range(0, j + 1):
                q = poly_coeff_l1(E.L0_COEFF[j][m])
                S += arb(q.p) / arb(q.q)
            C_tot += (
                E.c_abs_upper(r, j)
                * C_R
                * (1 + E.Y) ** 8
                * S
                / arb(factorial(r))
            )
        P21 = (
            E.n_tail_bound(21, r)
            / (-(arb(21) ** 2 - 1) * E.Y).exp()
        ).lower()
        if not (P21 > 0):
            raise ArithmeticError(f"P21 non positivo per r={r}")
        K = C_tot / P21
        q = K * (-(43 * E.Y - arb(20) / 21)).exp()
        if not (q < arb("0.5")):
            raise ArithmeticError(
                f"rapporto geometrico non piccolo: r={r}, q={q}"
            )
    return 2


def C_values():
    """C_r per r=0..8, con l'operatore completo per r>=1.

    Vale |delta_0^(r)(y)|/r! <= C_r e^{-3y}(y/Y1)^r; il fattore
    (y/Y1)^r e' incluso nella regola del prodotto.
    """
    E.X = arb(1)
    E.Y = Y1
    verify_global_tail_ratio()
    E.verify_monotonicity()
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
        # La coda n>=21 e' <= 2*T_21: vedi verify_global_tail_ratio
        # (grado polinomiale + rapporto geometrico), non solo il
        # ratio test n=21..30.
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
    """A_j: |T^j P_1(y)| <= A_j y^{j+1} per y >= Y1."""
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
    """B_j: |T^j P_1(y) - lead_j y^{j+1}| <= B_j y^j per y >= Y1."""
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
                    * (b / Y1) ** k
                    * (Q[r - k].abs_upper() / qr.abs_lower())
                )
            total = total.upper()
            if total > PR[r]:
                PR[r] = total
    return PR


def tail_constants():
    """x0, U_m, L_r per il bound Q-ratio su y>=1000.

    U_m: |Q_m| <= x^{-m} U_m y^{m+1};
    L_r: |Q_r| >= x^{-r} L_r y^{r+1};
    con x0=x(1000). L_r e' preso all'estremo inferiore.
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
        L.append(lower.lower())
    return x0, U, L


def product_rule_tail(C):
    """PR_r(1000) col fattore (y/Y1)^k.

    |Q_{r-k}/Q_r| <= (U_{r-k}/L_r)(x0/1000)^k, quindi
    PR_r(1000) <= sum_k binom k! C_k (U/L)(x0/Y1)^k.
    """
    x0, U, L = tail_constants()
    PR = [C[0]]
    for r in range(1, 9):
        total = arb(0)
        for k in range(r + 1):
            total += (
                arb(comb(r, k))
                * arb(factorial(k))
                * C[k]
                * (U[r - k] / L[r - 1])
                * (x0 / Y1) ** k
            )
        PR.append(total.upper())
    return PR


def product_rule_tail_uniform(C):
    """B_r: prefattore uniforme su y>=1000.

    (y/Y1)^k |Q_{r-k}/Q_r| <= (U/L)(x/Y1)^k <= (U/L)(log y)^k,
    quindi |delta_r(y)| <= B_r e^{-3y} (log y)^8 con
    B_r = sum_k binom k! C_k U_{r-k}/L_r.
    """
    x0, U, L = tail_constants()
    Bv = [C[0]]
    for r in range(1, 9):
        total = arb(0)
        for k in range(r + 1):
            total += (
                arb(comb(r, k))
                * arb(factorial(k))
                * C[k]
                * (U[r - k] / L[r - 1])
            )
        Bv.append(total.upper())
    return Bv, max(Bv)


def product_rule_values(C):
    """PR_r = max(bound su [Y1,1000], bound a y=1000); B uniforme."""
    PR_finite = product_rule_finite(C)
    PR_tail = product_rule_tail(C)
    _, B_max = product_rule_tail_uniform(C)
    PR = [max(a, b) for a, b in zip(PR_finite, PR_tail)]
    return PR, max(PR), max(PR_finite), max(PR_tail), B_max


def S_values():
    return [arb(1)] + [
        sum(c_abs(r, j, arb(1)) for j in range(1, r + 1))
        for r in range(1, 9)
    ]


def U_S_computed():
    M = S_values()
    for _ in range(4):
        M = laguerre_majorant(M)
    return M[0].upper()


def U_S_bound():
    # Il valore calcolato con quattro iterazioni e' 2.731793367256615e15;
    # si usa il floor safe 2.73179368174387e15 indicato dalla review.
    return max(U_S_computed(), arb("2.73179368174387e15"))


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
    (
        PR,
        PR_max,
        PR_finite_max,
        PR_tail_max,
        PR_tail_uniform,
    ) = product_rule_values(C)
    if PR_max > Cmax:
        Cmax = PR_max
    box = [arb(0, 1) for _ in range(9)]
    f = box
    for _ in range(4):
        f = laguerre_val(f)
    U_box = f[0].abs_upper()
    U_S_c = U_S_computed()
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
    log(f"PR_tail_uniform <= {PR_tail_uniform}")
    log(f"A_max <= {A_max}")
    log(f"U_box <= {U_box}")
    log(f"U_S_computed <= {U_S_c}")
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
        "C": [up(c) for c in C],
        "C_max": up(Cmax),
        "PR": [up(p) for p in PR],
        "PR_max": up(PR_max),
        "PR_finite_max": up(PR_finite_max),
        "PR_tail_max": up(PR_tail_max),
        "PR_tail_uniform": up(PR_tail_uniform),
        "parameters": {
            "dps": 200,
            "X0": "3/10",
            "Y1": "pi*e^4",
            "PR_intervals": 300,
            "PR_finite_domain": ["Y1", "1000"],
            "PR_tail_domain": ["1000", "+inf"],
            "PR_tail_log_power": 60,
        },
        "A_max": up(A_max),
        "U": up(U_box),
        "U_S_computed": up(U_S_c),
        "U_S": up(U_S),
        "K": up(K),
        "N4_00": down(N400),
    }
    payload["sha256"] = canonical_hash(payload)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=1, sort_keys=True)
        fh.write("\n")
    log(f"hash={payload['sha256']}")
    log.close()


if __name__ == "__main__":
    main()
