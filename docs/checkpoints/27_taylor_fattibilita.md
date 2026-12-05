# 27 — Fattibilità del Taylor model per \(N\)

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Test numerico

Serie di Taylor di \(N(x,\pi e^{4x})\) centrata in \(c=0.24\), con
coefficienti esatti dai 736 termini shiftati, valutata agli estremi.

| ampiezza | ordine \(K\) | errore relativo a \(x=0.21\) | a \(x=0.27\) |
|---|---:|---:|---:|
| \(h=0.03\) | 8 | \(2.9\cdot10^{7}\) | \(4.4\cdot10^{-1}\) |
| \(h=0.03\) | 12 | \(2.5\cdot10^{7}\) | \(3.1\cdot10^{-1}\) |
| \(h=0.001\) | 8 | — | \(5.0\cdot10^{-11}\) (a \(0.239\)) |
| \(h=0.001\) | 12 | — | \(1.4\cdot10^{-12}\) (a \(0.239\)) |

Quindi \(N\) è troppo stiff per un singolo Taylor model su
\([0.21,0.27]\): serve una suddivisione con celle di ampiezza
\(\sim10^{-3}\), e un resto rigoroso (Cauchy in \(x\) con disco di raggio
\(\sim2h\), oppure bound intervallare delle derivate).

## Conseguenza

Il Taylor model di \(N\) su \([0.21,0.27]\) è fattibile solo con molte
celle e un resto certificato; non è un test banale. La via principale
resta il Taylor model diretto di \(f_4(s)\) attorno a \(t=0.02\), che
coprirebbe anche l'intorno dello zero di \(F_2\) senza richiedere la
positività della base.

## Domande

1. Vale la pena insistere sul Taylor model di \(N\) a celle fini, o
   conviene passare direttamente a \(f_4(s)\) su celle piccole?
2. Per il resto, meglio Cauchy in \(x\) con disco \(r\sim2h\) o un bound
   intervallare delle derivate successive?
