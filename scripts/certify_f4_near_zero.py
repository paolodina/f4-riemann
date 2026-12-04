
from flint import arb, arb_series, ctx
from math import factorial, comb

# ============================================================
# CONFIGURAZIONE
# ============================================================

ctx.dps = 300

K = 50
DELTA = arb("0.0005")

N_THETA = 20
N_CAUCHY = 100

RHO_IN = arb("0.20")
RHO_OUT = arb("0.30")

R_IN = RHO_IN**2
R_OUT = RHO_OUT**2

J_MAX = K + 8
MAX_DERIV = 2 * J_MAX

ctx.cap = J_MAX + 1

pi = arb.pi()


# ============================================================
# POLINOMI q_k
#
# q_0(y) = 2y - 3
# q_{k+1}(y) = 4y q'_k(y) + (5 - 4y)q_k(y)
# ============================================================

def build_q_polynomials(max_degree):
    Q = [[-3, 2]]

    for _ in range(max_degree):
        old = Q[-1]
        new = [0] * (len(old) + 1)

        for j, v in enumerate(old):
            new[j] += (4 * j + 5) * v
            new[j + 1] -= 4 * v

        Q.append(new)

    return Q


Q = build_q_polynomials(MAX_DERIV)

CPOLY = [
    sum(abs(v) for v in polynomial)
    for polynomial in Q
]


# ============================================================
# DERIVATE THETA IN ZERO E MAGGIORAZIONE DELLA CODA
#
# Phi^(k)(0) =
# sum_n pi*n^2*q_k(pi*n^2)*exp(-pi*n^2)
# ============================================================

def theta_derivative(k):
    total = arb(0)

    for n in range(1, N_THETA + 1):
        x = pi * n**2
        q_value = arb(0)

        for j, coefficient in enumerate(Q[k]):
            q_value += coefficient * x**j

        total += (
            pi * n**2
            * q_value
            * (-pi * n**2).exp()
        )

    # Maggiorazione assoluta della coda.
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
#
# s(t) = sum_j a_j*t^j
# a_j = Phi^(2j)(0)/(2j)!
# ============================================================

def build_s_coefficients():
    coefficients = []
    tail_bounds = []

    for j in range(J_MAX + 1):
        derivative, tail = theta_derivative(2 * j)

        divisor = factorial(2 * j)

        center = derivative / divisor
        radius = tail / divisor

        coefficients.append(
            center + arb(0, radius)
        )

        tail_bounds.append(radius)

    return coefficients, tail_bounds


# ============================================================
# OPERATORE DI LAGUERRE SU SERIE
#
# L[g] = (g')^2 - g*g''
# ============================================================

def laguerre(g):
    gp = g.derivative()

    return gp**2 - g * gp.derivative()


def compute_f4(s):
    f = s

    for _ in range(4):
        f = laguerre(f)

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
        raise ArithmeticError("A non positivo")

    if not (4 * rho < pi / 2):
        raise ArithmeticError(
            f"serve 4*rho < pi/2 per il maggiorante complesso: rho={rho}"
        )

    total = arb(0)

    for n in range(1, N_CAUCHY + 1):
        term = (
            pi * n**2
            * (
                2 * pi * n**2 * (4 * rho).exp()
                + 3
            )
            * (5 * rho - A * n**2).exp()
        )

        total += term

    # Coda: termine <= C*n^4*exp(5*rho-A*n^2)
    C = pi * (
        2 * pi * (4 * rho).exp() + 3
    )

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
        raise ArithmeticError("Coda Cauchy non valida")

    tail = first / (1 - ratio)

    return (total + tail).upper()


# ============================================================
# MAGGIORANTI DELLE DERIVATE
#
# Se |s| <= M su |t| <= R_OUT:
# |s^(r)| <= r! M / (R_OUT-R_IN)^r
# su |t| <= R_IN.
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
    H = []

    for n in range(len(G) - 2):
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
# ESECUZIONE DELLA CERTIFICAZIONE
# ============================================================

print("=" * 72)
print("CERTIFICAZIONE ANALITICA DI f4 VICINO A ZERO")
print("=" * 72)

print("\n1. Costruzione dei coefficienti di s...")

coeff_s, tails_s = build_s_coefficients()

print("Coefficienti di s:", len(coeff_s))
print("Massima coda sui coefficienti di s:")
print(max(tails_s))

print("\n2. Calcolo della serie di f4...")

s = arb_series(coeff_s, prec=J_MAX + 1)

f4 = compute_f4(s)

b = f4.coeffs()

if len(b) < K + 1:
    raise ArithmeticError(
        f"Coefficienti insufficienti: {len(b)}"
    )

b = b[:K + 1]

print("Coefficienti di f4:", len(b))

# ============================================================
# SOMMA DELLE VARIAZIONI
# ============================================================

print("\n3. Calcolo della somma dei contributi...")

b0_lower = b[0].lower()

variation = arb(0)
power = arb(1)

for k in range(1, K + 1):
    power *= DELTA

    contribution = b[k].abs_upper() * power

    variation += contribution

    if k <= 10 or k % 10 == 0:
        print(
            f"k={k:2d} | "
            f"|b[k]|*delta^k <= {contribution}"
        )

variation_upper = variation.upper()

# ============================================================
# RESTO DI CAUCHY
# ============================================================

print("\n4. Calcolo del maggiorante di Cauchy...")

M4, M_S = bound_f4_on_disk()

ratio = DELTA / R_IN

if not ratio < 1:
    raise ArithmeticError("DELTA/R_IN deve essere < 1")

remainder = (
    M4
    * ratio**(K + 1)
    / (1 - ratio)
).upper()

# ============================================================
# DISUGUAGLIANZA FINALE
# ============================================================

lower_bound = (
    b0_lower
    - variation_upper
    - remainder
)

print("\n" + "=" * 72)
print("RISULTATI")
print("=" * 72)

print("\nb0:")
print(b[0])

print("\nLimite inferiore b0:")
print(b0_lower)

print("\nSomma maggiorata dei contributi:")
print(variation_upper)

print("\nM_s:")
print(M_S)

print("\nM4:")
print(M4)

print("\nDELTA/R_IN:")
print(ratio)

print("\nResto di Taylor:")
print(remainder)

print("\nLimite inferiore finale:")
print(lower_bound)

print("\n" + "=" * 72)

if lower_bound > 0:
    print("POSITIVITA' CERTIFICATA")
    print(f"f4(t) > {lower_bound}")
    print(f"per ogni t in [0, {DELTA}]")
else:
    print("POSITIVITA' NON CERTIFICATA")
    print("Il test non implica che f4 sia negativa.")

print("=" * 72)
