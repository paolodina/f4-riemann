# 37 — Costanti certificate per \(t\ge1\)

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## \(b_r>0\)

Dal calcolo Arb con coefficienti esatti, i lower bound (incluso il
fattore \(\pi\)) sono:

| \(r\) | \(b_r\) (lower) |
|---:|---:|
| 0 | \(1.983\) |
| 1 | \(3.912\) |
| 2 | \(7.671\) |
| 3 | \(14.933\) |
| 4 | \(28.833\) |
| 5 | \(55.141\) |
| 6 | \(104.230\) |
| 7 | \(194.155\) |
| 8 | \(1114.660\) |

Tutti strettamente positivi: nessuna \(s_1^{(r)}\) si annulla per
\(x\ge1\).

## \(C_r\)

I valori \(C_r\) (upper bound in Arb) crescono fino a
\[
C_8<1.6206331707\cdot10^{6},
\]
quindi
\[
\varepsilon\le1.6206331708\cdot10^{6}\,e^{-3y}.
\]

## \(K\)

La somma dei coefficienti assoluti di \(f_4\) nella box \([-1,1]^9\) è
\[
U\le9.018\cdot10^{14},
\]
e \(\max_r A_r\le2102.33\). Quindi il bound crude
\[
K\le U\,(\max A_r)^{16}\le1.313\cdot10^{68}.
\]
È molto lasco, ma sufficiente: a \(y\ge1000\),
\[
K\,y^{144}(\log y)^{52}e^{-3y}<10^{-700}.
\]

## Tratto compatto

Il test crude del rapporto \(A/f_4\) su intervalli in \(y\) era mal
impostato: valutava \(f_4\) in un punto (\(+M_r\)) invece che sulla box
intervallare \([-M_r,M_r]\), perdendo il maggiorante assoluto. Il tratto
\([Y_1,1000]\) va quindi certificato con una vera valutazione
intervallare (o con l'AD su box), riportando per ogni sottointervallo:
lower bound di \(N\), upper bound di \(A/f_4\), e prodotto binomiale
esatto.

## Stato

Task 1 e 2 chiusi; task 3 (compatto \([Y_1,1000]\)) resta il collo di
bottiglia. \(t\ge1\) resta aperto.
