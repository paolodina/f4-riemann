# Review 03 — audit dei commit `cf2930c..eee795e`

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
- `cf2930c` — certificato dei numeratori shiftati `N_1..N_4`;
- `f5f3de6` — certificato vettoriale `[0.2,1]`;
- `7595f9d` — provenienza e checker;
- `f6016a1` — applicazione di REVIEW_02 e rigenerazione;
- `eee795e` — checkpoint 41 aggiornato.

**Scope:** audit dei nuovi certificati `[0.2,1]` e shiftato, della loro
integrazione, della provenienza e dei checker. Non è un nuovo audit
completo di `[0,0.01]` né della dominanza `[1,\infty)`.

---

## 1. Verdetto sintetico

Il nuovo lavoro è un passo avanti sostanziale. Il **nucleo matematico** del
certificato vettoriale `[0.2,1]` appare corretto: la ricorrenza per i
numeratori shiftati, la positività di \(N_k\), i bound polari/Taylor per
\(M_k\), la propagazione vettoriale di \(\delta_k\) e l'implicazione
\(E_4<1\Rightarrow f_4(s)>0\) reggono. Una rigenerazione completa delle 800
celle ha riprodotto esattamente i valori del certificato; il certificato
shiftato è stato rigenerato con lo stesso hash.

Il compatto `[0.01,0.2]` è stato riparato e rigenerato con provenienza; il
minimo lower `5.0427829e-46` e i numeri \(M=1.1473109\), resto
`1.790446e-97` sono corretti.

**Il lavoro però non è ancora audit-ready.** Restano:

1. un **errore matematico reale** nella coda di Cauchy di \(H_j\) (j=1),
   anche se numericamente irrilevante per l'\(E_4\) attuale;
2. **checker aggirabili** con JSON manipolati e re-hashati;
3. un **certificato shiftato fuori dalla catena di provenienza**, con un
   verifier che non prova l'identità dei polinomi e un loader che accetta
   dati semanticamente sbagliati;
4. la rappresentazione di \(E_4\) nel JSON vettoriale non è un upper
   endpoint rigoroso;
5. la tabella \(M_0..M_3\) del checkpoint 41 è sbagliata;
6. la dominanza `[1,\infty)` resta quella vecchia, con i problemi di
   REVIEW_01.

---

## 2. Cosa è stato verificato

### 2.1 Certificato vettoriale `[0.2,1]`

- 800 celle, copertura `[0.2000,1.0000]`; massimo \(E_4=1.989201e-13\)
  nella cella `[0.2000,0.2010]`; ultima cella `1.362e-207`.
- Rigenerazione completa delle 800 celle con il codice committato:
  tutti i campi `a`, `b`, `e4`, `e4_rad`, `M` coincidono con il JSON.
- Ricontrollo diretto di celle intermedie (`t=0.5,0.7,0.9`): gli \(E_4\)
  memorizzati vengono riprodotti.
- `polar_min` sotto il minimo campionato di \(\operatorname{Re} N_k\) sul
  cerchio; `model_bounds` sopra il massimo campionato di \(|N_k|\);
  `M_bounds` sopra il sup campionato di \(|f_k^2/f_{k+1}|\).
- Numeri shiftati \(N_k\): confronto serie `G[k]` vs polinomio shiftato
  ai punti `t=0.2,0.5,0.9995,1`; accordo alla precisione dei coefficienti.
- `e_0`: la formula di Leibniz e la coda \(T_r\) sono corrette;
  \(e_0(8)\) sulla prima cella è `4.2463546e-7` (non `4.47e-7`).
- Propagazione: la ricorrenza di \(\delta_k\) è verificata numericamente;
  \(\delta_4\) reale è `7.93e-16` sulla prima cella, contro
  \(E_4=1.989e-13\); sull'ultima `3.93e-211` contro `1.362e-207`.
- Implicazione: \(f_4(s)=f_4(s_1)(1+\delta_4)\), \(f_4(s_1)>0\) via
  \(N_4>0\), \(|\delta_4|<E_4<1\).

### 2.2 Certificato shiftato

- La ricorrenza `build_polynomials` è corretta: \(P_0=\pi(2y-3)\),
  \(D_x=\partial_x+4y\partial_y\),
  \(Q=(A-4By)P+D_xP\),
  \(P_{\rm new}=(Q^2-P((A-4By)Q+D_xQ-Q/x))/(4x^2)\), con \(A,B\)
  raddoppiati; verifica simbolica esatta contro \(L_t\).
