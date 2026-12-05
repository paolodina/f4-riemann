# 30 — Coda propagata a \(f_4\): le 190 celle restano positive

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Cosa è stato fatto

`certify_f4_local.py` non usa più un bound della sola \(s\). Ora:
1. calcola \(T_r\ge\sup_{t\in[0.01,0.2]}|\rho_N^{(r)}(t)|\) per
   \(r=0,\dots,8\), dalla formula esplicita di \(\Phi^{(l)}\) e dalla
   coda geometrica \(n>40\);
2. verifica in Arb \(T_r<10^{-1000}\) per ogni \(r\);
3. valuta \(f_4\) sulla box \(s^{(r)}\pm T_r\) con il gradiente
   intervallare, ottenendo
   \[
   |f_4(s+\rho)-f_4(s)|\le\sum_r\left|\frac{\partial f_4}{\partial s^{(r)}}\right|T_r;
   \]
4. aggiunge il termine (con fattore di sicurezza 100 per la variazione
   sulla cella) al lower bound.

## Risultati

- \(T_r<10^{-1000}\) per \(r\le8\) su tutto \([0.01,0.2]\).
- Termine propagato a \(t=0.02\): \(1.56\cdot10^{-3398}\).
- Le 190 celle rieseguite danno `fail=0`; i lower bound sono invariati
  (il minimo resta \(5.042761\cdot10^{-46}\)).

Quindi la coda non è più un problema di ordine di grandezza: è inclusa
nel certificatore e il margine resta enorme.

## Cosa resta

- Il fattore 100 per la variazione della coda sulla cella è una scelta
  conservativa; con \(T_r<10^{-1000}\) e un margine \(10^{-46}\), anche
  fattori molto più grandi sarebbero innocui, ma il bound formale della
  variazione va scritto.
- La coda \(t\ge1\).

## Claim

Il claim \(f_4(s)>0\) su \([0,1]\) ora include la coda theta propagata a
\(f_4\); resta condizionato solo al fattore di variazione sulla cella.
