# Review 05 — verifica dei fix post-REVIEW_04 (`4b9aafc..90e119e`)

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

**Data:** 2026-12-04
**Branch:** `main`, HEAD `90e119e` (worktree pulito)
**Commit esaminati:** `4b9aafc`, `881823b`, `fc61fc2`, `a0c32ff`,
`c04f001`, `0045078`, `7f5f6e7`, `fce5b6e`, `97ddbaf`, `90e119e`.

**Scope:** verifica dei fix \(C_r\), \(K_S\), coda, checker, certificati,
manifest e documentazione dopo REVIEW_04.

---

## 1. Verdetto sintetico

Il **valore numerico** della dominanza regge: tutti i 109 prodotti sono
`<1`, la coda è `4.956577596853e-775`, il vettoriale è
`E4=1.989201e-13`, e i checker full passano. Non ho trovato un
controesempio numerico alla disuguaglianza finale.

Il **certificato come scritto non è però audit-ready**: il fix \(C_r\)
è incompleto. La forma puntuale usata nella regola del prodotto è
falsa; manca il fattore \((y/Y_1)^k\). Il problema è riparabile con un
patch locale, e i numeri finali restano validi, ma il proof attuale
non dimostra ciò che dichiara.

Restano inoltre:

- `product_rule_tail` non è un bound sul prefattore vero (per
  \(r=8\) è circa 93 volte troppo piccolo a \(y=1000\));
- la coda non è quindi completamente stabilita come scritta;
- il checker accetta micro-lacune e non impone il margine direzionale
  dichiarato, né ricontrolla la monotonia della coda;
- le costanti sono midpoint a 60 cifre, non estremi outward;
- la catena \(C_r\) usa un fattore geometrico per \(n>30\) verificato
  solo fino a \(n=30\);
- documentazione e audit target sono ancora da aggiornare.

---

## 2. Criticità: \(C_r\) e la regola del prodotto

**Luogo:** `scripts/certify_dominance_constants.py:4-6,110-131,248-276`;
`scripts/certify_tail_e0.py:97-107,175-192`;
`docs/checkpoints/44_review_04_risolta.md:22-29,51-54`.

`term_bound` calcola \(e^{-\lambda Y_1}\) volte un bound razionale
basato su \(Y_1\); `C_values` moltiplica per \(e^{3Y_1}\). Quindi
\[
C_r \ge e^{3Y_1}\sup_{y\ge Y_1}\frac{|\delta_0^{(r)}(y)|}{r!}.
\]
Il bound puntuale corretto è
\[
\frac{|\delta_0^{(r)}(y)|}{r!}
\le C_r\,e^{-3y}\left(\frac{y}{Y_1}\right)^r,
\]
non \(C_r e^{-3y}\). Il codice usa la seconda forma nella regola del
prodotto, quindi la disuguaglianza \(\varepsilon_r\le C_r e^{-3y}\) non
è dimostrata.

**Controesempi diretti** (SymPy su \(\delta_0=\rho/s_1\)):

| \(y\) | \(r\) | \(e^{3y}|\delta_0^{(r)}|/r!\) | \(C_r\) |
|---:|---:|---:|---:|
| 1000 | 1 | \(6.67\cdot10^4\) | \(1.6945\cdot10^4\) |
| 1000 | 4 | \(2.004\cdot10^{14}\) | \(8.2408\cdot10^{11}\) |
| 1000 | 8 | \(3.5663\cdot10^{25}\) | \(6.2481\cdot10^{20}\) |

A \(y=180\), \(r=8\), il rapporto è già \(1.033\): il fallimento
comincia appena sopra \(Y_1\).

**Correzione:** usare
\[
|\delta_0^{(k)}(y)|/k!\le C_k\,e^{-3y}(y/Y_1)^k
\]
e inserire \((y/Y_1)^k\) in `product_rule_finite`/`product_rule_tail`.
Con il fattore:

- \(PR_{\rm finite}\le(1000/Y_1)^8\cdot1.5495\cdot10^6
  =2.1\cdot10^{12}<C_{\max}\);
- \(PR_{\rm tail}(1000)\approx1.75\cdot10^7<C_{\max}\).

Quindi \(\varepsilon\le C_{\max}e^{-3a}\) diventa vera, e i numeri
finali del cover (massimo \(2.5239\cdot10^{-67}\)) e della coda
restano validi; non serve cambiare \(C_{\max}\), \(K\) o i prodotti,
ma vanno corretti i campi \(PR\), il checkpoint 44 e la derivazione.
La regola del prodotto algebrica è esatta; è solo il bound puntuale
\(C_r\) a essere sbagliato.

---

## 3. `product_rule_tail` e coda