- I denominatori ridotti sono \(4x^3, 32x^{10}, 4096x^{24}, 2^{25}x^{52}\),
  come `DEN` e come i campi `denominator` del JSON.
- L'espansione di \(N_k(X_0+u,Y_0+z)\) è esatta; supporti completi di
  cardinalità `8,40,176,736`; tutti i 960 coefficienti sono positivi a
  \(Y_0\) (minimi `31.58, 239.39, 5.5016e4, 2.9057e9`).
- Dominio: \(X_0=0.3<\sqrt{0.2}=0.4472\); \(Y_0=10.43045<\min y\) su
  \([0.2,1]\), che è \(18.79488\). Quindi \(N_k>0\) e \(f_k(s_1)>0\) sulle
  celle reali.
- Rigenerazione: `export_shift_all.py` riproduce il file con lo stesso
  hash canonico `9e9391…`.

### 2.3 Compatto `[0.01,0.2]`

- `check_f4_compact.py`: 190 celle, copertura `[0.0100,0.2000]`, minimo
  lower `5.042783e-46`.
- I numeri corretti a \(r=0.002\): \(M=1.1473109\), resto
  `1.790446e-97`, lower `5.0427829038e-46`.
- Provenienza: `commit`, `code_sha256`, `dirty_code`, log dello stesso
  run; i checker verificano il codice corrente e il codice al commit
  dichiarato.

---

## 3. Rilievi

### 3.1 Errore reale nella coda di \(H_j\) (Major, matematica)

**Luogo:** `scripts/certify_vector_cover.py:251-267`; formula anche in
`docs/checkpoints/41_vector_02_1.md:81-87`.

La coda usata è
\[
\text{tail} \le \frac{M}{\rho^j}\frac{(J+1)^j}{j!}
\frac{q^{J+1-j}}{1-q},\qquad q=h/\rho.
\]
Per \(j=1\) questa disuguaglianza è **falsa**. Il rapporto tra termini
successivi è
\[
q\frac{m+1}{m+1-j}>q,
\]
quindi il fattore geometrico \(1/(1-q)\) non è un maggiorante.

Controesempio esatto con i parametri del codice \(J=80\), \(q=1/4\),
\(j=1\):
\[
\sum_{m=81}^{\infty} m q^{m-1}
= q^{80}\left(108+\frac49\right)
=7.420070\cdot10^{-47},
\]
mentre il codice usa
\[
81\frac{q^{80}}{1-q}=108\,q^{80}=7.389660\cdot10^{-47},
\]
cioè sottostima la coda del **0.41%**. Per \(j=0\) la formula è esatta;
per \(j\ge2\) sovrastima; solo \(j=1\) fallisce.

**Impatto:** l'\(E_4\) attuale non cambia a nessuna cifra mostrata, perché
le code reali di \(H_k\) sono \(\le1.36\cdot10^{-156}\) volte la coda del
codice e \(H\) entra solo nella coda \(J=80\). Il certificato numerico
\(E_4<1\) resta vero, ma **il bound scritto non è rigoroso** finché la coda
non viene corretta.

**Correzione:** usare il rapporto massimo
\[
r_{\max}=q\frac{J+2}{J+2-j}
\]
e
\[
\text{tail}\le \binom{J+1}{j}
\frac{q^{J+1-j}}{1-r_{\max}},
\]
oppure un bound equivalente con \((J+1)^j/j!\) al numeratore; aggiornare
commento, checkpoint 41 e rigenerare il certificato. La conclusione
\(E_4<1\) resterà vera.

### 3.2 Checker aggirabili (Critical, audit layer)

I checker accettano JSON manipolati e re-hashati; le dimostrazioni sotto
sono state riprodotte su copie temporanee, senza toccare il repo.

#### C1 — `check_f4_vector` accetta \(E_4\ge1\) con `e4_rad` negativo

`scripts/check_f4_vector.py:86-91`: il controllo è solo
`e4 + rad < 1`; non richiede `e4 >= 0`, `rad >= 0`, e non controlla
`worst >= 1`. Con `e4=2`, `e4_rad=-10` in una cella intermedia il checker
stampa `massimo E4: 2.000e+00` e comunque
`ESITO: E4 < 1 CERTIFICATO`.

