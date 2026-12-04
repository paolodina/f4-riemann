# MATHEMATICS — Positività del quarto iterato di Laguerre del kernel theta di Riemann

> **Aggiornamento 2026-12-03.** Stato consolidato, verifiche e correzioni:
> [`STATUS.md`](STATUS.md). Le certificazioni riprodotte coprono `[0,0.01]`; il
> claim su `[0.01,0.2]` è risultato non supportato.

## 1. Obiettivo matematico

L'obiettivo della ricerca è studiare la validità della proprietà:

\[
\boxed{f_4(t)>0\qquad \forall t>0}
\]

dove \(f_4\) è il quarto iterato dell'operatore di Laguerre applicato alla funzione

\[
s(t)=\Phi(\sqrt t).
\]

Il problema riguarda quindi la positività di una particolare trasformazione differenziale del kernel theta di Riemann.

La positività globale di \(f_4\) non è stata ancora dimostrata.

---

## 2. Kernel theta di Riemann

La funzione di partenza è:

\[
\Phi(x)=
\sum_{n=1}^{\infty}
\pi n^2
\left(2\pi n^2e^{4x}-3\right)
e^{5x-\pi n^2e^{4x}}.
\]

Questa è una rappresentazione del kernel theta di Riemann.

La funzione soddisfa:

\[
\Phi(-x)=\Phi(x).
\]

Inoltre è analitica nella striscia \(|Im x|<\pi/8\) (e nelle strisce traslate
di \(\pi/4\)); la serie è lacunare in \(q=e^{-\pi e^{4x}}\) e la frontiera
della striscia è una frontiera naturale (teorema di Fabry). **Non** è una
funzione intera.

Di conseguenza ammette uno sviluppo di Taylor:

\[
\Phi(x)=
\sum_{j=0}^{\infty}
\frac{\Phi^{(2j)}(0)}{(2j)!}x^{2j}.
\]

Introducendo:

\[
s(t)=\Phi(\sqrt t),
\]

si ottiene una funzione analitica in \(t\) nel disco \(|t|<\pi^2/64\)
(la singolarità più vicina è \(t=-\pi^2/64\)); **non** è intera in \(t\).

\[
s(t)=\sum_{j=0}^{\infty}a_jt^j,
\]

con coefficienti:

\[
\boxed{
a_j=\frac{\Phi^{(2j)}(0)}{(2j)!}
}
\]

I certificati usano raggi massimi \(0.09\) (main), \(0.04\) (near-zero) e
\(0.03\) (scan), tutti sotto \(\pi^2/64\approx0.1542\): la correzione non ne
altera la validità.

Questa rappresentazione è fondamentale per la strategia computazionale adottata.

---

## 3. Derivazione delle funzioni theta

Per calcolare le derivate di \(\Phi\), si introduce:

\[
y=\pi n^2e^{4x}.
\]

Il singolo termine della serie può essere scritto come:

\[
\pi n^2e^{5x}(2y-3)e^{-\pi n^2e^{4x}}.
\]

Definiamo i polinomi \(Q_k(y)\) mediante:

\[
\Phi^{(k)}(x)=
\sum_{n=1}^{\infty}
\pi n^2 e^{5x-\pi n^2e^{4x}}Q_k(y).
\]

La condizione iniziale è:

\[
Q_0(y)=2y-3.
\]

Poiché:

\[
\frac{dy}{dx}=4y,
\]

la derivazione di un termine produce la ricorrenza:

\[
\boxed{
Q_{k+1}(y)=4yQ_k'(y)+(5-4y)Q_k(y)
}
\]

I primi polinomi sono:

\[
Q_0(y)=2y-3,
\]

\[
Q_1(y)=-8y^2+30y-15.
\]

Questa ricorrenza permette di calcolare le derivate di ordine arbitrario senza derivare simbolicamente l'intera serie theta a ogni passaggio.

In particolare:

\[
\Phi^{(2j)}(0)=
\sum_{n=1}^{\infty}
\pi n^2 e^{-\pi n^2}
Q_{2j}(\pi n^2).
\]

Pertanto:

