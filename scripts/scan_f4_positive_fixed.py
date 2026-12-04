# Copia corretta di scripts/archive/scan_f4_positive.py.
#
# Fix REVIEW_05: in compute_tail l'esponente ell-2k va valutato con rhi
# se positivo e con rlo se negativo; la versione archiviata usava
# sempre rlo, quindi non era un upper bound rigoroso.
# Questa copia riproduce lo scan storico [0.0005,0.01] e lo confronta
# con f4_scan_verified_0005_001.csv. Non fa parte della catena finale:
# [0,0.01] e' coperto da certify_f4_full_interval.py.

import argparse
import csv
from flint import arb, arb_series, ctx
from fractions import Fraction
from math import factorial

# ============================================================
# CONFIGURAZIONE
# ============================================================

parser = argparse.ArgumentParser()
parser.add_argument(
    "--out",
    default="results/f4_scan_verified_fixed_0005_001.csv",
)
parser.add_argument(
    "--limit",
    type=int,
    default=None,
    help="numero massimo di intervalli (per test rapidi)",
)
args = parser.parse_args()

ctx.dps = 150

N_TAYLOR = 50

# Quattro iterazioni di L consumano 8 ordini della serie.
# Per ottenere f4 fino al grado 50 servono quindi 58
# coefficienti di s.
MAX_DERIV = N_TAYLOR + 8
PREC = MAX_DERIV + 1

ctx.cap = PREC

M_TERMS = 12

START = 500_000_000
END = 10_000_000_000
SCALE = 1_000_000_000_000

STEP = 1_000_000
CSV_FILE = args.out

# Raggio del disco di Cauchy in t.
R_TAYLOR = arb("0.02")

# Ipotesi: maggiorante di |f4(z)| su |z| <= 0.04.
# ATTENZIONE: deve essere verificato indipendentemente.
M4_BOUND = arb("4.453e117").upper()


# ============================================================
# COSTANTI
# ============================================================

pi = arb.pi()

# ============================================================
# POLINOMI P_k
#
# Phi^(k)(x) =
# pi * n^2 * P_k(q) * exp(5x-q)
#
# q = pi*n^2*exp(4x)
# ============================================================

P = [[-3, 2]]

for k in range(MAX_DERIV):
    old = P[-1]
    new = [0] * (len(old) + 1)

    for j, v in enumerate(old):
        new[j] += (4 * j + 5) * v
        new[j + 1] -= 4 * v

    P.append(new)

Cpoly = [
    sum(abs(v) for v in polynomial)
    for polynomial in P
]

# ============================================================
# COEFFICIENTI DELLA DERIVATA COMPOSTA
#
# d^k/dt^k Phi(sqrt(t))
# =
# sum_l a[k,l] Phi^(l)(sqrt(t)) t^(l/2-k)
#
# Poiché r=sqrt(t), la potenza è r^(l-2k).
# ============================================================

a = [[Fraction(1)]]

for k in range(MAX_DERIV):
    row = []

    for ell in range(k + 2):
        value = Fraction(0)

        if ell <= k:
            value += (ell - 2 * k) * a[k][ell]

        if ell > 0:
            value += a[k][ell - 1]

        row.append(value / 2)

    a.append(row)

# ============================================================
# MAGGIORANTE DELLA CODA THETA
#
# Restituisce limiti superiori per:
#
# |s^(k)(T) - s_M_TERMS^(k)(T)|
#
# per k=0,...,MAX_DERIV.
# ============================================================

