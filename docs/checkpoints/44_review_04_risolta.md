# 44 — REVIEW_04/05 risolte: regola del prodotto, K_S, coda, certificati

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

> **Nota (2026-12-04, dopo REVIEW_05).** Questo checkpoint è stato
> aggiornato con i fix richiesti da REVIEW_05: fattore \((y/Y_1)^k\)
> nella regola del prodotto, coda uniforme con \(B_r(\log y)^8\),
> prova globale del rapporto \(n\ge21\), costanti outward,
> \(L_r\) all'estremo inferiore. I valori della prima versione
> (\(PR_{\max}=1.5495\cdot10^6\), coda \(4.9566\cdot10^{-775}\)) sono
> superati.

## Stato

REVIEW_04 aveva individuato tre gap matematici nella dominanza
\([1,\infty)\). I fix di verifica sono nel commit `4b9aafc`; i fix
matematici di REVIEW_04 nei commit `881823b`, `fc61fc2`, `fce5b6e`.
REVIEW_05 ha corretto il fattore \((y/Y_1)^k\) e la coda: i fix sono
nei commit `753a5dc`, `1a90095`, `a30282e` e `064011b`; i certificati
sono stati rigenerati nei commit `64a7d5d` e `3c0e48b`. La catena
\([0,\infty)\) resta coperta; l'audit indipendente complessivo non è
ancora stato fatto e `v0.1.1` non è taggato.

## 1. \(C_r\) e regola del prodotto

Con \(\rho=s-s_1\), \(\delta_0=\rho/s_1\), la regola del prodotto dà
\[
\frac{\rho^{(r)}}{s_1^{(r)}}=
\sum_{k=0}^r\binom rk
\frac{s_1^{(r-k)}}{s_1^{(r)}}\delta_0^{(k)}.
\]
Il bound puntuale corretto, dopo REVIEW_05, è
\[
\frac{|\delta_0^{(k)}(y)|}{k!}
\le C_k\,e^{-3y}\left(\frac{y}{Y_1}\right)^k,
\]
quindi
\[
\left|\frac{\rho^{(r)}}{s_1^{(r)}}\right|
\le e^{-3y}PR_r(y),\qquad
PR_r(y)=\sum_{k=0}^r\binom rk k!\,C_k
\left(\frac{y}{Y_1}\right)^k
\left|\frac{s_1^{(r-k)}(y)}{s_1^{(r)}(y)}\right|.
\]

Il certificato maggiora \(PR_r\) in modo uniforme:

- su \([Y_1,1000]\), con 300 intervalli log e \(Q_m\) intervallari;
  per ogni intervallo si usa \((b/Y_1)^k\) e
  \(\sup|Q_{r-k}|/\inf|Q_r|\);
- su \([1000,+\infty)\), il prefattore a \(y=1000\) è
  \(PR_r(1000)\le1.7537\cdot10^7\), ma non è uniforme. Per la coda
  si usa il bound uniforme
  \[
  \left(\frac{y}{Y_1}\right)^k
  \left|\frac{Q_{r-k}(y)}{Q_r(y)}\right|
  \le \frac{U_{r-k}}{L_r}\left(\frac{x}{Y_1}\right)^k
  \le \frac{U_{r-k}}{L_r}(\log y)^k,
  \]
  da cui, con
  \[
  B_r=\sum_{k=0}^r\binom rk k!\,C_k\frac{U_{r-k}}{L_r},
  \qquad B_{\max}=1.1494\cdot10^{23},
  \]
  segue \(|\delta_r(y)|\le B_{\max}e^{-3y}(\log y)^8\).

Valori (upper bound intervallari):

| \(r\) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| \(PR_r\) | 16.24 | 88.62 | 485.26 | 2682.39 | 14983.56 | 84698.74 | 485948.38 | 2851556.12 | 17536694.02 |