**Fix:** richiedere `e4 >= 0`, `rad >= 0`, usare un upper endpoint
(`e4.abs_upper()+rad` o un campo `e4_upper`), e rendere `worst < 1` un
controllo, non solo una stampa.

#### C2 — `check_f4_compact` accetta lower/rad negativi

`scripts/check_f4_compact.py:84,105,107`: `low - rad > 0` non richiede
`rad >= 0`. Con `lower=-1`, `rad=-2` si ha `1>0`, il checker passa e
stampa `minimo lower: -1.000000e+00`.

**Fix:** richiedere `rad >= 0` e `lower > 0` (o `low-rad>0` con
`rad>=0`); stampare il minimo di `lower-rad` in Arb, non `float(lower)`.

#### C3 — regione e numero di celle non fissati

`check_f4_compact.py:66-71,107` e `check_f4_vector.py:73-78,116`
confrontano la regione solo con la prima `a` e l'ultima `b`, non con
`[0.01,0.2]`/`[0.2,1]`, e non controllano il numero di celle; l'ESITO è
hardcoded.

**Repro:** togliere le celle con `b>0.19` (compatto) o `b>0.9`
(vettoriale), aggiornare `region` e hash; il checker stampa la copertura
troncata ma l'ESITO completo.

**Fix:** fissare regione, numero di celle e `h` attesi; derivare l'ESITO
dal payload.

#### C4 — campionamento troppo stretto e tolleranza troppo larga

`check_f4_compact.py:90-100` ricontrolla solo `cells[0]` e la cella
`worst` memorizzata; una cella intermedia con `lower='1e300'`, `rad='0'`
passa. `check_f4_vector.py:100-109` ricontrolla solo prima e ultima cella,
non la `worst` calcolata; la tolleranza
`(e4-stored).abs_upper() <= max(e4.abs_upper(),1)*1e-20` è assoluta
`1e-20` per ogni cella con \(E_4<1\). La cella finale può essere messa a
`e4='0'`, `e4_rad='0'` e il checker passa (il vero \(E_4\) è
`1.36e-207`).

**Fix:** ricalcolare tutte le celle (o offrire `--full`), campionare
celle intermedie deterministiche e la `worst`; usare una tolleranza
relativa all'intervallo memorizzato, non `max(...,1)*1e-20`.

#### C5 — i log non sono legati al certificato

`check_f4_compact.py:60-64` e `check_f4_vector.py:61-67` controllano solo
la presenza di `code_sha256=`, `commit=` e (vettoriale) `sha256=shift`;
non controllano l'hash finale del certificato né i parametri
`a/b/h/r/k/n_theta`. Un log vecchio con lo stesso commit/codice passerebbe.

**Fix:** richiedere nel log l'hash canonico finale e i parametri del
payload.

#### C6 — `code_sha256_at_commit` va in traceback

`scripts/provenance.py:24-32` usa `subprocess.check_output(["git",
"show", f"{commit}:{path}"])` senza gestire `CalledProcessError`. Con un
commit o un path mancante il checker muore con un traceback invece di un
errore di provenienza.

**Fix:** catturare `CalledProcessError`, validare il commit e stampare
quale path/commit manca.

### 3.3 Certificato shiftato fuori dalla catena di provenienza (Major)

**Luogo:** `scripts/export_shift_all.py:88-105`,
`scripts/certify_vector_cover.py:38-43`,
`scripts/verify_shift_all.py:48-71`,
`scripts/certify_vector_cover.py:64-84`.

- `f_shift_all_030.json` non contiene `commit`, `dirty_code`,
  `code_sha256`, `source` né un log; `export_shift_all.py` non usa
  `provenance.py` e non rifiuta il codice dirty.
- `CODE_FILES` del vettoriale non include `export_shift_all.py` né
  `verify_shift_all.py`; il certificato vettoriale lega solo
  `shift_sha256` (hash del payload), che un attaccante può ricalcolare.
- `verify_shift_all.py` controlla solo che i coefficienti elencati siano
  positivi a \(Y_0\). Non controlla chiavi `1..4`, supporto completo,
  coefficiente \((0,0)\), denominatore o identità
  \(N_k=d_k x^{m_k}P_k\). Togliendo il polinomio `4`, o il coefficiente
  \((0,0)\), o cambiando denominatore/`x0`, il verifier esce comunque 0.