**Luogo:** `scripts/certify_dominance_constants.py:279-318`;
`docs/checkpoints/44_review_04_risolta.md:49-53`.

`PR_tail` è un bound corretto su
\[
S_r(y)=\sum_k\binom rk k!\,C_k
\left|\frac{Q_{r-k}(y)}{Q_r(y)}\right|,
\]
ma \(S_r\) non è il prefattore vero, perché \(C_k\) non contiene
\((y/Y_1)^k\). A \(y=1000\):

| \(r\) | vero \(e^{3y}|\rho^{(r)}/s_1^{(r)}|\) | \(PR_{\rm tail}\) |
|---:|---:|---:|
| 0 | 16.018 | 16.141 |
| 1 | 64.181 | 28.917 |
| 4 | 4143.96 | 233.470 |
| 8 | 1,082,899.5 | 11,592.48 |

Quindi la frase “\(PR_{\max}=1.1592\cdot10^4\) sulla coda” non è un
bound sul prefattore per \(r\ge1\). Il macchinario \(Q\)-ratio
(\(A_j,B_j,U_m,L_r,x_0\)) è corretto; manca il fattore \((y/Y_1)^k\).

La coda \(K2^{25}/N_{4,00}y^{144}(\log y)^{52}16\varepsilon_0
(1+\varepsilon_0)^{15}\) è algebricamente corretta e numericamente
\(4.9566\cdot10^{-775}\), ma \(\varepsilon_0=C_{\max}e^{-3000}\) non è
ancora dimostrato come prefattore; con il fattore corretto il bound
\(1.75\cdot10^7e^{-3000}\) è sotto \(C_{\max}e^{-3000}\).

---

## 4. Checker della dominanza

I checker full passano sui certificati spediti; i problemi sotto sono
di ciò che il checker **impone**, non dei dati attuali.

### M1 — micro-lacune interne accettate

`check_dominance.py:160-174` usa `close(prev_b,a,"1e-50")` per la
contiguità. Una cella con \(a_i=b_{i-1}+1.15\cdot10^{-48}\) viene
accettata; il checker ricalcola sui decimali memorizzati, non su
`D.partition()`. Il certificato spedito non ha lacune, ma il checker
non lo garantisce.

