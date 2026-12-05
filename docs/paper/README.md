# docs/paper — preparazione del paper su \(f_4>0\)

Questa cartella ospita la preparazione del paper, non la dimostrazione
certificata. Regole:

- **Stato:** manoscritto completo (40 pagine, inglese), audit v1 e
  delta chiusi, release `v0.1.1`. L'audit v1 del target
  `audit-target-2026-12-04` (commit `3cc32ad`) ha chiuso con
  “Proof survives with conditions”. F1/F2/F3 sono stati corretti in
  `a447ac4`; i certificati sono stati rigenerati con payload numerici
  invariati (`9993035`); il target v2 è
  `audit-target-2026-12-04-v2` (peeled `aaaf04c`) e il delta audit è
  chiuso con lo stesso verdetto (report in
  `docs/audit/2026-12-04_delta_audit_report.md`). Restano le condizioni
  residue dichiarate; i valori definitivi sono quelli del target v2.
  Il manoscritto è pronto per la release: bibliografia verificata,
  metadati e rimozione di “Draft” completati; restano la release
  GitHub/Zenodo e il DOI.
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
| `BIBLIOGRAPHY.md` | bibliografia verificata, con stato e DOI |
| `manuscript/` | sorgenti LaTeX del paper (sezioni, appendici, `refs.bib`, `Makefile`) |

Il paper si compila con `make` (o `make arxiv`) da
`docs/paper/manuscript/`.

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
5. **Il target corrente è `audit-target-2026-12-04-v2`** (`aaaf04c`);
   il target v1 `3cc32ad` resta storico. Il delta audit è chiuso con
   verdetto “Proof survives with conditions”; restano le condizioni
   residue dichiarate.
6. **Provenance e uso dell'AI:** il paper dichiara ruoli e responsabilità
   dell'autore umano, assistenza AI, target e condizioni dell'audit; gli
   sistemi AI non sono autori. La sezione è
   `manuscript/sections/11_provenance.tex`.
