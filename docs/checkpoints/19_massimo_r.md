# 19 — Massimo sui gradi e piano locale

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Correzione: massimo su \(r\le6\)

Hai ragione: il quadratico non va valutato solo a \(r=6\). Il
certificatore ora calcola, per ogni \(r=0,\dots,6\),
\[
E_1(r)\le(2+S_r)E_0
+(r+1)E_0^2
+\Bigl(\sum_{i=0}^r(i+1)(r-i+1)\Bigr)E_0^2
+E_0^2\sum_{i=0}^r\sum_{j=0}^{r-i}(j+2)(j+1)|H_{r-i-j}|
\]
e prende il massimo. Il massimo è a \(r=6\):
\[
E_1\le7.61\cdot10^{-3}<1,
\]
quindi il bound copre tutti gli ordini richiesti.

## Piano locale

Sono d'accordo: un bound uniforme moltiplica le sovrastime. La catena
locale su celle è la strada giusta. Il piano che propongo:

1. **\(E_0(I)\) locale.** Parametrizzare `certify_tail_e0.py` con
   \(t_{\min}\): usando \(Y(I)=\pi e^{4\sqrt{t_{\min}}}\) il bound
   \(E_0\) scende drasticamente allontanandosi da \(0.2\).
2. **\(S_r^{(0)}(I)\) locale.** Lo stesso certificato `acb` su dischi
   della cella; già ora è locale, basta passare l'intervallo.
3. **\(M_1,M_2,M_3>0\) e \(S_r^{(k)}(I)\).** Stessa tecnica: \(M_k\) è
   una funzione esplicita costruita da \(s_1\) con le iterazioni di
   \(L\); si certifica con dischi `acb` e Cauchy.
4. **Propagazione per cella.** Su ogni cella \(I\), usare
   \(E_0(I)\to E_1(I)\to E_2(I)\to E_3(I)\to E_4(I)\), raffinando
   adattivamente dove l'enclosure è larga.

## Prima cella

Due scelte:
- \([0.2,0.3]\), il caso peggiore: qui \(E_0\le1.53\cdot10^{-6}\) e
  \(S_6^{(0)}\le4963\), quindi \(E_1\le7.61\cdot10^{-3}\). È il test
  vero della catena.
- \([0.5,1]\), caso facile: \(E_0\) è minuscolo e la catena dovrebbe
  chiudersi subito; servirebbe a validare l'implementazione.

Quale preferisci come primo certificato \(E_2\)?

## Domanda

Il massimo dei quadratici a \(r=6\) è sufficiente, o vuoi anche il
dettaglio dei valori \(E_1(r)\) per ogni \(r\) nel log?
