
from flint import arb, arb_series, ctx
from math import factorial

# ============================================================
# CONFIGURAZIONE
# ============================================================

ctx.dps = 100

J_MAX = 12
PREC = J_MAX + 1
N_TERMS = 12

ctx.cap = PREC

pi = arb.pi()

# ============================================================
# POLINOMI q_k
# ============================================================

MAX_K = 2 * J_MAX

Q = [[-3, 2]]

for k in range(MAX_K):
    old = Q[-1]
    new = [0] * (len(old) + 1)

    for j, v in enumerate(old):
        new[j] += (4 * j + 5) * v
        new[j + 1] -= 4 * v

    Q.append(new)

C = [
    sum(abs(v) for v in polynomial)
    for polynomial in Q
]

def eval_poly(coeffs, x):
    result = arb(0)

    for c in reversed(coeffs):
        result = result * x + c

    return result

# ============================================================
# CODA DELLA SOMMA THETA
# ============================================================

def derivative_tail(k):
    """
    Maggiorante della coda:

    sum_{n>N} pi*n^2*q_k(pi*n^2)*exp(-pi*n^2)
    """

    n0 = N_TERMS + 1
    p = 2 * k + 4

    first = (
        arb(C[k])
        * pi ** (k + 2)
        * n0 ** p
        * (-pi * n0**2).exp()
    ).abs_upper()

    ratio = (
        (arb(n0 + 1) / n0) ** p
        * (-pi * (2 * n0 + 1)).exp()
    ).upper()

    assert ratio < 1

    return (first / (1 - ratio)).abs_upper()

# ============================================================
# COEFFICIENTI DI s(t)
# ============================================================

coeff_s = []

for j in range(J_MAX + 1):
    k = 2 * j

    value = arb(0)

    for n in range(1, N_TERMS + 1):
        x = pi * n**2

        term = (
            pi * n**2
            * eval_poly(Q[k], x)
            * (-x).exp()
        )

        value += term

    tail = derivative_tail(k)

    value += arb(0, tail)

    coeff_s.append(value / factorial(k))

# ============================================================
# COSTRUZIONE DELLA SERIE
# ============================================================

s = arb_series(coeff_s, prec=PREC)

# ============================================================
# QUARTO ITERATO
# ============================================================

def L(g):
    gp = g.derivative()
    return gp**2 - g * gp.derivative()

f = s

for _ in range(4):
    f = L(f)

coeff_f = f.coeffs()

f4_zero = coeff_f[0]

# ============================================================
# RISULTATI
# ============================================================

print("=" * 65)
print("CERTIFICAZIONE DI f4(0)")
print("=" * 65)

print("\nCoefficienti iniziali di s:")

for j in range(min(9, len(coeff_s))):
    print(f"a[{j}] =", coeff_s[j])

print("\nf4(0) =", f4_zero)

print("\nLimite inferiore:", f4_zero.lower())
print("Limite superiore:", f4_zero.upper())

if f4_zero.lower() > 0:
    print("\nPOSITIVITA' CERTIFICATA IN t=0.")
else:
    print("\nSEGNO NON CERTIFICATO.")

print("\nCoda theta per la derivata di ordine 24:")
print(derivative_tail(24))

print("\nVERIFICA INTERVALLO")
print("lower =", f4_zero.lower())
print("upper =", f4_zero.upper())
print("radius =", f4_zero.rad())
print("contains zero =", f4_zero.contains(0))