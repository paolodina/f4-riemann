#!/usr/bin/env python3
"""Certificato uniforme di S_r^(0) su [0.2,1] via Cauchy complesso.

M_0(t) è esplicito e analitico in un intorno del semiasse reale positivo.
Si copre [0.2,1] con dischi complessi D(c_j, r_big); per ognuno si verifica
con acb che M_0 non si annulli, si pone M=sup|1/M_0| sul disco e si usa
Cauchy su un disco interno di raggio r_eff:

    |(1/M_0)^(j)(t)|/j! <= M / r_eff^j   per |t-c_j| <= r_eff.

Con centri distanziati step e r_big >= r_eff + step/2, ogni disco interno
è contenuto in un disco certificato. Segue

    S_r^(0)(t) = sum_j (j+2)(j+1)|H_{r-j}| <= sum_j (j+2)(j+1) M/r_eff^(r-j).

Il risultato è un bound uniforme, non una monotonia numerica.
"""

from flint import acb, arb, ctx

ctx.dps = 100

R_EFF = arb("0.12")
R_BIG = arb("0.155")
STEP = arb("0.06")
E0 = arb("1.532129399e-6")


def M0_ball(t):
    x = t.sqrt()
    y = acb.pi() * (4 * x).exp()
    G = acb(5) / 2 - 2 * y + 4 * y / (2 * y - 3)
    return (
        G / (2 * x**3)
        + 4 * y / x**2
        + 24 * y / (x**2 * (2 * y - 3) ** 2)
    )


def centers():
    out = []
    c = arb("0.2") + STEP / 2
    while c < arb(1):
        out.append(c)
        c += STEP
    out.append(arb(1))
    return out


def cauchy(c, r_big, r_eff):
    m = M0_ball(acb(c, r_big))
    if m.contains(0):
        raise ArithmeticError(f"M_0 contiene 0 nel disco centrato in {c}")
    M = (1 / m).abs_upper()
    return M, [M / r_eff**j for j in range(7)]


def main():
    cs = centers()
    # copertura: ogni t in [0.2,1] dista al piu' step/2 da un centro
    t = arb("0.2")
    while t <= arb(1):
        if min(abs(t - c) for c in cs) > STEP / 2:
            raise ArithmeticError(f"copertura fallita in t={t}")
        t += arb("0.001")

    S = [arb(0)] * 7
    Mmax = arb(0)
    print("# c  sup|1/M_0|  S_6")
    for c in cs:
        M, B = cauchy(c, R_BIG, R_EFF)
        if M > Mmax:
            Mmax = M
        s6 = sum(
            (j + 2) * (j + 1) * B[6 - j] for j in range(7)
        )
        print(f"  {float(c): .3f}  {float(M): .6e}  {float(s6): .6e}")
        for r in range(7):
            sr = sum((j + 2) * (j + 1) * B[r - j] for j in range(r + 1))
            if sr > S[r]:
                S[r] = sr

    print(f"dischi: {len(cs)}  r_eff={R_EFF}  r_big={R_BIG}  step={STEP}")
    print(f"max sup|1/M_0| = {Mmax}")
    for r in range(7):
        print(f"S_{r} <= {S[r]}")

    # quadratici per ogni r<=6; si prende il massimo, non solo r=6
    E1 = arb(0)
    argmax = 0
    quad_max = arb(0)
    for r in range(7):
        quad = arb(r + 1) * E0**2  # delta^2
        quad += arb(
            sum((i + 1) * (r - i + 1) for i in range(r + 1))
        ) * E0**2  # (delta')^2
        extra = arb(0)
        for i in range(r + 1):
            for j in range(r - i + 1):
                extra += (
                    (j + 2)
                    * (j + 1)
                    * (Mmax / R_EFF ** (r - i - j))
                )
        quad += E0**2 * extra  # delta delta'' h
        e1 = (arb(2) + S[r]) * E0 + quad
        if e1 > E1:
            E1 = e1
            argmax = r
            quad_max = quad
        print(f"r={r}: quadratico <= {quad}  E_1(r) <= {e1}")

    print(f"massimo per r={argmax}, quadratico <= {quad_max}")
    print(f"E_1 <= {E1}")
    if not (E1 < 1):
        raise ArithmeticError("E_1 >= 1")
    print("ESITO: E_1 < 1 certificato su [0.2,1] per ogni r<=6")


if __name__ == "__main__":
    main()
