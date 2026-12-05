# 42 — Stato dopo REVIEW_02/03: [0,1] chiuso, resta la dominanza

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

> **Nota (2026-12-04, dopo REVIEW_05).** Checkpoint storico: la
> dominanza \([1,\infty)\) è ora chiusa (checkpoint 43 e 44). Gli hash e
> i valori di questo file sono quelli del commit `971680b` e non sono
> più correnti; vedi checkpoint 44 e `MANIFEST.json` v1.1.

GPT è fermo al checkpoint 40. Questo file riassume cosa è cambiato e
cosa resta. Dettagli del metodo per \([0.2,1]\) in
`checkpoints/41_vector_02_1.md`; dettagli dell'audit in
`review/REVIEW_03.md`.

## 1. Stato dei certificati

Tag `v0.1.0` congelato. Branch `fix/review-01`, HEAD `971680b`.
Commit rilevanti:

- `0039832`: compatto \([0.01,0.2]\) riparato;
- `cf2930c`: numeri shiftati \(N_1,\dots,N_4\);
- `f5f3de6`: certificato vettoriale \([0.2,1]\);
- `7595f9d`: provenienza e checker;
- `f6016a1`: REVIEW_02;
- `40c5dcd`: patch REVIEW_03 (coda \(H_j\), layer di verifica);
- `971680b`: rigenerazione dei certificati.

Certificati all'epoca, tutti al commit di **codice** `40c5dcd`
(artifact commit `971680b`; il vettoriale è stato poi rigenerato: hash
corrente `88df53c6…`, vedi checkpoint 44):

| certificato | sha256 canonico | esito |
|---|---|---|
| `f_shift_all_030.json` | `10419755…2702e40b` | \(N_k(X_0,Y_0)>0\), identità \(N_k\) verificata |
| `f4_compact_001_02.json` | `bc8280f6…e8200aa` | 190 celle, min lower \(5.0427829\cdot10^{-46}\) |
| `f4_vector_02_1.json` | `73eb5d7d…b27b0c0` | 800 celle, max \(E_4=1.989201\cdot10^{-13}\) |

I checker `check_f4_compact.py --full` (190/190) e
`check_f4_vector.py --full` (800/800) passano; `verify_shift_all.py`
verifica provenienza, struttura, supporto, \((0,0)\), positività e
identità \(N_k\). Ogni JSON registra `commit`, `dirty_code`,
`code_sha256` e il log prodotto dallo stesso run.

## 2. Cosa è stato fatto su [0.2,1]

La propagazione scalare non era riparabile: il punto \(c+iR_{\rm big}\)
non è il sup e la norma scalare \(E_4\) perdeva troppa informazione.
La soluzione:

1. **Numeratori shiftati.** A \(X_0=3/10\), i numeratori
   \(N_1,\dots,N_4\) di \(f_k(s_1)=e^{a_kx-b_ky}N_k/(d_kx^{m_k})\)
   hanno tutti i coefficienti positivi in \(u=x-X_0\), \(z=y-Y_0\).
   Quindi \(N_k(x,y)\ge N_k(X_0,Y_0)>0\) per \(x\ge X_0\), \(y\ge Y_0\).

2. **\(M_k=\sup|1/M_k|\)** sul disco \(\rho=0.002\): Taylor model di
   \(N_k\) (coefficienti puntuali fino a \(J=80\), resto crudo su
   \(\rho_2=0.004\)) per il massimo; bound polare su
   \(\operatorname{Re}N_{k+1}\) sul bordo, che per armonicità vale
   su tutto il disco (niente zeri). Sulla prima cella:
   \(M_0\le5.61974\cdot10^{-3}\), \(M_1\le3.60232\cdot10^{-3}\),
   \(M_2\le3.02297\cdot10^{-3}\), \(M_3\le4.27711\cdot10^{-3}\).

3. **\(H_j=(1/M_k)^{(j)}/j!\)** fino a \(J=80\), uniformati sulla
   cella con
   \[
   H_j^{\sup}=\sum_{m=j}^{J}\binom mj|H_m|h^{m-j}
   +\frac{M_k}{\rho^j}\binom{J+1}{j}
   \frac{q^{J+1-j}}{1-r_{\max}},\quad
   r_{\max}=q\frac{J+2}{J+2-j}.
   \]
   La versione precedente con \((J+1)^j/j!\) e \(1/(1-q)\) era falsa
   per \(j=1\) (REVIEW_03 §3.1); la coda reale è trascurabile, ma il
   bound è stato corretto.