- `load_shift` accetta un JSON con schema/hash corretti ma
  semanticamente sbagliato: per esempio tutti i numeratori moltiplicati
  per 10; i bound \(M\) diventano circa 10 volte troppo piccoli e un
  certificato vettoriale rigenerato può ancora stampare \(E_4<1\), perché
  \(M\) entra solo nella coda \(H\) (numericamente trascurabile). Il file
  committato è corretto; il problema è che nulla nel check chain lo
  impone.

**Fix:** estendere lo schema shift con `commit`, `dirty_code`,
`code_sha256`, log; includere exporter/verifier in `CODE_FILES`; nel
verifier controllare chiavi, supporto, \((0,0)\), denominatore e identità
contro la ricorrenza o contro la serie \(G_k\) in Arb; in `load_shift`
controllare versione, denominatore, \(x_0\) e campioni dell'identità
\(N_k\).

### 3.4 \(E_4\) e \(M\) non sono upper endpoint rigorosi nel JSON (Major)

**Luogo:** `scripts/certify_vector_cover.py:366-367`;
`scripts/check_f4_vector.py:86-91`.

Il generatore salva
```python
"e4": e4.mid().str(40, radius=False),
"e4_rad": e4.rad().str(5, radius=False),
```
e i campi `M` come `m.mid().str(20)`. L'arrotondamento a 40 cifre del
midpoint vale circa \(5\cdot10^{-53}\) per \(E_4\sim2\cdot10^{-13}\),
mentre il raggio memorizzato è circa \(9.4\cdot10^{-221}\): quindi
`e4 + e4_rad` può stare sotto il vero upper endpoint di circa
\(10^{-52}\). Il generatore controlla `e4 < 1` in Arb, ma il JSON e il
checker non conservano quella garanzia. I campi `M` sono midpoint senza
`M_rad`.

**Fix:** salvare un upper endpoint con margine di conversione (come fa il
compatto con `lower`/`rad`) o l'intervallo completo; aggiungere
`M_rad`/`M_upper`; far leggere al checker l'upper endpoint.

### 3.5 Tabella \(M_0..M_3\) del checkpoint 41 sbagliata (Major, documentazione)

**Luogo:** `docs/checkpoints/41_vector_02_1.md:77-79`.

Il checkpoint dichiara a \(c=0.2\):
`M0..M3 <= [5.62, 3.19, 2.03, 1.63]e-3`.
I valori veri del certificato:
- prima cella `[0.2,0.201]` (centro `0.2005`):
  `[5.6197367456, 3.6023144202, 3.0229685193, 4.2771053965]e-3`;
- `M_bounds` a \(c=0.2\):
  `[5.6238269, 3.6070200, 3.0304187, 4.2977476]e-3`.

`M_3` è sottostimato di un fattore circa 2.6, `M_2` di 1.5, `M_1` di
1.13. Il valore `5.62e-3` coincide solo con il midpoint della prima
cella; a \(c=0.2\) il bound rigoroso è `5.6238e-3`. I valori
`3.19/2.03/1.63` corrispondono a una variante più stretta (fattori
`xmax^4`) diversa dal codice. **Nessun impatto sulla validità**:
il codice usa i suoi \(M\) più grandi e \(M\) entra solo nella coda
\(H\); ma la tabella documenta un calcolo diverso da quello del
certificato.

**Fix:** usare i valori della prima cella o i bound a \(c=0.2\), con il
centro esplicitato.

### 3.6 Altri problemi di provenienza e documentazione

#### M5 — default e STATUS non allineati

`docs/review/REVIEW_02_RESPONSE.md:37-38` dice che
`certify_f4_local.py` usa `--r=0.002`; il file a `7595f9d` e a HEAD ha
ancora `--r=0.001` (`scripts/certify_f4_local.py:182`). Il certificato
compatto usa `r=0.002` esplicitamente; il default no. Inoltre
`docs/STATUS.md:109` cita ancora `r=1e-3, K=20` e `docs/STATUS.md:512`
il vecchio minimo `5.042761e-46`, mentre altrove c'è
`5.0427829e-46`.

#### m1 — log di default del compatto

`scripts/certify_f4_compact.py:90` ha default
`results/logs/2026-12-04_certify_f4_compact_001_02.log`, ma il
certificato usa come `source` `..._fix.log`. Un rerun con i default
produce un `source` e un hash diversi; serve documentare il comando o
allineare il default.

#### m2 — `minimo lower` del compatto

