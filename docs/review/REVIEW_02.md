# Review 02 — verifica mirata dei commit `0039832` e `1ed8e27` (WIP)

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

**Data:** 2026-12-04
**Branch:** `fix/review-01`
**Commit esaminati:** `0039832` (riparazione del compatto `[0.01,0.2]`), `1ed8e27` (response e checkpoint 40).
**Scope:** verifica mirata dei due commit, non una nuova review completa del progetto.

**Verdetto sintetico.** Il fix del compatto è sostanzialmente corretto e il
certificato passa: rettangolo complesso, quattro iterazioni di `laguerre_ad`,
coefficienti compositi in valore assoluto, \(K=160\). Restano però tre
problemi da sistemare prima di considerare il certificato chiuso e
riproducibile: **provenienza** del JSON, **numeri sbagliati** nel checkpoint
40/response e **checker** non rafforzato. `[0.2,1]` resta aperto, come la
response dichiara.

---

## 1. Verifiche eseguite

### 1.1 Checker del compatto

```text
$ .venv/bin/python scripts/check_f4_compact.py
celle: 190
copertura: [0.0100, 0.2000] senza lacune
minimo lower: 5.042783e-46
ESITO: f4(s)>0 CERTIFICATO SU [0.01,0.2]
```

Il checker verifica schema, hash canonico, copertura e `lower > 0`. Non
rifà i calcoli.

### 1.2 Cella peggiore, `t0 = 0.1995`

Comando:

```bash
.venv/bin/python scripts/certify_f4_local.py 0.1995 0.0005 \
    --r 0.002 --k 160 --n-theta 40
```

Risultati:

| quantità | valore |
|---|---:|
| \(f_4(t_0)\) puntuale | `2.335936608e-45` |
| \(M\) sul rettangolo | `1.1473109089` |
| resto di Cauchy | `1.7904461179e-97` |
| coda theta propagata | `2.3116362198e-3398` |
| lower finale (main locale) | `5.0427830082e-46` |
| lower nel JSON | `5.0427829038e-46` |

Il lower è positivo. Il valore JSON è leggermente più conservativo perché è
l'endpoint inferiore della ball, non il lower del polinomio puntuale.

### 1.3 Prima cella, `t0 = 0.0105`

| quantità | valore |
|---|---:|
| \(M\) sul rettangolo | `8.878309821e90` |
| resto di Cauchy | `1.3855124386e-6` |
| coda theta propagata | `5.360494363e-3336` |
| lower finale (main locale) | `6.0043021243e27` |
| lower nel JSON | `6.0043021058e27` |

Anche qui il lower è positivo. Il valore enorme di \(M\) non è un problema:
con \(K=160\) il fattore \((h/r)^{161}\) rende il resto trascurabile rispetto
al lower.

### 1.4 Riproducibilità delle celle

Un run del generatore a HEAD su una singola cella:

```bash
.venv/bin/python scripts/certify_f4_compact.py 0.01 0.011 \
    --out /tmp/f4_one.json --log /tmp/f4_one.log
```

produce per la prima cella:

```text
lower: 6004302105810663201980473030.05526142715158029043341095209300
rad:   6.004302106e-23
```

cioè **esattamente** gli stessi valori del primo elemento di
`results/certificates/f4_compact_001_02.json`. Le celle sono quindi
riproducibili con il generatore committato.

### 1.5 Geometria del JSON

Ho controllato tutte le 190 celle:

- `b - a = 0.001` per ogni cella;
- `t0 = (a+b)/2` per ogni cella;
- regione `[0.0100, 0.2000]`, nessuna cella anomala.

La geometria del JSON attuale è corretta. Il problema è che il checker non
la impone (vedi §2.3).

---

## 2. Rilievi

### 2.1 Provenienza del certificato (importante per l'audit)

`results/certificates/f4_compact_001_02.json` contiene:

```text
commit: deffd36bbae3bb7980fb089bb1f48f7192f89d88
source: results/logs/2026-12-04_certify_f4_compact_001_02_fix.log
```

ma il generatore e i fix sono nel commit **`0039832`**, non in `deffd36`.
Il certificato è stato generato prima del commit, con codice non committato.
`git_commit()` registra semplicemente HEAD al momento del run
(`scripts/certify_f4_compact.py:57-63`); non registra né lo stato dirty né un
hash del codice.

