
# ============================================================
# FILE: certify_m0_complex.py
#
# Certificazione del maggiorante complesso M0:
#
#     |s(z)| <= M0,  |z| <= 0.08
#
# Usa python-flint / Arb.
# ============================================================

from flint import arb, ctx

# ============================================================
# CONFIGURAZIONE
# ============================================================

ctx.dps = 120

Z_RADIUS = arb("0.08")
N_TERMS = 50

# Raggi dei dischi per la propagazione di Cauchy.
RADII = [
    arb("0.08"),
    arb("0.07"),
    arb("0.06"),
    arb("0.05"),
    arb("0.04"),
]

# ============================================================
# COSTANTI
# ============================================================

pi = arb.pi()

r = Z_RADIUS.sqrt()

four_r = 4 * r

if not (four_r < pi / 2):
    raise ArithmeticError(
        "La condizione 4*sqrt(Z_RADIUS) < pi/2 non è verificata."
    )

# ============================================================
# MAGGIORANTI COMPLESSI
#
# Per |x| <= r:
#
# |exp(4x)| <= exp(4r)
#
# Re(exp(4x)) >= exp(-4r)*cos(4r)
#
# |exp(5x)| <= exp(5r)
#
# Pertanto:
#
# |Phi(x)| <= sum_n pi*n^2 *
#   (2*pi*n^2*exp(4r)+3) *
#   exp(5r-pi*n^2*exp(-4r)*cos(4r))
# ============================================================

A = pi * (-4 * r).exp() * (4 * r).cos()
B = pi * (4 * r).exp()
C = (5 * r).exp()

A_LO = A.lower()
B_HI = B.upper()
C_HI = C.upper()
PI_HI = pi.upper()

if not (A_LO > 0):
    raise ArithmeticError("Il parametro esponenziale A non è positivo.")

print("=" * 72)
print("CERTIFICAZIONE DEL MAGGIORANTE COMPLESSO M0")
print("=" * 72)

print()
print("Raggio nel piano t:", Z_RADIUS)
print("Raggio nel piano x:", r)
print()
print("A =", A)
print("B =", B)
print("C =", C)
print()
print("A_LO =", A_LO)
print("B_HI =", B_HI)
print("C_HI =", C_HI)

# ============================================================
# CODA GEOMETRICA
#
# Per p >= 1:
#
# g(n) = n^p * exp(-A*n^2)
#
# g(n+1)/g(n) =
#   ((n+1)/n)^p * exp(-A*(2n+1))
#
# Il rapporto è decrescente per n >= n0.
#
# Se q = g(n0+1)/g(n0) < 1:
#
# sum_{n=n0}^infinity g(n)
# <= g(n0)/(1-q)
# ============================================================

def geometric_tail(p: int, n0: int) -> arb:
    n = arb(n0)

    first = (
        n**p
        * (-A_LO * n**2).exp()
    )

    ratio = (
        (arb(n0 + 1) / n0)**p
        * (-A_LO * (2 * n0 + 1)).exp()
    )

    if not (ratio < 1):
        raise ArithmeticError(
            f"Coda non convergente: p={p}, n0={n0}, ratio={ratio}"
        )

    return (first / (1 - ratio)).upper()


# ============================================================
# SOMMA FINITA
#
# pi*n^2*(2*B*n^2+3)*C*exp(-A*n^2)
#
# = 2*pi*B*C*n^4*exp(-A*n^2)
#   + 3*pi*C*n^2*exp(-A*n^2)
# ============================================================

finite_sum = arb(0)

for n in range(1, N_TERMS + 1):
    term = (
        PI_HI
        * n**2
        * (2 * B_HI * n**2 + 3)
        * C_HI
        * (-A_LO * n**2).exp()
    )

    finite_sum += term

finite_sum = finite_sum.upper()

# ============================================================
# CODA INFINITA
#
# Due somme:
#
# sum n^4 exp(-A*n^2)
# sum n^2 exp(-A*n^2)
# ============================================================

n0 = N_TERMS + 1

tail4 = geometric_tail(4, n0)
tail2 = geometric_tail(2, n0)

constant4 = (
    2 * PI_HI * B_HI * C_HI
).upper()

constant2 = (
    3 * PI_HI * C_HI
).upper()

tail_sum = (
    constant4 * tail4
    + constant2 * tail2
).upper()

# ============================================================
# MAGGIORANTE M0
# ============================================================

M0 = (finite_sum + tail_sum).upper()

print()
print("-" * 72)
print("SOMMA FINITA")
print("-" * 72)

print("Termini:", N_TERMS)
print("Somma finita:", finite_sum)

print()
print("-" * 72)
print("CODA INFINITA")
print("-" * 72)

print("Primo indice coda:", n0)
print("Coda n^4:", tail4)
print("Coda n^2:", tail2)
print("Coda complessiva:", tail_sum)

print()
print("-" * 72)
print("RISULTATO M0")
print("-" * 72)

print("M0 =", M0)
print("M0 > 0:", M0 > 0)

# ============================================================
# PROPAGAZIONE DI CAUCHY
#
# Raggi:
#
# 0.08 -> 0.07 -> 0.06 -> 0.05 -> 0.04
#
# d = 0.01
#
# Se |f_k| <= M_k sul disco R_k:
#
# |f'_k|  <= M_k/d
# |f''_k| <= 2*M_k/d^2
#
# f_{k+1} = (f'_k)^2 - f_k*f''_k
#
# Quindi:
#
# M_{k+1} = 3*M_k^2/d^2
# ============================================================

print()
print("=" * 72)
print("PROPAGAZIONE DEI MAGGIORANTI")
print("=" * 72)

M = M0

print()
print(f"M0 sul disco R={RADII[0]}:")
print(M)

for k in range(4):
    R_outer = RADII[k]
    R_inner = RADII[k + 1]

    d = R_outer - R_inner

    if not (d > 0):
        raise ArithmeticError("Raggi dei dischi non decrescenti.")

    M_next = (
        3 * M**2 / d**2
    ).upper()

    print()
    print(f"Iterazione {k + 1}")
    print(f"Disco iniziale: {R_outer}")
    print(f"Disco finale:   {R_inner}")
    print(f"Distanza:       {d}")
    print(f"M{k + 1} =", M_next)

    M = M_next

# ============================================================
# RISULTATO FINALE
# ============================================================

M4 = M

print()
print("=" * 72)
print("RISULTATO FINALE")
print("=" * 72)

print()
print("M0 =", M0)
print()
print("M4 =", M4)
print()
print("Maggiorante ottenuto:")
print("|f4(z)| <= M4 per |z| <= 0.04")
print()
print("ATTENZIONE:")
print("Questo risultato dipende dalla validità delle")
print("maggiorazioni complesse e della coda geometrica.")
print("La verifica indipendente della dimostrazione resta necessaria.")
