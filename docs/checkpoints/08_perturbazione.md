# 08 — Checkpoint: stima perturbativa di f4

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Bound della coda

- Il target del certificato dei rapporti è stato stretto a \(10^{-15}\):
  `scripts/verify_tail_ratios.py` certifica ancora 553 intervalli su
  \([0.2,1]\), massimo \(3.489\cdot10^{-18}\).
- Le misure dirette \(f_4(s)\) vs \(f_4(s_1)\) danno
  \(|f_4(s)-f_4(s_1)|/|f_4(s_1)|\le7.93\cdot10^{-16}\) a \(t=0.2\),
  \(1.1\cdot10^{-35}\) a \(0.36\), \(1.4\cdot10^{-211}\) a \(1\).

## Stima perturbativa (AD)

`scripts/perturbation_bound.py` calcola gradiente e Hessiana di \(f_4\)
rispetto a \(s^{(0)},\dots,s^{(8)}\) con differenziazione automatica, su una
**box intervallare** \(s_1^{(j)}(1\pm\varepsilon)\): la box copre tutto il
segmento \(s_1+\theta\rho\), \(\theta\in[0,1]\), non solo gli estremi.

Con \(\varepsilon=10^{-15}\), sul grid \(t=0.2,0.25,\dots,1\):

- primo ordine relativo: massimo \(9.51\cdot10^{-6}\) a \(t=1\);
- secondo ordine relativo: massimo \(1.00\cdot10^{-13}\).

Con un fattore di sicurezza 100 si resta sotto \(10^{-3}\), contro un margine
del certificato \(P_4\) di circa \(7\%\).

## Cosa resta

1. Copertura **uniforme in \(x\)** su \([0.2,1]\) del gradiente/Hessiana
   (la box copre il segmento, ma il grid è puntuale in \(x\)).
2. Coda theta \(n>40\).
3. Bound crude per \(x\ge1\), dove il rapporto della coda è \(\le e^{-514}\).

Poi il compatto \([0.01,0.2]\).
