# 34 — Costanti esplicite per la dominanza

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Lower bound per le derivate di \(s_1\)

\[
s_1^{(r)}=x^{-r}P_r(y)e^{5x-y}.
\]
Per \(y\ge Y_1=\pi e^4\simeq171.525\), posto
\[
b_r=|c_0|-\sum_{i\ge1}|c_i|Y_1^{-i}
\]
sui coefficienti \(P_r=\sum_i c_i y^{d-i}\), si ha
\(|s_1^{(r)}|\ge x^{-r}b_r y^{d}e^{5x-y}>0\). I valori:

| \(r\) | \(b_r\) |
|---:|---:|
| 0 | \(6.228\cdot10^{0}\) |
| 1 | \(1.229\cdot10^{1}\) |
| 2 | \(2.410\cdot10^{1}\) |
| 3 | \(4.691\cdot10^{1}\) |
| 4 | \(9.058\cdot10^{1}\) |
| 5 | \(1.732\cdot10^{2}\) |
| 6 | \(3.274\cdot10^{2}\) |
| 7 | \(6.100\cdot10^{2}\) |
| 8 | \(1.115\cdot10^{3}\) |

Tutti positivi: nessuna \(s_1^{(r)}\) si annulla per \(x\ge1\).

## Bound di \(\varepsilon\)

Con \(P_{n,r}=T_n^rP_{n,0}\), \(|P_{n,r}(y)|\le A_r(n^2)y^{r+1}\) per
\(y\ge Y_1\), e \(A_r(4)=\sum_i|c_i(4)|Y_1^{-i}\):
\[
\varepsilon_r
\le\frac{A_r(4)}{b_r}
\sum_{n\ge2}\Bigl(\frac{n^2}{4}\Bigr)^{r+2}e^{-(n^2-1)y}
\le C_r e^{-3y}.
\]
Il massimo è a \(r=8\):
\[
C=\max_r C_r\approx1.620\cdot10^{6}.
\]
Quindi
\[
\varepsilon\le1.620\cdot10^{6}\,e^{-3y}.
\]

## Fattore binomiale esatto

A \(y=Y_1\):
\[
\varepsilon\le1.620\cdot10^{6}\,e^{-3Y_1}
\simeq5.40\cdot10^{-218},
\]
e
\[
(1+\varepsilon)^{16}-1
\simeq8.64\cdot10^{-217}.
\]
Con \(A/f_4(s_1)\simeq9.3\cdot10^{42}\) a \(x=1\), il prodotto è
\(\sim8\cdot10^{-174}\).

## Cosa manca

Un maggiorante uniforme di \(A/f_4(s_1)\) per \(y\ge Y_1\), non solo
misure a \(x=1,1.5,2\). Il rapporto è \(B(x,y)2^{25}x^{52}/N(x,y)\);
serve un bound polinomiale \(B\le P(y)\) e un lower bound per \(N\).
Il decadimento \(e^{-3y}\) rende il massimo del prodotto vicino a \(Y_1\),
ma il bound va scritto e verificato in Arb.
