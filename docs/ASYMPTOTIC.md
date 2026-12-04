# ASYMPTOTIC — Positività di `f4` per `t` grande

> **Stato (2026-12-04).** Documento **storico**: le sezioni 1–7 sono la
> derivazione asintotica sviluppata fino al 2026-12-03 e non lo stato
> corrente. La via principale è quella diretta di §0 (polinomio `P4` per il
> termine `n=1`), che evita il problema tecnico delle derivate di
> `log(1-ρ)`; l'induzione sui logaritmi delle sezioni 4–5 resta come
> alternativa. Per lo stato aggiornato vedi il blocco "chiusura" qui sotto,
> `README.md`, `docs/STATUS.md` e checkpoint 44.
>
> **Aggiornamento 2026-12-04.** `P4>0` per `x≥√0.2` è certificato in Arb:
> 736 coefficienti shiftati, tutti positivi (minimo lower bound `4.135e19`),
> `scripts/export_p4_shift.py` (generatore) e `scripts/verify_p4_shift.py`
> (verificatore). All'epoca restavano la coda `s-s_1` e il compatto
> `[0.01,0.2]`, ora chiusi (vedi blocco successivo).
>
> **Aggiornamento 2026-12-04 (chiusura).** La catena `[0,∞)` è completa:
> `[0,0.01]` con Taylor adattivo, `[0.01,0.2]` con il certificato
> compatto (`f4_compact_001_02.json`, minimo lower `5.042783e-46`),
> `[0.2,1]` con il certificato vettoriale (`f4_vector_02_1.json`, massimo
> `E4=1.989201e-13`), `[1,∞)` con la dominanza a operatore completo
> (`dominance_cover.json`, massimo prodotto `2.5239348418e-67`, coda
> `4.7273098688e-766`). Dopo REVIEW_05 la dominanza usa il bound
> puntuale \(C_k e^{-3y}(y/Y_1)^k\), il coefficiente \(S\)-pesato
> \(U_S\), il bound uniforme \(B_{\max}(\log y)^8\) e il fattore
> \((1+\varepsilon)^{15}\) nella coda. Vedi README, `STATUS.md`
> §4.18–4.19 e checkpoint 44. Le sezioni 1–7 restano come via
> alternativa storica; le frasi "resta la coda" o "resta il compatto"
> che vi compaiono sono superate da questo blocco.

## 0. Aggiornamento 2026-12-03: via diretta con `P4`

Il calcolo simbolico del solo termine `n=1`,

\[
s_1(t)=\pi(2y-3)e^{5x-y},
\]

dà

\[
f_4(s_1)=e^{80x-16y}P_4(x,y),
\qquad
P_4(x,y)=\frac{N(x,y)}{2^{25}x^{52}},
\]

dove `N` è un polinomio in `y` di grado 31, con 637 termini e coefficiente
leader

\[
2^{52}\pi^{16}x^7(4x-1)^{15}>0
\qquad (x>1/4).
\]

Il segno di `f4(s_1)` è quindi il segno di `N` (il denominatore è positivo).
Rapporto tra somma dei termini inferiori e termine leader, valutato
numericamente:

| `x` | `t=x^2` | `lower/lead` |
|---:|---:|---:|
| 0.447214 | 0.2 | 1.822 |
| 0.48 | 0.2304 | 0.944 |
| 0.50 | 0.25 | 0.695 |
| 0.55 | 0.3025 | 0.298 |
| 0.60 | 0.36 | 0.080 |
| 0.70 | 0.49 | 0.090 |
| 1.00 | 1 | 0.075 |
| 2.00 | 4 | 0.002 |

**Certificato (2026-12-04).** L'espansione

\[
N(X+u,\,Y+z),\qquad X=\sqrt{1/5},\quad Y=\pi e^{4X},
\]

ha 736 coefficienti in `u,z`; tutti i lower bound Arb sono strettamente
positivi, con minimo `4.135e19` (`scripts/export_p4_shift.py`, verificato da
`scripts/verify_p4_shift.py`). Quindi
`N(x,y)>0` per ogni `x≥X`, `y≥Y`. Poiché `y(x)=πe^{4x}≥Y` per `x≥X`, segue

\[
P_4(x,y(x))>0\qquad\forall x\ge\sqrt{1/5},
\]

cioè `f4(s_1)(t)>0` per ogni `t≥0.2`.

Il certificato è riproducibile: i 736 coefficienti shiftati esatti sono in
`results/certificates/p4_shift_coefficients.json` (6,5 MB), con schema
`p4-shift-coefficients` v1.0 e SHA-256
`be8f64d4a5b5a2e9bd354257fd7e20b2e2561f5d032cc6726f58ebc2181f95d2`.
Il verificatore controlla schema e hash **prima** di Arb; la verifica da file
dà gli stessi 736 coefficienti, 0 non positivi, minimo `4.135e19` in 0,41 s
(`results/logs/2026-12-04_verify_p4_shift_from_file.log`).

