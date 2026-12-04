# ASYMPTOTIC — Positività di `f4` per `t` grande

> **Stato (2026-12-03).** Bozza di lavoro, non ancora una dimostrazione
> completa. La via principale è ora quella diretta di §0 (polinomio `P4` per il
> termine `n=1`), che evita il problema tecnico delle derivate di `log(1-ρ)`.
> L'induzione sui logaritmi delle sezioni 4–5 resta come alternativa.
> Non presentare questo documento come risultato acquisito.
>
> **Aggiornamento 2026-12-04.** `P4>0` per `x≥√0.2` è certificato in Arb:
> 736 coefficienti shiftati, tutti positivi (minimo lower bound `4.135e19`),
> `scripts/export_p4_shift.py` (generatore) e `scripts/verify_p4_shift.py`
> (verificatore). Restano la coda `s-s_1` e il compatto
> `[0.01,0.2]`.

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
2. Chiudere la coda:
   - maggiorare la coda theta \(n>40\) (trascurabile);
   - bound intervallare uniforme del gradiente/Hessiana su \([0.2,1]\)
     (misure AD: primo ordine \(\le 9.15\cdot10^{-6}\));
   - bound crude per \(x\ge1\), con \(\varepsilon\) molto più piccolo.
3. Se possibile, abbassare `T` a `0.15` con lo stesso metodo di shift.
4. Collegare il lemma alla certificazione compatta `[0.01,0.2]`.
