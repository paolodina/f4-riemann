#!/usr/bin/env python3
"""Audit phase B, part 2: independent Taylor coefficients of s and f4,
and independent recheck of the eight exported near-zero leaves."""
import json
import os
from math import comb, factorial

from flint import arb, arb_series, ctx

ctx.dps = 800
PI = arb.pi()

T = arb("0.01")
RHO_IN = arb("0.20")
RHO_OUT = arb("0.30")
R_IN = RHO_IN**2
R_OUT = RHO_OUT**2
K = 160
J_MAX = K + 8
MAX_K = 2*J_MAX
N_THETA = 50
N_CAUCHY = 100
ctx.cap = J_MAX + 1

# ---------------------------------------------------------------
# M_s and M4, independently (same code as phase B1).
# ---------------------------------------------------------------
def cauchy_bound_s(rho):
    A = PI*(-4*rho).exp()*(4*rho).cos()
    assert A > 0 and 4*rho < PI/2
    total = sum(PI*n**2*(2*PI*n**2*(4*rho).exp() + 3)
                *(5*rho - A*n**2).exp()
                for n in range(1, N_CAUCHY + 1))
    C = PI*(2*PI*(4*rho).exp() + 3)
    n0 = N_CAUCHY + 1
    first = C*n0**4*(5*rho - A*n0**2).exp()
    ratio = (arb(n0 + 1)/n0)**4*(-A*(2*n0 + 1)).exp()
    assert ratio < 1
    return (total + first/(1 - ratio)).upper()

def lag_bounds(G):
    H = []
    for n in range(len(G) - 2):
        total = arb(0)
        for i in range(n + 1):
            total += arb(comb(n, i))*(G[i+1]*G[n-i+1] + G[i]*G[n-i+2])
        H.append(total.upper())
    return H

M_S = cauchy_bound_s(RHO_OUT)
G = [(arb(factorial(r))*M_S/(R_OUT - R_IN)**r).upper()
     for r in range(9)]
for _ in range(4):
    G = lag_bounds(G)
M4 = G[0]
ratioT = T/R_IN
remainder = (M4*ratioT**(K + 1)/(1 - ratioT)).upper()
print("# M_s =", M_S)
print("# M4  =", M4)
print("# remainder =", remainder)

# ---------------------------------------------------------------
# Exact Q_k recurrence (integer coefficients).
# ---------------------------------------------------------------
Q = [[-3, 2]]
for _ in range(MAX_K):
    old = Q[-1]
    new = [0]*(len(old) + 1)
    for j, v in enumerate(old):
        new[j] += (4*j + 5)*v
        new[j + 1] -= 4*v
    Q.append(new)
CPOLY = [sum(abs(v) for v in p) for p in Q]
print("# Q_k built up to k =", len(Q) - 1)

def theta_derivative(k):
    total = arb(0)
    for n in range(1, N_THETA + 1):
        x = PI*n**2
        p = arb(0)
        for c in reversed(Q[k]):
            p = p*x + c
        total += PI*n**2*p*(-PI*n**2).exp()
    n0 = N_THETA + 1
    p = 2*k + 4
    first = arb(CPOLY[k])*PI**(k + 2)*n0**p*(-PI*n0**2).exp()
    ratio = (arb(n0 + 1)/n0)**p*(-PI*(2*n0 + 1)).exp()
    assert ratio < 1, k
    return total, (first/(1 - ratio)).abs_upper()

CACHE_S = "/tmp/audit-work/coeff_s.json"
CACHE_F = "/tmp/audit-work/coeff_f.json"
if os.path.exists(CACHE_S):
    raw = json.load(open(CACHE_S, encoding="utf-8"))
    coeff_s = [arb((arb(lo) + arb(hi))/2, (arb(hi) - arb(lo))/2)
               for lo, hi in raw]
    print("# s coefficients loaded from cache:", len(coeff_s))
else:
    print("# computing s Taylor coefficients ...")
    coeff_s = []
    for j in range(J_MAX + 1):
        deriv, tail = theta_derivative(2*j)
        div = factorial(2*j)
        coeff_s.append(deriv/div + arb(0, tail/div))
    # cache endpoints with a 1e-100 outward margin
    raw = []
    for c in coeff_s:
        lo = (c.lower()*(1 - arb("1e-100"))).str(900, radius=False)
        hi = (c.upper()*(1 + arb("1e-100"))).str(900, radius=False)
        raw.append([lo, hi])
    json.dump(raw, open(CACHE_S, "w", encoding="utf-8"))
    print("# s coefficients built:", len(coeff_s))

