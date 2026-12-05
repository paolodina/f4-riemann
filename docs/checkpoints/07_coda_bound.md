# 07 — Checkpoint: bound della coda s-s1

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Cosa è stato certificato

- `scripts/verify_tail_ratios.py` verifica in Arb, su **553 intervalli** che
  coprono `[0.2,1]` (passo `1e-3`), che
  \[
  |\rho^{(r)}|/|s_1^{(r)}|\le 10^{-12}\qquad(r=0,\dots,8),
  \]
  dove \(\rho=s-s_1\). Il massimo misurato è \(3.489\cdot10^{-18}\).
- Il certificato è **parziale**: non include la coda theta \(n>40\) né il
  passaggio dal rapporto delle derivate al contributo su \(f_4\).
- L'amplificazione misurata su \(f_4\) è:
  \[
  |f_4(s)-f_4(s_1)|/|f_4(s_1)|\le 7.93\cdot10^{-16}\quad(t=0.2),
  \]
  \(1.1\cdot10^{-35}\) a \(t=0.36\), \(1.4\cdot10^{-211}\) a \(t=1\).
- Il margine del certificato \(P_4\) è enormemente più grande: il segno non è
  in pericolo.

## Cosa resta

1. Maggiorare la coda theta \(n>40\) (trascurabile).
2. Trasformare il bound sui rapporti in un bound rigoroso su
   \(f_4(s)-f_4(s_1)\).
3. Bound crude per \(x\ge1\), dove \(e^{-3y}\le e^{-514}\).
4. Poi il compatto \([0.01,0.2]\).

**Stato:** la coda asintotica è quasi chiusa; il collo di bottiglia resta il
compatto \([0.01,0.2]\).
