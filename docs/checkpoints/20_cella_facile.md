# 20 — Catena completa sulla cella facile \([0.5,1]\)

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Risultato

`scripts/certify_local.py 0.5 1` certifica, con serie complessa di ordine
8 e 11 dischi `acb` che coprono \([0.5,1]\):
\[
E_0\le8.41\cdot10^{-52},\quad
E_1\le7.93\cdot10^{-48},\quad
E_2\le3.89\cdot10^{-46},
\]
\[
E_3\le8.70\cdot10^{-46},\quad
E_4\le1.74\cdot10^{-45}.
\]
Quindi \(f_4(s)>0\) su \([0.5,1]\), non solo \(f_4(s_1)>0\).

## Costanti usate

\[
\sup|1/M_0|\le3.44\cdot10^{-3},\quad
\sup|1/M_1|\le1.72\cdot10^{-3},
\]
\[
\sup|1/M_2|\le8.58\cdot10^{-4},\quad
\sup|1/M_3|\le4.29\cdot10^{-4}.
\]
I valori di \(M_k\) sono coerenti con i valori reali a \(t=0.5\):
\(M_0=281.56\), \(M_1=563.26\), \(M_2=1126.69\), \(M_3=2253.54\).

## Implementazione

- Serie di Taylor **completa** di ordine 8 in \(t\), su `acb`: il jet a due
  derivate non bastava, perché \(L\) consuma due ordini per iterazione e
  \(M_3\) richiede derivate di \(s_1\) fino all'ordine 8. Il primo test
  dava \(M_1\sim10^{-10}\) invece di \(1/563\); corretto con la serie
  completa.
- Copertura: 11 dischi, passo \(0.05\), \(r_{\mathrm{big}}=0.13\),
  \(r_{\mathrm{eff}}=0.1\); copertura verificata senza lacune.
- Log: per ogni disco \(c\), i quattro \(M_k\); per ogni stadio, i
  contributi lineari e quadratici separati per \(r\).

## Prossimo passo

La cella decisiva è \([0.2,0.3]\): qui \(E_0\le1.53\cdot10^{-6}\) e
\(S_6^{(0)}\le4963\), quindi \(E_1\le7.61\cdot10^{-3}\). Per \(E_2\)
servirà \(S_4^{(1)}\) locale; se la catena resta troppo larga, si può:
1. raffinare la copertura a dischi su \([0.2,0.3]\);
2. usare un Taylor model locale per \(1/M_k\), più stretto di Cauchy;
3. suddividere \([0.2,0.3]\) in celle più piccole.

## Domande

1. La struttura della catena locale e i log sono sufficienti per l'audit?
2. Per \([0.2,0.3]\), preferisci raffinare subito i dischi o passare a
   un Taylor model locale per \(1/M_k\)?
