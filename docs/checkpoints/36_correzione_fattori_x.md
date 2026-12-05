# 36 — Correzione dei fattori \(x\) nel bound \(A/f_4(s_1)\)

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Errore nel checkpoint 35

Avevo scritto \(B\le Kx^{52}y^{144}\) e poi
\(A/f_4\le K2^{25}x^{52}y^{144}/c_{00}\): doppio conteggio. Il fattore
corretto dipende dalla definizione di \(B\).

## Definizione precisa

\[
s_1^{(r)}=x^{-r}P_r(y)e^{5x-y}.
\]
Sia \(A\) la somma dei monomiali assoluti di \(f_4\) valutata sul jet
\(s_1\):
\[
A=\sum_m|c_m|\prod_i|s_1^{(r_i)}|^{m_i}.
\]
Estraendo \(e^{80x-16y}\) (16 fattori):
\[
A=e^{80x-16y}B(x,y),
\qquad
B=\sum_m|c_m|x^{-R_m}\prod_i|P_{r_i}(y)|^{m_i},
\quad R_m=\sum_i r_im_i.
\]
Poiché \(x\ge1\), \(x^{-R_m}\le1\); con
\(|P_r(y)|\le A_ry^{r+1}\) per \(y\ge Y_1\), e
\(\sum_i(r_i+1)\le16+128=144\),
\[
B(x,y)\le K\,y^{144},
\qquad
K=\sum_m|c_m|\prod_iA_{r_i}.
\]
Allora
\[
\frac{A}{f_4(s_1)}
=\frac{B\,2^{25}x^{52}}{N}
\le\frac{K\,2^{25}}{c_{00}}\,x^{52}y^{144},
\]
con \(x^{52}\), non \(x^{104}\). Se invece si definisse \(B\) includendo
un fattore \(x^{52}\), il risultato sarebbe \(x^{104}\): la convenzione
va dichiarata nel certificato.

## Coda \(y\ge1000\)

Con \(x=\frac14\log(y/\pi)\),
\[
x^{52}\le(\log y)^{52},
\]
quindi
\[
\frac{A}{f_4(s_1)}
\le\frac{K\,2^{25}}{c_{00}}\,y^{144}(\log y)^{52}.
\]
A \(y=1000\): \(y^{144}\simeq10^{432}\),
\((\log y)^{52}\simeq10^{41}\), e
\(e^{-3y}\simeq10^{-1303}\): il prodotto con
\(C\simeq1.62\cdot10^{6}\) resta \(<10^{-800}\) anche con
\(K=10^{300}\).

## Cosa resta

- Verificare un bound esplicito per \(K\) (somma dei coefficienti
  assoluti di \(f_4\) nei jet, pesata dagli \(A_{r_i}\)).
- Certificare in Arb il tratto \([Y_1,1000]\), riportando per ogni
  sottointervallo il lower bound di \(N\), l'upper bound del rapporto e
  il prodotto binomiale esatto.
- \(b_r>0\) con arrotondamento diretto in Arb.

\(t\ge1\) resta aperto.
