# 44 — REVIEW_04 risolta: regola del prodotto, K_S, coda, certificati

## Stato

REVIEW_04 aveva individuato tre gap matematici nella dominanza
\([1,\infty)\) e alcuni gap nel layer di verifica. I gap di verifica
sono stati applicati nel commit `4b9aafc` (checker C1–C4, identità
\(N_k\) a \(X_0\)). I gap matematici sono corretti nei commit
`881823b` e `fc61fc2`; gli upper sono arrotondati verso l'alto in
`fce5b6e`; i certificati sono stati rigenerati nei commit `a0c32ff`,
`c04f001` e `97ddbaf`. La catena \([0,\infty)\) resta coperta;
l'audit indipendente complessivo non è ancora stato fatto e `v0.1.1`
non è taggato.

## 1. \(C_r\) e regola del prodotto

Con \(\rho=s-s_1\), \(\delta_0=\rho/s_1\), la regola del prodotto dà
\[
\frac{\rho^{(r)}}{s_1^{(r)}}=
\sum_{k=0}^r\binom rk
\frac{s_1^{(r-k)}}{s_1^{(r)}}\delta_0^{(k)},
\]
e quindi, se \(|\delta_0^{(k)}|\le k!\,C_k e^{-3y}\),
\[
\left|\frac{\rho^{(r)}}{s_1^{(r)}}\right|
\le e^{-3y}PR_r,\qquad
PR_r=\sum_{k=0}^r\binom rk k!\,C_k
\left|\frac{s_1^{(r-k)}}{s_1^{(r)}}\right|.
\]

Il certificato ora maggiora \(PR_r\) in modo uniforme:

- su \([Y_1,1000]\), con 300 intervalli log e valutazione
  intervallare dei \(Q_m\) (operatore completo); per ogni intervallo
  si usa \(\sup|Q_{r-k}|/\inf|Q_r|\);
- su \([1000,+\infty)\), con un bound polinomiale uniforme: da
  \(|L^jP_1(y)|\le A_j y^{j+1}\) e
  \(|L^rP_1(y)|\ge(|\ell_r|-B_r/y)y^{r+1}\) segue
  \[
  \left|\frac{Q_{r-k}(y)}{Q_r(y)}\right|
  \le \frac{U_{r-k}}{L_r}\left(\frac{x_0}{1000}\right)^k
  \quad(y\ge1000),\qquad x_0=\frac14\log\frac{1000}{\pi}.
  \]

Valori (upper bound intervallari, massimo a \(Y_1\)):

| \(r\) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| \(PR_r\) | 16.24 | 66.78 | 275.93 | 1146.33 | 4789.89 | 20132.43 | 85123.58 | 362085.58 | 1549546.09 |

\(PR_{\max}=1.5495\cdot10^6\le C_{\max}=6.2481\cdot10^{20}\);
sulla coda \(y\ge1000\), \(PR_{\max}=1.1592\cdot10^4\). Quindi
\(\varepsilon=|\rho^{(8)}/s_1^{(8)}|\le C_{\max}e^{-3y}\) è
finalmente dimostrato, non solo verificato a campione.

## 2. \(K\) \(S\)-pesato

Il coefficiente usato è
\[
U_S=2.73179368174387\cdot10^{15},
\]
ottenuto con raggi iniziali \(S_r=\sum_j|c_{r,j}(1)|\)
(\(r=0,\dots,8\)) e quattro iterazioni del maggiorante di \(L\).
Segue
\[
K=U_S A_{\max}^{16}\le3.9780\cdot10^{68},
\]
al posto di \(K=U A_{\max}^{16}=2.00137\cdot10^{64}\), che era
valido solo per coincidenza numerica.

## 3. Coda con \((1+\varepsilon)^{15}\)

La coda \(y\ge1000\) ora include il fattore:
\[
K\frac{2^{25}}{N_{4,00}}y^{144}(\log y)^{52}\,
16\,\varepsilon_0(1+\varepsilon_0)^{15}
=4.9566\cdot10^{-775},\qquad
\varepsilon_0=C_{\max}e^{-3000}.
\]

## 4. Certificati e manifest

| certificato | sha256 canonico | code commit | artifact commit |
|---|---|---|---|
| `f_shift_all_030.json` | `10419755…` | `40c5dcd` | `971680b` |
| `f4_compact_001_02.json` | `bc8280f6…` | `40c5dcd` | `971680b` |
| `f4_vector_02_1.json` | `88df53c6…` | `881823b` | `a0c32ff` |
| `dominance_constants.json` | `fb3f2cc9…` | `fc61fc2` | `c04f001` |
| `dominance_cover.json` | `5ff0f1f0…` | `fce5b6e` | `97ddbaf` |

`results/certificates/MANIFEST.json` (sha256 `f638c8d3…`) registra
per ogni artefatto schema, versione, sha256 canonico, sha256 del file,
code commit e artifact commit. I `commit` interni ai certificati sono
commit di codice, non commit degli artefatti.

Risultati numerici:

- 109 intervalli, prodotto massimo \(2.5239348418\cdot10^{-67}\);
- coda \(4.9565775969\cdot10^{-775}\);
- vettoriale: 800 celle, massimo \(E_4=1.989201\cdot10^{-13}\).

## 5. Verifiche eseguite

- `check_dominance.py --tamper`: 109 intervalli ricalcolati, massimo
  prodotto e coda coerenti, provenienza di costanti e dominanza,
  tamper test superati. `product_upper`, `tail_upper` e `max_product`
  sono ora arrotondati verso l'alto; il cover registra il path dello
  shift.
- `check_f4_vector.py --full`: tutte le 800 celle ricontrollate,
  provenienza e shift verificati.
- `build_manifest.py`: verifica che ogni certificato sia committato
  e identico alla versione nel suo `artifact_commit`.
- `verify_shift_all.py` e i checker del compatto restano verdi; shift
  e compatto non sono stati toccati.

## 6. Cosa resta

1. Audit indipendente mirato alla coda (regola del prodotto e bound
   \(y\ge1000\)), poi audit complessivo.
2. Tag `v0.1.1` solo dopo l'audit; `v0.1.0` resta congelato.
3. Dopo l'audit: paper dedicato a \(f_4>0\), poi ritorno a RH.

## Domande per GPT

1. La regola del prodotto è ora dimostrata nella forma giusta? Il
   bound su \([1000,\infty)\) con \(U_m/L_r\) copre tutti i casi
   \(r\le8\), o vedi un passaggio da esplicitare meglio?
2. Il coefficiente \(S\)-pesato \(U_S\) e \(K=U_S A_{\max}^{16}\)
   sono ora coerenti con la derivazione del checkpoint 35?
3. La coda con \((1+\varepsilon_0)^{15}\) e la giunzione a
   \(y=1000\) sono accettabili come scritte?