Conseguenze:

- un verificatore che fa checkout di `deffd36` **non trova**
  `scripts/certify_f4_compact.py` e non può rigenerare il certificato;
- un rerun a HEAD produce le stesse celle, ma `commit = 1ed8e27` e un hash
  diverso: il JSON completo non è riproducibile a partire dal commit
  dichiarato;
- il campo `source` punta a `..._fix.log`, mentre il default `--log` è
  `..._certify_f4_compact_001_02.log` (`scripts/certify_f4_compact.py:78`);
  inoltre il generatore **non scrive** il log: `--log` serve solo a
  riempire il campo `source`, quindi può puntare a un file prodotto da un
  run diverso o inesistente.

L'audit challenge (§E) chiede che i certificati corrispondano al commit
esatto del codice sorgente. Qui non è così.

**Correzione consigliata:** committare prima il codice, poi rigenerare il
JSON con un log effettivamente prodotto dallo stesso run; oppure aggiungere
al payload `source_commit` e/o `code_sha256` (hash dei file
`certify_f4_local.py`, `certify_f4_compact.py`, `check_tail_ratios.py`,
`perturbation_bound.py`) e farli verificare dal checker. Non usare il solo
HEAD-at-generation come provenienza.

### 2.2 Numeri del checkpoint 40 e della response (documentazione)

Il certificato usa `r = 0.002`. Con questi parametri:

| quantità | valore |
|---|---:|
| \(M\) del rettangolo a \(t=0.1995\) | `1.1473109` |
| resto di Cauchy a \(t=0.1995\) | `1.790446e-97` |

I valori citati in `docs/checkpoints/40_review_01_02_1.md` §1 e in
`docs/review/REVIEW_01_RESPONSE.md` — \(M = 6.495\cdot10^{-4}\) e resto
\(4.4\cdot10^{-52}\) — sono quelli con **`r = 0.001`**, non con `r = 0.002`.
Infatti:

- `complex_bound(0.1995, 0.001)` restituisce `6.495169014e-4`;
- `complex_bound(0.1995, 0.002)` restituisce `1.1473109089`;
- con `h/r = 0.5` (cioè `r=0.001`) e \(K=160\) il resto è circa
  \(4.4\cdot10^{-52}\);
- con `h/r = 0.25` (cioè `r=0.002`) il resto è `1.790446e-97`.

La conclusione «resto \(\ll\) lower» resta vera — anzi con `r=0.002` il
resto è ancora più piccolo — ma il «caso peggiore» documentato non è quello
del certificato. Va corretto, altrimenti la documentazione descrive un
calcolo diverso da quello che produce il JSON.

Inoltre:

- il checkpoint dice lower finale `5.0427786e-46`, mentre il JSON ha
  `5.0427829038e-46`;
- `certify_f4_local.py` ha default `--r=0.001`
  (`scripts/certify_f4_local.py:182`), il generatore `--r=0.002`
  (`scripts/certify_f4_compact.py:71`): la response sembra usare i numeri
  del default `0.001` mentre dichiara `0.002`. Allineare i default o
  documentare esplicitamente quale run produce i numeri citati.

### 2.3 Checker non rafforzato (importante)

`scripts/check_f4_compact.py` continua a controllare solo:

- schema e versione;
- hash canonico del JSON;
- celle contigue e estremi `[0.01,0.2]`;
- `lower - rad > 0` con `float`.

Non verifica:

- `t0 = (a+b)/2`;
- `b - a = 2h`;
- che `t0` cada nella cella;
- che i parametri dichiarati (`h`, `r`, `k`) siano quelli usati;
- un ricalcolo, nemmeno campionario.

Il commit `0039832` ha cambiato solo un commento in questo file
(`scripts/check_f4_compact.py:47-57`). La geometria del JSON attuale è
corretta, ma il checker non la impone: un JSON alterato e re-hashato
passerebbe. L'hash canonico garantisce l'integrità del file, non la
correttezza matematica né il legame con il codice.

Inoltre il checker usa `float`: per i valori attuali il segno resta
positivo, ma non è un controllo rigoroso. Il `minlower` stampato non
sottrae `rad`; è solo indicativo.

