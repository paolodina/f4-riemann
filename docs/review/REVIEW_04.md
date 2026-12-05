# Review 04 — audit degli ultimi commit (`971680b..a494e12`)

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

**Data:** 2026-12-04
**Branch:** `fix/review-01`
**Commit esaminati:**
- `971680b` — rigenerazione dei certificati dopo REVIEW_03;
- `8ca3e88` — checkpoint 42;
- `9b8410a` — riscrittura della dominanza con l'operatore completo;
- `61db222` — estremi della dominanza a 60 cifre;
- `a494e12` — certificati `dominance_constants`/`dominance_cover`, checker e documentazione.

**Scope:** audit della nuova dominanza `[1,\infty)`, della catena di
provenienza dei certificati rigenerati e della documentazione. Non è un
nuovo audit completo di `[0,0.01]` o del compatto.

> **Stato (2026-12-04, post-review).** I punti §3.1–3.3 e §4 sono stati
> risolti: commit `4b9aafc` (patch di verifica), `881823b` e `fc61fc2`
> (regola del prodotto, \(U_S\), coda), `a0c32ff` e `c04f001`
> (rigenerazione), `0045078` (documentazione e manifest). Il §9 descrive
> lo stato al momento della review; lo stato corrente è nel checkpoint
> 44.

---

## 1. Verdetto sintetico

Il **certificato numerico** della dominanza non è vacuo: i 109 prodotti
sono tutti `<1`, il massimo è `2.5239348418343115e-67`, la coda è
`2.493698357658934e-779`, e `M_vector`, `laguerre_majorant`, `base` e
la partizione reggono i controlli indipendenti. Non ho trovato un
controesempio numerico alla disuguaglianza di dominanza.

Il **proof come certificato** non è però completo, e il checker non è
un verificatore affidabile:

1. \(C_r\) limita le derivate di \(\delta_0\), non il rapporto
   \(\rho^{(r)}/s_1^{(r)}\) usato nella disuguaglianza; manca la regola
   del prodotto. Il margine numerico è enorme, ma la disuguaglianza
   scritta non è quella dimostrata.
2. \(K=U A_{\max}^{16}\) ignora i coefficienti dell'operatore completo;
   \(U\) è più grande del necessario solo per una coincidenza non
   verificata. Il valore di \(K\) è valido, ma la derivazione
   documentata (checkpoint 35/43) non lo è.
3. La coda omette \((1+\varepsilon)^{15}\), anche se a \(y=1000\) il
   fattore è \(1+O(10^{-1280})\).
4. `check_dominance.py` può certificare una copertura troncata o un
   prodotto intermedio enorme; il certificato genuino è corretto, ma il
   checker non lo dimostra.
5. Lo shift non è verificato nella catena della dominanza; inoltre
   `verify_shift_all.py`/`load_shift` campionano l'identità a
   \(c=0.5,1.0\) e non a \(X_0\), quindi un coefficiente \((0,0)\)
   scalato di 10 passa.

**Conclusione:** la matematica numerica regge, ma la dominanza non è
ancora audit-ready. Prima del tag `v0.1.1` vanno corretti i due gap
\(C_r\)/\(K\), il checker, la verifica dello shift a \(X_0\) e la
provenienza degli artefatti.

---

## 2. Cosa è stato verificato

- 109 intervalli; \(a<b\); contiguità; ultimo \(b=1000\); primo
  \(a=Y_1\) a meno di \(3.7\cdot10^{-58}\) (arrotondamento a 60 cifre,
  verso il basso, quindi copertura sicura).
- Tutti i `product_upper` memorizzati sono `<1`; ricalcolo completo dei
  109 prodotti con le costanti memorizzate: massimo
  `2.5239348418343115e-67`, minimo `2.3417769691084724e-1062`.
- Coda ricalcolata: `2.493698357658934e-779`; derivata di monotonia a
  \(y=1000\) negativa.
