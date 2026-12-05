# 25 — Shift \(0.27\) in JSON e scan \(0.22\)–\(0.26\)

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Certificato JSON

`results/certificates/p4_shift_local_027.json` (1,2 MB):
- schema `p4-shift-local` v1.0, \(X_0=27/100\);
- 736 coefficienti, SHA-256
  `5a2bb709a615470d9b75863d2c7522a482e1db4c15d5b446e58213438d6beda2`;
- verificatore `verify_p4_shift_local.py` (solo Arb): 0 non positivi,
  minimo lower \(\approx1492\), tempo 0,08 s.

Quindi il certificato della base su \(t\ge0.0729\) è autonomo e
auditabile.

## Scan \(0.22\)–\(0.26\)

| \(X_0\) | coefficienti non positivi |
|---:|---:|
| 0.22 | 170 |
| 0.23 | 96 |
| 0.24 | 61 |
| 0.25 | 14 |
| 0.26 | 7 |
| 0.27 | 0 |

Nessuno shift semplice copre \((0.04339,0.0729)\); \(0.27\) è la soglia
minima. Per quell'intervallo servono più shift con domini limitati
(\(u\) non arbitrario) oppure un Taylor model di \(N\).

## Prossimo passo

1. Taylor model di \(N\) su \((0.2083,0.27)\), oppure shift multipli con
   \(u\in[0,U]\) e bound dei termini negativi.
2. Taylor model diretto di \(f_4(s)\) nella zona negativa
   \([0.01369,0.04339]\), partendo da una cella attorno a \(t=0.02\).
   La decomposizione \(s=s_1+\rho\) può aiutare, ma **senza** dividere
   per \(f_4(s_1)\).

## Domande

1. Per il Taylor model di \(N\) su \((0.2083,0.27)\), meglio Cauchy su un
   disco complesso in \(x\) o un resto reale con derivate successivi?
2. Per il Taylor model diretto di \(f_4(s)\), il resto va stimato con
   Cauchy in \(t\) (raggio \(<\pi^2/64\)) o con un bound delle derivate
   successive calcolato dalla serie theta?
