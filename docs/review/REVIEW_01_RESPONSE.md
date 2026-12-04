# REVIEW 01 — Risposta e tracciamento delle correzioni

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
circa \(7\cdot10^4\) dal vero supremo, oppure un metodo reale diverso
(Taylor model con resto certificato, senza disco complesso).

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

Nessuna correzione è ancora applicata: questo documento registra solo
verifiche e piano.
