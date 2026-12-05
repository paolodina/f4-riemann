# REVIEW 01 — Risposta e tracciamento delle correzioni

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

**Riferimento:** `docs/review/REVIEW_01.md`, tag `v0.1.0` (`c761774`).
**Branch di correzione:** `fix/review-01`.
**Verdetto della review:** *proof has a gap* (non *proof is incorrect*).

Il tag `v0.1.0` resta congelato come fotografia della versione revisionata.
Questo documento traccia, rilievo per rilievo, verifica e correzione.

## Stato delle verifiche rapide

| ID | Rilievo | Verifica | Stato |
|---|---|---|---|
| 1.0 | `acb(c,r)` è un punto, non un disco | `acb(0.205,0.2)` stampa un punto; `acb(arb(0.205,0.2),arb(0,0.2))` è il rettangolo | **CONFERMATO** |
| 1.1 | `laguerre_ad` applicato una volta (gradiente di \(f_1\)) | `certify_f4_local.py:161` | **CONFERMATO** |
| 1.2 | `[0.5,1]` non riproducibile | `certify_local.py 0.5 1 0.05 0.1 0.13` → `ArithmeticError: disco grande troppo piccolo` | **CONFERMATO** |
| 1.3 | Dominanza con solo \(j=r\) di \(D_t^r\) | `certify_dominance_t.py:77-82` e `certify_dominance_constants.py` | **CONFERMATO** |
| 1.4 | `yi` centrato su `ylo` | `yi = arb(ylo, (yhi-ylo)/2)` | **CONFERMATO** |
| 2.1 | \(E_0\) senza \(r=0\) | `certify_tail_e0.py:241`: `range(1, R_MAX+1)` | **CONFERMATO** |
| 2.2 | Formula quadratica `M^j` invece di `M/R^j`; convoluzione incompleta | `certify_local.py:190-195` | **CONFERMATO** |
| 2.3 | Documenti contraddittori | da censire | **DA FARE** |
| 2.4 | Pre-tag checks non rieseguono i certificatori | `2026-12-04_pre_tag_checks.log` | **CONFERMATO** |
| 2.5 | \(T_r\) con coefficienti compositi con segno | `certify_f4_local.py:95-100` | **CONFERMATO** |
| 3.1 | `arb(-1,1)` è `[-2,0]`, non `[-1,1]` | `arb(-1,1)` stampa `[+/- 2.01]` | **CONFERMATO** |
| 3.13 | Hash dello shift locale non lega `x0` | `export/verify_p4_shift_local.py` | da verificare |
| 3.14 | Manca una radice di \(N\) in STATUS §4.16 | da rieseguire lo scan | da verificare |
| 3.15 | Fattori omessi in coda/\(C_r\) | da verificare | da verificare |
| 3.16 | Incoerenze checkpoint 37/38 | da verificare | da verificare |

## Il nodo principale: enclosure complesse

`acb(c, r)` è il punto \(c+ir\). I certificati `[0.01,0.2]` e `[0.2,1]`
usano `.abs_upper()` di quel punto come se fosse il supremo sul disco
\(|t-c|\le r\): non lo è.

- `certify_f4_local.py`: `M` (resto di Cauchy) e `M_s` (`s_interval`)
  sono puntuali.
- `certify_local.py`: `m0_to_m3(acb(c,R_BIG))` valuta \(M_k\) in
  \(c+iR_{\mathrm{big}}\).
- `certify_m0_s6.py`: stesso problema per \(S_r\).

La review riporta che un'enclosure rettangolare grossolana del compatto
non basta: il resto di Cauchy diventerebbe \(10^{-14}\)–\(10^{-12}\),
molto sopra il lower \(5\cdot10^{-46}\). Serve un bound stretto entro
circa \(7\cdot10^4\) dal vero supremo, oppure un metodo reale diverso.

### Sonda sul caso peggiore \([0.199,0.2]\)

Misure eseguite con la serie theta (\(t_0=0.1995\), \(r=0.001\)):