**Fix:** richiedere `prev_b >= a` e ricalcolare i prodotti sugli
estremi di `D.partition()` (o sull'hull stored/partition).

### M2 — margine direzionale non imposto

`check_dominance.py:185-206,262-266`:

- `product_upper` abbassato di \(4\cdot10^{-21}\) passa (tolleranza
  \(10^{-20}\), mentre il generatore usa \(10^{-25}\));
- `product_upper="1.5"` passa: non c'è un controllo `product_upper<1`;
- la coda usa `arb(const["K"])` memorizzata, non la \(K\) ricalcolata;
- `max_product`/`tail_upper` usano `close` simmetrico;
- le costanti `C/PR/A_max/U_S/K/N4` sono midpoint a 60 cifre, non
  estremi outward; \(N_{4,00}\) è sopra il suo lower bound
  certificato.

I dati spediti hanno margini \(1+10^{-25}\) e sono safe, ma il
checker non lo dimostra.

**Fix:** usare \(K,C_{\max},N_{4,00}\) ricalcolati; richiedere
`stored >= recomputed_upper` con margine diretto giustificato;
`0<product_upper<1`; `max_product >= max stored`; `tail_upper >=
tail.upper()`; store outward endpoints per le costanti.

### M3 — monotonia della coda non ricontrollata

`check_dominance.py:199-206` ricalcola la coda solo a \(y=1000\). Il
generatore verifica
\(144/y+52/(y\log y)-3<0\), il checker no. Senza monotonia il valore a
1000 non è un bound su \([1000,\infty)\). Oggi la proprietà è vera
(derivata \(-2.848\)), ma va aggiunta al checker.

### Altri

- `--tamper` non copre prodotto/tail midpoint, parametri/path,
  tolleranza direzionale, micro-lacune, shift \(X_0\times10\).
- `dom["constants"]`/`const["shift"]` non sono legati ai file
  effettivamente caricati.
- `PR` grid costruita con `math.exp` float; il ricalcolo del checker
  può differire di \(5\cdot10^{-15}\) (cella 28) e la tolleranza
  \(10^{-20}\)/\(10^{-40}\) è più stretta dell'errore di costruzione;
  rischio di falsi negativi/portabilità, non di falsi positivi.
- Il checker richiama `DC.C_values`, `DC.product_rule_values`,
  `D.M_vector`: non è una derivazione indipendente; è una
  ri-esecuzione del generatore. Va bene per un certificato numerico,
  ma va detto.

---

## 5. Catena \(n>30\) e costanti

- `C_values` usa `n_tail_bound(21,r)*2` per \(n>21\). Il ratio test
  in `certify_tail_e0` copre solo \(n=21..30\); la dominanza non lo
  invoca. Il fattore `*2` è una prova geometrica non verificata per
  \(n\ge31\). Numericamente il rapporto è enorme (a \(n=30\) circa
  \(1.7\cdot10^{-4544}\)); è un gap di proof, non un rischio numerico.
- `U_S` è `max(computed, 2.73179368174387e15)`; il valore calcolato
  con quattro iterazioni è `2.731793367256615e15`, diverso di
  \(1.15\cdot10^{-7}\). Il floor è safe, ma la documentazione “ottenuto
  con quattro iterazioni” non è esatta; \(K\) resta valido.
- `L_r` usa `lower.upper()` in
  `certify_dominance_constants.py:305`; per un lower bound servirebbe
  `lower.lower()`. L'effetto è \(\sim10^{-200}\) relativo, ma la
  direzione è sbagliata.
- La notazione \(L^jP_1\) nel docstring/checkpoint è impropria: i
  bound \(A_j/B_j\) si applicano a \(T^jP_1\), con
  \(T=L+(5/2-2y)\); l'implementazione è coerente, il testo no.

---

## 6. Documentazione, audit target e manifest

### Audit target

`README.md:22-27` dice “congelato per l’audit”, ma l’unico tag è
`v0.1.0` (antenato, senza i certificati attuali); `v0.1.1` non esiste
e HEAD `90e119e` non è taggato. L’audit challenge non identifica un
commit/tag univoco.

**Fix:** indicare esplicitamente `90e119e` (o il commit dell’audit) in
README/AUDIT_CHALLENGE, oppure creare il tag solo dopo l’audit;
`v0.1.0` va marcato storico.

### Documenti stale

- `docs/AUDIT_CHALLENGE_F4.md` descrive ancora \(C=1.6206\cdot10^6\),
  prodotto \(8.901235\cdot10^{-6}\), \(K\le1.313\cdot10^{68}\), coda
  \(4.427\cdot10^{-748}\) e checkpoint 38; non le costanti nuove.
- `docs/COMPUTATIONAL_METHOD.md:621-624,713-717,743` dice che
  \([0.01,0.2]\) non è supportato e la coda è aperta.
- `docs/ASYMPTOTIC.md` contiene sia “restano la coda e il compatto”
  sia “la coda è chiusa” (righe 12-24, 94, 523-524, 651-664).
- `docs/STATUS.md:150-151,403` dice che oltre \([0,0.01]\) c’è solo
  valutazione numerica e che la coda resta.
- `README.md:70,143` rimanda a checkpoint 32–38 e descrive ASYMPTOTIC
  come bozza.
- `checkpoint 42` non ha il banner “superato”; `checkpoint 43` ha una
  tabella “correnti” con hashes vecchi.
- Inventari script incompleti (`build_manifest.py`, `check_dominance.py`,
  ecc.); log del compatto vecchio (`5.042761e-46`); nessun log fresco
  per `verify_shift_all`; `MANIFEST` copre solo 5 dei 9 JSON.
- La nota “tutti al commit 40c5dcd” o “al medesimo commit” va intesa
  come code commit; i certificati sono in artifact commit successivi
  (il manifest lo dice, i documenti no).

---

## 7. Cosa è sound

- \(Q_m\), \(c_{m,j}\), `Q_value`, `peval`: verificati contro
  differenziazione SymPy diretta di \(s_1(t)\).
- La regola del prodotto algebrica è esatta; `PR_finite` è un upper
  corretto su \(S_r\); i 300 intervalli log sono contigui e \(Q_m\) è
  sign-definite su \([Y_1,1000]\).
- `product_rule_tail` \(A_j,B_j,U_m,L_r,x_0\) è corretto come bound su
  \(S_r\); manca solo \((y/Y_1)^k\).
- \(U_S\) è un maggiorante \(S\)-pesato valido; \(K=U_S A_{\max}^{16}\)
  è valido; la coda algebrica è corretta.
- Gli upper `product_upper`, `tail_upper`, `max_product` sono
  direzionali e il margine \(1+10^{-25}\) copre la stampa a 30 cifre;
  tutti i 109 prodotti sono sotto il ricalcolo.
- Provenienza, `code_sha256`, log, artifact/code commit, manifest:
  coerenti; `build_manifest` riproduce il manifest byte-identico;
  `check_dominance`, `check_f4_vector --full`, `check_f4_compact
  --full`, `verify_shift_all` passano.
- Il certificato vettoriale è stato rigenerato con il fix \(X_0\);
  il compatto e lo shift non sono toccati.
- Nessun controesempio numerico: il prefattore vero è \(\le1.31e6\),
  i prodotti sono \(2.52e-67\), la coda \(4.96e-775\).

---

## 8. Fix consigliati

### Matematica (LLM originale)

1. Inserire \((y/Y_1)^k\) nel bound puntuale \(C_k\) e in
   `product_rule_finite`/`product_rule_tail`; aggiornare \(PR\),
   \(PR_{\max}\), checkpoint 44.
2. Correggere `product_rule_tail` e la conseguente coda; usare
   \(1.75e7e^{-3000}\) (o il bound corretto) sotto
   \(C_{\max}e^{-3000}\).
3. Verificare/provare il ratio per \(n\ge31\) o usare un bound
   esplicito; non lasciare `*2` non verificato.
4. `L_r.lower()`, \(U_S\) computed/floor documentato, notazione
   \(T^jP_1\), costanti outward (lower per \(N4\), upper per
   \(C/PR/A/U_S/K\)).
5. Rigenerare `dominance_constants` e `dominance_cover`.

### Checker (noi)

1. M1 contiguità direzionale e ricalcolo su `D.partition()`.
2. M2 \(K,C_{\max},N4\) ricalcolati; `stored >= upper` con margine
   diretto; `product_upper<1`; `max_product`/`tail_upper` direzionali.
3. M3 monotonia della coda.
4. `--tamper` per micro-lacune, midpoint, path, shift \(X_0\times10\).
5. Tolleranze/PR grid Arb, metadata/path, log final hash.

### Documentazione e audit

1. Aggiornare AUDIT_CHALLENGE, COMPUTATIONAL_METHOD, ASYMPTOTIC,
   STATUS, README; inventari/log; manifest scope.
2. Indicare il commit/tag di audit (`90e119e` o nuovo) e marcare
   `v0.1.0` storico.
3. Dopo i fix: rigenerare, eseguire full checker, poi audit.

### Sequenza operativa (serializzata)

Per evitare conflitti, la sequenza è:

1. **LLM originale**: corregge \(C_r\), `PR_tail`, coda, ratio
   \(n>30\), costanti outward, \(L_r\), \(U_S\), notazione \(T^j\);
   rigenera `dominance_constants` e `dominance_cover`. Non tocca
   `check_dominance.py`, `build_manifest.py` o la documentazione.
2. **Noi**: quando i nuovi certificati sono pronti, correggiamo il
   checker M1–M3, `--tamper`, controlli direzionali e documentazione;
   rieseguiamo i full checker.
3. **Utente**: commit, aggiornamento manifest, audit indipendente,
   tag `v0.1.1` solo dopo l’audit.

Quindi, in questa modalità seriale, **parte prima l’LLM originale**;
noi interveniamo dopo la sua rigenerazione.

---

## 9. Cosa non è stato fatto

- Nessun file di codice o certificato è stato modificato da questa
  review.
- Non sono stati corretti \(C_r\), `PR_tail`, il ratio \(n>30\), le
  costanti outward o il checker M1–M3.
- `v0.1.1` non è taggato.

**Conclusione:** il valore numerico e la disuguaglianza finale
reggono; il certificato \(C_r\)/coda e il layer di verifica non sono
ancora audit-ready. Il fix \(C_r\) è locale e i numeri finali possono
restare gli stessi, ma va fatto prima dell’audit.

---

## 10. Aggiornamento post-review (revisore, 2026-12-04)

Dopo la parte matematica dell’LLM originale, il revisore ha completato
la propria parte:

- `scripts/check_dominance.py` portato a M1–M3: contiguità e ricalcolo
  su `D.partition()`, margini direzionali, `0<product_upper<1`,
  monotonia della coda, costanti outward, `--tamper` esteso
  (micro-lacune, midpoint, path, margine direzionale, \(X_0\times10\));
- `results/certificates/MANIFEST.json` v1.1, con artifact commit e
  sezione `historical` per i JSON intermedi;
- aggiornati `README.md`, `AUDIT_CHALLENGE_F4.md`,
  `COMPUTATIONAL_METHOD.md`, `ASYMPTOTIC.md`, `STATUS.md`,
  `OPEN_ISSUES.md` e i checkpoint 42–44.

Verifiche eseguite: `check_dominance.py --tamper` (109 intervalli,
coda `4.7273098688e-766`, `tamper test: ok`),
`check_f4_vector.py --full` (800 celle, \(E_4\le1.989201e-13\)),
`check_f4_compact.py --full` (190 celle, lower
`5.042783e-46`), `verify_shift_all.py` (identità \(N_k\) ok),
`build_manifest.py` (manifest riproducibile).

Resta da fare: commit dei fix, audit indipendente mirato alla coda e
poi complessivo; tag `v0.1.1` solo dopo l’audit. `v0.1.0` resta
storico.