- `M_vector` usa l'operatore completo e `yi` centrato; campionamenti
  densi e punti casuali non mostrano violazioni.
- `laguerre_majorant`/\(A\) è un maggiorante valido; `base` è un lower
  bound valido e molto conservativo.
- Il certificato shiftato genuino passa `verify_shift_all.py`
  (8/40/176/736 coefficienti, identità, denominatori).
- Il commit `971680b` contiene i certificati rigenerati dopo REVIEW_03
  con hash e log coerenti; `check_f4_compact.py --full` e
  `check_f4_vector.py --full` passano.
- `check_dominance.py` e `--tamper` passano sul certificato genuino.

---

## 3. Gap matematici (Major, proof)

### 3.1 \(C_r\) non limita il rapporto usato

**Luogo:** `scripts/certify_dominance_constants.py:4-6,92-115`;
`scripts/certify_tail_e0.py:97-107`.

`term_bound`/`n_tail_bound` maggiorano
\[
\left|D_t^r\!\left(R_n(y)e^{-(n^2-1)y}\right)\right|/r!,
\]
cioè le derivate del termine \(n\)-esimo di
\(\delta_0=\rho/s_1\). Non maggiorano
\(\rho^{(r)}/s_1^{(r)}\). La regola del prodotto richiede
\[
\frac{\rho^{(r)}}{s_1^{(r)}}=
\sum_{k=0}^r\binom rk
\frac{s_1^{(r-k)}}{s_1^{(r)}}\delta_0^{(k)},
\]
quindi il certificato dovrebbe verificare
\[
\sum_{k=0}^r\binom rk k!\,C_k
\left|\frac{s_1^{(r-k)}}{s_1^{(r)}}\right|\le C_{\max}
\]
(o un bound equivalente su numeratore e denominatore). Questo passo
manca sia nel generatore sia nel checker.

**Impatto:** non è un controesempio numerico. Il lato sinistro reale,
calcolato sulle derivate vere di \(s_1\), è al massimo circa
`16.1, 66.2, 273, 1129, 4705, 19715, 83102, 352386, 1.503e6` per
\(r=0,\dots,8\), contro \(C_{\max}=6.2481\cdot10^{20}\): il margine è
enorme e i prodotti restano `<1`. Ma il bound scritto non è quello
dimostrato: va aggiunto il passo di regola del prodotto e ricalcolato
\(C_{\max}\), oppure va documentato un bound diretto equivalente.

### 3.2 \(K=U A_{\max}^{16}\) ignora l'operatore completo

**Luogo:** `scripts/certify_dominance_constants.py:8-11,152-160`;
`docs/checkpoints/43_dominanza_fatta.md:40-46`.

La derivazione di checkpoint 35 assume la forma a solo termine
principale \(s_1^{(r)}=x^{-r}P_r(y)e^{5x-y}\). Con l'operatore completo
serve
\[
|s_1^{(r)}|\le e^{5x-y}A_{\max}y^{r+1}S_r,\qquad
S_r=\sum_{j=1}^r|c_{r,j}|,
\]
e quindi un coefficiente \(S\)-pesato, non \(U\) da solo. Il valore
esatto \(S\)-pesato calcolato sui 1101 monomi di \(f_4\) è
`1.1884553803851929e11`, mentre
\(U=1.37438974464e11\): \(U\) è circa \(1.156\) volte più grande, quindi
\(K=U A_{\max}^{16}\) è valido **solo per questa coincidenza**, non per
la derivazione documentata. Un valore safe calcolato con raggi
iniziali \(S_r\) è \(U_S=2.73179368174387e15\), con
\(K_S=U_S A_{\max}^{16}\) e coda circa `4.96e-775` (ancora `<1`).