4. **\(e_0\) vettoriale** dalla serie theta intervallare \(n=2,\dots,40\)
   più la coda \(n>40\); **propagazione vettoriale** per-derivata della
   ricorrenza di \(\delta_k\).

Risultato: 800 celle, massimo \(E_4=1.989201\cdot10^{-13}\);
\(E_4<1\) implica \(f_4(s)=f_4(s_1)(1+\delta_4)>0\), perché
\(f_4(s_1)>0\) segue da \(N_4>0\).

## 3. REVIEW_02 e REVIEW_03

- **REVIEW_02** (provenienza, numeri, checker): risolta. I generatori
  registrano commit/code hash/log; i checker verificano geometria,
  parametri, provenienza, Arb e ricalcolo di un campione. Numeri del
  compatto corretti a \(r=0.002\): \(M=1.1473\), resto
  \(1.79\cdot10^{-97}\), lower \(5.0427829\cdot10^{-46}\).
- **REVIEW_03** (audit dei nuovi certificati): il nucleo matematico è
  corretto; sono stati corretti un errore reale nella coda \(H_j\)
  (\(j=1\)), `cos_lower`, la provenienza dello shift, gli upper
  endpoint \(E_4/M\), e i checker tamperabili C1–C6. Patch in
  `40c5dcd`, certificati rigenerati in `971680b`; REVIEW_03 §8
  registra la chiusura.

## 4. Cosa resta: la dominanza [1,∞)

Il certificato `certify_dominance_t.py` è ancora quello vecchio e usa:

- solo il termine \(j=r\) dell'operatore esatto
  \(D_t^r=\sum_{j=1}^r c_{r,j}(x)L^j\);
- la finestra `yi = arb(ylo,(yhi-ylo)/2)` centrata su `ylo`, che copre
  solo la metà inferiore di `[ylo,yhi]`;
- costanti \(C_r\), \(K\), \(U\) da rivedere.

REVIEW_01 §1.3–1.4 e REVIEW_03 §4 chiedono di rigenerarlo con
l'operatore completo e `yi=arb((ylo+yhi)/2,(yhi-ylo)/2)`. Le stime
indipendenti del revisore danno un prodotto vero
\(\sim6.25\cdot10^{-174}\) a \(Y_1=\pi e^4\),
\(\sim4.39\cdot10^{-210}\) a \(y=200\), \(\sim2.41\cdot10^{-1242}\) a
\(y=1000\): il target è comodamente vero, ma il certificato va scritto.

Strumenti utili già nel repo:

- `scripts/certify_tail_e0.py` implementa l'operatore completo
  \(D_t^r\), i bound razionali \(T_n^jR_n\), `n_tail_bound` e
  `c_abs_upper`; può essere riusato per \(M_r\) e \(C_r\).
- Il certificato shiftato dà un lower bound quasi esatto di
  \(f_4(s_1)=e^{80x-16y}N_4/(2^{25}x^{52})\) sull'asse reale
  (\(N_4\ge N_4(X_0,Y_0)>0\)): sostituisce utilmente il vecchio
  \(N\ge1492\) e riduce il rapporto \(A/f_4(s_1)\).
- Il reviewer ha già indicato la via: includere tutti i \(c_{r,j}\)
  in \(M_r\) e \(C_r\), correggere `yi`, rigenerare 109 intervalli e
  la coda \(y\ge1000\).

## 5. Domande per GPT

1. Confermi la strategia: \(M_r=\sum_j|c_{r,j}(x)||L^jP_1(y)|e^{5x-y}\)
   con l'operatore completo, \(C_r\) da `term_bound`/`n_tail_bound` a
   \(X=1\), e lower \(f_4(s_1)\) dal numeratore shiftato \(N_4\)?
2. Serve una derivazione esplicita delle nuove costanti \(C_r,K,U\) da
   mettere in `certify_dominance_constants.py`, o basta un bound
   generoso verificato in Arb (il margine vero è enorme)?
3. Dopo la dominanza: documentazione, tag `v0.1.1`, nuovo audit. C'è
   altro che vuoi verificare prima?