# ---------------------------------------------------------------
# f4 as a power series.
# ---------------------------------------------------------------
s = arb_series(coeff_s, prec=J_MAX + 1)
f = s
for _ in range(4):
    gp = f.derivative()
    f = gp**2 - f*gp.derivative()
f_coeff = f.coeffs()
print("# f4 coefficients:", len(f_coeff))
assert len(f_coeff) >= K + 1
json.dump([[ (c.lower()*(1 - arb("1e-100"))).str(900, radius=False),
            (c.upper()*(1 + arb("1e-100"))).str(900, radius=False)]
           for c in f_coeff], open(CACHE_F, "w", encoding="utf-8"))

# Independent sanity: b_0 = f4 evaluated on the jet at 0.
def lag_val(gd):
    m = len(gd) - 2
    return [sum(arb(comb(d, i))*(gd[i+1]*gd[d-i+1] - gd[i]*gd[d-i+2])
                for i in range(d + 1)) for d in range(m)]
jet = [arb(factorial(r))*coeff_s[r] for r in range(9)]
vv = jet
for _ in range(4):
    vv = lag_val(vv)
print("# f4(0) from the jet  =", vv[0])
print("# b_0 from the series =", f_coeff[0])
print("# |difference|        =", (vv[0] - f_coeff[0]).abs_upper())

# ---------------------------------------------------------------
# Check the eight exported leaves.
# ---------------------------------------------------------------
cert = json.load(open(
    "/tmp/audit-f4/results/certificates/f4_near_zero_cover.json",
    encoding="utf-8"))
coeff = f_coeff[:K + 1]

def shift_polynomial(coeffs, center):
    shifted = [coeffs[-1]]
    for k in range(len(coeffs) - 2, -1, -1):
        new = [arb(0)]*(len(shifted) + 1)
        new[0] = coeffs[k] + center*shifted[0]
        for j in range(1, len(shifted)):
            new[j] = center*shifted[j] + shifted[j - 1]
        new[-1] = shifted[-1]
        shifted = new
    return shifted

def local_lower(coeffs, A, B, rem):
    center = (A + B)/2
    radius = (B - A)/2
    sh = shift_polynomial(coeffs, center)
    variation = arb(0)
    power = arb(1)
    for j in range(1, len(sh)):
        power *= radius
        variation += sh[j].abs_upper()*power
    lower_ball = sh[0] - variation - rem
    return lower_ball.lower(), center, sh[0], variation

print("# leaf-by-leaf independent recheck")
prev_b = None
max_deficit = arb(0)
min_low = None
for i, leaf in enumerate(cert["leaves"]):
    a, b = arb(leaf["a"]), arb(leaf["b"])
    if prev_b is not None:
        assert prev_b >= a, (i, prev_b, a)
    prev_b = b
    low, center, cv, var = local_lower(coeff, a, b, remainder)
    stored = arb(leaf["lower"])
    deficit = (stored - low).abs_upper()
    if deficit > max_deficit:
        max_deficit = deficit
    if min_low is None or low < min_low:
        min_low = low
    print(f"  leaf {i}: [{a.str(12)},{b.str(12)}] low={low}")
    print(f"          stored={stored}  |stored-low|={deficit}  "
          f"positive={low > 0}")
    assert low > 0
assert arb(cert["leaves"][0]["a"]) <= 0
assert prev_b >= T
print("# max |stored - independent| =", max_deficit)
print("# min independent lower =", min_low)
print("# stored min_lower =", cert["min_lower"])
print("# T/R_IN =", ratioT)

# Also recompute with the certificate's M4 (slightly larger than ours),
# to compare directly with the stored lowers.
M4_cert = arb(cert["M4"])
rem_cert = (M4_cert*ratioT**(K + 1)/(1 - ratioT)).upper()
print("# M4 certificate / independent ratio =", M4_cert/M4)
print("# remainder with certificate M4 =", rem_cert)
max_def2 = arb(0)
for i, leaf in enumerate(cert["leaves"]):
    a, b = arb(leaf["a"]), arb(leaf["b"])
    low2, _, _, _ = local_lower(coeff, a, b, rem_cert)
    stored = arb(leaf["lower"])
    d = (stored - low2).abs_upper()
    if d > max_def2:
        max_def2 = d
    print(f"  leaf {i}: low(cert M4)={low2}  stored={stored}  "
          f"|diff|={d}  positive={low2 > 0}")
    assert low2 > 0
print("# max |stored - independent with cert M4| =", max_def2)