\(PR_{\max}=1.7537\cdot10^7\le C_{\max}=6.2481\cdot10^{20}\).
Il massimo finito è \(1.3448\cdot10^7\). Quindi
\(\varepsilon\le C_{\max}e^{-3y}\) è dimostrato su \([Y_1,1000]\);
sulla coda si usa il bound uniforme \(B_{\max}(\log y)^8\), non
\(PR_{\max}(1000)\).

## 2. \(K\) \(S\)-pesato

Il valore calcolato con raggi iniziali \(S_r=\sum_j|c_{r,j}(1)|\)
(\(r=0,\dots,8\)) e quattro iterazioni è
\[
U_{S,\mathrm{computed}}=2.731793367256615\cdot10^{15}.
\]
Il certificato usa il floor safe indicato dalla review:
\[
U_S=2.73179368174387\cdot10^{15},
\qquad
K=U_S A_{\max}^{16}\le3.9780\cdot10^{68}.
\]
Il floor è più grande del valore calcolato di \(1.15\cdot10^{-7}\)
relativo; la documentazione ora distingue computed e floor.

## 3. Coda uniforme con \((1+\varepsilon)^{15}\)

La coda \(y\ge1000\) usa il bound uniforme
\(|\delta_r(y)|\le B_{\max}e^{-3y}(\log y)^8\):
\[
K\frac{2^{25}}{N_{4,00}}y^{144}(\log y)^{60}\,
16\,\varepsilon_0(1+\varepsilon_0)^{15}
=4.7273\cdot10^{-766},
\qquad
\varepsilon_0=B_{\max}e^{-3000}.
\]
Il fattore \((\log y)^8\) si somma al \((\log y)^{52}\) del bound
base; il polinomio \(y^{144}(\log y)^{60}e^{-3y}\) decresce da
\(y=1000\) (derivata \(144/y+60/(y\log y)-3<0\)).

Rispetto alla coda precedente (\(4.9566\cdot10^{-775}\), con
\(C_{\max}e^{-3000}\)) il valore è più grande, ma sempre
\(\ll1\): il prefattore \(1.75\cdot10^7\) a \(y=1000\) non è
uniforme su tutta la coda, mentre \(B_{\max}(\log y)^8\) lo è.

## 4. Catena \(n\ge21\)

La coda \(n\ge21\) della serie theta è ancora maggiorata da
\(2\,T_{21}\). Il fattore 2 è ora giustificato da
`verify_global_tail_ratio` in `certify_dominance_constants.py`:
ogni termine è un polinomio in \(n\) di grado \(\le20\) per
\(e^{-(n^2-1)Y}\), e si costruisce esplicitamente \(C_r\) con
\(T_n\le C_r n^{20}e^{-(n^2-1)Y}\). Detti \(P_{21}\) la parte
polinomiale di \(T_{21}\) e \(K_r=C_r/P_{21}\), per \(n\ge22\)
\[
(n^2-1)-440=43(n-21)+(n-21)(n-22)\ge43(n-21),
\]
quindi
\[
\frac{T_n}{T_{21}}\le
K_r\,e^{(20/21-43Y)(n-21)}.
\]
Il codice verifica \(K_r e^{20/21-43Y}<1/2\) per ogni \(r\le8\)
(il massimo \(K_r\) è \(\approx10^8\), mentre \(43Y\approx7374\)),
da cui la serie geometrica è \(<2\). Non serve il solo ratio test
\(n=21..30\).

## 5. Costanti outward e notazione

- \(N_{4,00}\) è arrotondato verso il basso; \(C_r,PR_r,A_{\max},
  U_S,U,K\) verso l'alto, con margine \(10^{-50}\).
