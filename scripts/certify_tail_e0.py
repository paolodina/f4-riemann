#!/usr/bin/env python3
"""Certificato Arb del bound uniforme di E_0 su [0.2,1].

Per ogni n,j costruisce T_n^j R_n = P_{n,j}/Q_{n,j} con coefficienti
razionali esatti (SymPy), poi verifica in Arb:

1. deg P - deg Q = j;
2. b_{n,j} = |q_d| - sum_{i<d} |q_i| / Y^{d-i} > 0;
3. il maggiorante B_{n,j} = (A/b) Y^j, con
   A = sum_i |p_i| / Y^{d_P-i}, soddisfa |P/Q| <= B (y/Y)^j per y>=Y.

L'implicazione del punto 3 è algebrica: |P(y)| <= A y^{d_P} e
|Q(y)| >= b y^{d_Q} per y>=Y, quindi |P/Q| <= (A/b) y^j. Non si campiona y.

Il bound finale usa l'operatore esatto D_t^r = sum_j c_{r,j} L^j con
c_{r,j} in forma chiusa. È un certificato numerico Arb, non una
formalizzazione dell'aritmetica intervallare.
"""

from flint import arb, ctx
import sympy as sp

ctx.dps = 250

y, x = sp.symbols("y x", positive=True)
LAM = sp.symbols("lam", positive=True)
X = (arb(1) / arb(5)).sqrt()
Y = arb.pi() * (4 * X).exp()
N_MAX = 7
R_MAX = 8

# L_0^j = sum_m a_{j,m}(y, lambda) d^m/dy^m, L_0=2y d/dy - 2 lambda y.
# Ricorrenza: a_{j+1,m}=2y a'_{j,m} - 2 lambda y a_{j,m} + 2y a_{j,m-1}.
L0_COEFF = {0: {0: sp.Integer(1)}}
for _j in range(0, R_MAX):
    _new = {}
    for _m in range(0, _j + 2):
        _term = sp.Integer(0)
        if _m in L0_COEFF[_j]:
            _term += (
                2 * y * sp.diff(L0_COEFF[_j][_m], y)
                - 2 * LAM * y * L0_COEFF[_j][_m]
            )
        if _m - 1 in L0_COEFF[_j] and _m - 1 >= 0:
            _term += 2 * y * L0_COEFF[_j][_m - 1]
        _new[_m] = sp.expand(_term)
    L0_COEFF[_j + 1] = _new


def to_arb(q):
    q = sp.Rational(q)
    return arb(int(q.p)) / arb(int(q.q))


def poly_data(poly):
    num, den = sp.fraction(poly)
    pn = sp.Poly(sp.expand(num), y)
    pd = sp.Poly(sp.expand(den), y)
    return pn.all_coeffs(), pd.all_coeffs(), pn.degree(), pd.degree()


def rational_bound(poly, j):
    """Restituisce (B_upper, d) con |P/Q| <= B (y/Y)^d per y>=Y."""
    cn, cd, dP, dQ = poly_data(poly)
    d = dP - dQ
    if d != j:
        raise ArithmeticError(f"grado relativo {d}, atteso {j}")

    A = arb(0)
    for i, co in enumerate(reversed(cn)):
        A += abs(to_arb(co)) / Y ** (dP - i)

    b = abs(to_arb(cd[0]))
    for i, co in enumerate(reversed(cd)):
        if i == dQ:
            continue
        b -= abs(to_arb(co)) / Y ** (dQ - i)

    if not (b.lower() > 0):
        raise ArithmeticError("denominatore non separato da zero")

    B = (A.upper() / b.lower()) * (Y**j).upper()
    return B


def c_abs_upper(r, j):
    k = r - j
    coeff = (
        sp.factorial(2 * r - j - 1)
        / (sp.factorial(k) * sp.factorial(j - 1) * 4**k)
    )
    return (
        to_arb(coeff) * (X ** (-(2 * r - j))).upper()
    )