**Correzione:** calcolare e verificare il coefficiente \(S\)-pesato nel
generatore/checker, aggiornare checkpoint 35/43 e la documentazione di
\(U\) (che è un maggiorante interval, non la somma esatta dei
coefficienti: l'\(\ell^1\) esatto è `45,264`).

### 3.3 Coda senza \((1+\varepsilon)^{15}\)

**Luogo:** `scripts/certify_dominance_t.py:208-217`.

La coda usa \(16C_{\max}e^{-3y_0}\), ma il prodotto finito include
\((1+\varepsilon)^{15}\). A \(y_0=1000\),
\(\varepsilon=C_{\max}e^{-3000}\sim10^{-1281}\), quindi il fattore è
\(1+1.5\cdot10^{-1280}\): numericamente irrilevante, ma va incluso per
rigore (o va maggiorato con \(e^{15\varepsilon}\)).

---

## 4. Checker della dominanza (Critical, audit layer)

### C1 — copertura iniziale e \(Y_1\) non verificati

`scripts/check_dominance.py:116-134` controlla 109 intervalli,
contiguità, ultimo \(b=1000\), `product_upper<1`, `max_product<1`,
`tail_upper<1`, ma non:
- `intervals[0]["a"] == Y1`;
- `Y1 == pi*e^4`;
- `a < b` per ogni cella;
- che la lista sia esattamente `D.partition()`.

Accetta quindi una copertura che parte da 200 o 500, o 109 celle
degeneri `[1000,1000]`. Il certificato genuino parte da \(Y_1\), ma il
checker non lo impone.

**Correzione:** confrontare tutti gli estremi con `D.partition()`,
richiedere `a<b`, primo \(a\le Y_1\) (con margine di arrotondamento
diretto), ultimo \(b\ge1000\), e verificare \(Y_1\) con un enclosure
rigoroso di \(\pi e^4\), non con la stringa a 60 cifre.

### C2 — solo 3 intervalli su 109

`check_dominance.py:180-190` ricalcola solo `cells[0]`, la cella con
`product_upper` massimo memorizzato e `cells[-1]`. Un `product_upper`
intermedio alterato a `0` o `1e-70` passa; una cella intermedia può
avere un prodotto reale enorme. È stato costruito un certificato con
la cella 29 sostituita da `[200,1000]` e prodotto reale
`2.3684553349e+5461`, e il checker ha comunque stampato
`ESITO: DOMINANZA CERTIFICATA`.

**Correzione:** ricalcolare tutti i 109 prodotti (sono veloci),
richiedere `product.upper() < 1` e
`stored_product_upper >= product.upper()` con margine diretto; la
`worst` non deve essere scelta dai valori memorizzati. Aggiungere
`--full` o rendere il full il default.

### C3 — nessun controllo di positività

`validate_dominance` accetta `product_upper<1`, `max_product<1`,
`tail_upper<1` senza richiedere che siano positivi. Un \(N_{4,00}\)
negativo, prodotti negativi o una coda negativa passano. Il generatore
ha i controlli di positività, il checker no.

**Correzione:** richiedere `N4_00>0`, `C_max>0`, `K>0`, ogni
`product_upper>0`, `max_product>0`, `tail_upper>0`; il prodotto
ricalcolato deve essere positivo e `<1`.

### C4 — shift non verificato; identità campionata nel punto sbagliato

`check_dominance.py:77-97,146-162` legge lo shift solo per il
coefficiente \((0,0)\) di \(N_4\), verifica solo l'hash canonico e
`shift_sha256`, e calcola \(Y_0\) con \(X_0=3/10\) hardcoded. Non
verifica schema/versione/`x0`/provenienza/log/identità
\(N_k=d_kx^mP_k\).

Inoltre `verify_shift_all.py` (e `load_shift` del vettoriale)
campionano l'identità a \(c=0.5,1.0\), non a \(X_0\). Un coefficiente
\((0,0)\) moltiplicato per 10 passa: a quei punti il contributo è sotto
la tolleranza relativa \(10^{-18}\), mentre a \(X_0\) è dominante.
Questo è un **fix necessario anche per il certificato vettoriale**,
perché \(N_4(X_0,Y_0)\) è usato nella dominanza.

**Correzione:** verificare l'identità a \(u=z=0\), cioè a
\(x=X_0\), \(y=Y_0\), per tutti i \(k\); verificare schema, versione,
provenienza, \(x_0\) e supporto; chiamare `load_shift`/il verifier
dello shift nella catena della dominanza; non hardcodare \(X_0\).

### Altri problemi del checker

- I log sono controllati solo per tre sottostringhe: un log finto di
  tre righe passa; non si confrontano i 109 prodotti, \(Y_1\),
  `max_product`, `tail`.
- `max_product`, `product` e `tail` (midpoint) non sono verificati:
  possono essere arbitrari.
- `--tamper` è superficiale: non prova il primo estremo, le celle
  intermedie, i prodotti negativi, `max_product` incoerente, lo shift
  scalato.
- `product_upper`/`tail_upper` sono arrotondati al più vicino, non
  verso l'alto: 53/109 sono sotto il vero upper endpoint di circa
  \(10^{-30}\) relativo; non c'è rischio pratico (prodotti
  \(\sim10^{-67}\)), ma la semantica non è rigorosa.