`scripts/check_f4_compact.py:105` stampa
`min(float(c['lower']))`, non il minimo di `lower - rad`; per i dati
attuali la differenza è trascurabile, ma la statistica non è il bound
garantito.

#### m3 — hash canonico vs SHA-256 del file

I valori `sha256` nei JSON e nei documenti sono hash canonici del payload,
non `sha256sum` del file:
- compatto file `626a0695…`, payload `78a6353c…`;
- vettoriale file `8d799bed…`, payload `7f210138…`;
- shift file `53220175…`, payload `9e939119…`.

Inoltre `docs/checkpoints/41_vector_02_1.md:32` abbrevia il compatto come
`78a6353c…3ff3f58`; il suffisso vero è `…8ff3f58`. Da chiarire nel testo.

#### m4 — `cos_lower` latente

`scripts/certify_vector_cover.py:108-117` considera solo i punti critici
`0, ±π, ±2π`. Se un intervallo di angolo di ampiezza \(<\pi\) contiene
`±3π, ±5π, …`, il minimo vero `-1` non viene visto e il bound può essere
troppo alto. Nei parametri attuali tutti gli angoli hanno modulo
\(<0.9559<\pi/2\), quindi il certificato committato non è affetto; è un
bug latente da correggere o proteggere con un'asserzione.

#### m5 — `CODE_FILES` incompleti

`scripts/certify_f4_compact.py:38-45` omette `scripts/certify_tail_e0.py`
(importato via `certify_local.py`). `scripts/certify_vector_cover.py:38-43`
omette `scripts/certify_local.py`, `scripts/perturbation_bound.py` e
`scripts/certify_tail_e0.py` (importati via `certify_f4_local.py`), oltre
a `export_shift_all.py`/`verify_shift_all.py`. I checker non sono inclusi.
Se l'obiettivo è «sorgenti esatti», va inclusa la chiusura degli import
o documentata l'esclusione.

#### m6 — `e0(8)` nel checkpoint

`docs/checkpoints/41_vector_02_1.md:91` dice \(e_0(8)\approx4.47\cdot10^{-7}\);
il calcolo corrente sulla prima cella dà `4.2463546e-7` (il massimo vero
di \(|\delta_0^{(8)}|/8!\) a \(t=0.2\) è circa `1.81e-9`). Il bound è
conservativo, ma il numero citato non è quello del certificato.

#### m7 — dizione del dominio

`docs/checkpoints/41_vector_02_1.md:59` dice «Per \(x\ge0.3\), \(N_k(x,y)\ge...\)»;
serve anche \(y\ge Y_0\). Sulla curva \(y=\pi e^{4x}\), \(x\ge X_0\)
implica \(y\ge Y_0\), quindi non c'è impatto, ma la frase è imprecisa.

#### m8 — nomenclatura \(M_k\)

Il checkpoint chiama \(M_k=\sup|1/M_k|\); la ricorrenza moltiplica per
\(1/M_k\) e il codice chiama `M` la quantità \(f_k^2/f_{k+1}\). Va
chiarito per evitare confusione.

---

## 4. Cosa resta fuori

- **Dominanza `[1,\infty)`**: il certificato esistente usa solo il
  termine \(j=r\) di \(D_t^r\) e una finestra `yi` non coprente; i valori
  `8.901235e-6` e `4.427e-748` non sono certificati come scritti. Va
  rigenerato con l'operatore completo e `yi` centrato (REVIEW_01). Il
  README/STATUS lo dicono; la dimostrazione globale resta incompleta.
- **`[0,0.01]`**: già riprodotto ma con derivazioni da auditare; non è
  oggetto di questa review.
- **Audit indipendente**: questa review non sostituisce l'audit
  challenger; i problemi di checker sopra vanno risolti prima.

---

## 5. Ordine di correzione consigliato

1. **Coda \(H_j\)**: correggere `hsup` con \(r_{\max}\), aggiornare il
   checkpoint 41, rigenerare il certificato vettoriale e verificare che
   \(E_4\) resti `<1`.
2. **Checker**: richiedere segni non negativi, upper endpoint rigorosi,
   regione/numero celle/parametri fissati; ricalcolare tutte le celle o
   almeno campioni deterministici e la `worst`; legare il log all'hash
   finale; gestire gli errori di `code_sha256_at_commit`.
