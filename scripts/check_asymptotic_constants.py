#!/usr/bin/env python3
"""Costanti di base per il lemma asintotico f4>0 per t >= T.

Verifica numerica (Arb) delle costanti che entrano nel caso base dell'induzione:
R0 = log(s) + y, con s ~ s1 = pi(2y-3)exp(5x-y), y=pi exp(4x), x=sqrt(t).

Il documento di riferimento e' docs/ASYMPTOTIC.md.
"""

from flint import arb, ctx

ctx.dps = 120
PI = arb.pi()

T = arb("0.2")
x = T.sqrt()
y = PI * (4 * x).exp()

# log s1 = 9x - y + 2 log(pi) + log(2 - 3/y)
# R0 = log s1 + y = 9x + 2 log(pi) + log(2 - 3/y)
g = (2 - 3 / y).log()
g_x = 12 / (2 * y - 3)
g_xx = -96 * y / (2 * y - 3) ** 2

R0 = 9 * x + 2 * PI.log() + g
R0p = 9 / (2 * x) + g_x / (2 * x)
R0pp = -9 / (4 * x**3) + g_xx / (4 * x**2) - g_x / (4 * x**3)

C0 = (-R0pp * x**3).upper()
B0 = (R0p.abs_upper() * x).upper()

# log M, M = y(4x-1)/x^3, per c=1
h_x = 4 / (4 * x - 1)
h_xx = -16 / (4 * x - 1) ** 2
f_x = -3 / x
f_xx = 3 / x**2

logM_pp = (
    -1 / x**3
    + h_xx / (4 * x**2)
    - h_x / (4 * x**3)
    + f_xx / (4 * x**2)
    - f_x / (4 * x**3)
)
KC = (logM_pp.abs_upper() * x**3).upper()

rho0 = C0 / (y * (4 * x - 1))
rho_with_KC = (C0 + KC) / (y * (4 * x - 1))

tail = (arb(33) * (-3 * y).exp()).upper()

print(f"T = {T}")
print(f"x = {x}")
print(f"y = {y}")
print(f"R0 = {R0}")
print(f"R0p = {R0p}")
print(f"R0pp = {R0pp}")
print(f"B0 = |R0'| x <= {B0}")
print(f"C0 = |R0''| x^3 <= {C0}")
print(f"K_C = |(log M)''| x^3 <= {KC}")
print(f"rho0 = C0/(y(4x-1)) = {rho0}")
print(f"rho (C0+K_C)/(y(4x-1)) = {rho_with_KC}")
print(f"tail bound 33 exp(-3y) = {tail}")
