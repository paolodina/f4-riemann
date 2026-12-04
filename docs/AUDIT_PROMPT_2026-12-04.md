# Prompt per l'auditor indipendente — f4(t) > 0 su [0, +inf)

> **Stato.** Istanza concreta del prompt operativo usata per l'audit
> indipendente del tag `audit-target-2026-12-04` (commit `3cc32ad`).
> È post-target: non fa parte del checkout auditato e non è un
> certificato. Il template riutilizzabile è in
> `docs/AUDIT_PROMPT_TEMPLATE.md`.

Sei un auditor indipendente. Non hai scritto il codice, i certificati o la
documentazione del progetto e non hai partecipato alle revisioni precedenti.
Il tuo compito è tentare di falsificare il claim, non di confermarlo.

## 1. Target congelato

- Tag annotato: `audit-target-2026-12-04`
- Commit (peeled): `3cc32adca6c320734e6cdec03d9e530bf84954c1`

Lavora su un checkout pulito del tag, non su HEAD e non sul worktree
dell'autore:

```bash
git worktree add /tmp/audit-f4 audit-target-2026-12-04
cd /tmp/audit-f4
git rev-parse 'audit-target-2026-12-04^{}'
git status --porcelain
git cat-file -t audit-target-2026-12-04
```

Verifica che l'hash peeled sia `3cc32ad...`, che `git status --porcelain`
sia vuoto e che il tag sia annotato (`tag`). Se non hai accesso al
repository o al commit, fermati e chiedi l'accesso: non procedere su una
copia diversa.

## 2. Materiali, in questo ordine

1. `docs/TRUSTED_CORE.md` — leggilo per primo: distingue ricalcolo,
   struttura, assunzioni e ciò che l'audit deve rifare in modo
   indipendente.
2. `docs/AUDIT_TARGET.md` — artefatti, comandi, limiti noti.
3. `docs/AUDIT_CHALLENGE_F4.md` — obiettivi, aree, formato del report.
4. `docs/M4_DERIVATION.md` — derivazione del maggiorante M4.
5. I certificati e i checker elencati in
   `results/certificates/MANIFEST.json` v1.1.
6. L'Appendice A di questo prompt (chiarimenti post-target): non è nel
   checkout del tag e non va cercata lì.

Non usare `docs/review/` come prova e non assumere che le revisioni
precedenti siano corrette. Non consultare gli autori per risolvere i
passaggi: al massimo per chiarire il materiale.

## 3. Ambiente

- Python 3.14.4, python-flint 0.9.0, SymPy 1.14.0.
- `uv sync` per allineare l'ambiente; i comandi di verifica sono in
  `docs/AUDIT_TARGET.md`.
- Registra versioni, comandi e hash dei file che usi.
- Puoi eseguire i checker forniti, ma ricorda che sono in gran parte
  ri-esecuzioni del generatore. Non modificare codice o certificati nel
  worktree del target; se devi rigenerare qualcosa, fallo in una copia
  separata e riporta i risultati.
- Il manifest contiene un campo `generated` con la data di build. La
  rigenerazione è byte-identica solo se avviene nella stessa data del
  target; in caso contrario confronta gli artefatti e i `file_sha256`
  ignorando `generated` (il `sha256` canonico cambia con la data).

## 4. Audit in tre fasi

Produci prima un piano sintetico e la lista delle componenti che intendi
reimplementare in modo indipendente. Poi esegui le fasi in ordine,
fermandoti e riportando al termine di ciascuna.

### Fase A — Coda e dominanza [1, +inf)

- Deriva o reimplementa indipendentemente le costanti C_r, PR_r, B_r, K,
  il bound uniforme B_max (log y)^8 e la monotonia della coda.
- Verifica i 109 prodotti e la copertura di [pi e^4, 1000], il
  passaggio a y >= 1000 e il bound finale.
- Non fidarti di `check_dominance.py`: ri-esegue il generatore.

### Fase B — M4 e foglie [0, 0.01]