**Correzione consigliata:** validare `t0`, larghezza e parametri; leggere i
valori come stringhe/`arb` invece di `float`; verificare almeno un campione
di celle ricalcolando il lower con il generatore; includere nel payload un
hash del codice sorgente.

### 2.4 Rilievi minori

- `scripts/certify_f4_compact.py:100`:
  `t0a = arb(f"{float(t0):.5f}")` passa da `float` e arrotonda a 5
  decimali. Per la griglia attuale (centri a 4 decimali) è esatto, ma non è
  generale.
- `scripts/certify_f4_compact.py:89-91`: il controllo della coda verifica
  solo `tr < 1e-1000`, non `tr > 0`. La positività è vera per costruzione,
  ma il controllo è asimmetrico.
- `scripts/certify_f4_compact.py:127-133`: `parameters.h` e `parameters.r`
  sono stringhe `arb` con raggio (es. `[0.0005 +/- 4.5e-225]`), non
  decimali semplici. È coerente con l'uso di Arb, ma il checker non li
  interpreta.
- Il log del generatore stampa `low.mid()` e `low.rad()`; il JSON salva
  l'endpoint inferiore e il margine di conversione decimale. La semantica è
  dichiarata nel JSON (`lower_semantics`) ma non nel log: un audit che
  legge solo il log non ricostruisce i campi JSON senza un passaggio in più.
- `README.md:46`, `docs/STATUS.md` e il pre-tag log citano ancora il vecchio
  minimo `5.042761e-46` e «audit pendente». Vanno aggiornati quando il
  certificato è finale.

### 2.5 Sul commit `1ed8e27`

La response è onesta sullo stato:

- compatto riparato;
- `[0.2,1]` ancora aperto;
- nessuna correzione ancora applicata a `certify_local.py`,
  `certify_m0_s6.py` e alla dominanza.

Questo è corretto: il commit `0039832` tocca solo il compatto. Il checkpoint
40 è utile come piano, ma il §1 contiene i numeri sbagliati descritti in
§2.2. Le domande finali sono sensate; la via a due raggi con resto
certificato resta la più promettente per il bound uniforme di
\(|1/M_k|\), mentre il passaggio a \(T_r\) strette + \(P_4\) su
`[0.25,1]` è ragionevole ma lascia `[0.2,0.25]` come nodo residuo.

---

## 3. Cosa è stato verificato e cosa no

**Verificato:**

- il checker del compatto passa sulle 190 celle;
- le celle del JSON sono geometricamente corrette;
- la cella peggiore e la prima cella danno lower positivi con i parametri
  del certificato;
- il generatore a HEAD riproduce esattamente `lower`/`rad` della prima
  cella;
- i tre difetti critici del compatto (punto `acb(c,r)`, una sola iterazione
  di `laguerre_ad`, \(T_r\) con segni) sono effettivamente corretti nel
  codice.

**Non verificato in questo giro:**

- una riesecuzione completa delle 190 celle da zero;
- una ri-derivazione completa del bound \(T_r\) e della coda theta;
- i certificati `[0.2,1]` e `[1,∞)`, che restano oggetto della review 01 e
  del checkpoint 40;
- i numeri della propagazione \(E_k\) e delle costanti di dominanza.

---

## 4. Ordine di correzione consigliato

1. **Provenienza.** Committare il codice; rigenerare il JSON con un log
   prodotto dallo stesso run; registrare `source_commit`/`code_sha256`;
   aggiornare l'hash; committare il nuovo JSON.
2. **Numeri.** Correggere il checkpoint 40 e la response: \(M\) e resto con
   `r=0.002`, lower del JSON; allineare i default `--r` o documentare il run
   usato.
3. **Checker.** Validare `t0`, larghezza, parametri; leggere i valori senza
   `float`; ricalcolare almeno un campione; collegare il payload a un hash
   del codice.
4. **Documentazione.** Aggiornare `README.md`, `docs/STATUS.md`, il pre-tag
   log e l'inventario dei certificati con il nuovo minimo
   `5.0427829e-46`.
5. **Poi** riprendere `[0.2,1]` (bound uniforme di \(|1/M_k|\)) e la
   dominanza, come già pianificato nel checkpoint 40.

---

**Nota.** Questa verifica non modifica il codice né i certificati. I comandi
e i valori riportati sono riproducibili con l'ambiente `.venv` del
repository.
