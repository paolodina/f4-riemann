#!/usr/bin/env python3
"""Audit phase A, part 3: certificate structure and stored values.

Recomputes the canonical/file hashes, parses the 109 intervals,
checks exact coverage [Y1,1000], directional product_upper, and the
stored tail against an independent recomputation that uses the
certificate constants (as the checker does).
"""
import hashlib
import json
import os
import subprocess
from math import comb, factorial

from flint import arb, ctx

ctx.dps = 200
PI = arb.pi()
Y1 = PI*arb(4).exp()
BASE = "/tmp/audit-f4"

def canon(payload):
    body = {k: v for k, v in payload.items() if k != "sha256"}
    enc = json.dumps(body, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(enc.encode()).hexdigest()

def file_sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()

for name in ["dominance_constants.json", "dominance_cover.json",
             "f_shift_all_030.json", "f4_near_zero_cover.json",
             "f4_compact_001_02.json", "f4_vector_02_1.json",
             "MANIFEST.json"]:
    path = os.path.join(BASE, "results/certificates", name)
    d = json.load(open(path, encoding="utf-8"))
    ch = canon(d)
    print(f"# {name}: canonical_sha256 ok={ch == d.get('sha256')} "
          f"file_sha256={file_sha(path)[:16]}...")
    if name != "MANIFEST.json":
        assert ch == d.get("sha256"), name

# Manifest agreement.
man = json.load(open(os.path.join(BASE, "results/certificates/MANIFEST.json"),
                     encoding="utf-8"))
assert canon(man) == man["sha256"]
for entry in man["artifacts"]:
    path = os.path.join(BASE, entry["path"])
    d = json.load(open(path, encoding="utf-8"))
    assert entry["canonical_sha256"] == d["sha256"], entry["path"]
    assert entry["file_sha256"] == file_sha(path), entry["path"]
    assert entry["code_commit"] == d.get("commit"), entry["path"]
    print(f"# manifest ok: {entry['path']} "
          f"code={entry['code_commit'][:12]} "
          f"artifact={entry['artifact_commit'][:12]}")

# ---------------------------------------------------------------
# Recompute the certificate's PR on its own 300 log intervals.
# ---------------------------------------------------------------
const = json.load(open(os.path.join(
    BASE, "results/certificates/dominance_constants.json"), encoding="utf-8"))
C = [arb(x) for x in const["C"]]
y = None

# Rebuild the Q polynomials exactly as in the certificate.
import sympy as sp
ys = sp.symbols('y', positive=True)
def T(P):
    return sp.expand(2*ys*sp.diff(P, ys) + (sp.Rational(5, 2) - 2*ys)*P)
P = sp.pi*(2*ys - 3)
POLYS = []
for _ in range(9):
    POLYS.append(sp.Poly(sp.expand(P), ys))
    P = T(P)
def coeffs_arb(poly):
    out = []
    for c in poly.all_coeffs():
        q = sp.Rational(sp.simplify(c/sp.pi))
        out.append(arb(int(q.p))/arb(int(q.q))*PI)
    return out
COEFFS = [coeffs_arb(p) for p in POLYS]
def peval(j, yv):
    p = arb(0)
    for c in COEFFS[j]:
        p = p*yv + c
    return p
def c_value(r, j, xv):
    k = r - j
    q = sp.Rational(sp.factorial(2*r - j - 1)
                    /(sp.factorial(k)*sp.factorial(j - 1)*4**k))
    return (arb(int(q.p))/arb(int(q.q)))*xv**(-(2*r - j))
def Q_value(m, yv):
    x = (yv/PI).log()/4
    if m == 0:
        return peval(0, yv)
    return sum(c_value(m, j, x)*peval(j, yv) for j in range(1, m + 1))

import math
intervals = 300
lo, hi = math.log(float(Y1)), math.log(1000.0)
ends = [Y1] + [arb(str(math.exp(lo + (hi - lo)*i/intervals)))
               for i in range(1, intervals)] + [arb(1000)]
PR = [arb(0)]*9
for i in range(intervals):
    a, b = ends[i], ends[i + 1]
    yv = arb((a + b)/2, (b - a)/2)
    Q = [Q_value(m, yv) for m in range(9)]
    for r in range(9):
        assert not Q[r].contains(0), (i, r)
        total = sum(arb(comb(r, k))*arb(factorial(k))*C[k]
                    *(b/Y1)**k*(Q[r-k].abs_upper()/Q[r].abs_lower())
                    for k in range(r + 1))
        PR[r] = max(PR[r], total.upper())
print("# PR recomputed on the certificate 300-cell log grid:")
for r in range(9):
    stored = arb(const["PR"][r])
    print(f"PR_{r}: recomputed {PR[r]} <= stored {stored}: {PR[r] <= stored}")

# ---------------------------------------------------------------
# Parse and check the 109 intervals of dominance_cover.json.
# ---------------------------------------------------------------
dom = json.load(open(os.path.join(
    BASE, "results/certificates/dominance_cover.json"), encoding="utf-8"))
cells = dom["intervals"]
print(f"# dominance cells = {len(cells)}")
assert len(cells) == 109
def close(a, b, rel="1e-55"):
    return (a - b).abs_upper() <= max(a.abs_upper(), b.abs_upper())*arb(rel)

prev_b = None
for i, cell in enumerate(cells):
    a, b = arb(cell["a"]), arb(cell["b"])
    assert a < b
    if i == 0:
        assert a <= Y1
    if prev_b is not None:
        assert prev_b >= a or close(prev_b, a), (i, prev_b, a)
    prev_b = b
    pu = arb(cell["product_upper"])
    assert 0 < pu < 1
assert prev_b >= arb(1000)

# Recompute each product with the certificate constants and the exact
# partition endpoints, as check_dominance does.
N400 = arb(const["N4_00"])
Cmax = arb(const["C_max"])
K = arb(const["K"])
Bmax = arb(const["PR_tail_uniform"])
log_power = int(const["parameters"]["PR_tail_log_power"])

def partition():
    out = []
    a = Y1
    while a < arb(200):
        b = min(a + 1, arb(200)); out.append((a, b)); a = b
    while a < arb(500):
        b = min(a + 10, arb(500)); out.append((a, b)); a = b
    while a < arb(1000):
        b = min(a + 10, arb(1000)); out.append((a, b)); a = b
    return out

def M_vector(a, b):
    yi = arb((a + b)/2, (b - a)/2)
    xi = (yi/PI).log()/4
    ex = (5*xi - yi).exp()
    xlo = (a/PI).log()/4
    M = [abs(ex*peval(0, yi)).abs_upper()]
    for r in range(1, 9):
        total = arb(0)
        for j in range(1, r + 1):
            total += abs(c_value(r, j, xlo))*abs(peval(j, yi))
        M.append((ex*total).abs_upper())
    return M

def lag_majorant(M):
    return [sum(arb(comb(d, i))*(M[i+1]*M[d-i+1] + M[i]*M[d-i+2])
                for i in range(d + 1)) for d in range(len(M) - 2)]

print("# directional check of the 109 stored products")
max_rec = arb(0)
for i, ((a, b), cell) in enumerate(zip(partition(), cells)):
    assert close(a, arb(cell["a"]))
    assert close(b, arb(cell["b"]))
    M = M_vector(a, b)
    for _ in range(4):
        M = lag_majorant(M)
    A_ = M[0].upper()
    xhi = (b/PI).log()/4
    base = ((arb(80)*xhi - arb(16)*b).exp()*N400
            /(arb(2)**25*xhi**52))
    eps = Cmax*(-3*a).exp()
    prod = arb(16)*eps*(1 + eps)**15*A_/base
    assert prod < 1, (i, prod)
    assert arb(cell["product_upper"]) >= prod, (i, prod, cell["product_upper"])
    max_rec = max(max_rec, prod)
print(f"# max recomputed product = {max_rec}")
print(f"# stored max_product   = {dom['max_product']}")

# Tail with certificate constants and the correct eps_max.
y0 = arb(1000)
logy = y0.log()
eps0 = Bmax*(-3*y0).exp()
eps_max = eps0*logy**8
tail = (K*arb(2)**25/N400*y0**144*logy**log_power*arb(16)
        *eps0*(1 + eps_max)**15)
print(f"# tail recomputed = {tail}")
print(f"# stored tail_upper = {dom['tail_upper']} >= recomputed: "
      f"{arb(dom['tail_upper']) >= tail}")
assert arb(dom["tail_upper"]) >= tail
assert tail < 1
print("# all Phase A structural checks passed")
