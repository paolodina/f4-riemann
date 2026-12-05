# 39 — Esito della review 01 e via di riparazione

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Stato

- Tag `v0.1.0` (`c761774`) **congelato**: è la versione revisionata, non
  viene riscritta.
- Review 01: verdetto *proof has a gap*, non *proof is incorrect*.
- Branch di correzione: `fix/review-01`.
- Documento di tracciamento: `docs/review/REVIEW_01_RESPONSE.md`.

## Rilievi critici confermati

1. `acb(c,r)` è un punto, non un disco: i resti di Cauchy di
   `certify_f4_local.py`, `certify_local.py` e `certify_m0_s6.py` non
   sono validi come scritti.
2. `certify_f4_local.py` applica `laguerre_ad` una volta: usa il
   gradiente di \(f_1\), non di \(f_4\).
3. \(T_r\) somma i coefficienti compositi con segno: serve
   \(|A[r][l]|\).
4. La dominanza usa solo il termine \(j=r\) di \(D_t^r\); `yi` è
   centrato su `ylo`, non sul punto medio.
5. `certify_local.py` non riproduce `[0.5,1]` per la guardia `half`.
6. \(E_0\) senza \(r=0\); formula quadratica `M^j` invece di `M/R^j`.

Sono confermati anche i rilievi minori su `arb(-1,1)`, arrotondamenti,
hash dello shift locale e documentazione.

## Sonda sul caso peggiore \([0.199,0.2]\)

Con \(t_0=0.1995\), \(r=0.001\):

| quantità | valore |
|---|---:|
| \(f_4(t_0)\) puntuale | \(2.335937\cdot10^{-45}\) |
| massimo campionato sul bordo | \(7.429787\cdot10^{-45}\) (3.18×) |
| rettangolo `acb(arb(t0,r),arb(0,r))` | \(6.495\cdot10^{-4}\) (inutilizzabile) |
| somma assoluta di Taylor sul disco, \(K=20\) | \(7.429786889\cdot10^{-45}\) |

La somma assoluta di Taylor converge al vero supremo già a \(K=12\).
Con \(K=20\), \(h/r=0.5\):
\[
M(h/r)^{21}/(1-h/r)\approx7\cdot10^{-51}
<5.04\cdot10^{-46}.
\]
Quindi il compatto è riparabile con un **Taylor model complesso**:
coefficienti al centro, somma assoluta sul disco, coda geometrica.

## Piano

1. Taylor model per \(M\) nel compatto; rerun delle 190 celle.
2. Stesso schema per \(M_s\) e per \(M_k\) in `[0.2,1]`.
3. Correzioni deterministiche: gradiente 4 iterazioni, \(|A[r][l]|\),
   `yi` centrato, guardia `half`, \(E_0\) con \(r=0\), formula
   quadratica.
4. Rigenerare JSON/log, aggiornare i documenti, nuovo tag `v0.1.1`,
   nuovo audit.

## Domande

1. Per il Taylor model di \(M\), come certificare la coda della serie
   oltre i coefficienti calcolati? Basta un ratio test su \(K+10\)
   coefficienti più una coda geometrica, o serve un bound di Cauchy su
   un disco più grande?
2. Per \(M_k\), basta il Taylor model di \(1/M_k\) sul disco per
   ottenere sia il sup sia i coefficienti \(H_j\)?
3. Ordine: chiudere prima il compatto o prima `[0.2,1]`?