def compute_tail(T):
    r = T.sqrt()

    rlo = r.lower()
    rhi = r.upper()

    if not (rlo > 0):
        raise ValueError("Il centro deve essere strettamente positivo.")

    clo = (pi * (4 * rlo).exp()).lower()
    chi = (pi * (4 * rhi).exp()).upper()

    pref = (pi * (5 * rhi).exp()).abs_upper()

    if not (clo > 0):
        raise ArithmeticError("Maggiorante esponenziale non positivo.")

    result = []
    m0 = M_TERMS + 1

    for k in range(MAX_DERIV + 1):
        total = arb(0)

        for ell in range(k + 1):
            ak = abs(a[k][ell])

            if ak == 0:
                continue

            p = 2 * ell + 4

            ratio = (
                (arb(m0 + 1) / m0) ** p
                * (-clo * (2 * m0 + 1)).exp()
            )

            if not (ratio < 1):
                raise ArithmeticError(
                    f"Rapporto della coda non convergente: k={k}, ell={ell}"
                )

            first = (
                arb(m0) ** p
                * (-clo * m0**2).exp()
            )

            const = (
                pref
                * Cpoly[ell]
                * chi ** (ell + 1)
                * (
                    rhi ** (ell - 2 * k)
                    if ell - 2 * k > 0
                    else rlo ** (ell - 2 * k)
                    if ell - 2 * k < 0
                    else arb(1)
                )
                * arb(str(ak))
            )

            total += const * first / (1 - ratio)

        result.append(total.abs_upper())

    return result

# ============================================================
# COSTRUZIONE DELLA SERIE DI TAYLOR DI s(t)
#
# T è un punto centrale, non un intervallo di scansione.
# La coda theta viene aggiunta come incertezza ai coefficienti.
# ============================================================

def build_theta(T, tail):
    z = arb_series(
        [T, arb(1)],
        prec=PREC
    )

    r = z.sqrt()

    s = arb_series(
        [arb(0)],
        prec=PREC
    )

    for m in range(1, M_TERMS + 1):
        q = pi * m**2 * (4 * r).exp()

        term = (
            pi * m**2
            * (2 * q - 3)
            * (5 * r - q).exp()
        )

        s += term

    coeff = s.coeffs()

    coeff = [
        coeff[k] if k < len(coeff) else arb(0)
        for k in range(PREC)
    ]

    for k in range(MAX_DERIV + 1):
        coeff[k] += arb(
            0,
            tail[k] / factorial(k)
        )

    return arb_series(coeff, prec=PREC)

# ============================================================
# OPERATORE DI LAGUERRE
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
# CERTIFICAZIONE TAYLOR-CAUCHY
#
# Intervallo [A,B], centro c, semilarghezza r.
#
# f4(c+h) = sum b_k*h^k + resto
#
# Variazione del polinomio:
# sum |b_k| r^k
#
# Resto di Cauchy:
# M4 * (r/R)^51 / (1-r/R)
# ============================================================

def certify_interval(A, B):
    center = (A + B) / 2
    radius = (B - A) / 2

    if not (radius < R_TAYLOR):
        raise ValueError("Il semintervallo supera il raggio di Cauchy.")

    if not (abs(center) + R_TAYLOR <= arb("0.04")):
        raise ArithmeticError("Disco di Taylor fuori dal dominio di M4.")

    # --------------------------------------------------------
    # Serie di s centrata in center
    # --------------------------------------------------------

    tail_center = compute_tail(center)
    s_center = build_theta(center, tail_center)

    # --------------------------------------------------------
    # Quarto iterato
    # --------------------------------------------------------

    f4_center = compute_f4(s_center)

    tc = f4_center.coeffs()

    if len(tc) < N_TAYLOR + 1:
        raise RuntimeError(
            f"Coefficienti insufficienti: {len(tc)} "
            f"invece di almeno {N_TAYLOR + 1}"
        )

    # --------------------------------------------------------
    # Variazione del polinomio di Taylor
    # --------------------------------------------------------

    variation = arb(0)
    power = arb(1)

    for k in range(1, N_TAYLOR + 1):
        power *= radius
        variation += tc[k].abs_upper() * power

    # --------------------------------------------------------
    # Resto di Cauchy
    # --------------------------------------------------------

    q = radius / R_TAYLOR

    if not (q < 1):
        raise ArithmeticError("Rapporto di Cauchy non inferiore a 1.")

    remainder = (
        M4_BOUND
        * q ** (N_TAYLOR + 1)
        / (1 - q)
    )

    remainder = remainder.abs_upper()

    # --------------------------------------------------------
    # Limite inferiore
    # --------------------------------------------------------

    lower_bound = (
        tc[0].lower()
        - variation
        - remainder
    )

    lower_bound = lower_bound.lower()

    upper_bound = (
        tc[0].upper()
        + variation
        + remainder
    ).upper()

    return {
        "lower": lower_bound,
        "upper": upper_bound,
        "center_value": tc[0],
        "variation": variation,
        "remainder": remainder,
        "positive": lower_bound > 0,
    }