3. **Shift**: aggiungere provenienza e log a `f_shift_all_030.json`;
   includere exporter/verifier in `CODE_FILES`; far controllare al
   verifier chiavi, supporto, \((0,0)\), denominatore e identità \(N_k\);
   far controllare a `load_shift` versione/denominatore/\(x_0\)/campioni.
4. **\(E_4\) vettoriale**: salvare upper endpoint e `M_rad`; rigenerare.
5. **Documentazione**: correggere tabella \(M\), \(e_0(8)\), default
   `--r`, STATUS, hash canonico/file, dizione del dominio.
6. **Poi** la dominanza `[1,\infty)`, il tag `v0.1.1` e l'audit.

---

## 6. Divisione dei fix consigliata

La correzione del layer di verifica è la parte più delicata emersa da
questa review: è circoscritta, ma richiede i test di tampering C1–C6 e la
rigenerazione dei certificati con provenienza. La raccomandazione è di
non affidarla tutta allo stesso autore che ha prodotto il proof senza un
passaggio di verifica indipendente.

| Area | Chi | Note |
|---|---|---|
| `hsup` (coda \(H_j\)), checker C1–C6, provenienza/verifier/loader dello shift, `e4`/`M` upper endpoint, documentazione | chi ha condotto questa review | fix circoscritti, con test di tampering e rigenerazione |
| Dominanza `[1,\infty)` con \(D_t^r\) completo e `yi` centrato; narrativa matematica; revisione del fix di `hsup` | LLM originale | è la parte in cui ha più contesto e paternità |
| Commit intermedio del codice corretto, decisione su tag/audit | utente | i generatori rifiutano codice dirty: serve un commit pulito prima di rigenerare |

In pratica:

1. il layer di verifica viene corretto e testato;
2. si committa il codice corretto (commit intermedio);
3. si rigenerano shift, compatto e vettoriale con provenienza;
4. l'LLM originale riprende `[1,\infty)` e la parte matematica;
5. si aggiorna la documentazione, si tagga `v0.1.1` e si lancia l'audit.

Se si preferisce un unico autore per tutto, la scelta naturale è l'LLM
originale, ma in quel caso vanno consegnati `REVIEW_03.md` e i repro: il
rischio è che il layer di verifica venga “rattoppato” senza i test di
tampering che hanno fatto emergere C1–C6.

## 7. Stato dei fix applicati (working tree, pre-commit)

Su indicazione dell'utente è stato corretto il layer di verifica, senza
committare e senza rigenerare i certificati:

- `scripts/certify_vector_cover.py`: coda \(H_j\) corretta con
  \(r_{\max}=q(J+2)/(J+2-j)\) e \(\binom{J+1}{j}\);
  `cos_lower` usa l'enclosure di Arb su tutto l'intervallo;
  `CODE_FILES` include i moduli importati e l'export/verifier dello
  shift; `e4` è salvato come `e4_upper` a 60 cifre + margine, `M` come
  `M_upper`/`M_rad`; `load_shift` verifica versione, provenienza,
  chiavi, denominatore, supporto, \((0,0)\), dominio e identità \(N_k\)
  su un campione.
- `scripts/export_shift_all.py`: schema v1.1 con `commit`,
  `dirty_code`, `code_sha256`, `source`/log; rifiuta codice dirty.
- `scripts/verify_shift_all.py`: verifica provenienza, chiavi,
  denominatore, supporto, \((0,0)\), positività e identità \(N_k\).
- `scripts/check_f4_vector.py`: `e4_upper + e4_rad < 1`, segni,
  regione/numero celle/parametri fissati, log legato all'hash finale,
  campione prima/centrale/peggiore/ultima e opzione `--full`.
- `scripts/check_f4_compact.py`: `rad >= 0`, lower in Arb, regione/
  celle/parametri fissati, log legato all'hash finale, campione
  prima/centrale/peggiore/ultima e opzione `--full`.
- `scripts/provenance.py`: `code_sha256_at_commit` gestisce commit/path
  mancanti con un errore di provenienza.
- `scripts/certify_f4_compact.py` e `scripts/certify_f4_local.py`:
  `CODE_FILES` completato, default `--log` allineato, `--r=0.002`,
  controllo \(T_r>0\).
- Documentazione: checkpoint 40/41 e STATUS aggiornati per \(M\),
  \(e_0(8)\), coda \(H_j\), default e hash canonico/file.

**Non è stato committato nulla e i certificati non sono stati
rigenerati.** I JSON attuali hanno ancora lo schema vecchio
(`e4`/`M` midpoint, shift senza provenienza) e i checker falliranno
finché non si esegue il commit intermedio e la rigenerazione:

