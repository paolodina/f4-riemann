# Review 06 — pacchetto pre-audit: trusted core, M4, foglie, `rlo/rhi`

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

**Data:** 2026-12-04
**HEAD:** `ff0fdf1` (worktree pulito)
**Commit esaminati:** `5a03cb1` (layer REVIEW_05) … `ff0fdf1`
**Scope:** verifica del pacchetto pre-audit indicato dall'LLM originale:
`docs/TRUSTED_CORE.md`, `docs/M4_DERIVATION.md`, il certificato
`f4_near_zero_cover.json` con il suo checker, `scan_f4_positive_fixed.py`
e il CSV corretto, checkpoint 45–46, manifest v1.1.

---

## 1. Verdetto

Il pacchetto è **sostanzialmente pronto per l'audit mirato**: i checker
passano, il manifest è riproducibile e la catena `[0,∞)` è registrata.
Ho trovato **un problema minore di coerenza** nel certificato delle
foglie (R1), un punto di documentazione sulla derivazione M4 (R2) e
alcune incoerenze di documentazione (R3), queste ultime corrette in
questo passaggio. Nessun controesempio numerico.

La scelta sulla griglia PR float è discussa in §5: consiglio di
**documentarla ora** e di non rigenerare la dominanza prima dell'audit
mirato.

---

## 2. Cosa ho verificato

- `check_f4_near_zero_cover.py --tamper`: 8 foglie, copertura
  `[0,0.01]`, ordinamento/contiguità, `M_s`/`M4`, provenance e tamper
  ok.
- `check_dominance.py --tamper`: 109 intervalli, coda
  `4.7273098688e-766`, `tamper test: ok`; la dominanza è invariata
  (`dominance_cover` canonico `8ec8e74d…`, artifact commit `3c0e48b`).
- `build_manifest.py`: manifest v1.1 riproducibile, 6 artefatti
  correnti + 3 storici; `f4_near_zero_cover.json` è registrato con
  code commit `412a89f` e artifact commit `a2d75b1`.
- `scan_f4_positive_fixed.py`: CSV da 9501 righe (9500 intervalli),
  log con 9500/9500 certificati, condizionato a `M4_BOUND`; è
  dichiarato fuori dalla catena finale.
- `docs/M4_DERIVATION.md`: i lemmi 1–4 corrispondono alle funzioni
  `cauchy_bound_s`, `initial_derivative_bounds`,
  `laguerre_derivative_bounds`, al resto di Cauchy e alla bisetzione
  adattiva; le assunzioni (evenezza/analyticità, Arb, codice) sono
  dichiarate.

---

## 3. R1 — lower delle foglie su intervalli espansi (minore)

**Luogo:** `scripts/certify_f4_near_zero_cover.py`, export delle foglie
(`"a": down(A)`, `"b": up(B)`, `"lower": down(lower)`).

La funzione `certify_local_interval` calcola il lower sul dominio
`[A,B]` (con `center=(A+B)/2`, `radius=(B-A)/2`). Il JSON esporta
`[down(A), up(B)]`, leggermente più grande, e `down(lower)`. Il margine
`1e-50` su `a,b` amplifica la variazione del polinomio di un fattore
legato al grado (fino a ~160), quindi il lower memorizzato non è
rigorosamente valido sull'intervallo memorizzato.

**Verifica.** Ricalcolando `certify_local_interval(coeff, a, b, remainder)`
sugli estremi esportati, il lower ricalcolato è sotto quello memorizzato
di:

| foglia | deficit relativo |
|---|---:|
| 0 | \(\approx 7.3\cdot10^{-51}\) |
| 1–6 | \(3.1\cdot10^{-50}\) … \(1.3\cdot10^{-49}\) |
| 7 | \(\approx 1.45\cdot10^{-49}\) |

Il deficit assoluto massimo è \(\approx3.9\cdot10^{-20}\) (foglia 1,
dal log del generatore; il confronto stored-vs-ricalcolo dà
\(\approx2.9\cdot10^{-20}\)), mentre i lower sono
\(\approx10^{27}\)–\(10^{30}\): la conclusione \(f_4>0\) non è in
pericolo. È però una discrepanza tra il dato esportato e il dato
dimostrato, che un auditor può rilevare.

**Fix suggerito (LLM originale):** calcolare il lower esportato sugli
stessi estremi `down(A)`, `up(B)` (o esportare gli estremi esatti
`A`, `B` e usare una tolleranza di copertura), poi rigenerare
`f4_near_zero_cover.json` e aggiornare manifest/checkpoint. Il checker
attuale non può rilevarlo: è dichiarato data/structure, non ricalcola
la matematica.

**Classificazione:** minore, nessun impatto sul valore finale; da
chiudere prima dell'audit M4/foglie o da dichiarare esplicitamente.

---

