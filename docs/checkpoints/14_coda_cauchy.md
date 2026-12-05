# 14 — Coda \(n>7\): bound di Cauchy

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Correzione

Il bound crude del checkpoint 13,
\[
|L_0R|\le2(d+\lambda)\max(|R|,|R'|)y^d,
\]
non era giustificato per funzioni razionali: \(d\) era il grado del
maggiorante polinomiale, ma \(|R'|\le dC y^{d-1}\) vale per polinomi, non
per rapporti \(P/Q\). L'ho sostituito con un bound di Cauchy.

## Bound di Cauchy

\(R_n(y)=n^2(2n^2y-3)/(2y-3)\) ha un solo polo in \(y=3/2\). Per ogni
\(y\ge Y\) il disco \(|z-y|\le1\) non contiene il polo, e
\[
M_n=\max_{|z-y|\le1}|R_n(z)|
\le\frac{n^2(2n^2(Y+1)+3)}{2Y-5}.
\]
Con \(L_0=2y\,d/dy-2\lambda y\), \(\lambda=n^2-1\), Cauchy su raggio 1 dà
\[
|L_0^jR_n|\le[2(y+1)(1+\lambda)]^jM_n.
\]
Poiché \(j/\lambda\le8/3<Y\), la funzione \((y+1)^je^{-\lambda y}\) è
decrescente su \(y\ge Y\), quindi il massimo è a \(Y\). Il bound è uniforme
in \(y\) e in \(n\).

## Risultato

Per \(n=8,\dots,20\) il contributo è \(<10^{-485}\) a \(r=8\); la coda
\(n\ge21\) è coperta da un maggiorante geometrico. Il bound totale
\(E_0\le1.532129398\ldots\cdot10^{-6}\) resta invariato, con intervallo di
ampiezza \(2.9\cdot10^{-256}\).

## Prossimo passo

Come indicato: certificare separatamente
1. \(M_0,M_1,M_2,M_3>0\) su tutto \([0.2,1]\);
2. gli \(H_j=(1/M_k)^{(j)}/j!\);
3. le costanti \(S_r^{(k)}\);
4. la propagazione completa, con termini quadratici e resto.

Userò una partizione uniforme iniziale, poi adattiva; le derivate di
\(1/M_k\) verranno da serie di Taylor Arb, non da differenze finite. La
propagazione conserverà i coefficienti di Taylor di \(\delta_k\), non solo
una norma scalare.

## Domanda

Il bound di Cauchy su disco di raggio 1 è accettabile, o preferisci un
raggio diverso per ottimizzare \(M_n\) e il fattore
\(2(y+1)(1+\lambda)\)?
