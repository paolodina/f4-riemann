# 09 — Checkpoint: propagazione logaritmica della coda

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Stato

- La review 00 è chiusa: generatore SymPy e verificatore Arb separati,
  overlap della coda a \(10^{-12}\), assert sul disco di Taylor, etichette AD
  corrette.
- La stima AD non è una dimostrazione: dà primo e secondo ordine, ma non il
  resto di ordine \(\ge3\) né la copertura uniforme in \(x\).
- Correzione al punto 08: il «margine del 7%» non era un numero certificato.
  Il certificato \(P_4\) dà solo \(N>0\) (minimo coefficiente \(4.1\cdot10^{19}\)):
  non ne segue un margine relativo del 7%. Quel numero va ignorato.

## Via nuova: propagazione logaritmica

Scrivo
\[
g_k=f_k(s),\qquad G_k=f_k(s_1),\qquad \delta_k=\frac{g_k}{G_k}-1.
\]
Vale l'identità
\[
L[G(1+\delta)]
=(1+\delta)^2L[G]+G^2\bigl[(\delta')^2-(1+\delta)\delta''\bigr].
\]
Poiché \(L[G_k]=G_{k+1}\) e \(G_k^2/G_{k+1}=1/M_k\) con
\(M_k=-(\log G_k)''>0\),
\[
\delta_{k+1}=2\delta_k+\delta_k^2+
\frac{(\delta_k')^2-(1+\delta_k)\delta_k''}{M_k}.
\]
La norma giusta sembra quella dei coefficienti di Taylor:
\[
E_k=\max_{0\le r\le 8-2k}\frac{|\delta_k^{(r)}|}{r!}.
\]
A \(t=0.2\) (`scripts/tail_propagation.py`, `dps=300`, `N_THETA=40`):

| \(k\) | \(M_k\) | \(E_k\) |
|---:|---:|---:|
| 0 | 193.8 | \(1.81\cdot10^{-9}\) |
| 1 | 385.3 | \(5.35\cdot10^{-10}\) |
| 2 | 769.8 | \(4.20\cdot10^{-11}\) |
| 3 | 1538.5 | \(6.44\cdot10^{-13}\) |
| 4 | 3076.2 | \(7.93\cdot10^{-16}\) |

A \(t=0.3\): \(E_0=6.9\cdot10^{-21}\), \(E_4=1.9\cdot10^{-27}\). A \(t=1\):
\(E_0=1.6\cdot10^{-203}\), \(E_4=1.4\cdot10^{-211}\). Il caso peggiore è
\(t=0.2\).

## Bound esplicito (stima)

Per \(\delta_0=\rho/s_1\), il termine \(n=2\) è
\[
f_2(y)=\frac{4(8y-3)}{2y-3}e^{-3y}.
\]
Maggiorando i coefficienti di \(L_y^r f_2/r!\) con la somma dei valori
assoluti a \(Y=\pi e^{4\sqrt{0.2}}\):
\[
\frac{|L_y^8 f_2(Y)|}{8!}e^{3Y}\le7.49\cdot10^{15},
\qquad
\frac{|\delta_0^{(8)}(Y)|}{8!}
\le X^{-8}\cdot7.49\cdot10^{15}\cdot e^{-3Y}
\approx1.4\cdot10^{-6}.
\]
I termini \(n\ge3\) sono \(<10^{-35}\) a \(Y\) (il fattore
\(e^{-8Y}\approx10^{-65}\) domina anche le derivate). Per la ricorrenza, i
coefficienti \(H_j^{(k)}=(1/M_k)^{(j)}/j!\) a \(t=0.2\) danno, agli ordini
richiesti dai singoli stadi,
\[
S_r^{(k)}=\sum_i(i+2)(i+1)|H_{r-i}^{(k)}|,
\qquad
S_6^{(0)}\approx8.7,\ S_4^{(1)}\approx0.19,\ S_2^{(2)}\approx0.026,\ S_0^{(3)}\approx0.0013.
\]
L'amplificazione lineare è
\((2+S_6^{(0)})(2+S_4^{(1)})(2+S_2^{(2)})(2+S_0^{(3)})\approx95\), quindi
\[
E_4\lesssim95\cdot1.4\cdot10^{-6}\approx1.4\cdot10^{-4}\ll1.
\]

## Domande

1. L'identità e la ricorrenza sono corrette? La norma \(E_k\) sui
   coefficienti di Taylor è quella giusta, o conviene una norma pesata con
   \(M_k\)?
2. I coefficienti \(H_j=(1/M_k)^{(j)}/j!\) crescono con \(j\) (a \(k=0\):
   \(H_0=5.2\cdot10^{-3}\), \(H_7=5.8\)). C'è un modo pulito di maggiorarli
   uniformemente su \([0.2,1]\), o conviene stimare direttamente
   \((\delta''/M)^{(r)}/r!\) con una norma che includa \(M\)?
3. Esiste in letteratura un lemma di propagazione per \(L[G(1+\delta)]\)
   (Laguerre–Pólya, sign regularity) che eviti i bound espliciti su \(H_j\)?
4. Il punto delicato resta \(E_0\): il termine \(n=2\) dà \(1.4\cdot10^{-6}\)
   a \(Y\), ma va reso uniforme in \(y\). Conviene dimostrare la monotonia in
   \(y\) di \(L_y^r f_n/r!\), o passare a un bound intervallare su
   \([Y,\infty)\) con coda geometrica?
5. Per il compatto \([0.01,0.2]\): a \(t=0.01\), \(y=4.78\) e
   \(e^{-3y}=6\cdot10^{-7}\). La propagazione logaritmica resta valida, ma le
   costanti peggiorano; conviene trattarlo con lo stesso schema o serve un
   metodo diverso (Taylor model locale, suddivisione fine)?
