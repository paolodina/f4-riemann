# 45 — Verso l'audit: stato dopo REVIEW_05 e piano del paper

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Stato in breve

La catena \(f_4>0\) su \([0,\infty)\) è completa come certificato
computer-assisted e i checker passano. L'audit indipendente non è
ancora stato fatto; l'audit target è il commit `5a03cb1` (README +
`MANIFEST.json` v1.1). `v0.1.0` è storico, `v0.1.1` non è taggato.

| Regione | Certificato | Esito |
|---|---|---|
| `[0, 0.01]` | 8 foglie adattive (log 2026-12-03) | min lower `9.890567e27`; **M4 non ancora formalizzato, foglie non esportate** |
| `[0.01, 0.2]` | `f4_compact_001_02.json` | 190 celle, min lower `5.042783e-46` |
| `[0.2, 1]` | `f4_vector_02_1.json` | 800 celle, max \(E_4=1.989201e-13\) |
| `[1, \infty)` | `dominance_cover.json` | 109 intervalli, max prodotto `2.5239348418e-67`, coda `4.7273098688e-766` |

Verifiche eseguite: `check_dominance.py --tamper`,
`check_f4_vector.py --full`, `check_f4_compact.py --full`,
`verify_shift_all.py`, `build_manifest.py` (riproducibile).

## Cosa è cambiato dopo il checkpoint 44

REVIEW_05 ha corretto il bound puntuale \(C_k e^{-3y}(y/Y_1)^k\), il
prefattore di coda e la catena \(n\ge21\); il revisore ha portato
`check_dominance.py` a M1–M3, aggiornato il manifest a v1.1 e la
documentazione. Dettagli nel checkpoint 44 e in `docs/review/REVIEW_05.md`.

## Punti aperti prima dell'audit complessivo

1. **M4**: la derivazione del maggiorante \(M_4=1.51717\cdot10^{112}\)
   usato su \([0,0.01]\) è riprodotta ma non formalizzata. Serve una
   nota con i lemmi (bound theta sul disco, Cauchy, propagazione di
   \(T=L+(5/2-2y)\), resto di Taylor) + audit del codice + certificato
   con provenance.
2. **Foglie adattive**: esportare le 8 foglie di `[0,0.01]` con
   estremi, lower e profondità, più un checker di copertura.
3. **`rlo/rhi`**: il bug è confinato allo scan archiviato
   `[0.0005,0.01]`, non alla catena finale; va corretto in una copia e
   rieseguito per chiudere il debito storico.
4. **Griglia PR con `math.exp` float**: rischio di portabilità del
   checker, non falso positivo; passare a endpoint Arb o documentare
   il vincolo di piattaforma.

## Domande per GPT

1. **Paper.** Per un testo leggibile e non ermetico, punterei a
   45–60 pagine di corpo + appendice certificata (JSON, checker, log,
   hash), con struttura a due livelli. È la forma giusta? Cosa
   metteresti nel corpo e cosa nell'appendice?
2. **Computer-assisted proof.** Il "trusted core" è Arb/acb + un
   checker piccolo e dichiarato; i certificati sono dati con artifact
   commit. È un livello di dettaglio accettabile per un matematico,
   o serve esplicitare di più i lemmi numerici?
3. **RH.** \(f_4>0\) non ha un'implicazione nota verso RH. Qual è il
   framing migliore: risultato autonomo di sign regularity (dopo
   Sra), lemma in un programma più ampio, o altro? E qual è il passo
   successivo sensato verso RH, se esiste?
4. **Unificazione.** Vale la pena cercare un solo metodo per
   \([0,1]\) (ad esempio un certificato adattivo unico) per
   accorciare il paper, o conviene presentare i quattro metodi così
   come sono?

## Nota

Il checkpoint è pensato per GPT come aggiornamento strategico, non
tecnico: i dettagli stanno nei documenti e nei certificati. La
prossima milestone è l'audit mirato alla coda; poi l'audit
complessivo e solo dopo il tag `v0.1.1`.