Quindi:

- per ogni `x≥√0.2` il polinomio è positivo per il certificato di shift;
- non serve più la dominanza del termine leader;
- resta solo la coda `s-s_1`.

La coda `s-s_1` è `O(e^{-3y})` rispetto a `s_1`; a `x=0.6`, `y≈34.6`, quindi
l'errore relativo è `~e^{-104}`, trascurabile rispetto al margine del polinomio.

Questa via sostituisce, come percorso principale, l'induzione sui logaritmi;
le sezioni 4–5 restano come alternativa e non sono più necessarie per la
soglia `T=0.2`.

## 1. Enunciato

**Teorema 1.1 (schema).** Sia `T = 1/5`. Per ogni `t ≥ T` e ogni `k ≥ 0`,
`f_k(t) > 0`. Inoltre, posto

\[
x=\sqrt t,\qquad y=\pi e^{4x},\qquad c_k=2^k,
\]

esistono funzioni `R_k` tali che

\[
\log f_k(t) = -c_k y + R_k(t),
\]

con, per opportune costanti `A_k, B_k, C_k > 0`,

\[
|R_k(t)|\le A_k x,\qquad
|R_k'(t)|\le \frac{B_k}{x},\qquad
|R_k''(t)|\le \frac{C_k}{x^3},
\]

e

\[
\frac{C_k}{c_k\,y\,(4x-1)}\le \rho_*<1.
\]

La conclusione `f_k>0` segue dall'identità `L[g] = -g^2(\log g)''`:
la condizione su `C_k` implica `(\log f_k)'' < 0`, quindi
`f_{k+1} = L[f_k] > 0`.

Il valore `T=0.2` è una scelta prudente; `T=0.15` è probabilmente raggiungibile
con stime più fini, `T=0.1` no con questo schema (il rapporto residuo/principale
sarebbe `≈0.84`).

## 2. Notazione

\[
s(t)=\Phi(\sqrt t),\qquad
\Phi(x)=\sum_{n\ge1}\varphi_n(x),\qquad
\varphi_n(x)=\pi n^2(2n^2y-3)e^{5x-n^2y}.
\]

Il termine `n=1` è

\[
s_1(t)=\varphi_1(x)=\pi(2y-3)e^{5x-y},
\]

e si scrive

\[
s(t)=s_1(t)\bigl(1+\varepsilon(t)\bigr),\qquad
\varepsilon(t)=\frac{s(t)-s_1(t)}{s_1(t)}.
\]

Infine

