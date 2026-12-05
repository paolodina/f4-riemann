# 10 — Correzione dell'operatore e verifica della ricorrenza

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Hai ragione sull'operatore

\(d^r/dt^r\neq x^{-r}L_y^r\): il fattore \(1/x\) va derivato. L'operatore
esatto è
\[
D_t=\frac1xL,\qquad L=2y\frac{d}{dy},
\]
e, sui coefficienti, \(L=\frac12 d/dx\). Scrivendo
\[
D_t^r=\sum_{j=1}^r c_{r,j}(x)L^j,
\]
si ha
\[
c_{r+1,j}=\frac1x\bigl(Lc_{r,j}+c_{r,j-1}\bigr),
\qquad c_{1,1}=\frac1x.
\]
Per esempio
\[
D_t^2=x^{-2}L^2-\frac{1}{2x^3}L.
\]
I coefficienti \(c_{8,j}\) sono:
\[
c_{8,8}=x^{-8},\quad
c_{8,7}=-14x^{-9},\quad
c_{8,6}=\frac{189}{2}x^{-10},\quad
c_{8,5}=-\frac{1575}{4}x^{-11},
\]
\[
c_{8,4}=\frac{17325}{16}x^{-12},\quad
c_{8,3}=-\frac{31185}{16}x^{-13},\quad
c_{8,2}=\frac{135135}{64}x^{-14},\quad
c_{8,1}=-\frac{135135}{128}x^{-15}.
\]

## Bound ricalcolato

Applicando \(D_t^8=\sum_j c_{8,j}L^j\) a \(f_2(y)=4(8y-3)/(2y-3)e^{-3y}\) e
maggiorando ogni \(L^j f_2/8!\) a \(Y\):
\[
\frac{|D_t^8 f_2(Y)|}{8!}
\le4.71\cdot10^{18}e^{-3Y}
=1.53\cdot10^{-6}.
\]
Il termine \(j=8\) vale \(4.68\cdot10^{18}\), cioè le correzioni
dell'operatore sono meno dell'\(1\%\) del maggiorante. Quindi
\[
E_0\lesssim1.6\cdot10^{-6},\qquad
E_4\lesssim95\cdot1.6\cdot10^{-6}\approx1.5\cdot10^{-4}.
\]
I termini \(n\ge3\) sono \(<10^{-30}\) a \(Y\).

## Verifica della ricorrenza

`scripts/verify_tail_recurrence.py` confronta \(\delta_{k+1}\) con il membro
destro della ricorrenza, coefficiente per coefficiente, trattando
\(M_k=-(\log G_k)''\) come **serie** (non come costante). A \(t=0.2\):
discrepanza relativa massima \(<10^{-295}\), caso peggiore \(k=0\), \(r=0\).

## Piano

1. Verifica simbolica della propagazione dei coefficienti, inclusi i
   termini quadratici.
2. Bound uniformi di \(1/M_k\) e derivate su \([0.2,1]\): norma pesata
   \(\|\delta\|_R=\sum_r|\delta^{(r)}|R^r/r!\) oppure Cauchy su un disco
   complesso.
3. Bound iniziale rigoroso per \(\delta_0\) fino all'ordine 8, coda
   \(n>40\) inclusa.
4. Propagazione intervallare fino a \(E_4<1\), con margine esplicito.

## Domande

1. La ricorrenza per i coefficienti \(c_{r,j}\) e i valori \(c_{8,j}\) sono
   corretti?
2. Per la norma pesata, che raggio \(R\) conviene? Non conosciamo ancora un
   disco complesso libero da zeri di \(M_k\).
3. Il bound con la somma dei coefficienti a \(Y\) è accettabile, o conviene
   un Taylor model in \(y\) con resto esplicito?