- Verifica `docs/M4_DERIVATION.md` contro il codice: bound theta sul
  disco x, passaggio al disco t e stime di Cauchy, propagazione
  attraverso L, resto di Taylor.
- Controlla le 8 foglie adattive, la copertura di [0, 0.01], la
  validità dei lower sugli estremi esportati e la dipendenza da M4.
- Le assunzioni dichiarate (evenezza/analyticità di Phi, località della
  singolarità, correttezza di Arb/acb) vanno trattate come assunzioni
  da verificare o da dichiarare, non come fatti già dimostrati.

### Fase C — Assembly [0, +inf)

- Verifica le interfacce tra le regioni, la copertura globale e
  l'assenza di gap.
- Verifica manifest, provenance, code commit e artifact commit.
- Verifica che i certificati correnti siano quelli del target e che il
  manifest sia riproducibile. Il manifest del target ha `sha256`
  canonico `de60ba437012…`; la rigenerazione è byte-identica solo nella
  stessa data (vedi §3). Per non sporcare il worktree del target, esegui
  `build_manifest.py` in una copia separata e confronta lì.

## 5. Formato del report

Per ogni componente classifica:

- VERIFIED — derivato o riprodotto in modo indipendente;
- VERIFIED WITH CONDITIONS — valido sotto assunzioni esplicite;
- NOT VERIFIED — evidenza insufficiente;
- INCORRECT — difetto concreto.

Per ogni problema riporta:

- severità (Critical / Major / Minor / Informational);
- luogo (formula, lemma, script, funzione o certificato);
- problema preciso;
- conseguenza (se invalida un bound locale o la conclusione globale);
- riproduzione minima (calcolo, controesempio o comando);
- correzione, se nota.

Dichiara esplicitamente cosa hai reimplementato in modo indipendente e
cosa hai solo ispezionato. Verdetto finale tra i cinque di
`AUDIT_CHALLENGE_F4.md` §7.

## 6. Regole

- Non modificare codice o certificati durante l'audit: riporta i fix, non
  applicarli.
- Non assumere che le revisioni precedenti siano corrette.
- Non inferire o rivendicare alcuna conseguenza per l'ipotesi di Riemann.
- Se trovi un difetto, fermati e riportalo con una riproduzione minima,
  invece di aggiustarlo in silenzio.
- Il target è congelato: nuovi commit successivi non lo spostano; se
  servono fix ai certificati, si congela un nuovo target e si audita il
  delta.

---

## Appendice A — chiarimenti post-target (non fanno parte del tag)

Questi due punti sono successivi al tag `audit-target-2026-12-04` e non
modificano il target né i certificati. Sono riprodotti dal file
`docs/AUDIT_TARGET_ERRATA.md`, che si trova a HEAD `740bb68` ma **non**
nel checkout del tag: non cercarlo lì. Vanno usati solo per non
interpretare male la documentazione.

1. **Deficit massimo dei lower delle foglie.** Nei documenti del target
   il deficit massimo assoluto era riportato come ~1.5e-20 (checkpoint
   47) o ~1e-21 (REVIEW_06). Il valore corretto, dal log del generatore,
   è ~3.9e-20 (foglia 1; il confronto stored-vs-ricalcolo dà ~2.9e-20).
   Il deficit relativo è ~4e-50 e i lower sono ~1e27–1e30: la
   conclusione non cambia. Il certificato delle foglie è già quello
   corretto (lower ricalcolati sugli estremi esportati).

2. **`canonical_sha256` dei due JSON storici.** In `MANIFEST.json` v1.1
   il campo `canonical_sha256` è l'hash dichiarato dal certificato. Per
   i sei artefatti correnti è l'hash canonico del JSON senza `sha256`;
   per i due file storici `p4_shift_coefficients.json` e
   `p4_shift_local_027.json` è l'hash del payload dei coefficienti
   prodotto dai rispettivi generatori, non l'hash canonico del JSON.
   `file_sha256` è sempre lo SHA-256 dei byte del file e coincide. I due
   file storici non fanno parte della catena finale: non confrontare il
   loro `canonical_sha256` con un ricalcolo canonico.