\[
L[g]=(g')^2-gg''=-g^2(\log g)''.
\]

## 3. Coda theta

**Lemma 3.1.** Per `x ≥ X = √(1/5)`, si ha

\[
|\varepsilon(t)|\le 33\,e^{-3y},
\qquad
|\varepsilon'(t)|,\ |\varepsilon''(t)|\le e^{-2y}.
\]

**Dimostrazione (schema).** Per `n ≥ 2`,

\[
\frac{\varphi_n}{\varphi_1}
=\frac{n^2(2n^2y-3)}{2y-3}\,e^{-(n^2-1)y}
\le 2n^4e^{-(n^2-1)y}.
\]

Poiché `n^2-1 ≥ 3(n-1)` e `n^4 ≤ 16\cdot 16^{n-2}`, la somma su `n≥2` è
maggiorata da

\[
33\,e^{-3y}\sum_{m\ge0}\bigl(16e^{-3y}\bigr)^m
\le 34\,e^{-3y},
\]

e per `x≥X` si ha `16e^{-3y}<1`. Le derivate si stimano termine a termine:
ogni derivazione introduce un fattore maggiorato da `4n^2y` (per `n` fissato),
e per `x≥X`, `y≥18`, il fattore `y^2e^{-3y}` è molto minore di `e^{-2y}`.
La verifica numerica dei rapporti \(|\rho^{(r)}|/|s_1^{(r)}|\) è in
`results/logs/2026-12-04_tail_ratios.log`; i bound espliciti su
\(\varepsilon'\) e \(\varepsilon''\) vanno ancora formalizzati. ∎

**Rapporti misurati (2026-12-04).** `scripts/check_tail_ratios.py` misura
\(|\rho^{(r)}|/|s_1^{(r)}|\), \(\rho=s-s_1\), a \(t=0.2\):

| \(r\) | rapporto |
|---:|---:|
| 0 | \(5.546\cdot10^{-24}\) |
| 1 | \(2.457\cdot10^{-23}\) |
| 2 | \(1.121\cdot10^{-22}\) |
| 3 | \(5.293\cdot10^{-22}\) |
| 4 | \(2.595\cdot10^{-21}\) |
| 5 | \(1.329\cdot10^{-20}\) |
| 6 | \(7.165\cdot10^{-20}\) |
| 7 | \(4.112\cdot10^{-19}\) |
| 8 | \(2.556\cdot10^{-18}\) |

A \(t=0.36\) il massimo scende a \(2.1\cdot10^{-39}\); a \(t=1\) a
\(4.2\cdot10^{-218}\). Il caso peggiore è quindi \(t=0.2\), \(r=8\).

**Bound intervallare su \([0.2,1]\) (2026-12-04).**
`scripts/verify_tail_ratios.py` certifica su 553 intervalli (passo \(10^{-3}\))
che
\[
|\rho^{(r)}|/|s_1^{(r)}|\le 10^{-15}\qquad(r=0,\dots,8),
\]
con massimo misurato \(3.489\cdot10^{-18}\). Il certificato è ancora parziale:
non include la coda theta \(n>40\) né il passaggio dal rapporto delle derivate
al contributo su \(f_4\).

**Amplificazione su \(f_4\) (misura).** A \(t=0.2\),
\[
|f_4(s)-f_4(s_1)|/|f_4(s_1)|\le 7.93\cdot10^{-16};
\]
a \(t=0.36\) si scende a \(1.1\cdot10^{-35}\), a \(t=1\) a
\(1.4\cdot10^{-211}\). Il certificato \(P_4\) dà positività; il margine
rispetto alla perturbazione va ancora quantificato esplicitamente.

**Stima perturbativa (AD, 2026-12-04).** `scripts/perturbation_bound.py`
calcola gradiente e Hessiana di \(f_4\) rispetto a \(s^{(0)},\dots,s^{(8)}\)
su una **box intervallare** \(s_1^{(j)}(1\pm\varepsilon)\), che copre tutto il
segmento \(s_1+\theta\rho\), \(\theta\in[0,1]\), non solo gli estremi.
Con \(\varepsilon=10^{-15}\), sul grid \(t=0.2,0.25,\dots,1\):
- errore relativo del primo ordine \(\le 9.51\cdot10^{-6}\) (massimo a
  \(t=1\));
- errore relativo del secondo ordine \(\le 1.00\cdot10^{-13}\).

Con un fattore di sicurezza 100 si resta sotto \(10^{-3}\). La box copre il
segmento per ogni \(t\), ma il grid è ancora puntuale in \(t\): restano la
copertura uniforme in \(x\) su \([0.2,1]\), il resto di ordine \(\ge3\)
dell'espansione AD e la coda theta \(n>40\).

**Via di propagazione logaritmica (2026-12-04).** La stima AD non è una
dimostrazione, ma suggerisce una via analitica più pulita. Sia
\[
g_k=f_k(s),\qquad G_k=f_k(s_1),\qquad \delta_k=\frac{g_k}{G_k}-1.
\]
Dall'identità, valida per \(G>0\) e \(g=G(1+\delta)\),
\[
L[G(1+\delta)]
=(1+\delta)^2L[G]+G^2\bigl[(\delta')^2-(1+\delta)\delta''\bigr],
\]
e da \(L[G_k]=G_{k+1}\), \(G_k^2/G_{k+1}=1/M_k\) con
\(M_k=-(\log G_k)''>0\), segue
\[
\delta_{k+1}=2\delta_k+\delta_k^2
+\frac{(\delta_k')^2-(1+\delta_k)\delta_k''}{M_k}.
\]
Ponendo
\[
E_k=\max_{0\le r\le 8-2k}\frac{|\delta_k^{(r)}|}{r!},
\]
la formula si propaga con costanti combinatorie esplicite. La ricorrenza è
verificata coefficiente per coefficiente da
`scripts/verify_tail_recurrence.py`, con \(M_k\) trattato come serie: a
\(t=0.2\) la discrepanza relativa massima è \(<10^{-295}\). I valori misurati
(`scripts/tail_propagation.py`, `dps=300`, `N_THETA=40`) sono:

| \(t\) | \(E_0\) | \(E_1\) | \(E_2\) | \(E_3\) | \(E_4\) | \(M_0\) |
|---:|---:|---:|---:|---:|---:|---:|
| 0.2 | \(1.81\cdot10^{-9}\) | \(5.35\cdot10^{-10}\) | \(4.20\cdot10^{-11}\) | \(6.44\cdot10^{-13}\) | \(7.93\cdot10^{-16}\) | 193.8 |
| 0.3 | \(6.89\cdot10^{-21}\) | \(1.80\cdot10^{-21}\) | \(1.25\cdot10^{-22}\) | \(1.70\cdot10^{-24}\) | \(1.87\cdot10^{-27}\) | 218.5 |
| 0.5 | \(3.47\cdot10^{-52}\) | \(7.01\cdot10^{-53}\) | \(3.75\cdot10^{-54}\) | \(3.98\cdot10^{-56}\) | \(3.45\cdot10^{-59}\) | 281.6 |
| 1 | \(1.61\cdot10^{-203}\) | \(1.75\cdot10^{-204}\) | \(5.10\cdot10^{-206}\) | \(2.95\cdot10^{-208}\) | \(1.42\cdot10^{-211}\) | 516.9 |

A \(t=0.2\), \(E_0\approx1.8\cdot10^{-9}\) e \(E_4\approx7.9\cdot10^{-16}\);
per \(t\ge0.2\) le norme decrescono di oltre un fattore \(10\) ogni \(0.05\)
in \(t\). Il margine rispetto a \(E_4<1\) è di circa quindici ordini di
grandezza; anche il solo \(E_0\) ne dà nove.

Restano due punti analitici:
1. un bound uniforme \(E_0\le E_0^\ast\) su \([0.2,1]\), cioè derivate fino
   all'ordine 8 di \(\delta_0=\rho/s_1\), con il rate \(e^{-3y}\) (più fine
   del \(e^{-2y}\) del Lemma 3.1; segue dallo stesso conto termine a termine,
   tenendo il fattore \(e^{-(n^2-1)y}\) anche dopo le derivazioni);
2. le costanti esplicite della ricorrenza per \(E_1,\dots,E_4\). Per
   controllare i coefficienti \(H_j=(1/M_k)^{(j)}/j!\) si può usare una norma
   di Taylor pesata
   \(\|\delta\|_R=\sum_r|\delta^{(r)}|R^r/r!\), oppure un bound di Cauchy
   per \(1/M_k\) su un disco complesso; la scelta dipende dalle costanti.

Per il punto 1 si scrive
\[
T_n[P]=2yP'+\Bigl(\frac52-2n^2y\Bigr)P,
\]
così \(L[P(y)e^{5x-n^2y}]=(T_nP)(y)e^{5x-n^2y}\). Attenzione però:
\(d/dt=(1/x)L\) con \(L=2y\,d/dy\), e le derivate di \(1/x\) non sono
trascurabili. L'operatore esatto è
\[
D_t^r=\sum_{j=1}^r c_{r,j}(x)L^j,\qquad
c_{r+1,j}=\frac1x\bigl(Lc_{r,j}+c_{r,j-1}\bigr),\quad c_{1,1}=\frac1x,
\]
dove \(L=(1/2)d/dx\) sui coefficienti \(c_{r,j}\). La soluzione è
\[
c_{r,j}=(-1)^{r-j}
\frac{(2r-j-1)!}{(r-j)!(j-1)!}\,
4^{-(r-j)}x^{-(2r-j)},
\]
verificata simbolicamente per \(r\le8\) da
`scripts/verify_operator_coefficients.py`. La forma chiusa si dimostra
anche per induzione: posto \(c_{r,j}=A_{r,j}x^{-(2r-j)}\), la ricorrenza
dà
\[
A_{r+1,j}=-\frac{2r-j}{2}A_{r,j}+A_{r,j-1},
\]
e la formula fattoriale la soddisfa per l'identità di Pascal, con
\(A_{r,r}=1\), \(A_{r,0}=0\). Dunque
\[
s_1^{(r)}=\sum_j c_{r,j}(x)(T_1^jP_0)(y)e^{5x-y},
\qquad
\rho^{(r)}=\sum_{n\ge2}\sum_j c_{r,j}(x)(T_n^jP_{n,0})(y)e^{5x-n^2y}.
\]
Il rapporto \(\rho^{(r)}/s_1^{(r)}\) è quindi una funzione esplicita di
\(y\), e il fattore \(e^{-(n^2-1)y}\le e^{-3y}\) per \(n\ge2\) dà il rate
richiesto.

**Bound uniforme di \(E_0\) (2026-12-04).** Per il punto 1, il termine
dominante è \(n=2\):
\[
f_2(y)=\frac{4(8y-3)}{2y-3}e^{-3y}.
\]
Applicando l'operatore esatto \(D_t^8=\sum_{j=1}^8c_{8,j}(x)L^j\) e
maggiorando ogni \(L^j f_2/8!\) con la somma dei valori assoluti a \(Y\),
si ottiene
\[
\frac{|D_t^8 f_2(Y)|}{8!}
\le 4.71\cdot10^{18}\,e^{-3Y}.
\]
Il termine \(j=8\) vale \(4.68\cdot10^{18}\), quindi le correzioni
dell'operatore contribuiscono meno dell'\(1\%\). Segue
\[
\frac{|\delta_0^{(8)}(Y)|}{8!}\le1.53\cdot10^{-6}.
\]
Lo stesso bound vale per ogni \(y\ge Y\). Per ogni \(n,j\) si ha
\(T_n^jR_n=P_{n,j}/Q_{n,j}\) con
\(\deg P_{n,j}-\deg Q_{n,j}=j\): infatti, se \(R=P/Q\) e
\(L_0[R]=2yR'-2\lambda yR\), allora
\[
L_0[R]=\frac{2y(P'Q-PQ')-2\lambda yPQ}{Q^2},
\]
e il termine \(-2\lambda yPQ\) ha grado \(d_P+d_Q+1\), strettamente
maggiore del termine derivativo \(d_P+d_Q\); quindi il nuovo numeratore ha
grado \(d_P+d_Q+1\), il denominatore \(2d_Q\), e la differenza di grado
aumenta di \(1\). Partendo da \(d=0\) per \(R_n\), dopo \(j\) applicazioni
\(d=j\). Il denominatore è separato da zero:
\(Q_{n,j}(y)\ge b_{n,j}y^{d_Q}\) per \(y\ge Y\), con \(b_{n,j}>0\)
verificato dalla somma dei coefficienti a \(Y\). Il maggiorante a \(Y\) dà
\[
\left|\frac{P_{n,j}}{Q_{n,j}}(y)\right|
\le B_{n,j}\Bigl(\frac{y}{Y}\Bigr)^j.
\]
Poiché \(j/(n^2-1)\le8/3<Y\) (il massimo è \(n=2\), \(j=8\)), la funzione
\(y^je^{-(n^2-1)y}\) è decrescente su \(y\ge Y\), quindi il massimo è a
\(Y\). Il bound è quindi uniforme. La versione intervallare
`scripts/certify_tail_e0.py` (Arb, `dps=250`) certifica
\[
E_0\le1.532129398\ldots\cdot10^{-6}\qquad\text{su }[0.2,1],
\]
con intervallo di ampiezza \(2.9\cdot10^{-256}\). La coda \(n>7\) è
maggiorata usando
\[
R_n(y)=n^4+\frac{3n^2(n^2-1)}{2y-3},
\qquad
R_n^{(m)}(y)=(-1)^m\frac{3n^2(n^2-1)2^mm!}{(2y-3)^{m+1}}
\quad(m\ge1).
\]
L'operatore \(L_0=2y\,d/dy-2\lambda y\) si espande in derivate ordinarie,
\(L_0^j=\sum_m a_{j,m}(y)d^m/dy^m\), con
\(a_{j+1,m}=2ya'_{j,m}-2\lambda ya_{j,m}+2ya_{j,m-1}\). Ogni termine
\(|a_{j,m}||R_n^{(m)}|e^{-\lambda y}\) è decrescente su \(y\ge Y\)
(\(\lambda\ge63\) per \(n\ge8\)), quindi il massimo è a \(Y\). La monotonia
è certificata da assert per ogni \((j,m,n)\):
\(d/Y-2q/(2Y-3)-\lambda<0\) e \(d/Y-\lambda<0\), dove \(d=\deg a_{j,m}\),
\(q=m+1\) (per \(m=0\), \(d=0\), \(q=1\)); la seconda disuguaglianza implica
la negatività della derivata logaritmica per ogni \(y\ge Y\), perché
\(d/y\le d/Y\). L'identità \(L_0^j=\sum_m a_{j,m}D^m\) è verificata
simbolicamente su \(y^k\) per \(j\le8\). Il risultato è \(<10^{-485}\) per
\(n=8,\dots,20\). La coda \(n\ge21\) è coperta da un ratio test esplicito:
\(T_{n+1}\le T_n/2\) per \(n=21,\dots,30\) (verificato per ogni \(r\le8\)),
quindi \(T_{n\ge21}\le2T_{21}\). Il log riporta anche i contributi per ogni
\((j,m)\) a \(n=8\), \(r=8\). I tre assert sono verificati
termine per termine: grado relativo \(j\), \(b_{n,j}>0\), costruzione
algebrica del maggiorante. La stima precedente
(`scripts/tail_e0_bound.py`, SymPy + mpmath) dà lo stesso valore; il
contributo \(n\ge3\) a \(r=8\) è \(2.3\cdot10^{-43}\). Il controllo
indipendente dell'operatore \(c_{r,j}\) contro la serie differenziata
direttamente in \(t\), a \(t=0.2\), dà una differenza relativa
\(1.3\cdot10^{-18}\).

Per il punto 2, i
coefficienti \(H_j^{(k)}=(1/M_k)^{(j)}/j!\) a \(t=0.2\) danno, agli ordini
richiesti dai singoli stadi,
\[
S_6^{(0)}\approx8.7,\quad S_4^{(1)}\approx0.19,\quad
S_2^{(2)}\approx0.026,\quad S_0^{(3)}\approx0.0013,
\qquad
S_r^{(k)}=\sum_i(i+2)(i+1)|H_{r-i}^{(k)}|.
\]
Per il primo passo \(E_0\to E_1\), posto
\(e_k(r)=|\delta_k^{(r)}|/r!\) e \(h=1/M_0\),
\(H_k=h^{(k)}/k!\), la ricorrenza
\[
\delta_1=2\delta_0+\delta_0^2+
\frac{(\delta_0')^2-(1+\delta_0)\delta_0''}{M_0}
\]
dà, termine per termine e per \(r\le6\),
\[
e_1(r)\le2e_0(r)
+\sum_{i=0}^r e_0(i)e_0(r-i)
+\sum_{i=0}^r(i+1)(r-i+1)e_0(i+1)e_0(r-i+1)
\]
\[
+\sum_{j=0}^r(j+2)(j+1)e_0(j+2)|H_{r-j}|
+\sum_{i+j+k=r}e_0(i)(j+2)(j+1)e_0(j+2)|H_k|.
\]
Con \(e_0\le E_0\) segue
\[
E_1\le2E_0+E_0S_6^{(0)}
+\bigl(7+84+882\bigr)E_0^2,
\qquad
S_r^{(0)}=\sum_{j=0}^r(j+2)(j+1)|H_{r-j}|,
\]
dove \(7=\sum_{i=0}^6 1\), \(84=\sum_{i=0}^6(i+1)(7-i)\) e
\(882=(r+1)\max_{j\le6}(j+2)(j+1)\sum_{k=0}^6|H_k|\) è una stima crude
del termine \(\delta_0h\delta_0''\). Le costanti misurate da `scripts/check_m0_s6.py` decrescono da
\(S_6=8.70\), \(S_4=0.74\) a \(t=0.2\) fino a \(S_6=0.27\), \(S_4=0.13\)
a \(t=1\). La versione **uniforme** è certificata da
`scripts/certify_m0_s6.py` con Cauchy complesso: si copre \([0.2,1]\) con
14 dischi di raggio \(0.155\) su cui \(M_0\neq0\) (verificato in `acb`),
si usa un raggio interno \(r_{\mathrm{eff}}=0.12\), e si ottiene
\[
S_6^{(0)}\le4963,\qquad S_4^{(0)}\le71.4,\qquad S_2^{(0)}\le1.02,
\]
con \(\sup|1/M_0|\le5.05\cdot10^{-3}\). Quindi
\[
E_1\le(2+S_6^{(0)})E_0+1.35\cdot10^{-8}
\approx7.61\cdot10^{-3}<1.
\]
Il primo passo è certificato; il margine è circa \(130\). Il certificato
calcola \(E_1(r)\) per ogni \(r=0,\dots,6\) e prende il massimo: il caso
peggiore è \(r=6\), quindi il quadratico valutato a \(r=6\) maggiora tutti
gli ordini.

Poiché \(f_4(s)=f_4(s_1)(1+\delta_4)\) e \(f_4(s_1)>0\) per il certificato
\(P_4\), la disuguaglianza \(E_4<1\) implica \(|\delta_4|<1\) e quindi
\(f_4(s)>0\). È questo che rende la catena \(E_0\to\cdots\to E_4\) una
prova di positività per la funzione completa.

**Certificato locale su \([0.5,1]\) (2026-12-04).** Parametrizzando il bound
\(E_0\) con \(t_{\min}=0.5\) si ottiene \(E_0\le8.41\cdot10^{-52}\). Con
una serie di Taylor complessa di ordine 8 per \(G_k=f_k(s_1)\) e
\(M_k=-(\log G_k)''\), e Cauchy su 11 dischi `acb` che coprono
\([0.5,1]\), si certifica la catena completa:
\[
E_1\le7.93\cdot10^{-48},\quad
E_2\le3.89\cdot10^{-46},\quad
E_3\le8.70\cdot10^{-46},\quad
E_4\le1.74\cdot10^{-45}.
\]
I bound usati sono
\(\sup|1/M_0|\le3.44\cdot10^{-3}\),
\(\sup|1/M_1|\le1.72\cdot10^{-3}\),
\(\sup|1/M_2|\le8.58\cdot10^{-4}\),
\(\sup|1/M_3|\le4.29\cdot10^{-4}\).
Quindi \(f_4(s)>0\) su \([0.5,1]\), non solo \(f_4(s_1)>0\). Questa è la
cella facile, che valida l'implementazione.

**Cella decisiva \([0.2,0.21]\) (2026-12-04).** Con un disco centrato in
\(0.205\), \(r_{\mathrm{big}}=0.2\), \(r_{\mathrm{eff}}=0.19\) (il disco
resta nel semipiano destro: \(0.205-0.2=0.005>0\)), si certifica
\[
E_0\le1.532\cdot10^{-6},\quad
E_1\le6.47\cdot10^{-4},\quad
E_2\le6.21\cdot10^{-3},
\]
\[
E_3\le1.45\cdot10^{-2},\quad
E_4\le2.99\cdot10^{-2}<1.
\]
Quindi \(f_4(s)>0\) anche su \([0.2,0.21]\), con margine \(\approx33\).
Il log riporta versioni, commit, centri e raggi dei dischi, enclosure di
\(M_k\) e \(1/M_k\), copertura e contributi lineari/quadratici per ogni
\(r\).

**Copertura completa di \([0.2,1]\) (2026-12-04).** Le celle
\([0.2,0.21]\), \([0.21,0.22]\), \([0.22,0.23],\dots,[0.49,0.5]\) e
\([0.5,1]\) coprono \([0.2,1]\) senza lacune. Tutte chiudono con
\(E_4<1\); il massimo è nella prima cella:

| cella | \(E_4\) massimo |
|---|---:|
| \([0.2,0.21]\) | \(2.99\cdot10^{-2}\) |
| \([0.21,0.22]\) | \(1.64\cdot10^{-4}\) |
| \([0.22,0.23]\) | \(7.44\cdot10^{-6}\) |
| \([0.3,0.31]\) | \(6.20\cdot10^{-16}\) |
| \([0.4,0.41]\) | \(2.08\cdot10^{-30}\) |
| \([0.49,0.5]\) | \(5.56\cdot10^{-46}\) |
| \([0.5,1]\) | \(1.74\cdot10^{-45}\) |

Il massimo globale è \(E_4\le2.99\cdot10^{-2}<1\). Poiché su ogni cella
\(f_4(s)=f_4(s_1)(1+\delta_4)\) con \(f_4(s_1)>0\) e \(|\delta_4|\le E_4\),
segue
\[
f_4(s)(t)>0\qquad\forall t\in[0.2,1].
\]
La coda asintotica è quindi certificata; all'epoca restava il compatto
\([0.01,0.2]\), ora chiuso dal certificato `f4_compact_001_02.json`
(vedi blocco in testa).

**Stadi successivi.** Con il bound uniforme \(S_6^{(0)}\le4963\), il primo
passo è certificato. Per \(E_1\to E_2\) servirà \(S_4^{(1)}\), per
\(E_2\to E_3\) \(S_2^{(2)}\), per \(E_3\to E_4\) \(S_0^{(3)}\), tutti
uniformi. I valori puntuali a \(t=0.2\) sono
\(S_4^{(1)}\approx0.19\), \(S_2^{(2)}\approx0.026\),
\(S_0^{(3)}\approx0.0013\), ma non sono ancora certificati. Un prodotto
ingenuo con il bound uniforme \(S_6^{(0)}\le4963\) e i valori puntuali
successivi darebbe \(E_4\approx0.07<1\); usando per tutti gli stadi i
bound uniformi di \(M_0\) si otterrebbe invece \(E_4>1\). La catena va
quindi chiusa con bound uniformi specifici per \(M_1,M_2,M_3\), oppure
sfruttando il profilo decrescente di \(E_1(t)\). La stima AD resta un
controllo indipendente, non un certificato.

## 4. Induzione

**Definizione 4.1.** Per `c>0` e `A,B,C>0`, sia `\mathcal C(c,A,B,C)` la
classe delle funzioni `g>0`, `C^2`, tali che, per `x≥X`,

\[
\log g=-cy+R,\qquad
|R|\le Ax,\quad |R'|\le \frac Bx,\quad |R''|\le \frac C{x^3},
\qquad
\frac{C}{c\,y\,(4x-1)}\le\rho_*<1.
\]

**Lemma 4.2 (preservazione).** Se `g∈\mathcal C(c,A,B,C)` con `c≥1`, allora
`L[g]>0` e `\log L[g]∈\mathcal C(2c,A',B',C')`, con costanti esplicite
`A',B',C'` della forma

\[
A'\le 2A+K_A,\qquad B'\le 2B+K_B,\qquad C'\le 2C+K_C+K_\rho,
\]

dove `K_A,K_B,K_C` vengono dai termini `4x` e `\log M`, e `K_\rho` dal termine
`\log(1-\rho)`, `\rho=R''/M`, `M=cy(4x-1)/x^3`.

**Dimostrazione (schema).** Posto `M=cy(4x-1)/x^3>0`,
`(\log g)''=-M+R''`, quindi

\[
L[g]=g^2(M-R'')>0
\]

perché `|R''|/M\le\rho_*<1`. Inoltre

\[
\log L[g]
=2\log g+\log(M-R'')
=-2cy+R_+,
\]

con

\[
R_+=2R+4x+\log\!\left(\frac{c\pi(4x-1)}{x^3}\right)
+\log(1-\rho).
\]

Le derivate di `4x`, di `\log(c\pi(4x-1)/x^3)` e di `\log(1-\rho)` si
maggiorano su `x≥X`; il punto delicato è `\log(1-\rho)`, perché `\rho` dipende
da `y` e le sue derivate non sono esponenzialmente piccole. A `T=0.2` il
contributo è dell'ordine di `K_\rho x^{-3}` con `K_\rho` confrontabile a
`K_C`; per questo la verifica numerica delle costanti è parte essenziale della
dimostrazione.

La ricorsione per le costanti è

\[
C_{k+1}\le 2C_k+K_C+K_\rho,
\qquad c_{k+1}=2c_k.
\]

Quindi

\[
C_k\le 2^k(C_0+K_C+K_\rho)-(K_C+K_\rho),
\qquad
\frac{C_k}{c_k\,y(4x-1)}
\le \frac{C_0+K_C+K_\rho}{y(4x-1)}.
\]

A `T=0.2`, con `K_C\le1.788` e la stima preliminare `K_\rho\le3.30`, il membro
destro è `≈0.512<1`. Il valore `K_\rho` va però ricalcolato al punto fisso
`\rho\approx0.51`, non a `\rho_0\approx0.17`; la verifica rigorosa deve
risolvere questo punto fisso. ∎

## 5. Caso base

Per `s_1`,

\[
\log s_1=5x-y+\log\pi+\log(2y-3)
=9x-y+2\log\pi+\log(2-3/y),
\]

quindi

\[
R_0:=9x+2\log\pi+\log(2-3/y).
\]

La coda modifica `R_0` di `\log(1+\varepsilon)`, esponenzialmente piccolo
(Lemma 3.1), e non cambia le costanti in modo significativo.

A `T=0.2` (`x=0.4472136`, `y=18.794876`) lo script archiviato
`scripts/archive/check_asymptotic_constants.py` dà:

| Quantità | Valore |
|---|---:|
| `R_0` | `6.9244` |
| `|R_0'| x` | `≤ 4.674` |
| `|R_0''| x^3` | `≤ 2.505` |
| `K_C = |(\log M)''| x^3` | `≤ 1.788` |
| `K_\rho = |(\log(1-\rho_0))''| x^3` | `≤ 3.30` |
| `\rho_0 = C_0/(y(4x-1))` | `0.169` |
| `(C_0+K_C)/(y(4x-1))` | `0.290` |
| `(C_0+K_C+K_\rho)/(y(4x-1))` | `0.512` |
| coda `33e^{-3y}` | `1.07e-23` |

I valori `R''/M` osservati sulla valutazione diretta sono `0.16` a `t=0.2`,
`0.07` a `t=0.3`, `0.025` a `t=0.5`, `0.005` a `t=1`: il margine cresce con
`t`, come atteso.

## 6. Conseguenza

> **Nota (2026-12-04).** Sezione storica. La stima della coda
> `s-s_1` e il compatto `[0.01,0.2]` sono ora chiusi dai certificati
> citati nel blocco in testa; le frasi al futuro qui sotto vanno lette
> come piano di lavoro del 2026-12-03.

Il certificato di §0 dà `f4(s_1)(t)>0` per ogni `t≥0.2`. Per ottenere
`f4(s)(t)>0` serve ancora la stima della coda `s-s_1` (Lemma 3.1 e derivate
fino all'ordine 8). Una volta chiusa, si avrà

\[
f_4(t)>0\qquad \forall t\ge 0.2.
\]

Insieme alla certificazione (ancora da auditare) su `[0,0.01]`, resta il solo
intervallo compatto

\[
[0.01,\,0.2].
\]

Questo è esattamente il vecchio obiettivo "Parte A" del dossier, ma ora con una
motivazione indipendente: la coda `t≥0.2` sarebbe dimostrata analiticamente,
non solo certificata numericamente.

## 7. Lavoro residuo

1. **[fatto 2026-12-04]** Certificare `P_4>0` per `x≥√0.2` (736 coefficienti,
   minimo lower bound `4.135e19`).
2. Chiudere la coda con la propagazione logaritmica:
   - **[fatto 2026-12-04]** bound uniforme
     \(E_0\le1.532\cdot10^{-6}\) su \([0.2,1]\), certificato Arb
     (`certify_tail_e0.py`), coda \(n>7\) inclusa;
   - **[fatto 2026-12-04]** \(S_r^{(0)}\) uniformi via Cauchy complesso
     (`certify_m0_s6.py`): \(S_6\le4963\), \(E_1\le7.61\cdot10^{-3}<1\);
   - proseguire con \(E_1\to E_2\to E_3\to E_4\), usando le costanti
     \(S_r^{(k)}\) per \(M_k\); il margine del primo passo è circa \(130\);
   - maggiorare la coda theta \(n>40\) (trascurabile anche alle derivate
     richieste).
   La stima AD resta come controllo indipendente: primo ordine
   \(\le9.51\cdot10^{-6}\), secondo ordine \(\le1.00\cdot10^{-13}\) sul grid.
3. Se possibile, abbassare `T` a `0.15` con lo stesso metodo di shift.
4. Collegare il lemma alla certificazione compatta `[0.01,0.2]`.