\[
\boxed{
a_j=
\frac{1}{(2j)!}
\sum_{n=1}^{\infty}
\pi n^2e^{-\pi n^2}
Q_{2j}(\pi n^2)
}
\]

Questa formula è utilizzata per generare i coefficienti della serie di Taylor di \(s\).

---

## 4. Operatore di Laguerre

Si definisce l'operatore:

\[
\boxed{
L[g]=(g')^2-gg''
}
\]

dove le derivate sono rispetto alla variabile \(t\).

Una proprietà utile, quando \(g\) è positiva, è:

\[
L[g]=-g^2(\log g)''.
\]

Di conseguenza:

\[
L[g]\geq0
\]

equivale alla concavità di \(\log g\), purché \(g>0\).

Questa interpretazione collega l'operatore di Laguerre alla log-concavità.

## 5. Iterati dell'operatore

Si definiscono ricorsivamente:

\[
f_0(t)=s(t),
\]

\[
f_{k+1}(t)=L[f_k](t).
\]

Esplicitamente:

\[
f_1=(s')^2-ss'',
\]

\[
f_2=(f_1')^2-f_1f_1'',
\]

\[
f_3=(f_2')^2-f_2f_2'',
\]

\[
\boxed{
f_4=(f_3')^2-f_3f_3''
}
\]

Il problema principale consiste nel verificare:

\[
f_4(t)>0
\]

per ogni \(t>0\).

È importante osservare che la positività di \(f_k\) non segue automaticamente dalla positività di \(f_{k-1}\).

Ogni iterazione richiede un controllo ulteriore della struttura differenziale.

---

## 6. Serie di Taylor degli iterati

Supponiamo di avere:

\[
g(t)=\sum_{j=0}^{\infty}c_jt^j.
\]

Le derivate sono:

\[
g'(t)=\sum_{j=0}^{\infty}(j+1)c_{j+1}t^j,
\]

\[
g''(t)=\sum_{j=0}^{\infty}(j+2)(j+1)c_{j+2}t^j.
\]

L'operatore di Laguerre produce:

\[
L[g]=(g')^2-gg''.
\]

Il coefficiente di ordine \(n\) è:

\[
\boxed{
[t^n]L[g]
=
\sum_{i=0}^{n}
(i+1)(n-i+1)c_{i+1}c_{n-i+1}
-
\sum_{i=0}^{n}
(n-i+2)(n-i+1)c_i c_{n-i+2}
}
\]

Questa formula consente di calcolare iterativamente i coefficienti di Taylor di:

\[
f_1,\ f_2,\ f_3,\ f_4.
\]

È una rappresentazione utile sia per i calcoli numerici sia per le verifiche intervallari.

---

## 7. Formula per le derivate degli iterati

Per controllare le funzioni su intervalli, è utile disporre di maggioranti sulle derivate.

Per:

\[
L[g]=(g')^2-gg'',
\]

la derivata di ordine \(n\) è:

\[
\frac{d^n}{dt^n}L[g]
=
\frac{d^n}{dt^n}(g')^2
-
\frac{d^n}{dt^n}(gg'').
\]

Applicando la formula di Leibniz:

\[
\boxed{
(L[g])^{(n)}
=
\sum_{i=0}^{n}
\binom ni
\left[
g^{(i+1)}g^{(n-i+1)}
-
g^{(i)}g^{(n-i+2)}
\right]
}
\]

Questa identità è alla base della propagazione dei maggioranti delle derivate attraverso gli iterati di Laguerre.

---

## 8. Contesto teorico: sign-regularity

**Verificato il 2026-12-03.** Il lavoro è:

S. Sra, *Sharp order-four sign regularity of a Jacobi theta kernel*, v1,
10 ottobre 2026, 11 pp., Hexagon:2610.00721v1,
<https://suvrit.github.io/papers/csordas/> (nessun arXiv/DOI nella pagina).

Theorem 1.1 del paper: `W1>0`, `W2<0`, `W3<0`, `W4>0` per `t≥0` (sotto
Assumption 1.5, modello di fiducia nell'aritmetica intervallare); il kernel
`Φ(√(x+y))` è strict reverse-regular fino all'ordine quattro, ma non RR5:
`W5[s](10⁻²)<0`. Corollary 4.1: `L(s), L²(s), L³(s)>0`, cioè `f1,f2,f3>0`.
Il paper **non tratta `f4`**. Metodo: stime polinomiali esatte per `t≥1` e
aritmetica intervallare su `[0,1]`.

Il risultato riguarda la sign-regularity del kernel theta fino all'ordine quattro.

Nel contesto discusso, il risultato sostiene la positività dei primi tre iterati di Laguerre:

\[
f_1(t)>0,\qquad
f_2(t)>0,\qquad
f_3(t)>0.
\]

Non dimostra invece la positività di:

\[
f_4(t).
\]

È proprio questo il livello successivo che la ricerca intende investigare.

Il lavoro teorico costituisce un riferimento importante, ma non deve essere interpretato come una dimostrazione già disponibile del risultato cercato.

---

## 9. Relazione con l'ipotesi di Riemann

Il kernel theta di Riemann è strettamente collegato alla funzione xi di Riemann e alla distribuzione degli zeri della funzione zeta.

Una formulazione classica dell'ipotesi di Riemann è collegata all'appartenenza della funzione xi alla classe di Laguerre-Pólya.

Tuttavia, non è stato individuato un teorema che stabilisca l'equivalenza o l'implicazione:

\[
f_4(t)>0\quad\forall t>0
\]

\[
\Longrightarrow RH.
\]

La positività del quarto iterato potrebbe essere una proprietà matematica interessante del kernel, ma non deve essere presentata come una dimostrazione dell'ipotesi di Riemann.

Per stabilire una connessione effettiva sarebbe necessario un risultato teorico aggiuntivo.

---

## 10. Obiettivo matematico ancora aperto

Il problema può essere suddiviso in due parti.

### Parte A — Dominio compatto

Dimostrare:

\[
f_4(t)>0
\qquad t\in[0,T]
\]

per un valore finito di \(T\).

Il lavoro computazionale ha prodotto certificazioni riprodotte su `[0,0.01]`
(2026-12-03), ancora da auditare matematicamente. Il claim su `[0.01,0.2]` è
risultato **non supportato**: metodo, parametri e dati non sono recuperabili.
Vanno quindi distinte:

- la parte compatta effettivamente coperta: `[0,0.01]`;
- la parte `[0.01,0.2]`, da rifare con un metodo valido oltre `t≈0.154`;
- la coda `t≥T`, ancora aperta.

Dettagli: `STATUS.md` §3 e §4.11.

### Parte B — Coda asintotica

Dimostrare:

\[
f_4(t)>0
\qquad t\geq T.
\]

Questa parte non è ancora stata risolta.

Una dimostrazione globale richiede quindi una combinazione di:

1. certificazione su un intervallo compatto;
2. dimostrazione analitica della positività per \(t\) sufficientemente grande;
3. raccordo rigoroso tra i due domini.

---

## 11. Convenzioni e notazione

In tutti gli script e nei documenti del progetto:

- \(\Phi\) indica il kernel theta in variabile reale \(x\);
- \(s(t)=\Phi(\sqrt t)\);
- \(L[g]=(g')^2-gg''\);
- \(f_0=s\);
- \(f_{k+1}=L[f_k]\);
- \(a_j\) indica il coefficiente di Taylor di \(s\);
- \(Q_k\) indica il polinomio associato alla derivata \(k\)-esima di \(\Phi\).

Tutte le derivate degli iterati \(f_k\) sono rispetto a \(t\), mentre le derivate di \(\Phi\) sono rispetto a \(x\).

Questa distinzione è importante per evitare errori nella derivazione e nell'implementazione.

---

## 12. Stato epistemico

È necessario mantenere distinte le seguenti categorie:

**Identità analitiche:** definizioni, ricorrenze e formule di derivazione riportate in questo documento.

**Risultati teorici esterni:** risultati di sign-regularity attribuiti alla letteratura, da verificare direttamente sulle fonti originali prima di una pubblicazione.

**Risultati computazionali:** valori e certificazioni riportati dagli script Python/Arb, ancora da sottoporre ad audit indipendente.

**Congettura investigata:**

\[
\boxed{f_4(t)>0\quad\forall t>0}
\]

La congettura rimane il risultato centrale da dimostrare.