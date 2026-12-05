# 13 — Certificato Arb di E_0

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Risultato

`scripts/certify_tail_e0.py` (Arb, `dps=250`) certifica
\[
E_0\le1.532129398974903\ldots\cdot10^{-6}
\qquad\text{su }[0.2,1],
\]
con intervallo di ampiezza \(2.9\cdot10^{-256}\). La coda \(n>7\) è
maggiorata da un bound crude \(<10^{-300}\). Il bound non cambia rispetto
alla stima SymPy+mpmath.

## I tre assert

1. **Grado:** per ogni \(n,j\), i polinomi \(P_{n,j},Q_{n,j}\) sono
   costruiti con razionali esatti e si verifica
   \(\deg P_{n,j}-\deg Q_{n,j}=j\).
2. **Denominatore:** con \(Y\) come intervallo Arb,
   \[
   b_{n,j}=|q_d|-\sum_{i<d}\frac{|q_i|}{Y^{d-i}},
   \]
   e si richiede `b.lower() > 0`. L'uso di \(Y\) come intervallo seleziona
   automaticamente l'estremo inferiore per i poteri negativi.
3. **Maggiorante:** con
   \[
   A=\sum_i\frac{|p_i|}{Y^{d_P-i}},
   \qquad
   B=\frac{A}{b}Y^j,
   \]
   si ha \(|P(y)|\le A y^{d_P}\) e \(|Q(y)|\ge b y^{d_Q}\) per \(y\ge Y\),
   quindi \(|P/Q|\le B(y/Y)^j\). Il calcolo usa `A.upper()`, `b.lower()`,
   `(Y**j).upper()`, `(-lambda*Y).exp().upper()`: nessun campionamento di
   \(y\).

## Coda \(n>7\)

Per \(n\ge8\) uso \(R_n\le2n^4\) e
\(|L_0R|\le2(d+\lambda)\max(|R|,|R'|)y^d\). Il bound risultante è
\(<10^{-300}\) per ogni \(r\le8\); il contributo alla somma è quindi
ininfluente.

## Prossimo passo

Costanti \(S_r^{(k)}\): propagazione intervallare reale a tratti su
\([0.2,1]\), verificando \(M_k>0\) su ogni intervallo (non solo agli
estremi), maggiorando \(H_j=(1/M_k)^{(j)}/j!\), e propagando \(E_k\)
includendo tutti i termini di convoluzione.

## Domande

1. La costruzione Arb di \(B\) è corretta, in particolare l'uso di \(Y\)
   come intervallo invece di estremi espliciti \(Y_{lo},Y_{hi}\)?
2. Il bound crude per \(n>7\) è accettabile, o conviene estendere il calcolo
   esatto a \(n=10\)?
3. Per le \(S_r^{(k)}\): suddivisione uniforme iniziale o adattiva fin
   dall'inizio?
