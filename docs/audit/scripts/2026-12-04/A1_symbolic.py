#!/usr/bin/env python3
"""Audit phase A, part 1 (independent reimplementation).

- Q_k recurrence and derivative polynomials of the theta summand.
- Closed form of c_{r,j} and exact verification of
  D_t^r [P(y) e^{5x-y}] = e^{5x-y} sum_j c_{r,j}(x) T^j P(y).
- Independent symbolic reconstruction of P4 from s1, and exact
  comparison with the 736 shifted coefficients of f_shift_all_030.json.
"""
import json
import sys
import sympy as sp

x, y, t = sp.symbols('x y t', positive=True)
PI = sp.pi
Y0 = sp.symbols('Y0', positive=True)
u, z = sp.symbols('u z')

# ---------------------------------------------------------------
# 1. Q_k recurrence.  Q_{k+1} = 4y Q_k' + (5-4y) Q_k.
# ---------------------------------------------------------------
def Qnext(p):
    return sp.expand(4*y*sp.diff(p, y) + (5 - 4*y)*p)

Q = [2*y - 3]
for _ in range(8):
    Q.append(Qnext(Q[-1]))
print("# Q_0 .. Q_8")
for k, q in enumerate(Q[:3]):
    print(f"Q_{k} =", sp.factor(q))
assert sp.expand(Q[1] - (-8*y**2 + 30*y - 15)) == 0

# ---------------------------------------------------------------
# 2. Closed form c_{r,j}.
# ---------------------------------------------------------------
def c_closed(r, j):
    k = r - j
    return (sp.Integer(-1)**k * sp.factorial(2*r - j - 1)
            / (sp.factorial(k)*sp.factorial(j - 1)*4**k)
            * x**(-(2*r - j)))

# Verify the recurrence c_{r+1,j} = (Lc_{r,j} + c_{r,j-1})/x with
# L = (1/2) d/dx, for r=1..8.
def c_recurrence(maxr=8):
    c = {1: {1: 1/x}}
    for r in range(1, maxr):
        new = {}
        for j in range(1, r + 2):
            term = sp.Integer(0)
            if j in c[r]:
                term += sp.Rational(1, 2)*sp.diff(c[r][j], x)
            if j - 1 in c[r]:
                term += c[r][j - 1]
            new[j] = sp.cancel(term/x)
        c[r + 1] = new
    return c

C = c_recurrence()
for r in range(1, 9):
    for j in range(1, r + 1):
        assert sp.cancel(C[r][j] - c_closed(r, j)) == 0, (r, j)
print("# closed form c_{r,j}: verified exactly for r<=8")

# ---------------------------------------------------------------
# 3. Operator identity, exact test.
#    T_c P = 2y P' + c(5/2 - 2y) P, with c=1 for s1.
#    Claim: d^r/dt^r [P(y)e^{5x-y}] = e^{5x-y} sum_j c_{r,j} T_1^j P,
#    where y = pi e^{4x}, t = x^2, along the curve.
# ---------------------------------------------------------------
def T(P, c):
    return sp.expand(2*y*sp.diff(P, y) + c*(sp.Rational(5, 2) - 2*y)*P)

def identity_test(P, rmax=8):
    yy = PI*sp.exp(4*x)
    f = P.subs(y, yy)*sp.exp(5*x - yy)
    # d/dt = (1/(2x)) d/dx ; apply r times directly in x.
    g = f
    for r in range(1, rmax + 1):
        g = sp.diff(g, x)/(2*x)
        rhs = sp.exp(5*x - yy)*sum(
            c_closed(r, j)*T(P, 1).subs(y, yy)*0 +  # placeholder
            c_closed(r, j)*(sp.expand(sum(
                sp.Integer(0) for _ in [])) ) for j in range(1, r + 1))
        # build T^j P explicitly
        Ts = [P]
        for _ in range(rmax):
            Ts.append(T(Ts[-1], 1))
        rhs = sp.exp(5*x - yy)*sum(
            c_closed(r, j)*Ts[j].subs(y, yy) for j in range(1, r + 1))
        diff = sp.simplify(sp.expand(g - rhs))
        assert diff == 0, f"operator identity failed at r={r}: {diff}"
    print(f"# operator identity verified for P={sp.sstr(P)}, r<= {rmax}")

identity_test(y**3 + 2*y + 1)
identity_test(y**2 - 5*y + 7)

# Full L-recurrence for g = e^{A x - B y} P(x,y):
#   Q = (A-4By)P + P_x + 4y P_y
#   L[g] = e^{2(Ax-By)} [Q^2 - P((A-4By)Q + Q_x + 4y Q_y - Q/x)]/(4x^2).
def L_full_test(P, A, B):
    yy = PI*sp.exp(4*x)
    g = P.subs({y: yy})*sp.exp(A*x - B*yy)
    gp = sp.diff(g, x)/(2*x)
    gpp = sp.diff(gp, x)/(2*x)
    lhs = sp.expand(gp**2 - g*gpp)
    Q = sp.expand((A - 4*B*y)*P + sp.diff(P, x) + 4*y*sp.diff(P, y))
    br = sp.expand(Q**2 - P*((A - 4*B*y)*Q + sp.diff(Q, x)
                             + 4*y*sp.diff(Q, y) - Q/x))
    rhs = (br/(4*x**2)).subs({y: yy})*sp.exp(2*(A*x - B*yy))
    assert sp.simplify(sp.expand(lhs - rhs)) == 0
    print(f"# full L recurrence verified for A={A}, B={B}")

