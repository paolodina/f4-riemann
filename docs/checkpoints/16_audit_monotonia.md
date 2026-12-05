# 16 — Audit dell'espansione e della monotonia

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Verifica simbolica di \(L_0^j\)

`certify_tail_e0.py` esegue ora `verify_expansion()`: per ogni
\(j=1,\dots,8\) e \(k=0,\dots,j+3\) confronta, in SymPy esatto,
\[
L_0^j(y^k)
\quad\text{con}\quad
\sum_{m=0}^j a_{j,m}(y)\frac{d^m}{dy^m}y^k.
\]
Tutte le differenze sono identicamente nulle. È un audit indipendente
della ricorrenza dei coefficienti.

## Assert di monotonia

Per ogni \(n=8,\dots,20\), \(j=1,\dots,8\), \(m=0,\dots,j\):

- \(m=0\): \(d=0\), \(q=1\);
- \(m\ge1\): \(d=\deg_y a_{j,m}\), \(q=m+1\).

Il termine maggiorante ha la forma
\[
C\frac{y^d}{(2y-3)^q}e^{-\lambda y},
\]
con derivata logaritmica
\[
\frac dy-\frac{2q}{2y-3}-\lambda.
\]
Lo script verifica
\[
\frac dY-\frac{2q}{2Y-3}-\lambda<0,
\qquad
\frac dY-\lambda<0.
\]
La seconda disuguaglianza è quella che dà la monotonia su tutto
\([Y,\infty)\): infatti
\[
\frac dy-\frac{2q}{2y-3}-\lambda
\le \frac dY-\lambda<0
\]
per \(y\ge Y\), perché \(d/y\le d/Y\) e il termine con \(q\) è negativo.
La prima è il controllo più forte richiesto, valutato in \(Y\).

## Log

Il log riporta, per \(n=8\), \(r=8\), i contributi
\(|c_{j}||a_{j,m}||R_8^{(m)}|\) per ogni \((j,m)\), insieme ai valori di
\(A\), \(R\) e \(c\). Questo rende immediato l'audit del termine dominante.

## Risultato

Invariato:
\[
E_0\le1.532129398\ldots\cdot10^{-6}
\]
su \([0.2,1]\), intervallo di ampiezza \(2.9\cdot10^{-256}\), coda
\(n>7\) \(<10^{-485}\).

## Prossimo passo

\(M_0,\dots,M_3>0\) su \([0.2,1]\) con partizione uniforme e raffinamento
adattivo; derivate di \(1/M_k\) da serie di Taylor Arb; \(H_j\),
\(S_r^{(k)}\); propagazione completa.
