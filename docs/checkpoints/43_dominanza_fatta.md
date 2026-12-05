# 43 — Dominanza [1,∞) fatta: la coda è chiusa

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

> **Nota (2026-12-04, dopo REVIEW_05).** Questo checkpoint fotografa lo
> stato *prima* della correzione dei gap matematici \(C_r\)/\(K\)/coda.
> I valori \(K=2.00137\cdot10^{64}\), coda \(2.4937\cdot10^{-779}\) e
> gli hash `df55688c…`/`f28d95d8…` sono superati: lo stato corrente
> (regola del prodotto con \((y/Y_1)^k\), \(U_S\) \(S\)-pesato, bound
> uniforme \(B_{\max}(\log y)^8\), fattore \((1+\varepsilon)^{15}\)) è
> nel checkpoint 44 e nei certificati rigenerati.

## Stato

La dominanza è stata rigenerata con l'operatore completo \(D_t^r\) e
`yi` centrato. Insieme ai certificati su \([0,0.01]\),
\([0.01,0.2]\), \([0.2,1]\), la catena copre ora \([0,\infty)\):

\[
f_4(s)(t)>0\qquad\forall t\ge0
\]

in modo **computer-assisted**; l'audit indipendente complessivo resta da
fare, come da piano.

Certificati all'epoca (superati; correnti in checkpoint 44):

| certificato | sha256 canonico | esito |
|---|---|---|
| `f_shift_all_030.json` | `10419755…` | \(N_k>0\), identità verificata |
| `f4_compact_001_02.json` | `bc8280f6…` | 190 celle, min lower `5.0427829e-46` |
| `f4_vector_02_1.json` | `73eb5d7d…` | 800 celle, max \(E_4=1.9892\cdot10^{-13}\) |
| `dominance_constants.json` | `df55688c…` | \(C_{\max}=6.2481\cdot10^{20}\), \(K=2.00137\cdot10^{64}\) |
| `dominance_cover.json` | `f28d95d8…` | 109 intervalli, max prodotto `2.5239e-67`; coda `2.4937e-779` |

## Metodo della dominanza

Per \(y=\pi e^{4x}\in[Y_1,1000]\), \(Y_1=\pi e^4\):

1. **Operatore completo.** Per ogni \(r\le8\):
   \[
   M_r=e^{5x-y}\sum_{j=1}^{r}|c_{r,j}(x)|\,|L^jP_1(y)|,
   \]
   con \(c_{r,j}\) in forma chiusa. La somma include tutti i \(j\),
   non solo \(j=r\); \(M_r\) è valutato sull'intervallo, non al centro.

2. **Finestra `yi`.** \(yi=\operatorname{arb}((y_{lo}+y_{hi})/2,
   (y_{hi}-y_{lo})/2)\), che copre tutto l'intervallo.

3. **Costanti esplicite.**
   - \(C_r\): somma dei bound di `term_bound`/`n_tail_bound` per
     \(n\ge2\), moltiplicata per \(e^{3Y_1}\); per \(r=0\) il rapporto
     diretto \(n^2(2n^2y-3)/(2y-3)e^{-(n^2-1)y}\).
   - \(U\): somma dei valori assoluti dei coefficienti di \(f_4\) sui
     jet in \([-1,1]\) (box `arb(0,1)`, non `arb(-1,1)`).
   - \(K=U\,A_{\max}^{16}\), \(A_{\max}=\max_r A_r\).
   - \(N_{4,00}=N_4(X_0,Y_0)>0\) dal certificato shiftato, usato come
     lower bound \(f_4(s_1)\ge e^{80x-16y}N_{4,00}/(2^{25}x^{52})\).

4. **Intervalli finiti.** 109 intervalli; per ciascuno
   \[
   16\varepsilon(1+\varepsilon)^{15}A/f_4(s_1)<1,
   \qquad \varepsilon=C_{\max}e^{-3y_{lo}}.
   \]

5. **Coda \(y\ge1000\).** Bound polinomiale con \(K\), monotonia di
   \(y^{144}(\log y)^{52}e^{-3y}\); valore \(2.4937\cdot10^{-779}\).

## Verifiche e test

- `check_dominance.py` ricostruisce \(C_r\), \(A_{\max}\), \(U\), \(K\),
  \(N_{4,00}\) dal codice e dallo shift (non si fida dei valori JSON),
  verifica copertura senza lacune, prodotti, coda e provenienza.
- `--tamper`: prodotti/coda alterati, lacune, hash delle costanti o
  dello shift errati vengono rifiutati.
- I cinque controlli richiesti sono coperti: operatore completo,
  finestre `yi`, costanti derivate, ratio test per tutti gli indici
  della coda, giunzione a \(y=1000\).
- Endpoint salvati a 60 cifre per rendere il ricalcolo del checker
  coerente.

## Cosa resta

1. Audit indipendente mirato alla coda (come raccomandato), poi audit
   complessivo.
2. Documentazione finale (README, STATUS, ASYMPTOTIC aggiornati).
3. Tag `v0.1.1`; `v0.1.0` resta congelato.
4. Nessuna implicazione nota verso RH.

## Domande per GPT

1. Confermi la derivazione delle costanti: \(C_r\) da
   `term_bound`/`n_tail_bound` per tutti i \(j\), \(U\) con la box
   \([-1,1]\), \(K=U A_{\max}^{16}\), \(N_{4,00}\) come lower?
2. Il bound della coda \(K\,2^{25}/N_{4,00}\,
   y^{144}(\log y)^{52}\) e la monotonia a \(y=1000\) sono accettabili
   come scritti?
3. Dopo l'audit mirato alla coda, procediamo con tag `v0.1.1` e audit
   complessivo, o vuoi altri controlli prima?
