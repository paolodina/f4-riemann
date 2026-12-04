#!/usr/bin/env python3
"""Audit phase B, part 1: independent M_s, M4, remainder; evenness check."""
import json
from math import comb, factorial

from flint import acb, arb, ctx

ctx.dps = 800
PI = arb.pi()

T = arb("0.01")
RHO_IN = arb("0.20")
RHO_OUT = arb("0.30")
R_IN = RHO_IN**2
R_OUT = RHO_OUT**2
K = 160
N_THETA = 50
N_CAUCHY = 100

# ---------------------------------------------------------------
# Lemma 1: M_s = sum_{n<=N} ... + geometric tail.
# ---------------------------------------------------------------
def cauchy_bound_s(rho):
    A = PI*(-4*rho).exp()*(4*rho).cos()
    assert A > 0 and 4*rho < PI/2
    total = arb(0)
    for n in range(1, N_CAUCHY + 1):
        total += (PI*n**2*(2*PI*n**2*(4*rho).exp() + 3)
                  *(5*rho - A*n**2).exp())
    C = PI*(2*PI*(4*rho).exp() + 3)
    n0 = N_CAUCHY + 1
    first = C*n0**4*(5*rho - A*n0**2).exp()
    ratio = (arb(n0 + 1)/n0)**4*(-A*(2*n0 + 1)).exp()
    assert ratio < 1
    return (total + first/(1 - ratio)).upper()

def initial_bounds(M):
    gap = R_OUT - R_IN
    return [(arb(factorial(r))*M/gap**r).upper() for r in range(9)]

def lag_bounds(G):
    H = []
    for n in range(len(G) - 2):
        total = arb(0)
        for i in range(n + 1):
            total += arb(comb(n, i))*(G[i+1]*G[n-i+1] + G[i]*G[n-i+2])
        H.append(total.upper())
    return H

M_s = cauchy_bound_s(RHO_OUT)
print("# M_s independent =", M_s)
print("# M_s certificate = 2929.15642238407965718113351659135307624621669150555989675752")
G = initial_bounds(M_s)
for j in range(1, 5):
    G = lag_bounds(G)
    print(f"# stage {j} independent = {G[0]}")
print("# M4 independent =", G[0])
print("# M4 certificate = 1.51717167400701359987152640929055685983339888783388109079276e+112")
ratio = T/R_IN
remainder = (G[0]*ratio**(K + 1)/(1 - ratio)).upper()
print("# T/R_IN =", ratio)
print("# remainder independent =", remainder)
print("# remainder certificate = 2.3676e15")

# ---------------------------------------------------------------
# Evenness of Phi, numerically at high precision.
# Phi(x) = sum pi n^2 (2 pi n^2 e^{4x} - 3) e^{5x - pi n^2 e^{4x}}.
# For x real, terms decay like e^{-pi n^2 e^{4x}} (x>0) or
# e^{-pi n^2 e^{-4x}} (x<0); use the same truncation both sides.
# ---------------------------------------------------------------
def phi_partial(xv, N=80):
    total = arb(0)
    for n in range(1, N + 1):
        q = PI*n**2*(4*xv).exp()
        total += PI*n**2*(2*q - 3)*(5*xv - q).exp()
    return total

print("# evenness check (high precision):")
for xs in ["-0.3", "-0.1", "0.1", "0.3", "1.0"]:
    xv = arb(xs)
    a = phi_partial(xv)
    b = phi_partial(-xv)
    diff = (a - b).abs_upper()
    scale = max(a.abs_upper(), b.abs_upper())
    print(f"  x={xs}: |Phi(x)-Phi(-x)| <= {diff}  (rel {diff/scale})")

# Analyticity in the strip: check termwise decay at complex x.
print("# complex convergence samples:")
for zs, re_, im_ in [("0.2+0.30j", "0.2", "0.30"),
                     ("0.2+0.35j", "0.2", "0.35"),
                     ("0.2+0.39j", "0.2", "0.39"),
                     ("0.2+0.40j", "0.2", "0.40")]:
    zv = acb(arb(re_), arb(im_))
    mags = []
    for n in (1, 2, 5, 10, 20, 40):
        q = PI*n**2*(4*zv).exp()
        mags.append(abs(PI*n**2*(2*q - 3)*(5*zv - q).exp()))
    print(f"  x={zs}: log10|terms| n=1,2,5,10,20,40: " +
          " ".join(f"{float(m.log().mid()/arb(10).log()):.2f}"
                   for m in mags))
