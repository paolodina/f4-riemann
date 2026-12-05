# 15 — Coda \(n>7\): derivate esplicite, senza Cauchy iterato

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Correzione

Hai ragione: l'iterazione
\[
|L_0^jR_n|\le[2(y+1)(1+\lambda)]^jM_n
\]
non segue da una sola applicazione di Cauchy. Ho eliminato del tutto il
disco e uso le derivate esplicite.

## Metodo esatto

\[
R_n(y)=n^2\frac{2n^2y-3}{2y-3}
=n^4+\frac{3n^2(n^2-1)}{2y-3}.
\]
Quindi, per \(m\ge1\),
\[
R_n^{(m)}(y)=(-1)^m\frac{3n^2(n^2-1)2^mm!}{(2y-3)^{m+1}},
\]
e per \(m=0\)
\[
|R_n(y)|\le n^4+\frac{3n^2(n^2-1)}{2y-3}.
\]
L'operatore \(L_0=2y\,d/dy-2\lambda y\) si espande come
\[
L_0^j=\sum_{m=0}^j a_{j,m}(y)\frac{d^m}{dy^m},
\qquad
a_{j+1,m}=2ya'_{j,m}-2\lambda ya_{j,m}+2ya_{j,m-1}.
\]
Per \(y\ge Y\),
\[
|a_{j,m}(y)|\le A_{j,m}\Bigl(\frac yY\Bigr)^{d_{j,m}},
\qquad
A_{j,m}=\sum_i|a_{j,m,i}|Y^i,
\]
e ogni termine \(|a_{j,m}||R_n^{(m)}|e^{-\lambda y}\) è decrescente su
\(y\ge Y\), perché \(\lambda\ge63\) per \(n\ge8\) domina i fattori
polinomiali. Il massimo è quindi a \(Y\), e il bound è uniforme senza
scegliere raggi.

## Risultato

Per \(n=8,\dots,20\) il contributo a \(r=8\) è \(4.1\cdot10^{-486}\); la
coda \(n\ge21\) è coperta da un maggiorante geometrico. Il bound
\(E_0\le1.532129398\ldots\cdot10^{-6}\) resta invariato, con intervallo di
ampiezza \(2.9\cdot10^{-256}\).

## Prossimo passo

Come indicato: \(M_0,\dots,M_3>0\) su \([0.2,1]\) con partizione uniforme
iniziale e raffinamento adattivo; derivate di \(1/M_k\) da serie di Taylor
Arb; \(H_j\) e \(S_r^{(k)}\); propagazione completa con convoluzioni e
resti.
