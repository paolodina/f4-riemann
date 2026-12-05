# 11 — Bound uniforme di E_0 su [0.2,1]

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Il bound a Y è già uniforme

Il punto 3 della tua risposta era il più delicato. In realtà il maggiorante
con somma dei coefficienti a \(Y\) **è** uniforme, per la struttura razionale
dei termini.

Per ogni \(n\ge2\) e \(j\ge1\),
\[
T_n^jR_n=\frac{P_{n,j}}{Q_{n,j}},
\qquad
\deg P_{n,j}-\deg Q_{n,j}=j,
\]
dove \(R_n(y)=n^2(2n^2y-3)/(2y-3)\). Il maggiorante a \(Y\) dà
\[
\left|\frac{P_{n,j}}{Q_{n,j}}(y)\right|
\le B_{n,j}\Bigl(\frac{y}{Y}\Bigr)^j\qquad(y\ge Y).
\]
Poiché \(j/(n^2-1)\le8/8<Y\), la funzione
\(y^je^{-(n^2-1)y}\) è decrescente su \(y\ge Y\). Quindi il massimo del
prodotto è a \(Y\), e il bound valutato a \(Y\) vale per tutti i \(y\ge Y\).

## Risultato

`scripts/tail_e0_bound.py` (SymPy esatto + mpmath 80 cifre):
\[
E_0\le1.53\cdot10^{-6}\qquad\text{su }[0.2,1],
\]
coda \(n\ge3\) inclusa. Contributo \(n\ge3\): \(2.3\cdot10^{-43}\) a
\(r=8\). I valori per \(r=1,\dots,8\) sono nella tabella del log.

## Controllo indipendente

Ho confrontato due modi di calcolare \(D_t^8 f_2/8!\) a \(t=0.2\):
- l'operatore \(D_t^8=\sum_j c_{8,j}(x)L^j\);
- la serie di Taylor in \(t\), differenziata direttamente.

Differenza relativa: \(1.3\cdot10^{-18}\). Questo valida insieme
l'espansione dell'operatore e l'implementazione della serie.

## Cosa resta

1. Costanti **uniformi** \(S_r^{(k)}\) della ricorrenza per \(\delta_k\)
   (finora solo a \(t=0.2\)).
2. Versione intervallare Arb del bound \(E_0\).
3. Coda \(n>40\) (trascurabile; il bound \(n\ge3\) è già esplicito).

## Domande

1. Il passaggio \(j/(n^2-1)<Y\) e la monotonia di
   \(y^je^{-(n^2-1)y}\) sono sufficienti, o vedi un caso in cui
   \(\deg P-\deg Q\) possa non essere esattamente \(j\)?
2. Per le costanti \(S_r^{(k)}\): preferisci una propagazione intervallare
   reale a tratti su \([0.2,1]\), con raggio locale scelto per intervallo,
   oppure una norma pesata globale?
3. Il controllo operatore/serie a \(1.3\cdot10^{-18}\) è sufficiente come
   test indipendente, o vuoi anche una verifica simbolica esatta della
   ricorrenza dei \(c_{r,j}\)?