1. commit del codice corretto;
2. `export_shift_all.py` con nuovo schema/log;
3. `certify_f4_compact.py` e `certify_vector_cover.py` (800 celle)
   con `code_sha256` nuovo;
4. `check_f4_compact.py --full`, `check_f4_vector.py --full`,
   `verify_shift_all.py`;
5. aggiornare hash, checkpoint 41 e STATUS con i nuovi valori.

Verifiche già eseguite sul working tree:

- `python -m py_compile` su tutti gli script modificati;
- import dei moduli modificati;
- confronto della nuova coda \(H_j\) con la somma esatta per
  \(j=0,1,2,3,6\): il nuovo bound è sopra la coda vera;
- `cell_certificate` sulle celle `[0.2000,0.2010]`, `[0.5000,0.5010]`,
  `[0.9990,1.0000]` con il nuovo codice: \(E_4\) resta
  `1.9892010244710439925e-13`, `2.1906800303832593504e-56`,
  `1.3620876567316057505e-207`, tutti `<1`;
- test sintetici di `load_shift` e `verify_shift_all`: il file corretto
  è accettato; scala 2 dei numeratori, rimozione di \(N_4\), denominatore
  errato, rimozione del coefficiente \((0,0)\) e `x0=1/2` sono rifiutati;
- `check_f4_compact` eseguito sul vecchio JSON con provenienza
  sintetica e hash monkeypatched: copertura e ricalcolo delle celle
  campione passano;
- `check_f4_vector` eseguito su un JSON sintetico schema 1.2 con
  `e4_upper`/`M_upper` e prime/centrali/ultime celle rigenerate: passa.
  Resta da eseguirlo sul certificato reale dopo la rigenerazione.

La review originale non modifica i certificati; le prove di tampering
sono state fatte su copie temporanee. I fix qui sopra sono nel working
tree e attendono il commit intermedio.

---

## 8. Stato dopo la rigenerazione (2026-12-04)

Il patch è stato verificato e committato in `40c5dcd`. I certificati
sono stati rigenerati nell'ordine indicato, al medesimo commit e con
provenienza completa:

| certificato | sha256 canonico | sha256 del file |
|---|---|---|
| `f_shift_all_030.json` | `10419755…2702e40b` | `1bca1e1c…3c6c7ca1` |
| `f4_compact_001_02.json` | `bc8280f6…e8200aa` | `5b9b6f66…e13cef64` |
| `f4_vector_02_1.json` | `73eb5d7d…b27b0c0` | `802275f9…8c515da` |

Verifiche eseguite:

- `verify_shift_all.py`: provenienza, struttura, supporto, \((0,0)\),
  positività e identità \(N_k\) verificate.
- `check_f4_compact.py --full`: 190 celle, tutte ricalcolate; minimo
  lower garantito \(5.0427829\cdot10^{-46}\).
- `check_f4_vector.py --full`: 800 celle, tutte ricalcolate; massimo
  \(E_4=1.989201\cdot10^{-13}\).

I rilievi §3.1–§3.4 e C1–C6 sono chiusi. Resta la dominanza
\([1,\infty)\), con l'operatore completo \(D_t^r\) e `yi` centrato.

---

## 9. Dominanza [1,inf) rigenerata (2026-12-04)

La coda è stata riscritta come richiesto (operatore completo \(D_t^r\),
`yi` centrato, costanti derivate esplicitamente, lower \(N_4\) shiftato):

| certificato | sha256 canonico | esito |
|---|---|---|
| `dominance_constants.json` | `df55688c…` | \(C_{\max}=6.2481\cdot10^{20}\), \(K=2.00137\cdot10^{64}\) |
| `dominance_cover.json` | `f28d95d8…` | 109 intervalli, max prodotto \(2.5239\cdot10^{-67}\); coda \(2.4937\cdot10^{-779}\) |

`check_dominance.py` ricostruisce le costanti dal codice e dallo shift,
verifica copertura, prodotti, coda e provenienza; `--tamper` rifiuta
prodotti/coda alterati, lacune e hash errati. I cinque controlli
richiesti (operatore, finestre, costanti, coda infinita, giunzione)
sono coperti.

Pronto per l'audit indipendente mirato alla coda, come raccomandato
prima del tag `v0.1.1`.