def term_bound(n, r):
    lam = n**2 - 1
    R = sp.cancel(n**2 * (2 * n**2 * y - 3) / (2 * y - 3))
    total = arb(0)
    for j in range(1, r + 1):
        R = sp.cancel(2 * y * sp.diff(R, y) - 2 * lam * y * R)
        B = rational_bound(R, j)
        total += c_abs_upper(r, j) * B
    total = total / arb(int(sp.factorial(r)))
    total *= (-lam * Y).exp().upper()
    return total


def verify_expansion():
    """Audit indipendente: L_0^j = sum_m a_{j,m} D^m su y^k."""
    for j in range(1, R_MAX + 1):
        for k in range(0, j + 4):
            f = y**k
            direct = f
            for _ in range(j):
                direct = 2 * y * sp.diff(direct, y) - 2 * LAM * y * direct
            expanded = sum(
                L0_COEFF[j][m] * sp.diff(f, y, m)
                for m in range(0, j + 1)
            )
            if sp.expand(direct - expanded) != 0:
                raise ArithmeticError(
                    f"espansione L_0 fallita per j={j}, k={k}"
                )


def verify_monotonicity():
    """d/Y - 2q/(2Y-3) - lambda < 0 e d/Y - lambda < 0 per n>=8."""
    for n in range(N_MAX + 1, 21):
        lam = n**2 - 1
        for j in range(1, R_MAX + 1):
            for m in range(0, j + 1):
                if m == 0:
                    d, q = 0, 1
                else:
                    d = sp.Poly(sp.expand(L0_COEFF[j][m]), y).degree()
                    q = m + 1
                lhs = arb(d) / Y - arb(2 * q) / (2 * Y - 3) - arb(lam)
                lhs2 = arb(d) / Y - arb(lam)
                if not (lhs.upper() < 0 and lhs2.upper() < 0):
                    raise ArithmeticError(
                        f"monotonia fallita: n={n}, j={j}, m={m}"
                    )


def poly_abs_sum(poly, lam):
    """Somma dei valori assoluti dei coefficienti di poly(y) a y=Y."""
    p = sp.Poly(sp.expand(poly), y)
    total = arb(0)
    for i, co in enumerate(reversed(p.all_coeffs())):
        cl = co.subs(LAM, lam)
        total += abs(to_arb(cl)) * Y**i
    return total


def R_deriv_bound(n, m):
    """Bound di |R_n^(m)(Y)|, con R_n=n^4+3n^2(n^2-1)/(2y-3)."""
    lam = n**2 - 1
    den = 2 * Y - 3
    if m == 0:
        value = arb(n) ** 4 + 3 * arb(n) ** 2 * arb(lam) / den
    else:
        value = (
            3
            * arb(n) ** 2
            * arb(lam)
            * arb(2) ** m
            * arb(int(sp.factorial(m)))
            / den ** (m + 1)
        )
    return value.upper()


def n_tail_bound(n, r):
    """Maggiorante di |T_n^r R_n| per y>=Y (n grande).

    Usa l'espansione esatta L_0^j = sum_m a_{j,m} d^m/dy^m e le derivate
    esplicite di R_n. Ogni termine |a_{j,m}| |R_n^(m)| e' decrescente su
    y>=Y dopo la moltiplicazione per e^{-lambda y} (lambda>=63 per n>=8),
    quindi il massimo e' a Y.
    """
    lam = n**2 - 1
    total = arb(0)
    for j in range(1, r + 1):
        inner = arb(0)
        for m in range(0, j + 1):
            inner += poly_abs_sum(L0_COEFF[j][m], lam) * R_deriv_bound(n, m)
        total += c_abs_upper(r, j) * inner
    total = total / arb(int(sp.factorial(r)))
    total *= (-lam * Y).exp().upper()
    return total


