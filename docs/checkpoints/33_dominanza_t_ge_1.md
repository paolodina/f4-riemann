# 33 — Dominanza per \(t\ge1\): misure e piano

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Misure

Con \(s_1\) il termine \(n=1\), \(\varepsilon=\max_{r\le8}|\rho^{(r)}|/|s_1^{(r)}|\)
e \(A\) il maggiorante dei monomiali assoluti di \(f_4\) sul jet \(s_1\):

| \(x\) | \(\varepsilon\) | \(A/f_4(s_1)\) | \(16\,\varepsilon\,A/f_4\) |
|---:|---:|---:|---:|
| 1 | \(4.2\cdot10^{-218}\) | \(9.3\cdot10^{42}\) | \(6.2\cdot10^{-174}\) |
| 1.5 | \(8.5\cdot10^{-298}\) | \(3.4\cdot10^{55}\) | \(4.6\cdot10^{-242}\) |
| 2 | \(6.6\cdot10^{-297}\) | \(1.8\cdot10^{68}\) | \(1.9\cdot10^{-228}\) |

Il prodotto è astronomicamente sotto 1; la dominanza
\[
|f_4(s)-f_4(s_1)|<f_4(s_1)
\]
è quindi molto plausibile per \(x\ge1\), ma le due quantità vanno
maggiorate uniformemente.

## Piano

1. **Lower bound per \(f_4(s_1)\).** Usare la forma
   \(f_4(s_1)=e^{80x-16y}N/(2^{25}x^{52})\) e il certificato \(P_4\) per
   \(x\ge0.27\). Serve un lower bound quantitativo, non solo \(N>0\).
   Poiché il fattore esponenziale decresce, conviene lavorare con il
   rapporto \(A/f_4(s_1)\), che è una funzione razionale di \(x,y\).
2. **Bound di \(\varepsilon\).** Dalla formula esplicita di \(\Phi^{(l)}\)
   e dalla coda geometrica \(n>40\):
   \[
   |\rho^{(r)}|\le C_r\,y^{r+1}e^{-3y},
   \]
   e analogamente per \(|s_1^{(r)}|\) dal basso; quindi
   \(\varepsilon\le C e^{-3y}\) per \(x\ge1\).
3. **Bound di \(A/f_4(s_1)\).** Il maggiorante assoluto è
   \(e^{80x-16y}\) volte un polinomio in \(x,y\); il rapporto è un
   polinomio/rational. Su \(x\ge1\), \(y\ge171.5\), si maggiora con
   \(P(y)\) di grado moderato.
4. **Conclusione.** \(P(y)C e^{-3y}<1/16\) per \(y\ge171.5\), quindi
   \(|f_4(s)-f_4(s_1)|/f_4(s_1)<1\).

## Stato

- \([0,1]\): chiuso nel modello intervallare (checkpoint 32).
- \(t\ge1\): misure favorevoli; manca la formalizzazione dei punti 1–3.
