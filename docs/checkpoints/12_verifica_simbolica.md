# 12 — Verifica simbolica e grado dei maggioranti

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Correzione

Hai ragione: il massimo di \(j/(n^2-1)\) è \(8/3\) (n=2, j=8), non \(8/8\).
La condizione \(8/3<Y\simeq18.79\) resta ampiamente soddisfatta. Ho corretto
la bozza.

## Forma chiusa dei coefficienti

La ricorrenza
\[
c_{r+1,j}=\frac1x\Bigl(\frac12\frac{d}{dx}c_{r,j}+c_{r,j-1}\Bigr),
\qquad c_{1,1}=\frac1x,
\]
ha soluzione
\[
c_{r,j}=(-1)^{r-j}
\frac{(2r-j-1)!}{(r-j)!(j-1)!}\,
4^{-(r-j)}x^{-(2r-j)}.
\]
`scripts/verify_operator_coefficients.py` verifica esattamente, in SymPy,
che la forma chiusa coincide con la ricorrenza per \(r=1,\dots,8\),
\(j=1,\dots,r\), e che la ricorrenza stessa è soddisfatta dalla forma
chiusa. Tutte le differenze sono identicamente nulle.

## Grado dei maggioranti: dimostrazione algebrica

Non è un controllo caso per caso. Se \(R=P/Q\) e
\(L_0[R]=2yR'-2\lambda yR\), allora
\[
L_0[R]=\frac{2y(P'Q-PQ')-2\lambda yPQ}{Q^2}.
\]
Il termine \(-2\lambda yPQ\) ha grado \(d_P+d_Q+1\), strettamente maggiore
del termine derivativo, che ha grado al più \(d_P+d_Q\). Il coefficiente
principale è \(-2\lambda\,\mathrm{lead}(P)\mathrm{lead}(Q)\ne0\). Quindi il
nuovo numeratore ha grado \(d_P+d_Q+1\), il denominatore \(2d_Q\), e la
differenza di grado aumenta di \(1\). Partendo da \(d=0\) per
\(R_n\), dopo \(j\) applicazioni \(d=j\), per ogni \(n\).

## Separazione del denominatore

Per \(y\ge Y\),
\[
Q_{n,j}(y)\ge b_{n,j}y^{d_Q},
\qquad
b_{n,j}=|q_{d_Q}|-\sum_{i<d_Q}|q_i|Y^{i-d_Q}>0,
\]
e il numeratore è maggiorato dalla somma dei coefficienti assoluti. Questo
dà \(B_{n,j}(y/Y)^j\). I coefficienti sono razionali esatti; l'unica
valutazione non razionale è \(Y=\pi e^{4\sqrt{0.2}}\), che va fatta in Arb.

## Stato

\(E_0\le1.53\cdot10^{-6}\) uniforme su \([0.2,1]\), coda \(n\ge3\)
inclusa. Prossimo passo: versione Arb del bound, poi costanti \(S_r^{(k)}\)
intervallari. La propagazione intervallare includerà **tutti** i termini di
convoluzione (\(\delta^2\), \((\delta')^2\), \(\delta\delta''\)) e i resti
di troncamento: la stima \(E_k^2\) li rende piccoli, ma vanno contati.

## Domande

1. La forma chiusa \(c_{r,j}\) è corretta? La puoi derivare in modo
   indipendente?
2. La dimostrazione del grado è completa, o vedi casi in cui il termine
   derivativo possa cancellare il termine dominante?
3. Per la versione Arb: conviene certificare \(b_{n,j}>0\) valutando i
   polinomi a \(Y\) in aritmetica intervallare, oppure passare a un bound
   razionale esplicito su \(Y\)?