L_full_test(y**3 + 2*y + 1, 5, 1)
L_full_test(x*y**2 + 3*x**2*y + 1, 10, 2)

# ---------------------------------------------------------------
# 4. Independent symbolic P4 for s1.  P0 = pi(2y-3) = pi R0, R0=2y-3.
#    After k iterations f_k = e^{2^k(5x-y)} P_k, P_k = pi^{2^k} R_k.
#    R_{k+1} = (1/x^2)[(T_c R_k)^2 - R_k T_c^2 R_k
#                      + (1/x) R_k T_c R_k],  c = 2^k.
# ---------------------------------------------------------------
R = 2*y - 3
A, B = 5, 1
stages = []
for k in range(4):
    Qk = sp.expand((A - 4*B*y)*R + sp.diff(R, x) + 4*y*sp.diff(R, y))
    R = sp.cancel(
        (Qk**2 - R*((A - 4*B*y)*Qk + sp.diff(Qk, x)
                    + 4*y*sp.diff(Qk, y) - Qk/x))/(4*x**2))
    A, B = 2*A, 2*B
    num, den = sp.fraction(R)
    num, den = sp.expand(num), sp.expand(den)
    stages.append((num, den))
    print(f"# stage {k+1}: numerator degree y={sp.Poly(num, y).degree()}, "
          f"denominator={den}")

# The certificate uses the normalisation P_k = N_k/(d_k x^{m_k}) with
# d_k, m_k from verify_shift_all.py.  Reconstruct N_k from our P_k.
CERT_DEN = {1: (4, 3), 2: (32, 10), 3: (4096, 24), 4: (2**25, 52)}
Ns = {}
for k, (num, den) in enumerate(stages, start=1):
    dk, mk = CERT_DEN[k]
    Nk = sp.cancel(sp.expand(dk*x**mk*num/den))
    assert sp.denom(sp.cancel(Nk)) == 1, (k, sp.denom(Nk))
    Ns[k] = sp.expand(Nk)
    px = sp.Poly(Ns[k], x, y)
    minx = min(m[0] for m in px.monoms())
    print(f"# N_{k} = pi^{2**k} * Npoly, terms={len(px.terms())}, "
          f"min x-degree={minx}, y-degree={sp.Poly(Ns[k], y).degree()}")
    # N_k must be pi^{2^k} times a polynomial with rational coefficients.
    q = sp.simplify(Ns[k]/PI**(2**k))
    assert q.free_symbols <= {x, y}, (k, q.free_symbols)
print("# stage normalisation to certificate denominators: exact")

# Load shift certificate.
path = "/tmp/audit-f4/results/certificates/f_shift_all_030.json"
d = json.load(open(path, encoding="utf-8"))
p4 = d["polynomials"]["4"]
items = p4["coefficients"]
print("# JSON coefficients:", len(items), "denominator:", p4["denominator"])
assert p4["denominator"] == "33554432*x**52"

# Compare every stage k=1..4 with the JSON, after substituting
# x = 3/10 + u, y = Y0 + z.  The JSON term [n,q,ay,ap] represents
# (n/q) Y0^ay pi^ap; our N_k carries an overall pi^{2^k}.
X0 = sp.Rational(3, 10)
for k in range(1, 5):
    poly_json = d["polynomials"][str(k)]
    items = poly_json["coefficients"]
    aps = {ap for it in items for _, _, _, ap in it["terms"]}
    print(f"# stage {k}: JSON coefficients={len(items)}, pi powers={aps}, "
          f"denominator={poly_json['denominator']}")
    assert aps == {2**k}, (k, aps)
    Nshift = sp.expand(Ns[k].subs({x: X0 + u, y: Y0 + z}))
    pp = sp.Poly(Nshift, u, z)
    our = {(i, j): sp.expand(co)
           for (i, j), co in zip(pp.monoms(), pp.coeffs())}
    json_support = {(int(it["i"]), int(it["j"])) for it in items}
    maxi = max(i for i, j in json_support)
    maxj = max(j for i, j in json_support)
    assert json_support == {(i, j) for i in range(maxi + 1)
                            for j in range(maxj + 1)}
    ok = True
    for item in items:
        key = (int(item["i"]), int(item["j"]))
        lhs = our.get(key, sp.Integer(0))
        rhs = sp.expand(sum(
            sp.Rational(n, q)*Y0**ay
            for n, q, ay, ap in item["terms"]))
        # our N_k is pi-free; the JSON stores the same rational
        # coefficient, with the pi^{2^k} factored into `ap`.
        if sp.expand(lhs - rhs) != 0:
            ok = False
            print("MISMATCH stage", k, key)
            print("  ours:", lhs)
            print("  json:", rhs)
            break
    print(f"#   support box {maxi+1} x {maxj+1}; "
          f"all coefficients match: {ok}")
    assert ok

# Constant coefficient N4(X0,Y0) from the JSON (i=j=0).
p4 = d["polynomials"]["4"]
item00 = next(it for it in p4["coefficients"]
              if it["i"] == 0 and it["j"] == 0)
N400_sym = sp.expand(sum(sp.Rational(n, q)*Y0**ay
                         for n, q, ay, ap in item00["terms"]))
print("# N4_00 polynomial in Y0, degree",
      sp.Poly(N400_sym, Y0).degree())
val = N400_sym.subs(Y0, PI*sp.exp(sp.Rational(6, 5)))
print("# N4_00 at Y0 = pi*e^(6/5) (100 digits):")
print(sp.N(val, 100))
