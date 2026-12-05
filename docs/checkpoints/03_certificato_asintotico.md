# 03 — Certificato asintotico: f4(s1)>0 per t>=0.2

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Decomposizione

\[
s=s_1(1+\varepsilon),\qquad s_1=\pi(2y-3)e^{5x-y},\quad y=\pi e^{4x}.
\]

La coda \(\varepsilon\) è \(O(e^{-3y})\); a \(x=\sqrt{0.2}\), \(y=18.79\), quindi \(e^{-3y}\approx4\cdot10^{-25}\).

## Calcolo simbolico

Per il solo termine \(n=1\):

\[
f_4(s_1)=e^{80x-16y}\frac{N(x,y)}{2^{25}x^{52}},
\]

dove \(N\) è un polinomio di grado 31 in \(y\), 637 termini espansi, con coefficiente leader
\[
2^{52}\pi^{16}x^7(4x-1)^{15}>0\qquad(x>1/4).
\]

Il segno di \(f_4(s_1)\) è il segno di \(N\).

## Certificato

Shift:
\[
x=X+u,\qquad y=Y+z,\qquad X=\sqrt{0.2},\quad Y=\pi e^{4X}.
\]

L'espansione \(N(X+u,Y+z)\) ha **736 coefficienti** in \(u,z\). `scripts/verify_p4_shift.py` li valuta in Arb (220 cifre) e trova:
- coefficienti non positivi: **0**;
- minimo lower bound: **\(4.135\cdot10^{19}\)**.

Quindi \(N(x,y)>0\) per \(x\ge X\), \(y\ge Y\). Poiché \(y(x)=\pi e^{4x}\ge Y\), segue
\[
P_4(x,y(x))>0\quad\forall x\ge\sqrt{0.2},
\]
cioè
\[
f_4(s_1)(t)>0\quad\forall t\ge0.2.
\]

Script: `scripts/asymptotic_p4.py`, `scripts/verify_p4_shift.py`.
Log: `results/logs/2026-12-03_asymptotic_p4.log`, `results/logs/2026-12-04_verify_p4_shift.log` (3m25s).

## Cosa manca

La coda \(s-s_1\): servono stime di \(\varepsilon\) e delle sue derivate fino all'ordine 8. Sono super-esponenzialmente piccole; il margine del certificato è enorme. Una volta chiuse, si avrà \(f_4(t)>0\) per ogni \(t\ge0.2\).

**Stato:** certificato computer-assisted per \(f_4(s_1)\), non ancora per \(f_4(s)\).