- `Y1` nei JSON è una stringa a 60 cifre, \(3.7e-58\) sotto
  \(\pi e^4\). La direzione è sicura, ma il checker non lo verifica.
- I `commit` dei certificati sono commit di codice, non commit che
  contengono gli artefatti: `git show 9b8410a:...json` fallisce;
  `git show 40c5dcd:...json` restituisce la versione vecchia. Serve
  un `artifact_commit` o un manifest.

---

## 5. Documentazione e provenienza

- `docs/checkpoints/43_dominanza_fatta.md` e `REVIEW_03.md §9`
  affermano che il checker verifica copertura, prodotti e coda e che
  `--tamper` copre i casi: **non è vero** allo stato attuale.
- `docs/STATUS.md` contiene ancora sezioni che dicono che
  \([0.01,0.2]\) va rifatto, che la coda è aperta e che la dominanza
  usa i vecchi valori `8.9e-6`/`4.4e-748`; `docs/AUDIT_CHALLENGE_F4.md`
  rimanda a checkpoint 38 e alle vecchie costanti.
- `docs/ASYMPTOTIC.md` e `README.md` hanno frasi contraddittorie
  (“restano la coda…” / “manca la coda \(t\to+\infty\)”) e liste di
  script incomplete (`check_dominance.py` manca).
- Checkpoint 42: `M_1 <= 3.60231e-3` è sotto il vero upper
  `3.602314423...e-3`; usare `3.60232e-3` o il valore esatto.
- I certificati della dominanza non registrano `parameters` (dps,
  \(X_0\), partizione, versioni) né il path dello shift nel cover;
  i log non sono legati ai singoli prodotti.
- I log di checker/full non sono salvati; i nomi dei log sono
  riutilizzati, quindi la vecchia evidenza resta solo in `git show`.

---

## 6. Cosa regge

- Il certificato numerico genuino: 109 intervalli, prodotti
  `<1`, massimo `2.5239348418343115e-67`, coda
  `2.493698357658934e-779`.
- `M_vector`, `laguerre_majorant`, \(A\), `base`; campionamenti e
  ricalcoli indipendenti.
- Il certificato shiftato genuino; i certificati compatto e vettoriale
  rigenerati; `--full` su 190/800 celle.
- Le provenance di codice di costanti/dominanza: `code_sha256` matcha
  i file correnti e `git show <commit>:<path>`; i log contengono gli
  hash finali.
- Il commit `971680b` è la catena di rigenerazione coerente dei
  certificati dopo REVIEW_03; `a494e12` aggiunge la dominanza.

---

## 7. Divisione dei fix consigliata

Alla luce dei gap matematici, la divisione cambia rispetto a REVIEW_03:

