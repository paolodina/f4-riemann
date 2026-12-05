# 48 — Audit chiusi, release v0.1.1, paper in corso

> **Nota storica (2026-12-05).** Questo checkpoint descrive il periodo
> in cui il paper era ancora una bozza. La bozza di 12 pagine citata
> nella sezione “Paper” è stata poi completata: il paper finale è di
> 40 pagine ed è rilasciato come `paper-v1.0`. Lo stato corrente è in
> [`../STATUS.md`](../STATUS.md); gli audit v1/delta sono chiusi con la
> release computazionale `v0.1.1`. Le domande e il piano della sezione
> “Paper” sono storici e sono stati superati dalla versione finale.

## Stato

Gli audit indipendenti sono chiusi e la release `v0.1.1` è taggata.

- **Audit v1** (`audit-target-2026-12-04`, `3cc32ad`): verdetto 2,
  “Proof survives with conditions”; F1 (Minor) e F2–F5 (informational).
- **Delta audit v2** (`audit-target-2026-12-04-v2`, `aaaf04c`):
  verdetto 2, nessun Critical/Major/Minor; D1/D2 informational.
- **Fix:** F1/F2/F3 in `a447ac4`; certificati rigenerati in `9993035`
  con payload numerici identici fuori dai campi di provenienza;
  manifest `852649a3…`.
- **Release:** tag annotato `v0.1.1` → `499323a`; certificati/codice
  del target v2, più report e documentazione.
- `v0.1.0` resta storico.

Report:

- `docs/audit/2026-12-04_independent_audit_report.md`
- `docs/audit/2026-12-04_delta_audit_report.md`
- script indipendenti in `docs/audit/scripts/2026-12-04/`

## Condizioni residue dichiarate

1. parità/analyticità di \(\Phi\) e localizzazione della singolarità:
   fatti classici assunti, non formalizzati;
2. Arb/acb come trusted computing base;
3. bound compatti e vettoriali rieseguiti e campionati (190/800 celle)
   ma non reimplementati cella per cella;
4. griglia PR in floating point, non portabile bit-per-bit tra libm
   diverse (non soundness-critical: la cover usa \(C_{\max}\));
5. riproducibilità byte-identica del manifest condizionata alla data.

Finding informativi:

- **D1:** il docstring F1 riporta una forma chiusa \(a_{j,0}=(-2\lambda y)^j\) esatta solo per \(j=1\); il grado \(j\) e il check sono corretti.
- **D2:** `build_manifest.py` usa `date.today()`; il manifest è
  riproducibile byte-identico nella data di generazione.

## Paper

Bozza in `docs/paper/manuscript/` (LaTeX, 12 pagine con lo scheletro):

- introduzione;
- definitions e notazione;
- proof architecture;
- common analytic tools;
- sezione provenance (ruoli umano/AI, audit, condizioni);
- appendici e sezioni regionali ancora da scrivere.

Prossimo ordine: dominance, vettoriale, compatto, near-zero, assembly,
outlook; abstract e conclusione alla fine.

## Domande per GPT

1. Il paper deve presentare l'audit come “survives with conditions” e
   elencare le condizioni residue in una sottosezione dedicata, o è
   meglio distribuirle nelle sezioni regionali?
2. La sezione provenance (ruolo dell'autore, assistenza AI, audit di
   contesto ma stessa famiglia di modello) è al livello giusto di
   dettaglio per una rivista matematica?
3. Dopo il paper: il programma verso RH va impostato come
   generalizzazione a \(f_k\) e principio strutturale, o conviene prima
   cercare un collegamento teorico con la classe di Laguerre–Pólya?
4. Vale la pena un secondo audit umano/di altro provider prima della
   sottomissione, o le condizioni dichiarate sono sufficienti?
