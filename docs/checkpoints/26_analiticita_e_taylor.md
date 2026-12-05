# 26 — Analiticità di \(\Phi\) e piano dei Taylor model

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Correzione importante

GPT afferma: «Poiché \(\Phi\) è pari e intera, \(s(t)=\Phi(\sqrt t)\) è
intera in \(t\)». **Non è corretto.**

La verifica della review 00 (già recepita in `docs/MATHEMATICS.md`) dice:
- \(\Phi(x)=\sum_{n\ge1}\pi n^2(2\pi n^2e^{4x}-3)e^{5x-\pi n^2e^{4x}}\)
  è una serie lacunare, analitica nella striscia
  \(|\operatorname{Im} x|<\pi/8\) e con frontiera naturale;
- \(s(t)=\Phi(\sqrt t)\) è analitica in \(|t|<\pi^2/64\approx0.1542\),
  con raggio \(\pi^2/64\); non è intera.

Quindi il raggio \(\pi^2/64\) è un **vincolo intrinseco** del dominio di
\(s\) (e di \(f_4(s)\), che è un polinomio nelle derivate di \(s\)), non
solo della particolare stima complessa usata. Un Cauchy in \(t\) deve
comunque scegliere un raggio nel dominio di analiticità; non basta
invocare l'interezza.

## Piano reale

Il resto del piano è sensato:
1. Taylor model **reale** in \(x\) per \(N\) su \((0.2083,0.27)\), con
   suddivisione adattiva e resto intervallare.
2. Taylor model **reale** in \(t\) per \(f_4(s)\), derivate dalla serie
   theta e resto intervallare; Cauchy locale come controllo indipendente,
   con raggio nel dominio di analiticità.

## Isolamento degli zeri

\[
N=\pi^{16}(2y-3)F_1(x,y)F_2(x,y),
\]
con \(F_1\) grado 6 in \(y\) e \(F_2\) grado 24. Il primo zero
(\(x\approx0.117012\)) è di \(F_1\) ed è gestibile con intervalli; il
secondo (\(x\approx0.208297\)) è di \(F_2\) e la valutazione intervallare
diretta è dominata dalla cancellazione (intervalli \(\sim10^{32}\)).

Un isolamento rigoroso di \(F_2\) è ancora aperto. Per non bloccarsi, si
può evitare di usare lo zero come bordo:
- partire con il Taylor model di \(N\) da \(x=0.21\), dove \(N>0\) con
  margine, e coprire \([0.21,0.27]\);
- coprire l'intorno dello zero con il Taylor model diretto di \(f_4(s)\),
  che non richiede la positività della base.

## Prossimo test

Taylor model reale di \(N\) su \([0.21,0.27]\) e di \(f_4(s)\) attorno a
\(t=0.02\); confronto con un Cauchy locale a raggio \(r<\pi^2/64\).