# ============================================================
# CONVERSIONE COORDINATE
# ============================================================

def endpoint(units):
    return arb(units) / SCALE

# ============================================================
# SCANSIONE AUTOMATICA
# ============================================================

total = (END - START) // STEP
run_end = END
if args.limit is not None:
    run_end = min(END, START + args.limit * STEP)
run_total = (run_end - START) // STEP

certified = 0
failed = False

print("=" * 70)
print("SCANSIONE TAYLOR-CAUCHY DELLA POSITIVITA' DI f4")
print("=" * 70)

print(f"Intervallo globale: {endpoint(START)} - {endpoint(END)}")
print(f"Passo: {STEP / SCALE}")
print(f"Numero intervalli: {run_total}")
if args.limit is not None:
    print(f"Limite di test: {args.limit}")
print(f"Grado Taylor: {N_TAYLOR}")
print(f"Raggio Cauchy: {R_TAYLOR}")
print(f"M4 assunto: {M4_BOUND}")
print(f"File risultati: {CSV_FILE}")
print()

print("ATTENZIONE: la certificazione dipende dalla validita' di M4.")
print()

with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow([
        "index",
        "A",
        "B",
        "lower",
        "upper",
        "center_value",
        "variation",
        "remainder",
        "status",
    ])

    for index, i in enumerate(
        range(START, run_end, STEP),
        start=1
    ):
        A = endpoint(i)
        B = endpoint(i + STEP)

        try:
            result = certify_interval(A, B)

            status = (
                "CONDITIONALLY_CERTIFIED"
                if result["positive"]
                else "NOT_CERTIFIED"
            )

            writer.writerow([
                index,
                str(A),
                str(B),
                str(result["lower"]),
                str(result["upper"]),
                str(result["center_value"]),
                str(result["variation"]),
                str(result["remainder"]),
                status,
            ])

            file.flush()

            if result["positive"]:
                certified += 1
            else:
                print()
                print("!!! PRIMO INTERVALLO NON CERTIFICATO !!!")
                print("Indice:", index)
                print("Intervallo:", A, B)
                print("Limite inferiore:", result["lower"])
                print("Limite superiore:", result["upper"])
                print("Variazione Taylor:", result["variation"])
                print("Resto Cauchy:", result["remainder"])

                failed = True
                break

        except Exception as exc:
            writer.writerow([
                index,
                str(A),
                str(B),
                "",
                "",
                "",
                "",
                "",
                f"ERROR: {type(exc).__name__}: {exc}",
            ])

            file.flush()

            print()
            print("!!! ERRORE DURANTE LA CERTIFICAZIONE !!!")
            print("Indice:", index)
            print("Intervallo:", A, B)
            print(repr(exc))

            failed = True
            break

        if index % 10 == 0 or index == run_total:
            print(
                f"\rProgresso: {index}/{run_total} "
                f"({100 * index / run_total:.2f}%) "
                f"| certificati: {certified}",
                end="",
                flush=True
            )

# ============================================================
# RIEPILOGO
# ============================================================

print("\n")
print("=" * 70)
print("RIEPILOGO")
print("=" * 70)

print("Intervalli certificati:", certified)
print("Intervalli totali:", run_total)
print("File CSV:", CSV_FILE)

if not failed and certified == run_total:
    print()
    print("TUTTI GLI INTERVALLI HANNO LIMITE INFERIORE POSITIVO.")
    print()
    print("RISULTATO CONDIZIONATO ALLA VALIDITA' DEL MAGGIORANTE M4.")
else:
    print()
    print("SCANSIONE INTERROTTA.")
    print("Verificare il primo intervallo non certificato o l'errore.")

print()
print("M4 NON E' STATO VERIFICATO INDIPENDENTEMENTE DA QUESTO SCRIPT.")