| Area | Chi | Note |
|---|---|---|
| \(C_r\) con regola del prodotto; \(K\) \(S\)-pesato; fattore \((1+\varepsilon)^{15}\); revisione della derivazione | LLM originale | è la parte matematica sensibile, dove ha più contesto |
| Checker C1–C4, shift a \(X_0\), provenienza/`artifact_commit`, rounding diretto, tamper test, documentazione stale | chi ha condotto questa review | fix circoscritti e testabili |
| Commit intermedio, tag/archivio, decisione audit | utente | i generatori rifiutano codice dirty |

Se l'originale corregge \(C_r\)/\(K\), il certificato numerico può
restare quasi identico (i margini sono enormi) ma va rigenerato con i
nuovi valori; il checker va comunque corretto prima dell'audit. Non
farei fare tutto all'originale: il checker è già stato dimostrato
aggirabile e ha bisogno dei test di tampering.

---

## 8. Fix applicati (working tree, pre-commit)

Sono stati corretti i problemi di verifica che non richiedono la
derivazione \(C_r\)/\(K\):

- `scripts/check_dominance.py`:
  - `validate_dominance` confronta tutti gli intervalli con
    `D.partition()`, richiede \(a<b\), primo \(a\le Y_1\), ultimo
    \(b\ge1000\), e verifica entrambi i campi `Y1` con \(\pi e^4\);
  - ricalcola **tutti** i 109 prodotti e la coda, richiede
    `prod.upper()<1`, `product_upper>0`, coerenza con il ricalcolo,
    `max_product` e `tail_upper` coerenti;
  - richiede \(N_{4,00},C_{\max},K>0\);
  - usa `ctx.dps=200`, la stessa precisione dei generatori;
  - carica lo shift tramite `load_shift`, che verifica provenienza,
    identità a \(X_0\) e dominio;
  - `--tamper` include copertura iniziale, prodotto intermedio,
    prodotto negativo, `max_product`, coda, lacuna e hash.
- `scripts/certify_vector_cover.py` / `scripts/verify_shift_all.py`:
  aggiunto il controllo dell'identità \(N_k\) a \(t=X_0^2\)
  (\(u=z=0\)); un coefficiente \((0,0)\) scalato di 10 ora è rifiutato.
- Test eseguiti:
  - `check_dominance.py`: 109 intervalli, massimo
    `2.523934841834e-67`, coda `2.493698357659e-779`, pass;
  - `check_dominance.py --tamper`: pass;
  - `verify_shift_all.py`: pass sul certificato genuino;
  - shift con coefficiente \((0,0)\) ×10: rifiutato con
    `identità N_4 non verificata in X0`;
  - falsi certificati con primo \(a=500\), prodotto intermedio nullo o
    negativo, `max_product=0.5`, coda \(2\), lacuna: rifiutati.

Il certificato vettoriale ha ora un `code_sha256` che non corrisponde
più ai file correnti (`certify_vector_cover.py`/`verify_shift_all.py`
sono cambiati): va rigenerato dopo il commit. Il compatto e lo shift
non sono toccati; il certificato di dominanza resta valido come dati e
il nuovo checker lo accetta.

## 9. Cosa non è stato fatto

- Non sono stati corretti \(C_r\) (regola del prodotto) né
  \(K\) \(S\)-pesato: restano all'LLM originale.
- Non è stato incluso \((1+\varepsilon)^{15}\) nel generatore della
  coda; il checker lo include nel ricalcolo, ma il JSON va rigenerato.
- Non sono stati rigenerati i certificati di dominanza né il
  vettoriale.
- Non sono stati aggiornati STATUS/AUDIT_CHALLENGE/ASYMPTOTIC/README,
  il manifest degli artefatti o il tag `v0.1.1`.
- Nessun commit è stato creato.

La disuguaglianza numerica di dominanza regge; il proof come
certificato no, finché i gap \(C_r\)/\(K\) e la rigenerazione non sono
sistemati.