- \(L_r\) usa l'estremo inferiore (`lower.lower()`), non l'upper.
- I polinomi sono \(T^jP_1\), con
  \(T[P]=2yP'+(5/2-2y)P\); la notazione \(L^jP_1\) era impropria
  (l'implementazione era già coerente).

## 6. Certificati

| certificato | sha256 canonico | code commit | artifact commit |
|---|---|---|---|
| `f_shift_all_030.json` | `10419755…` | `40c5dcd` | `971680b` |
| `f4_compact_001_02.json` | `bc8280f6…` | `40c5dcd` | `971680b` |
| `f4_vector_02_1.json` | `88df53c6…` | `881823b` | `a0c32ff` |
| `dominance_constants.json` | `bd8cbcec…` | `a30282e` | `64a7d5d` |
| `dominance_cover.json` | `8ec8e74d…` | `064011b` | `3c0e48b` |

Il manifest (`MANIFEST.json`, ora v1.1 con artifact commit e sezione
`historical`) e il checker `check_dominance.py` (portato a M1–M3)
sono stati aggiornati dal revisore dopo la parte matematica.

Risultati numerici:

- 109 intervalli, prodotto massimo \(2.5239348418\cdot10^{-67}\);
- coda \(4.7273098688\cdot10^{-766}\);
- vettoriale: 800 celle, massimo \(E_4=1.989201\cdot10^{-13}\).

## 7. Verifiche eseguite

- I generatori di costanti e dominanza hanno completato con le
  asserzioni interne: 109 prodotti \(<1\), coda \(<1\), monotonia
  della coda.
- Controllo diretto che i valori memorizzati siano outward rispetto
  ai ricalcoli (upper per \(C,A,PR,B,K,U_S\), lower per \(N_4\)).
- `check_dominance.py` è stato portato dal revisore a M1–M3:
  contiguità e ricalcolo su `D.partition()`, margini direzionali
  (`product_upper`, `max_product`, `tail_upper`), `0<product_upper<1`,
  monotonia della coda, costanti outward e `--tamper` esteso
  (micro-lacune, midpoint, path, margine direzionale, \(X_0\times10\)).
  Esito: `ESITO: DOMINANZA CERTIFICATA SU [1,+inf)`, `tamper test: ok`.
  Il checker usa per la coda il bound leggermente più forte
  \((1+\varepsilon_{\max})^{15}\) con
  \(\varepsilon_{\max}=B_{\max}e^{-3000}(\log1000)^8\); il valore
  memorizzato resta sopra il ricalcolo grazie al margine \(10^{-25}\)
  (la differenza è \(\sim10^{-1272}\) relativa).
- `check_f4_vector.py` (default) conferma che il certificato vettoriale
  è ancora valido: `certify_tail_e0.py` è stato ripristinato ai byte
  certificati, quindi `code_sha256` coincide. Il `--full` era già
  passato sulle stesse 800 celle. `verify_shift_all.py` e il compatto
  restano validi; non sono stati toccati.

## 8. Cosa resta

1. Checker M1–M3, manifest e documentazione: fatto dal revisore
   (`check_dominance.py` M1–M3, `MANIFEST.json` v1.1, documentazione
   aggiornata).
2. Commit dei fix del revisore e audit indipendente mirato alla coda,
   poi audit complessivo.
3. Tag `v0.1.1` solo dopo l'audit; `v0.1.0` resta congelato.
4. Dopo l'audit: paper dedicato a \(f_4>0\), poi ritorno a RH.
5. Per l'audit: la griglia \(PR\) usa `math.exp` in float; conviene
   fissare versione/libm o passare ad Arb. È un rischio di portabilità
   del checker, non un falso positivo numerico.

## Domande per GPT

1. Il fattore \((y/Y_1)^k\) e il bound uniforme
   \(B_{\max}(\log y)^8\) sono la forma giusta, o preferisci un
   bound diretto su \(\delta_0^{(k)}\) con \((y/x)^k\)?
2. La prova del rapporto \(n\ge21\) con il grado polinomiale 20 è
   abbastanza esplicita?
3. La coda \(4.7273\cdot10^{-766}\) sostituisce
   \(4.9566\cdot10^{-775}\): va bene mantenere il valore più
   conservativo?
