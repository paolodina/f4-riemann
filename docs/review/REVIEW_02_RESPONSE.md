# REVIEW 02 — Risposta e stato delle correzioni

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

**Riferimento:** `docs/review/REVIEW_02.md`, commit `0039832` e `1ed8e27`.
**Stato:** rilievi applicati e certificati rigenerati.

## 1. Provenienza (§2.1) — risolto

- I generatori registrano nel JSON `commit`, `dirty_code`,
  `code_sha256` (hash dei sorgenti esatti) e, per il vettoriale,
  `shift_sha256`.
- Il log è scritto dal generatore stesso (`provenance.Logger`), non
  tramite redirezione esterna; contiene gli stessi hash.
- I generatori rifiutano di partire se i file di codice non sono
  committati (`code_dirty`).
- I checker verificano `code_sha256` sui file correnti **e** al commit
  dichiarato (`code_sha256_at_commit`), oltre alla presenza degli hash
  nel log.

Certificati rigenerati al commit `7595f9d`:

| certificato | sha256 |
|---|---|
| `f4_compact_001_02.json` | `78a6353c355e23c36cc26d968acdf4f4ff82e15c01b14a3a01322b3558ff3f58` |
| `f4_vector_02_1.json` | `7f210138975dbc6bcdd440c3a15d7eb9e07ab8e074d2bf2b98622983834576c8` |

> **Nota (REVIEW_03).** Dopo REVIEW_03 i certificati sono stati
> rigenerati al commit `40c5dcd`, con provenienza e `e4_upper`/
> `M_upper`: compatto `bc8280f6…`, vettoriale `73eb5d7d…`, shift
> `10419755…`. La tabella sopra è lo stato al commit `7595f9d`.

## 2. Numeri del checkpoint 40 (§2.2) — corretti

Con i parametri del certificato, \(r=0.002\) e \(h=0.0005\):

| quantità | valore |
|---|---:|
| \(M\) del rettangolo a \(t=0.1995\) | `1.1473109` |
| resto di Cauchy | `1.790446e-97` |
| lower nel JSON | `5.0427829038e-46` |

Il checkpoint 40 e `REVIEW_01_RESPONSE.md` ora citano questi valori.
I default sono allineati: `certify_f4_local.py` usa `--r=0.002`,
`certify_vector_cover.py` usa `--narc=30`, come i certificati.

## 3. Checker (§2.3) — rafforzati

`check_f4_compact.py` e `check_f4_vector.py` ora verificano:

- schema, versione e hash canonico;
- geometria: \(b-a=2h\), \(t0=(a+b)/2\) (compatto), copertura senza
  lacune;
- parametri dichiarati;
- provenienza (hash corrente e al commit, log con gli hash);
- positività in Arb, non con `float`;
- ricalcolo di un campione di celle con il generatore
  (prima/peggiore per il compatto, prima/ultima per il vettoriale).

Entrambi i checker passano sui certificati rigenerati.

## 4. Rilievi minori (§2.4) — chiusi

- Griglia formattata da `Fraction`, senza passare da `float`.
- Controllo della coda theta simmetrico: \(0<T_r<10^{-1000}\).
- `parameters.h`/`parameters.r` sono decimali semplici.
- Il log stampa `lower_endpoint`/`rad`, la stessa semantica del JSON.
- `README.md` e `docs/STATUS.md` aggiornati; i certificati locali
  `[0.2,1]` sono marcati come superati.

## 5. Su `[0.2,1]` (§2.5)

Dopo REVIEW_02 il tratto è stato chiuso con il certificato vettoriale
(commit `cf2930c`, `f5f3de6`, `7595f9d`): numeratori shiftati a
\(X_0=3/10\), Taylor model e bound polare armonico per
\(M_k=\sup|1/M_k|\) su un disco piccolo, \(H_j\) uniformati, \(e_0\)
vettoriale e propagazione per-derivata. 800 celle, massimo
\(E_4=1.9892\cdot10^{-13}\). Dettagli in
`docs/checkpoints/41_vector_02_1.md`.

Resta la dominanza \([1,\infty)\), ancora da rigenerare con l'operatore
completo \(D_t^r\) e `yi` centrato.
