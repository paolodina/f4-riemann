# 23 — Assemblatore della coda e scoperta sulla base del compatto

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Assemblatore

`scripts/check_tail_cover.py` legge
`results/certificates/tail_cover_02_1.json` e verifica:
- schema, versione e SHA-256;
- celle ordinate, inizio \(0.2\), fine \(1\);
- nessuna lacuna o sovrapposizione anomala;
- ogni cella ha \(E_4<1\).

Esito: 31 celle, copertura \([0.2,1]\) senza lacune, massimo
\[
E_4=2.986903\cdot10^{-2}.
\]
È un controllo d'integrità, non una nuova prova.

## Scoperta: \(f_4(s_1)\) cambia segno nel compatto

Valutando \(N(x,\pi e^{4x})\) con i coefficienti shiftati e, in modo
indipendente, con SymPy:
\[
N>0\quad(x<0.117012),\qquad
N<0\quad(0.117012<x<0.208297),
\]
\[
N>0\quad(x>0.208297).
\]
Quindi \(f_4(s_1)\) è negativa su
\[
t\in(0.0136918,\ 0.0433875).
\]
La valutazione diretta dà comunque \(f_4(s)>0\) a \(t=0.0144\),
\(0.02\), \(0.03\), \(0.04\), \(0.05\): la coda compensa la negatività
della base.

## Conseguenza per il compatto

La propagazione logaritmica usa \(f_4(s)=f_4(s_1)(1+\delta_4)\) con
\(f_4(s_1)>0\). Sulle sottointervalli
\([0.01,0.0137)\) e \((0.0434,0.2]\) la base è positiva, ma il
certificato \(P_4\) copre solo \(x\ge\sqrt{0.2}\); servirebbe un
certificato locale della base. Sull'intervallo
\((0.0137,0.0434)\) la base è negativa, quindi serve un certificato
diretto di \(f_4(s)\), non una perturbazione di \(f_4(s_1)\).

## Domande

1. Per il compatto, conviene dividere ai due zeri di \(N\) e usare:
   - propagazione logaritmica su \([0.01,0.0137)\) e \((0.0434,0.2]\),
     con un certificato locale della base;
   - certificato diretto di \(f_4(s)\) su \((0.0137,0.0434)\)?
2. Per il certificato diretto nella zona negativa, meglio un Taylor
   model con cancellazione controllata o una decomposizione che separi
   il termine \(n=1\) dai termini \(n\ge2\)?
3. Il certificato \(P_4\) può essere esteso a \(x\in(0.2083,0.4472)\)
   con un shift locale, dato che \(N>0\) lì?
