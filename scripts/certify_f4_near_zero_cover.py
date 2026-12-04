"""Certificato di copertura adattiva su [0,0.01].

Copia strumentata di certify_f4_full_interval.py: esporta le foglie
certificate (a,b,lower,depth) in un JSON con provenance. La matematica
e' identica; la derivazione di M4 resta da formalizzare e il JSON lo
dichiara esplicitamente.
"""

import argparse
import hashlib
import json
import sys

from flint import arb, arb_series, ctx
from math import factorial, comb

from provenance import code_dirty, code_sha256, git_head

CODE_FILES = [
    "scripts/certify_f4_near_zero_cover.py",
    "scripts/provenance.py",
]

parser = argparse.ArgumentParser()
parser.add_argument(
    "--out", default="results/certificates/f4_near_zero_cover.json"
)
parser.add_argument(
    "--log",
    default="results/logs/2026-12-04_certify_f4_near_zero_cover.log",
)
args = parser.parse_args()

if code_dirty(CODE_FILES):
    raise SystemExit(
        "codice non committato o modificato: committa prima di generare"
    )

commit = git_head()
code_hash = code_sha256(CODE_FILES)

print(f"# f4-near-zero-cover v1.0")
print(f"# commit={commit}")
print(f"# code_sha256={code_hash}")
print(f"# source={args.log}")

# ============================================================
# CONFIGURAZIONE
# ============================================================

ctx.dps = 800

T = arb("0.01")

RHO_IN = arb("0.20")
RHO_OUT = arb("0.30")

R_IN = RHO_IN**2
R_OUT = RHO_OUT**2

K = 160
J_MAX = K + 8
MAX_K = 2 * J_MAX

N_THETA = 50
N_CAUCHY = 100

MAX_DEPTH = 20
MAX_INTERVALS = 100000

ctx.cap = J_MAX + 1

pi = arb.pi()


# ============================================================
# POLINOMI q_k
# ============================================================

Q = [[-3, 2]]

for k in range(MAX_K):
    old = Q[-1]
    new = [0] * (len(old) + 1)

    for j, v in enumerate(old):
        new[j] += (4 * j + 5) * v
        new[j + 1] -= 4 * v

    Q.append(new)

CPOLY = [
    sum(abs(v) for v in p)
    for p in Q
]


# ============================================================
# DERIVATE DI THETA IN ZERO E CODA
# ============================================================

def theta_derivative(k):
    total = arb(0)

    for n in range(1, N_THETA + 1):
        x = pi * n**2
        q = arb(0)

        for j, c in enumerate(Q[k]):
            q += c * x**j

        total += pi * n**2 * q * (-pi * n**2).exp()

    n0 = N_THETA + 1
    p = 2 * k + 4

    first = (
        arb(CPOLY[k])
        * pi**(k + 2)
        * n0**p
        * (-pi * n0**2).exp()
    )

    ratio = (
        (arb(n0 + 1) / n0)**p
        * (-pi * (2 * n0 + 1)).exp()
    )

    if not ratio < 1:
        raise ArithmeticError(
            f"Coda theta non valida per k={k}: {ratio}"
        )

    tail = (first / (1 - ratio)).abs_upper()

    return total, tail


# ============================================================
# COEFFICIENTI DI s(t)
# ============================================================

def build_s_coefficients():
    coeff = []

    for j in range(J_MAX + 1):
        # derivative, tail = theta_derivative(2 * j)
        derivative, tail = theta_derivative(2 * j)

        if j in (80, 100, 120, 140, 160, 168):
            print(f"\nTHETA j={j}, k={2*j}")
            print("  derivata:", derivative)
            print("  valore assoluto:", derivative.abs_upper())
            print("  coda:", tail)
            print("  rapporto coda/derivata:",
                  tail / derivative.abs_upper())
        if j in (100, 110, 120):
            print(
                f"j={j}, "
                f"CPOLY={CPOLY[2*j]}, "
                f"tail/derivative={tail / derivative.abs_upper()}"
            )

        divisor = factorial(2 * j)

        center = derivative / divisor
        radius = tail / divisor

        coeff.append(center + arb(0, radius))

    return coeff


# ============================================================
# SERIE E OPERATORE DI LAGUERRE
# ============================================================

def L(g):
    gp = g.derivative()
    return gp**2 - g * gp.derivative()


def compute_f4(s):
    f = s

    for _ in range(4):
        f = L(f)

    return f


# ============================================================
# MAGGIORANTE DI CAUCHY PER s
# ============================================================

