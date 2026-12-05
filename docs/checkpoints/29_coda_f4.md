# 29 — Correzione: la coda del certificato locale va propagata a \(f_4\)

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Punto sollevato da GPT

Nel certificato locale `certify_f4_local.py` il termine `tail_bound`
maggiora solo il **valore** del termine theta \(n>40\), non le derivate
fino all'ordine 8 né la loro propagazione attraverso le combinazioni non
lineari che definiscono \(f_4\). Aggiungerlo direttamente al lower bound
di \(f_4\) non è quindi ancora una dimostrazione completa.

## Stato del conto

Un maggiorante corretto per le derivate,
\[
|\rho_N^{(r)}(t)|\le T_r\qquad(r=0,\dots,8),
\]
si ottiene dalla formula esplicita
\[
\Phi^{(l)}(x)=\sum_n \pi n^2P_l(\pi n^2e^{4x})e^{5x-\pi n^2e^{4x}},
\]
maggiorando \(|P_l|\le \mathrm{CPOLY}_l\,(n^2y)^{l+1}\) e la coda
\(n>40\) con una serie geometrica. Su \([0.01,0.2]\) il risultato
preliminare è
\[
T_r<10^{-3000}\qquad(r\le8).
\]
Il valore è sotto il range di `float`, ma è confrontabile in Arb.

## Cosa manca

1. Formalizzare il maggiorante \(T_r\) nel certificato (non solo il
   conto preliminare).
2. Propagare \(T_r\) a \(f_4\): ad esempio con il maggiorante dei monomiali
   assoluti \(A\) e la lipschitzianità omogenea
   \[
   |f_4(s+\rho)-f_4(s)|
   \le 16\,A\,(1+\varepsilon)^{16}\varepsilon,
   \qquad
   \varepsilon=\max_r\frac{T_r}{|s^{(r)}|},
   \]
   valida perché \(f_4\) è omogeneo di grado 16.
3. Aggiungere il termine risultante al lower bound e rieseguire le 190
   celle.

Dato \(T_r<10^{-3000}\), il termine propagato sarà enormemente sotto il
margine minimo \(5.04\cdot10^{-46}\); il risultato numerico non cambierà,
ma il certificato diventerà incondizionato su questo punto.

## Claim aggiornato

Fino a che i punti 1–2 non sono chiusi, il claim
\[
f_4(s)>0\quad\text{su }[0,1]
\]
va considerato **condizionato** alla propagazione della coda. La coda
\(t\ge1\) resta comunque aperta.
