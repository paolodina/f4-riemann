# 32 — Gradiente uniforme sulla cella: condizione chiusa

## Implementazione

Per ogni cella \(I=[t_0-h,t_0+h]\), `certify_f4_local.py`:
1. calcola \(M_s=\sup_{|t-t_0|\le r}|s(t)|\) con la serie complessa;
2. per \(r=0,\dots,8\), calcola \(S_r(I)\) con Horner intervallare della
   serie di Taylor di \(s^{(r)}\) (ordine \(K+8\)) più il resto di Cauchy
   del troncamento, con raggio \(r=0.001\);
3. allarga a \(S_r(I)\pm T_r\), dove \(T_r<10^{-1000}\) è il bound
   uniforme della coda theta;
4. valuta il gradiente di \(f_4\) sulla box con l'AD intervallare;
5. usa
   \[
   \underline f_{4,N}(I)-R_K
   -\sum_{r=0}^{8}\sup_{B_I}\left|\frac{\partial f_4}{\partial s^{(r)}}\right|T_r>0,
   \]
   senza fattore 100.

## Risultati

- A \(t=0.02\): coda propagata \(1.63\cdot10^{-3400}\).
- Le 190 celle rieseguite: `fail=0`, minimo lower \(5.042761\cdot10^{-46}\).
- Il certificato `f4_compact_001_02.json` è rigenerato con i metadati
  del gradiente uniforme.

## Stato

Il claim \(f_4(s)>0\) su \([0,1]\) è chiuso nel modello di aritmetica
intervallare adottato (Arb/acb), salvo audit indipendente del codice e
dei bound. Resta la coda \(t\ge1\).
