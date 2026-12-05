# 31 — Gradiente uniforme sulla cella: condizione residua

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Osservazione di GPT

Il fattore 100 non è una dimostrazione. Per applicare il valor medio serve
\[
|f_4(s+\rho)-f_4(s)|
\le\sum_{r=0}^{8}\sup_{I}\left|\frac{\partial f_4}{\partial s^{(r)}}\right|T_r,
\]
dove il supremum è su **tutta** la box dei valori di \(s^{(r)}\) nella
cella, allargata di \(T_r\). Il codice attuale valuta il gradiente sulla
box \(s^{(r)}(t_0)\pm T_r\), cioè al centro, e moltiplica per 100 per
coprire la variazione lungo la cella. Il fattore 100 è conservativo ma
non giustificato.

## Correzione necessaria

Per ogni cella \(I=[t_0-h,t_0+h]\):
1. calcolare un enclosure intervallare \(S_r(I)\) delle derivate
   troncate \(s^{(r)}\) su \(I\), ad esempio con Horner intervallare della
   serie di Taylor di \(s\) (ordine sufficiente) più il bound della coda
   theta;
2. valutare il gradiente di \(f_4\) sulla box
   \(S_r(I)\pm T_r\) con l'AD intervallare;
3. usare direttamente
   \(\sum_r \sup|\partial f_4/\partial s^{(r)}|\,T_r\), senza fattore 100.

## Stato

- La coda \(T_r\) è rigorosa e uniforme: \(T_r<10^{-1000}\).
- Il contributo numerico propagato è \(\sim10^{-3398}\) a \(t=0.02\);
  l'esito delle 190 celle non cambierà.
- Il claim \(f_4(s)>0\) su \([0,1]\) è **quasi chiuso**: manca solo
  l'enclosure \(S_r(I)\) e il gradiente sulla box allargata.
- La coda \(t\ge1\) resta aperta.