def report_worst():
    """Log dei contributi per j,m a n=8, r=8 (il caso peggiore)."""
    print("# n=8, r=8: contributi per j,m")
    lam = 63
    r = 8
    for j in range(1, r + 1):
        for m in range(0, j + 1):
            A = poly_abs_sum(L0_COEFF[j][m], lam)
            R = R_deriv_bound(8, m)
            c = c_abs_upper(r, j)
            print(
                f"  j={j} m={m}  A={float(A): .3e}  "
                f"R={float(R): .3e}  c={float(c): .3e}  "
                f"term={float(A * R * c): .3e}"
            )


def verify_tail_ratio():
    """T_{n+1} <= T_n/2 per n=21..30, per ogni r<=8."""
    for r in range(1, R_MAX + 1):
        for n in range(21, 31):
            a = n_tail_bound(n, r)
            b = n_tail_bound(n + 1, r)
            if not (b <= a / 2):
                raise ArithmeticError(
                    f"rapporto di coda non valido: r={r}, n={n}"
                )


def polynomial_degree_bound():
    """D: ogni termine di n_tail_bound e' <= n^D e^{-lambda Y}.

    I coefficienti di L0_COEFF[j][m] sono polinomi in lam=n^2-1 di
    grado <= 8; R_deriv_bound ha grado <= 4 in n. Quindi il grado
    complessivo in n e' al piu' 2*8+4 = 20 (si usa 24 per margine).
    """
    max_deg = 0
    for j in range(1, R_MAX + 1):
        for m in range(0, j + 1):
            p = sp.Poly(sp.expand(L0_COEFF[j][m]), y)
            for c in p.all_coeffs():
                c = sp.expand(c)
                d = sp.Poly(c, LAM).degree() if c.has(LAM) else 0
                max_deg = max(max_deg, d)
    return 2 * max_deg + 4


def verify_global_tail_ratio():
    """Prova sum_{n>=21} T_n <= 2 T_21 per ogni r<=8.

    Ogni termine e' un polinomio in n di grado <= D per
    e^{-(n^2-1)Y}. Per n>=22 vale
      (n^2-1)-440 = 43(n-21) + (n-21)(n-22) >= 43(n-21),
    e (n/21)^D <= exp(D(n-21)/21). Quindi
      T_n/T_21 <= exp((D/21 - 43Y)(n-21)),
    e con 43Y-D/21 >= 1 la serie geometrica e' < 2.
    """
    D = polynomial_degree_bound()
    if D > 24:
        raise ArithmeticError(f"grado polinomiale troppo alto: {D}")
    n = sp.symbols("n", positive=True)
    lhs = sp.expand((n**2 - 1 - 440) - 43 * (n - 21))
    if sp.factor(lhs) != (n - 21) * (n - 22):
        raise ArithmeticError("disuguaglianza degli esponenti fallita")
    if not (43 * Y - arb(D) / 21 > 1):
        raise ArithmeticError("rapporto geometrico non piccolo")
    return 2


def e0_bound(t_min, verbose=False):
    """Bound uniforme di E_0 su [t_min,1]."""
    global X, Y
    X = arb(t_min).sqrt()
    Y = arb.pi() * (4 * X).exp()

    verify_expansion()
    verify_monotonicity()
    verify_tail_ratio()
    verify_global_tail_ratio()

    if verbose:
        print(f"X = {X}")
        print(f"Y = {Y}")
        report_worst()
        print("r  bound Arb uniforme")

    worst = arb(0)
    for r in range(1, R_MAX + 1):
        u = sum(term_bound(n, r) for n in range(2, N_MAX + 1))
        tail = sum(n_tail_bound(n, r) for n in range(N_MAX + 1, 21))
        tail += n_tail_bound(21, r) * 2  # coda geometrica n>=21
        if tail > arb("1e-300"):
            raise ArithmeticError("coda n>N_MAX non trascurabile")
        u += tail
        if u > worst:
            worst = u
        if verbose:
            print(f"{r}  {u}")
    return worst


def main():
    worst = e0_bound("0.2", verbose=True)
    print(f"E_0 <= {worst}")
    print("ESITO: CERTIFICATO (n=2..%d; coda n>%d < 1e-300)" % (N_MAX, N_MAX))


if __name__ == "__main__":
    main()
