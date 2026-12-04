# 30 — Coda propagata a \(f_4\): le 190 celle restano positive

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