| quantità | valore |
|---|---:|
| \(f_4(t_0)\) puntuale | \(2.335937\cdot10^{-45}\) |
| massimo campionato sul bordo del disco | \(7.429787\cdot10^{-45}\) (3.18×) |
| enclosure del rettangolo `acb(arb(t0,r),arb(0,r))` | \(6.495\cdot10^{-4}\) (inutilizzabile) |
| somma assoluta di Taylor sul disco, \(K=12\) | \(7.429786887\cdot10^{-45}\) |
| somma assoluta di Taylor sul disco, \(K=20\) | \(7.429786889\cdot10^{-45}\) |
| somma assoluta di Taylor sul disco, \(K=24\) | \(7.429786889\cdot10^{-45}\) |

La somma assoluta di Taylor converge al vero supremo già a \(K=12\).
Con \(K=20\), \(h/r=0.5\), il resto di Cauchy è
\[
M(h/r)^{21}/(1-h/r)\approx7\cdot10^{-51},
\]
sotto il lower \(5.04\cdot10^{-46}\): il certificato compatto è
riparabile sostituendo l'enclosure puntuale con un **Taylor model
complesso** (coefficienti al centro, somma assoluta sul disco, coda
geometrica). Lo stesso schema si applica a \(M_s\) e a \(M_k\).

## Ordine di correzione

1. **Enclosure complesse.** Verificare il rettangolo corretto
   `acb(arb(c,R),arb(0,R))`; misurare se basta per `[0.2,1]`. Per il
   compatto, decidere tra bound complesso stretto e Taylor model reale.
2. **Bug deterministici.** Quattro iterazioni di `laguerre_ad`;
   \(|A[r][l]|\); `yi` centrato; guardia `half=min(..., STEP/2)`;
   \(E_0\) con \(r=0\); formula quadratica allineata.
3. **Dominanza.** Includere tutti i \(c_{r,j}\), correggere `yi`,
   rigenerare costanti e 109 intervalli.
4. **Rigenerare** JSON/log e aggiornare i documenti.
5. **Nuovo tag** `v0.1.1` e nuovo audit.

## Stato della riparazione (2026-12-04)

**Compatto \([0.01,0.2]\): riparato.** `certify_f4_local.py` ora usa il
rettangolo `acb(arb(t0,r),arb(0,r))` (maggiorante sul disco), applica
`laguerre_ad` quattro volte (gradiente di \(f_4\)) e somma \(|A[r][l]|\).
Con \(K=160\), \(h=0.0005\), \(r=0.002\), il resto di Cauchy sul caso
peggiore è \(1.79\cdot10^{-97}\) sotto il lower \(5.0427829\cdot10^{-46}\).
Il generatore `scripts/certify_f4_compact.py` (prima mancante) rigenera
le 190 celle e scrive il JSON con semantica esplicita
`lower = endpoint, rad = margine`; dopo REVIEW_02 registra
`commit`, `code_sha256`, `dirty_code` e scrive il log dello stesso run.

**[0.2,1]: riparato (certificato vettoriale).** Il bound scalare era
troppo pessimista e il punto \(M\) non era il sup: il disco grande
quasi tocca la diramazione \(t=0\). La correzione usa i numeratori
shiftati \(N_1,\dots,N_4\) a \(X_0=3/10\), tutti a coefficienti
positivi (`f_shift_all_030.json`, sha256 `10419755…`), un Taylor model
di \(N_k\) e il bound polare armonico per \(M_k=\sup|1/M_k|\) sul
disco \(\rho=0.002\) (niente zeri), i coefficienti
\(H_j=(1/M_k)^{(j)}/j!\) fino a \(J=80\) uniformati sulla cella con la
correzione binomiale e la coda di Cauchy, \(e_0\) vettoriale dalla
serie theta intervallare, e la propagazione vettoriale per-derivata.
Sono 800 celle su \([0.2,1]\); il massimo \(E_4\) è
\(1.989201\cdot10^{-13}\) nella prima cella. Certificato
`f4_vector_02_1.json` (sha256 `73eb5d7d…b27b0c0`); dettagli in
`checkpoints/41_vector_02_1.md`.

I vecchi certificati `tail_cover_02_1.json` e gli script
`certify_local.py`/`certify_m0_s6.py` sono **superati** e non fanno più
parte della catena: \([0.2,1]\) è coperto dal certificato vettoriale.
Resta da correggere la dominanza \([1,\infty)\) (operatore completo
\(D_t^r\), `yi` centrato, \(C_r\) e \(K\)).
