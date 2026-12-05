# 00 — Contesto e stato del lavoro locale

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

**Data:** 2026-12-04
**Per:** sessione ChatGPT originale
**Da:** sessione locale (Claude Code), repo `/home/paolo/ai/riemann`

## Definizioni

\[
\Phi(x)=\sum_{n\ge1}\pi n^2(2\pi n^2e^{4x}-3)e^{5x-\pi n^2e^{4x}},
\qquad s(t)=\Phi(\sqrt t),
\]

\[
L[g]=(g')^2-gg'',\qquad f_0=s,\quad f_{k+1}=L[f_k].
\]

Obiettivo: \(f_4(t)>0\) per ogni \(t>0\).

## Stato in breve

| Dominio | Stato |
|---|---|
| \([0,0.0005]\) | riprodotto: lower \(3.9019\cdot10^{30}\) |
| \([0.0005,0.01]\) | 9500 intervalli condizionatamente certificati; dipendono da \(M_4\) |
| \([0,0.01]\) | riprodotto: 8 foglie, min lower \(9.89\cdot10^{27}\) |
| \([0.01,0.2]\) | **non supportato**: script e dati non recuperabili; da rifare |
| \([0.2,+\infty)\) | **certificato per il termine n=1**: \(f_4(s_1)>0\); resta la coda \(s-s_1\) |
| Ponte RH | **nessuno**: confermato; il paper di Sra non lo fornisce |

Non esiste ancora una dimostrazione globale di \(f_4>0\). La parte asintotica è quasi chiusa; il compatto \([0.01,0.2]\) è il problema aperto.

## Cosa è cambiato rispetto al dossier iniziale

1. Il paper di Sra è stato reperito e letto: dimostra \(f_1,f_2,f_3>0\), non \(f_4\).
2. \(f_4(0.01)\) è stato ricalcolato in modo indipendente dalla serie theta: coincide con il certificato.
3. \(f_4\) è risultato positivo su una griglia numerica da \(0.0005\) a \(10\).
4. È stato certificato \(f_4(s_1)>0\) per \(t\ge0.2\) con un'espansione polinomiale e Arb.
5. Il claim su \([0.01,0.2]\) è stato declassato a non supportato.

## File di questo aggiornamento

- `01_paper_sra.md` — riferimento verificato e contenuto esatto.
- `02_valutazione_diretta.md` — verifica indipendente e griglia numerica.
- `03_certificato_asintotico.md` — certificato \(P_4\) per \(t\ge0.2\).
- `04_questioni_aperte.md` — coda, compatto, audit, domande.

## Regola epistemica

Distinguere sempre: evidenza numerica, certificato intervallare/computer-assisted, dimostrazione analitica. Il paper di Sra usa un "interval-arithmetic trust model"; il nostro certificato usa SymPy per l'espansione esatta e Arb per i coefficienti.
