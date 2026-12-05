# 38 — Coda \(t\ge1\) certificata: \(f_4(s)>0\) su \([0,\infty)\)

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Risultato

`scripts/certify_dominance_t.py` certifica
\[
|f_4(s)-f_4(s_1)|<f_4(s_1)\qquad(t\ge1).
\]
- 109 intervalli in \(y=\pi e^{4x}\) coprono \([Y_1,1000]\),
  \(Y_1=\pi e^4\).
- Prodotto massimo
  \[
  16\varepsilon(1+\varepsilon)^{15}\frac{A}{f_4(s_1)}
  \le8.901235\cdot10^{-6}<1.
  \]
- Coda \(y\ge1000\):
  \[
  \frac{K2^{25}}{c_{00}}y^{144}(\log y)^{52}
  \cdot16\,C\,e^{-3y}\Big|_{y=1000}
  \le4.427\cdot10^{-748}.
  \]
  La monotonia del prodotto per \(y\ge1000\) segue da
  \(144/y+52/(y\log y)-3<0\).

## Metodo

Per ogni intervallo in \(y\):
- \(M_r\) racchiude \(|s_1^{(r)}|\) con \(P_r\) e \(e^{5x-y}\);
- \(A\) è la somma dei monomiali assoluti, calcolata con la ricorrenza
  maggiorante di \(L\):
  \[
  M'_d=\sum_i\binom di
  \bigl(M_{i+1}M_{d-i+1}+M_iM_{d-i+2}\bigr);
  \]
- \(f_4(s_1)\ge e^{80x-16y}\cdot1492/(2^{25}x^{52})\);
- \(\varepsilon\le C e^{-3y}\), \(C=1.6206331708\cdot10^{6}\);
- \(16\varepsilon(1+\varepsilon)^{15}\) maggiora il fattore binomiale
  esatto senza cancellazione.

## Conclusione

Insieme al certificato su \([0,1]\) (checkpoint 32):
\[
f_4(s)(t)>0\qquad\forall t\ge0.
\]
Il risultato è computer-assisted nel modello Arb/acb; resta l'audit
indipendente di codice e bound. Non c'è alcuna implicazione nota verso
RH.