def cauchy_bound_s(rho):
    A = (
        pi
        * (-4 * rho).exp()
        * (4 * rho).cos()
    )

    if not A.lower() > 0:
        raise ArithmeticError(f"A non positivo: {A}")

    if not (4 * rho < pi / 2):
        raise ArithmeticError(
            f"serve 4*rho < pi/2 per il maggiorante complesso: rho={rho}"
        )

    total = arb(0)

    for n in range(1, N_CAUCHY + 1):
        term = (
            pi * n**2
            * (2 * pi * n**2 * (4 * rho).exp() + 3)
            * (5 * rho - A * n**2).exp()
        )

        total += term

    C = pi * (2 * pi * (4 * rho).exp() + 3)
    n0 = N_CAUCHY + 1

    first = (
        C
        * n0**4
        * (5 * rho - A * n0**2).exp()
    )

    ratio = (
        (arb(n0 + 1) / n0)**4
        * (-A * (2 * n0 + 1)).exp()
    )

    if not ratio < 1:
        raise ArithmeticError(
            f"Coda Cauchy non valida: {ratio}"
        )

    tail = first / (1 - ratio)

    return (total + tail).upper()


# ============================================================
# MAGGIORANTE DELLE DERIVATE DI s
# ============================================================

def initial_derivative_bounds(M):
    gap = R_OUT - R_IN

    return [
        (
            arb(factorial(r))
            * M
            / gap**r
        ).upper()
        for r in range(9)
    ]


# ============================================================
# PROPAGAZIONE DEI MAGGIORANTI ATTRAVERSO L
# ============================================================

def laguerre_derivative_bounds(G):
    degree = len(G) - 1
    H = []

    for n in range(degree - 1):
        total = arb(0)

        for i in range(n + 1):
            c = comb(n, i)

            total += c * G[i + 1] * G[n - i + 1]
            total += c * G[i] * G[n - i + 2]

        H.append(total.upper())

    return H


def bound_f4_on_disk():
    M = cauchy_bound_s(RHO_OUT)
    G = initial_derivative_bounds(M)

    for _ in range(4):
        G = laguerre_derivative_bounds(G)

    if len(G) != 1:
        raise ArithmeticError(
            "Dimensione inattesa dei maggioranti"
        )

    return G[0], M


# ============================================================
# TRASLAZIONE DEL POLINOMIO
# ============================================================

def shift_polynomial(coeff, center):
    shifted = [coeff[-1]]

    for k in range(len(coeff) - 2, -1, -1):
        new = [arb(0)] * (len(shifted) + 1)

        new[0] = coeff[k] + center * shifted[0]

        for j in range(1, len(shifted)):
            new[j] = (
                center * shifted[j]
                + shifted[j - 1]
            )

        new[-1] = shifted[-1]
        shifted = new

    return shifted


# ============================================================
# LOWER BOUND SU UN SINGOLO INTERVALLO
# ============================================================

def certify_local_interval(coeff, A, B, remainder):
    center = (A + B) / 2
    radius = (B - A) / 2

    shifted = shift_polynomial(coeff, center)

    variation = arb(0)
    power = arb(1)

    for j in range(1, len(shifted)):
        power *= radius

        variation += (
            shifted[j].abs_upper() * power
        )

    lower_ball = (
        shifted[0]
        - variation
        - remainder
    )

    return {
        "center": center,
        "radius": radius,
        "center_value": shifted[0],
        "variation": variation,
        "lower": lower_ball.lower(),
        "positive": lower_ball.lower() > 0,
    }


# ============================================================
# CERTIFICAZIONE ADATTIVA
# ============================================================

def adaptive_certification(coeff, remainder):
    pending = [(arb(0), T, 0)]

    certified = []
    failed = []

    processed = 0

    while pending:
        A, B, depth = pending.pop()
        processed += 1

        if processed > MAX_INTERVALS:
            raise RuntimeError("Superato MAX_INTERVALS")

        result = certify_local_interval(
            coeff, A, B, remainder
        )

        if result["positive"]:
            certified.append((A, B, result["lower"], depth))

        elif depth < MAX_DEPTH:
            center = (A + B) / 2

            pending.append((A, center, depth + 1))
            pending.append((center, B, depth + 1))

        else:
            failed.append((A, B, result))
            break

        if processed % 100 == 0:
            print(
                f"\rIntervalli elaborati: {processed} "
                f"| certificati: {len(certified)} "
                f"| in attesa: {len(pending)}",
                end="",
                flush=True
            )

    print()

    return certified, failed, processed


# ============================================================
# ESECUZIONE
# ============================================================

