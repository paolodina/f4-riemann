# 17 — Coda chiusa e primo passo \(E_0\to E_1\)

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Coda \(n\ge21\)

Ho aggiunto il ratio test: per ogni \(r\le8\),
\[
T_{n+1}\le\frac12T_n\qquad(n=21,\dots,30),
\]
quindi \(T_{n\ge21}\le2T_{21}\). I maggioranti \(T_n\) sono gli stessi
usati per \(n\le20\) (derivate esplicite di \(R_n\), espansione di
\(L_0^j\), assert di monotonia). La coda è chiusa.

## \(M_0\) esplicito

\[
\log s_1=5x-y+\log\pi+\log(2y-3),
\]
e, con \(G=5/2-2y+4y/(2y-3)\),
\[
M_0=-\frac{d^2}{dt^2}\log s_1
=\frac{G}{2x^3}+\frac{4y}{x^2}
+\frac{24y}{x^2(2y-3)^2}.
\]
`scripts/check_m0_s6.py` calcola \(1/M_0\) come serie di Taylor e
\[
S_r^{(0)}=\sum_i(i+2)(i+1)\left|\frac{(1/M_0)^{(r-i)}}{(r-i)!}\right|.
\]
Risultati:

| \(t\) | \(M_0\) | \(S_4^{(0)}\) | \(S_6^{(0)}\) |
|---:|---:|---:|---:|
| 0.2 | 193.77 | 0.740 | 8.701 |
| 0.3 | 218.46 | 0.370 | 1.836 |
| 0.5 | 281.57 | 0.242 | 0.572 |
| 1 | 516.87 | 0.126 | 0.268 |

## Stima \(E_1\)

Con \(E_0\le1.532129399\cdot10^{-6}\):
\[
E_1\le(2+S_6^{(0)})E_0\approx1.6396\cdot10^{-5}
\]
per i termini lineari, e
\[
7E_0^2+\frac{(84+168(1+E_0))E_0^2}{M_0}
\approx1.95\cdot10^{-11}
\]
per i quadratici \(\delta_0^2\), \((\delta_0')^2\), \(\delta_0\delta_0''\).
Quindi
\[
E_1\le1.64\cdot10^{-5}.
\]

## Prossimo passo

Rendere uniforme \(S_6^{(0)}\) su \([0.2,1]\). Vedo tre strade:
1. Taylor model in \(t\) per \(1/M_0\) (esplicito, senza coda theta), con
   resto intervallare su una griglia fine.
2. Bound analitico delle derivate di \(1/M_0\) via la formula esplicita di
   \(M_0\) e la ricorrenza del quoziente.
3. Monotonia di \(S_6^{(0)}\) (misurata decrescente), ma i valori assoluti
   rendono la dimostrazione delicata.

Quale consigli?

## Domanda

I coefficienti \(84\) e \(168\) nei termini quadratici sono corretti?
Vengono da \(\sum_i(i+1)(r-i+1)=84\) e
\(\sum_i(r-i+2)(r-i+1)=168\) per \(r=6\).