## 4. R2 — mappa del codice M4 incompleta (minore, documentazione)

`docs/M4_DERIVATION.md` mappa i lemmi 1–4, ma non menziona
`theta_derivative`/`build_s_coefficients`, che costruiscono i
coefficienti di Taylor di \(s(t)\) usati dal polinomio. La loro
correttezza (ricorrenza \(Q_k\), coda theta, passaggio alle derivate in
\(t\)) è documentata in `COMPUTATIONAL_METHOD.md` §3–4 ed è parte delle
formule del generatore, ma la nota M4 dovrebbe rimandarvi
esplicitamente, altrimenti la mappa codice–lemma sembra coprire tutto
`M4` mentre copre solo il maggiorante.

**Fix suggerito:** aggiungere in §7 una riga per
`build_s_coefficients`/`theta_derivative` con il rimando a
`COMPUTATIONAL_METHOD.md` §3–4, e dire che l'audit dei coefficienti è
separato dall'audit di \(M_4\).

---

## 5. Griglia PR float: decisione consigliata

**Consiglio: documentare ora, non rigenerare prima dell'audit mirato.**

Motivi:

1. La cover di dominanza usa `C_max`, non `PR_max`: nel generatore
   `C_max = max(max(C), PR_max)` e `max(C)=6.2481e20` è molto maggiore
   di `PR_max=1.7537e7`. Una variazione di \(10^{-15}\) relativa nella
   griglia PR non può cambiare il bound usato nella disuguaglianza
   finale; i campi `PR` sono diagnostici/audit.
2. Il limite è già dichiarato in `docs/TRUSTED_CORE.md` §5, nel
   checkpoint 46 e nel docstring di `check_dominance.py`.
3. Passare la griglia ad Arb cambia il codice di
   `certify_dominance_constants.py`, quindi invalida `code_sha256` e
   artifact commit di costanti e cover, sposta il target dell'audit
   mirato e richiede una nuova rigenerazione completa. È un lavoro
   sensato **dopo** l'audit mirato alla coda (o come cleanup
   post-audit), non prima di congelare il target.

Se l'auditor richiede la riproducibilità bit-per-bit su un'altra
piattaforma, la conversione ad Arb va fatta e i certificati
rigenerati; il valore numerico resterà lo stesso a meno di
\(\sim10^{-15}\), con margini \(10^{-25}\) nella cover.

---

## 6. R3 — incoerenze di documentazione (corrette in questo passaggio)

Corrette nel worktree:

- `docs/TRUSTED_CORE.md`: la tabella diceva ancora "adaptive leaves
  (log; export pending)"; ora rimanda a `f4_near_zero_cover.json` e a
  `M4_DERIVATION.md`.
- `docs/STATUS.md`: il manifest era descritto con 5 artefatti correnti;
  ora 6. La tabella dei risultati `[0,0.01]` e il blocco iniziale
  citano il certificato delle foglie e la nota M4.
- `README.md`: la riga `[0,0.01]` cita il certificato e la nota M4;
  l'avvertenza su `certify_f4_full_interval.py` rimanda alla copia
  strumentata che esporta le foglie; l'inventario script include
  `certify_f4_near_zero_cover.py`, `check_f4_near_zero_cover.py` e
  `scan_f4_positive_fixed.py`.

Restano da valutare dall'LLM originale: R1 (fix o dichiarazione) e R2
(riga di mappa codice). Il checkpoint 46 dice "HEAD è `bd1bd39`": è
lo HEAD al momento della stesura, non quello attuale; è accettabile
come nota storica, ma va letto insieme al commit che lo pubblica.

---

## 7. Ordine di audit

1. **Audit mirato alla coda** sul commit corrente: la dominanza non è
   cambiata dopo `8ec8e74d`/`3c0e48b`; usare `check_dominance.py
   --tamper` e il manifest per congelare target e artefatti.
2. **Audit M4/foglie**: verificare `docs/M4_DERIVATION.md` contro il
   codice, rifare il bound theta e la propagazione, controllare le
   foglie. Prima chiudere o dichiarare R1.
3. **Audit complessivo** sul commit esatto destinato al tag.
4. **Tag `v0.1.1`** solo dopo l'audit; `v0.1.0` resta storico.

---

## 8. Cosa non è stato fatto

- Nessun certificato o file di codice è stato modificato da questa
  review; l'unica modifica al worktree è la documentazione di R3 (e
  questo file).
- R1 e R2 non sono stati corretti: sono indicati all'LLM originale.
- La griglia PR non è stata convertita ad Arb.
- `v0.1.1` non è taggato.

**Conclusione:** il pacchetto è adatto all'audit mirato, con R1 da
chiudere o dichiarare e R2 da completare nella nota M4. La decisione
sulla griglia PR può restare documentata; non è un problema di
soundness del bound finale.
