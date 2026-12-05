# 02 — Valutazione diretta di f4 e Wronskiani

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Metodo

`scripts/audit_direct_eval.py` valuta \(\Phi^{(\ell)}(\sqrt t)\) dalla serie theta, applica la regola della catena e calcola \(L^k(s)\) e i Wronskiani, senza usare la serie di Taylor in 0. Parametri: `dps=300`, `N_THETA=30`, `MAX_DERIV=8`.

## Verifica a t=0.01

- \(f_4(0.01)=1.25049358224339818\cdot10^{28}\), identico al certificato del progetto.
- \(W_5[s](0.01)<0\) (segno; la normalizzazione scalata del paper dà \(-1.106\cdot10^{29}\)).
- \((\log W_4)''(0.01)>0\); l'identità \((\log W_4)''=W_3W_5/W_4^2\) è verificata entro \(3.4\cdot10^{-283}\).

Quindi \(f_4\) è positivo proprio dove la quinta condizione di sign-regularity fallisce.

## Griglia

| \(t\) | \(f_4(t)\) | segno |
|---:|---:|---|
| 0.01 | \(1.2504935822\cdot10^{28}\) | POS |
| 0.10 | \(1.2066161703\cdot10^{-1}\) | POS |
| 0.11 | \(1.7498962735\cdot10^{-5}\) | POS |
| 0.20 | \(1.3082863667\cdot10^{-45}\) | POS |
| 0.50 | \(2.9190320317\cdot10^{-265}\) | POS |
| 1 | \(2.1715486955\cdot10^{-1065}\) | POS |
| 2 | \(1.7983944191\cdot10^{-6089}\) | POS |
| 5 | \(1.0023572349\cdot10^{-167075}\) | POS |
| 10 | \(2.7683502741\cdot10^{-6799448}\) | POS |

Il decadimento segue \(\log f_4\approx -16\pi e^{4\sqrt t}\); a \(t=10\) l'esponente osservato è \(-6.799.448\), coerente. L'infimo su \([0,\infty)\) sembra \(0\), non raggiunto.

**Avvertenza:** è evidenza numerica, non un certificato: non include una maggiorazione rigorosa della coda theta.
