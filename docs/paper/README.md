# docs/paper — preparazione del paper su \(f_4>0\)

Questa cartella ospita la preparazione del paper, non la dimostrazione
certificata. Regole:

- **Stato:** outline pre-audit. Non è una fonte di verità matematica e
  non fa parte del target congelato `audit-target-2026-12-04`
  (commit `3cc32ad`).
- **Numeri e hash definitivi** si congelano solo dopo l'audit
  indipendente. Fino ad allora l'outline usa intervalli e rimandi ai
  certificati, non valori definitivi.
- **Nessuna modifica al target:** i file qui sono post-target e non
  cambiano certificati, checker o manifest.
- **Niente claim RH:** il paper presenta \(f_4>0\) come risultato
  autonomo; qualsiasi relazione con RH va dichiarata come motivazione o
  programma, non come conseguenza.

## File

| File | Contenuto |
|---|---|
| `README.md` | questo file: regole e stato |
| `OUTLINE.md` | struttura del paper, corpo/appendice, schema dei lemmi, decisioni aperte |
| `NOTATION.md` | notazione condivisa del paper, con mappa ai nomi del codice |
| `BIBLIOGRAPHY.md` | bibliografia di partenza, con stato di verifica |

File previsti in seguito, dopo l'audit: `ABSTRACT.md`, `DRAFT_*.md`
(sezioni).

## Principi editoriali

1. **Due livelli:** corpo matematico leggibile + appendice certificata
   (JSON, checker, log, hash, comandi).
2. **Una sola architettura logica:** lemma locale → bound esplicito →
   certificato → checker → assemblatore di copertura. Quattro tecniche,
   non quattro prove scollegate.
3. **Lemmi comuni in testa:** theta, Cauchy, propagazione di \(L\),
   ricorrenza logaritmica, regola del prodotto.
4. **I lemmi numerici essenziali restano nel corpo** (enunciato e idea
   della prova); l'apparato esaustivo va in appendice.
5. **Il target dell'audit resta `3cc32ad`** finché non viene sostituito
   da un nuovo target esplicitamente congelato.