print("=" * 72)
print("DIAGNOSTICA DI f4 SU [0, 0.01]")
print("=" * 72)

print("\nCalcolo coefficienti di s...")

coeff_s = build_s_coefficients()

print("Coefficienti di s:", len(coeff_s))


# ============================================================
# COSTRUZIONE DELLA SERIE DI f4
# ============================================================

print("\nCostruzione della serie di f4...")

s = arb_series(coeff_s, prec=J_MAX + 1)
f4 = compute_f4(s)

f_coeff = f4.coeffs()

print("Coefficienti di f4:", len(f_coeff))


# ============================================================
# DIAGNOSTICA COEFFICIENTI DI f4
# ============================================================

print("\n" + "=" * 72)
print("DIAGNOSTICA GLOBALE DEI COEFFICIENTI DI f4")
print("=" * 72)

for k in range(len(f_coeff)):
    c = f_coeff[k]
    w = c * T**k

    denominator = max(abs(c.mid()), arb("1e-100"))
    rel = c.rad() / denominator

    if k % 5 == 0 or k >= 150:
        print(f"k={k:3d}")
        print("  contributo assoluto:", w.abs_upper())
        print("  incertezza relativa:", rel)


print("\n" + "=" * 72)
print("DIAGNOSTICA COEFFICIENTI 25-40")
print("=" * 72)

for k in range(25, 41):
    c = f_coeff[k]
    weighted = c * T**k

    print(f"\nb[{k}]")
    print("  coefficiente:", c)
    print("  valore assoluto:", c.abs_upper())
    print("  contributo a t=0.01:", weighted)
    print("  contributo assoluto:", weighted.abs_upper())


if len(f_coeff) < K + 1:
    raise RuntimeError("Coefficienti di f4 insufficienti")

coeff = f_coeff[:K + 1]

print("\nPrimi coefficienti di f4:")

for k in range(10):
    print(f"b[{k}] =", coeff[k])


# ============================================================
# CONTROLLO DI CAUCHY SUI COEFFICIENTI DI s
# ============================================================

print("\n" + "=" * 72)
print("CONTROLLO COEFFICIENTI DI s CONTRO CAUCHY")
print("=" * 72)

M_S = cauchy_bound_s(RHO_OUT)

for j in (40, 80, 120, 140, 160, 168):
    lhs = coeff_s[j].abs_upper()
    rhs = (M_S / R_OUT**j).upper()

    ratio = lhs / rhs

    print(f"\nCOEFF {j}")
    print("  |a_j|:", lhs)
    print("  limite Cauchy:", rhs)
    print("  rapporto:", ratio)
    print("  compatibile:", ratio <= 1)


# ============================================================
# CONTROLLO DEI MAGGIORANTI A OGNI ITERAZIONE
# ============================================================

print("\n" + "=" * 72)
print("CONTROLLO MAGGIORANTI DELLE ITERAZIONI")
print("=" * 72)

G = initial_derivative_bounds(M_S)

f = s
stages = []

for j in range(1, 5):
    f = L(f)
    G = laguerre_derivative_bounds(G)
    stages.append((j, G[0]))

    actual = f.coeffs()[0].abs_upper()
    bound = G[0]

    print(f"\nSTAGE {j}")
    print("  |f_j(0)|:", actual)
    print("  bound:", bound)
    print("  compatibile:", actual <= bound)


if len(G) != 1:
    raise ArithmeticError(
        "Dimensione inattesa dei maggioranti di f4"
    )

# Questo è il maggiorante di f4 sul disco |t| <= R_IN.
M4 = G[0]


# ============================================================
# CONTROLLO COEFFICIENTI DI f4 CONTRO CAUCHY
# ============================================================

print("\n" + "=" * 72)
print("VERIFICA COEFFICIENTI DI f4 CONTRO CAUCHY")
print("=" * 72)

for k in (40, 60, 80, 100, 120, 140, 150, 160):
    actual = (f_coeff[k] * T**k).abs_upper()
    bound = (M4 * (T / R_IN)**k).upper()

    ratio = actual / bound

    print(f"\nk={k}")
    print("  contributo effettivo:", actual)
    print("  limite Cauchy:", bound)
    print("  rapporto:", ratio)
    print("  compatibile:", ratio <= 1)


# ============================================================
# RESTO DI CAUCHY
# ============================================================

ratio = T / R_IN

if not ratio < 1:
    raise ArithmeticError("T/R_IN deve essere minore di 1")

remainder = (
    M4
    * ratio**(K + 1)
    / (1 - ratio)
).upper()

print("\n" + "=" * 72)
print("RIEPILOGO MAGGIORANTI")
print("=" * 72)

