
from flint import arb, arb_series, ctx
from fractions import Fraction
from math import factorial

# ============================================================
# CONFIGURAZIONE
# ============================================================

ctx.dps = 100

N = 4
MAX_DERIV = 16 + N + 1  # 21
PREC = MAX_DERIV + 1
ctx.cap = PREC

M_TERMS = 12

# Intervallo da certificare
A = arb("0.010001")
B = arb("0.010002")

CENTER = (A + B) / 2
RADIUS = (B - A) / 2

pi = arb.pi()

print("Intervallo:", A, B)
print("Centro:", CENTER)
print("Raggio:", RADIUS)

# ============================================================
# POLINOMI P_k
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
# COEFFICIENTI a[k,l]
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
# MAGGIORANTE UNIFORME DELLA CODA
# ============================================================

def compute_tail(T):
    r = T.sqrt()

    rlo = r.lower()
    rhi = r.upper()

    assert rlo > 0

    clo = (pi * (4 * rlo).exp()).lower()
    chi = (pi * (4 * rhi).exp()).upper()

    pref = (pi * (5 * rhi).exp()).abs_upper()

    assert clo > 0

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

            assert ratio < 1

            first = (
                arb(m0) ** p
                * (-clo * m0**2).exp()
            )

            const = (
                pref
                * Cpoly[ell]
                * chi ** (ell + 1)
                * rlo ** (ell - 2 * k)
                * arb(str(ak))
            )

            total += const * first / (1 - ratio)

        result.append(total.abs_upper())

    return result


# ============================================================
# COSTRUZIONE DELLA SERIE THETA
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
# QUARTO ITERATO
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
# 1. TAYLOR CENTRATO
# ============================================================

print("\nCalcolo Taylor centrato...")

T_center = CENTER

tail_center = compute_tail(T_center)
s_center = build_theta(T_center, tail_center)

f4_center = compute_f4(s_center)

tc = f4_center.coeffs()

tc = [
    tc[k] if k < len(tc) else arb(0)
    for k in range(N + 1)
]

print("\nCoefficienti Taylor di f4:")

for k, value in enumerate(tc):
    print(f"c[{k}] =", value)


# ============================================================
# 2. MAGGIORANTE DEL RESTO
# ============================================================

print("\nCalcolo enclosure della derivata quinta...")

T_interval = CENTER + arb(0, RADIUS)

tail_interval = compute_tail(T_interval)
s_interval = build_theta(T_interval, tail_interval)

f4_interval = compute_f4(s_interval)

interval_coeff = f4_interval.coeffs()

if len(interval_coeff) <= N + 1:
    raise RuntimeError(
        "Precisione della serie insufficiente."
    )

# f4^(5) = 5! * coefficiente di grado 5
M = (
    interval_coeff[N + 1] * factorial(N + 1)
).abs_upper()

remainder_bound = (
    M * RADIUS ** (N + 1) / factorial(N + 1)
).abs_upper()

print("Sup maggiorata |f4^(5)| =", M)
print("Maggiorante resto =", remainder_bound)


# ============================================================
# 3. VALUTAZIONE DEL POLINOMIO DI TAYLOR
# ============================================================

h = arb(0, RADIUS)

polynomial = tc[N]

for k in range(N - 1, -1, -1):
    polynomial = polynomial * h + tc[k]

remainder = arb(0, remainder_bound)

enclosure = polynomial + remainder

lower = enclosure.lower()
upper = enclosure.upper()


# ============================================================
# 4. RISULTATI
# ============================================================

print("\n" + "=" * 65)
print("CERTIFICAZIONE TAYLOR")
print("=" * 65)

print("Intervallo:", A, B)
print("Centro:", CENTER)
print("Ordine Taylor:", N)

print("\nPolinomio Taylor:", polynomial)
print("Resto:", remainder)
print("Enclosure finale:", enclosure)

print("\nLimite inferiore:", lower)
print("Limite superiore:", upper)

if lower > 0:
    print("\nPOSITIVITA' CERTIFICATA SU TUTTO L'INTERVALLO.")
else:
    print("\nPOSITIVITA' NON DETERMINATA.")

print("\nControlli aggiuntivi:")
print("f4 al centro:", tc[0])
print("Maggiorante derivata quinta:", M)
print("Maggiorante coda theta ordine 21:",
      tail_interval[21])