print("M_s =", M_S)
print("M4 =", M4)
print("T/R_IN =", ratio)
print("Resto globale =", remainder)

# Ci fermiamo qui: prima validiamo le diagnostiche.
# raise SystemExit


# ============================================================
# SCANSIONE ADATTIVA
# ============================================================

print("\nAvvio certificazione adattiva...")

certified, failed, processed = adaptive_certification(
    coeff,
    remainder
)


# ============================================================
# RIEPILOGO
# ============================================================

print("\n" + "=" * 72)
print("RIEPILOGO")
print("=" * 72)

print("Intervalli elaborati:", processed)
print("Intervalli certificati:", len(certified))
print("Intervalli non certificati:", len(failed))

if certified:
    minimum = min(x[2] for x in certified)
    print("Minimo dei limiti inferiori:", minimum)

if failed:
    A, B, result = failed[0]

    print("\nPRIMO INTERVALLO NON CERTIFICATO")
    print("A =", A)
    print("B =", B)
    print("Centro =", result["center"])
    print("Valore al centro =", result["center_value"])
    print("Variazione maggiorata =", result["variation"])
    print("Limite inferiore =", result["lower"])

if not failed and len(certified) > 0:
    print("\nPOSITIVITA' CERTIFICATA SU [0, 0.01].")
else:
    print("\nPOSITIVITA' NON CERTIFICATA.")
    print("Un fallimento non implica negativita'.")


# ============================================================
# EXPORT DELLE FOGLIE
# ============================================================

def up(x, digits=60):
    return (x * (1 + arb("1e-50"))).str(digits, radius=False)


def down(x, digits=60):
    return (x * (1 - arb("1e-50"))).str(digits, radius=False)


def canonical_hash(payload):
    body = {k: v for k, v in payload.items() if k != "sha256"}
    encoded = json.dumps(body, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode()).hexdigest()


if failed:
    raise SystemExit("copertura non certificata: nessun export")

leaves = []
for A, B, lower, depth in sorted(certified, key=lambda item: item[0]):
    a_str = down(A)
    b_str = up(B)
    recheck = certify_local_interval(
        coeff, arb(a_str), arb(b_str), remainder
    )
    if not recheck["positive"]:
        raise ArithmeticError("lower ricalcolato non positivo")
    # Il lower memorizzato deve essere quello calcolato sugli stessi
    # estremi esportati, non quello calcolato su [A,B].
    if not (recheck["lower"] <= lower):
        raise ArithmeticError(
            "lower ricalcolato sopra quello dell'intervallo originale"
        )
    print(
        f"# foglia {len(leaves)}: deficit lower = "
        f"{(lower - recheck['lower']).abs_upper()}"
    )
    leaves.append(
        {
            "a": a_str,
            "b": b_str,
            "lower": down(recheck["lower"]),
            "depth": depth,
        }
    )

min_lower = min(arb(leaf["lower"]) for leaf in leaves)
payload = {
    "schema": "f4-near-zero-cover",
    "version": "1.0",
    "commit": commit,
    "dirty_code": False,
    "code_sha256": code_hash,
    "source": args.log,
    "parameters": {
        "T": T.str(30, radius=False),
        "dps": 800,
        "RHO_IN": RHO_IN.str(30, radius=False),
        "RHO_OUT": RHO_OUT.str(30, radius=False),
        "R_IN": R_IN.str(30, radius=False),
        "R_OUT": R_OUT.str(30, radius=False),
        "K": K,
        "J_MAX": J_MAX,
        "N_THETA": N_THETA,
        "N_CAUCHY": N_CAUCHY,
        "MAX_DEPTH": MAX_DEPTH,
    },
    "count": len(leaves),
    "min_lower": min_lower.str(60, radius=False),
    "M_s": up(M_S),
    "M4": up(M4),
    "M4_stages": [
        {"stage": j, "bound": up(bound)} for j, bound in stages
    ],
    "leaves": leaves,
    "note": (
        "Copertura e foglie; i lower sono ricalcolati sugli stessi "
        "estremi decimali esportati (down(A), up(B)). La positivita' "
        "dipende dal maggiorante M4 calcolato in questo script, la cui "
        "derivazione non e' ancora formalizzata."
    ),
}
payload["sha256"] = canonical_hash(payload)
with open(args.out, "w", encoding="utf-8") as f:
    json.dump(payload, f, indent=1, sort_keys=True)
    f.write("\n")

print(f"# hash={payload['sha256']}")
print(f"# foglie esportate: {len(leaves)} in {args.out}")