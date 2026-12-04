# COMPUTATIONAL_METHOD — Certificazione computazionale della positività di f4

> **Aggiornamento 2026-12-03.** I tre run principali sono stati riprodotti; log
> in `results/logs/`. Stato consolidato e correzioni: [`STATUS.md`](STATUS.md).

## 1. Obiettivo

Questo documento descrive il metodo numerico utilizzato per investigare e certificare:

\[
f_4(t)>0.
\]

Il metodo combina:

- Python;
- python-flint / Arb;
- aritmetica intervallare a precisione arbitraria;
- sviluppo di Taylor;
- maggioranti analitici;
- stime di Cauchy;
- suddivisione adattiva degli intervalli.

L'obiettivo non è semplicemente valutare \(f_4\) in molti punti, ma ottenere un limite inferiore rigoroso e strettamente positivo su interi intervalli.

---

## 2. Ambiente computazionale

La libreria numerica principale è Arb, utilizzata attraverso Python.

Configurazione riportata nell'ultima esecuzione:

```python
ctx.dps = 800
```

La precisione è quindi di 800 cifre decimali.

L'aritmetica intervallare permette di rappresentare numeri reali mediante intervalli con arrotondamento controllato.

Un intervallo positivo certifica la positività soltanto se il suo estremo inferiore è strettamente maggiore di zero.

La precisione elevata è necessaria perché le derivate di ordine elevato e gli iterati di Laguerre coinvolgono cancellazioni numeriche importanti.

---

## 3. Calcolo delle derivate del kernel theta

Si parte dalla ricorrenza:

\[
Q_0(y)=2y-3,
\]

\[
Q_{k+1}(y)=4yQ_k'(y)+(5-4y)Q_k(y).
\]

L'implementazione utilizzata rappresenta ogni polinomio come una lista di coefficienti.

La ricorrenza implementata è:

```python
new[j] += (4*j+5)*v
new[j+1] -= 4*v
```

Per un coefficiente \(v\) di \(y^j\), questa formula genera i contributi:

\[
(4j+5)v\,y^j-4v\,y^{j+1}.
\]

La ricorrenza è coerente con quella analitica.

Un controllo elementare è:

\[
Q_1(y)=-8y^2+30y-15.
\]

Le derivate nel punto zero sono calcolate tramite:

\[
\Phi^{(k)}(0)=
\sum_{n=1}^{\infty}
\pi n^2e^{-\pi n^2}Q_k(\pi n^2).
\]

Per la serie di \(s(t)\):

\[
a_j=\frac{\Phi^{(2j)}(0)}{(2j)!}.
\]

---

## 4. Troncamento della serie theta

La serie infinita viene troncata a un numero finito di termini.

Il numero di termini utilizzato nell'ultima configurazione della certificazione principale è:

```python
N_THETA = 50
```

La parte non calcolata viene controllata tramite un maggiorante analitico.

Si definisce:

\[
C_k=\sum_j |q_{k,j}|,
\]

dove \(q_{k,j}\) sono i coefficienti di \(Q_k\).

Per \(y\geq1\):

\[
|Q_k(y)|\leq C_k y^{k+1}.
\]

Di conseguenza, il valore assoluto del termine della serie può essere maggiorato usando una quantità proporzionale a:

\[
\pi^{k+2}n^{2k+4}e^{-\pi n^2}.
\]

Definendo:

\[
p=2k+4,
\]

e:

\[
n_0=N_{\mathrm{THETA}}+1,
\]

il primo termine della maggiorazione è:

\[
B_{n_0}
=
C_k\pi^{k+2}n_0^p e^{-\pi n_0^2}.
\]

Il rapporto tra due termini consecutivi del maggiorante è:

\[
r_n=
\left(\frac{n+1}{n}\right)^p
e^{-\pi(2n+1)}.
\]

Se il rapporto è decrescente e inferiore a uno a partire da \(n_0\), si può utilizzare:

\[
\boxed{
R_k\leq
\frac{B_{n_0}}{1-r_{n_0}}
}
\]

Questo è il principio utilizzato per maggiorare la coda della serie theta.

### Problema riscontrato con N_THETA = 20

La configurazione iniziale con 20 termini produceva maggioranti della coda troppo larghi per gli ordini di derivazione più elevati.

In particolare, i controlli diagnostici dei coefficienti di Taylor mostravano che il contributo della coda poteva superare il maggiorante di Cauchy.

Questo non dimostrava che la serie fosse divergente o che i coefficienti fossero errati: indicava che il controllo della coda era insufficiente.

Portando:

```python
N_THETA = 50
```

i rapporti diagnostici sono diventati estremamente piccoli.

Esempi riportati:

| Indice j | Rapporto tail/derivative |
|---:|---:|
| 80 | circa \(6.18\cdot10^{-2959}\) |
| 100 | circa \(9.915317\cdot10^{-2818}\) |
| 110 | circa \(8.202005\cdot10^{-2748}\) |
| 120 | circa \(7.490165\cdot10^{-2678}\) |
| 140 | circa \(1.01\cdot10^{-2537}\) |
| 160 | circa \(4.75\cdot10^{-2399}\) |
| 168 | circa \(1.94\cdot10^{-2343}\) |

Questi valori sono diagnostici e devono essere riprodotti verificando il codice effettivo.

---

## 5. Coefficienti della serie di Taylor

I coefficienti vengono costruiti come intervalli Arb:

\[
a_j=
\frac{1}{(2j)!}
\left(
\sum_{n=1}^{N_{\mathrm{THETA}}}
\pi n^2e^{-\pi n^2}Q_{2j}(\pi n^2)
+
\varepsilon_j
\right),
\]

dove \(\varepsilon_j\) rappresenta l'intervallo che contiene la coda della serie.

L'obiettivo è ottenere intervalli che contengano rigorosamente i coefficienti esatti.

Una volta costruita la serie:

\[
s(t)=\sum_{j=0}^{J}a_jt^j+\text{resto},
\]

si applica iterativamente l'operatore:

\[
L[g]=(g')^2-gg''.
\]

La funzione utilizzata nello script è:

```python
def L(g):
    gp = g.derivative()
    return gp**2 - g*gp.derivative()
```

Il calcolo avviene mediante operazioni sulle serie di potenze con coefficienti Arb.

---

## 6. Maggiorante complesso della funzione iniziale

Per controllare il resto della serie di Taylor si utilizza un maggiorante di \(\Phi\) su un disco complesso.

Per:

\[
|z|\leq\rho,
\]

si ha:

\[
\operatorname{Re}(e^{4z})
\geq e^{-4\rho}\cos(4\rho).
\]

Si definisce:

\[
A(\rho)=e^{-4\rho}\cos(4\rho).
\]

Quando \(4\rho<\pi/2\) (in particolare \(A(\rho)>0\)), il termine
esponenziale soddisfa:

\[
|e^{-\pi n^2e^{4z}}|
\leq e^{-\pi n^2 A(\rho)}.
\]

Il codice controlla esplicitamente \(4\rho<\pi/2\): \(A(\rho)>0\) da solo non
basta, perché \(A\) è positivo anche per \(3\pi/8<\rho<5\pi/8\), dove la
disuguaglianza fallisce.

Inoltre:

\[
|e^{5z}|\leq e^{5\rho}.
\]

Utilizzando:

\[
|2\pi n^2e^{4z}-3|
\leq 2\pi n^2e^{4\rho}+3,
\]

si ottiene il maggiorante:

\[
\boxed{
M_\Phi(\rho)
=
\sum_{n=1}^{\infty}
\pi n^2
\left(2\pi n^2e^{4\rho}+3\right)
e^{5\rho-\pi n^2A(\rho)}
}
\]

Questo maggiorante controlla:

\[
|\Phi(z)|\leq M_\Phi(\rho).
\]

Nel codice la coda della somma viene ulteriormente maggiorata mediante una stima geometrica.

### Maggiorante riportato

Per:

\[
\rho=0.30,
\]

è stato ottenuto:

\[
M_\Phi(0.30)\approx2929.156422.
\]

Questo valore è stato utilizzato come maggiorante per la funzione iniziale.

---

## 7. Trasformazione del maggiorante per s(t)

Ricordando:

\[
s(t)=\Phi(\sqrt t),
\]

si utilizza la relazione tra il disco in \(t\) e quello in \(x\):

\[
|t|\leq R
\quad\Longrightarrow\quad
|\sqrt t|\leq\sqrt R.
\]

Nel caso considerato:

\[
R_{\mathrm{OUT}}=\rho_{\mathrm{OUT}}^2,
\]

con:

\[
\rho_{\mathrm{OUT}}=0.30.
\]

Quindi:

\[
R_{\mathrm{OUT}}=0.09.
\]

Per la circonferenza interna:

\[
\rho_{\mathrm{IN}}=0.20,
\]

\[
R_{\mathrm{IN}}=0.04.
\]

I parametri utilizzati sono:

```python
RHO_IN = arb("0.20")
RHO_OUT = arb("0.30")

R_IN = RHO_IN**2
R_OUT = RHO_OUT**2
```

Il maggiorante di Cauchy per i coefficienti di \(s\) è:

\[
\boxed{
|a_j|\leq\frac{M_s}{R_{\mathrm{OUT}}^j}
}
\]

dove:

\[
M_s=M_\Phi(\rho_{\mathrm{OUT}}).
\]

---

## 8. Maggioranti delle derivate

Per un disco di raggio \(R_{\mathrm{OUT}}\), il maggiorante di Cauchy fornisce:

\[
|s^{(r)}(t)|
\leq
\frac{r!M_s}
{(R_{\mathrm{OUT}}-R_{\mathrm{IN}})^r}
\]

per:

\[
|t|\leq R_{\mathrm{IN}}.
\]

Si inizializza quindi una lista di maggioranti:

\[
G[r]=
\frac{r!M_s}
{(R_{\mathrm{OUT}}-R_{\mathrm{IN}})^r}.
\]

Nell'implementazione:

```python
G[r] = factorial(r) * M / (R_OUT - R_IN)**r
```

La lista viene propagata attraverso gli operatori di Laguerre.

---

## 9. Propagazione dei maggioranti attraverso Laguerre

Si utilizza la formula:

\[
(L[g])^{(n)}
=
\sum_{i=0}^{n}
\binom ni
\left[
g^{(i+1)}g^{(n-i+1)}
-
g^{(i)}g^{(n-i+2)}
\right].
\]

Applicando la disuguaglianza triangolare:

\[
\boxed{
|(L[g])^{(n)}|
\leq
\sum_{i=0}^{n}
\binom ni
\left(
|g^{(i+1)}||g^{(n-i+1)}|
+
|g^{(i)}||g^{(n-i+2)}|
\right)
}
\]

Questa formula viene implementata per propagare i maggioranti delle derivate.

La configurazione riportata utilizza:

```python
K = 160
J_MAX = K + 8
MAX_K = 2 * J_MAX
```

La lista iniziale ha lunghezza 9, corrispondente alle derivate da 0 a 8.

Dopo ogni applicazione di Laguerre la lunghezza viene ridotta di due:

```text
9 → 7 → 5 → 3 → 1
```

Alla fine si ottiene un maggiorante per il valore assoluto di \(f_4\) sul disco interno.

Il valore riportato nell'ultima esecuzione è:

\[
\boxed{
M_4\approx1.5171716740070136\cdot10^{112}
}
\]

Questo è un maggiorante molto ampio, non una stima del valore effettivo di \(f_4\).

La sua utilità consiste nel fornire un controllo del resto e delle derivate.

---

## 10. Sviluppo di Taylor traslato

Per certificare la positività su un intervallo reale non è sufficiente valutare la serie soltanto attorno a zero.

Il codice calcola una volta il polinomio di Taylor \(P_K\) di \(f_4\) in 0.
Per ogni intervallo \([A,B]\) lo riscrive nel centro \(c=(A+B)/2\) mediante
traslazione algebrica:

\[
P_K(c+h)=\sum_{k=0}^{K}d_kh^k,
\]

e maggiora la variazione \(\sum_{k=1}^{K}|d_k|r^k\) su \(|h|\le r=(B-A)/2\).
Il resto è quello globale

\[
|f_4(t)-P_K(t)|\le
M_4\left(\frac{T}{R_{\mathrm{IN}}}\right)^{K+1}
\frac{1}{1-T/R_{\mathrm{IN}}},
\]

valido su \([0,T]\) e quindi su ogni foglia. I coefficienti \(d_k\) **non**
sono \(f_4^{(k)}(c)/k!\): sono i coefficienti del polinomio globale \(P_K\)
riscritto nel centro.

La positività è certificata se il limite inferiore di
\(P_K(c+h)+R_K(h)\) resta strettamente positivo su tutto l'intervallo.

La suddivisione adattiva permette di ridurre il raggio locale quando il limite inferiore non è sufficientemente netto.

---

## 11. Configurazione della certificazione principale

L'ultima configurazione riportata per `certify_f4_full_interval.py` è:

```python
ctx.dps = 800

T = arb("0.01")

RHO_IN = arb("0.20")
RHO_OUT = arb("0.30")

R_IN = RHO_IN**2
R_OUT = RHO_OUT**2

K = 160
J_MAX = K + 8
MAX_K = 2 * J_MAX

N_THETA = 50
N_CAUCHY = 100

ctx.cap = J_MAX + 1
```

Questi parametri devono essere conservati nella versione di riferimento dello script, salvo modifiche documentate e validate.

---

## 12. Risultato della certificazione su [0, 0.01]

L'ultima esecuzione riportata ha prodotto:

| Quantità | Risultato |
|---|---:|
| \(M_s\) | circa 2929.156422 |
| \(M_4\) | circa \(1.51717\cdot10^{112}\) |
| \(T/R_{\mathrm{IN}}\) | 0.25 |
| Resto globale | circa \(2.36764\cdot10^{15}\) |
| Intervalli elaborati | 15 |
| Intervalli certificati | 8 |
| Intervalli non certificati | 0 |
| Minimo lower bound | circa \(9.89057\cdot10^{27}\) |

Il programma ha stampato:

```text
POSITIVITA' CERTIFICATA SU [0, 0.01].
```

Il risultato deve essere considerato una certificazione computazionale riportata dallo script, subordinata alla verifica della correttezza dell'implementazione.

In particolare, occorre verificare che la suddivisione adattiva copra effettivamente tutto l'intervallo richiesto.

---

## 13. Altri risultati computazionali

### Vicino a zero

Lo script:

`certify_f4_near_zero.py`

ha riportato una certificazione su:

\[
[0,0.0005].
\]

Il limite inferiore riportato era circa:

\[
3.9019\cdot10^{30}.
\]

### Intervallo [0.0005, 0.01]

Uno scan Taylor-Cauchy ha riportato 9500 intervalli certificati.

Il risultato dipende dal maggiorante calcolato da:

`certify_m0_complex_bound.py`.

### Intervallo [0.01, 0.2]

**Aggiornamento 2026-12-03.** Il claim originale non è supportato: sorgente,
metodo, parametri e CSV non sono recuperabili. Va rimosso dall'evidenza e
rifatto con un metodo valido oltre `t≈0.154`, dove il maggiorante `A(ρ)` non è
più positivo. Vedi `STATUS.md` §3, §4.6 e §4.11.

**Aggiornamento 2026-12-04.** Il vecchio claim resta non supportato, ma un
nuovo certificato indipendente copre ora l'intervallo: 190 celle Taylor-Cauchy
in `results/certificates/f4_compact_001_02.json`, minimo lower
`5.042783e-46`, verificato da `check_f4_compact.py --full`. Il certificato
ha provenienza e hash propri; non riabilita il CSV storico.

---

## 14. Script coinvolti

Gli script principali sono:

```text
certify_f4_full_interval.py
certify_f4_near_zero.py
certify_m0_complex_bound.py
audit_direct_eval.py
export_p4_shift.py
verify_p4_shift.py
asymptotic_p4.py
check_tail_ratios.py
verify_tail_ratios.py
perturbation_bound.py
tail_propagation.py
verify_tail_recurrence.py
tail_e0_bound.py
certify_tail_e0.py
verify_operator_coefficients.py
check_m0_s6.py
certify_m0_s6.py
certify_local.py
check_tail_cover.py
check_p4_shift_local.py
export_p4_shift_local.py
verify_p4_shift_local.py
certify_f4_local.py
certify_f4_compact.py
check_f4_compact.py
export_shift_all.py
verify_shift_all.py
certify_vector_cover.py
check_f4_vector.py
certify_dominance_constants.py
certify_dominance_t.py
check_dominance.py
build_manifest.py
provenance.py
```

Lo scan storico e i prototipi sono in `scripts/archive/` (vedi il README della
cartella):

```text
scripts/archive/scan_f4_positive.py
scripts/archive/check_asymptotic_constants.py
scripts/archive/f4_0.py
scripts/archive/f4_foo.py
scripts/archive/fa.py
```

File di risultato:

```text
results/f4_scan_verified_0005_001.csv
results/f4_taylor_cauchy_0005_001.csv
results/f4_scan_0005_001.csv
results/f4_scan.csv
```

Non eliminare i file di risultato prima di averne verificato la provenienza.

---

## 15. Riproducibilità

Per riprodurre correttamente i risultati è necessario:

1. Recuperare i sorgenti esatti degli script.
2. Verificare la versione di Python e python-flint.
3. Verificare che i parametri siano quelli riportati.
4. Eseguire gli script senza modifiche.
5. Conservare stdout e stderr integrali.
6. Verificare gli intervalli certificati uno per uno.
7. Controllare che ogni operazione intervallare mantenga l'inclusione matematica.
8. Confrontare i risultati con una seconda implementazione indipendente, almeno per i passaggi critici.

I risultati non devono essere considerati riproducibili soltanto perché lo script stampa un messaggio di successo.

---

## 16. Limiti del metodo attuale

> **Nota (2026-12-04).** Questa sezione descrive i limiti al 2026-12-03.
> La coda \(t\to+\infty\) è ora coperta dal certificato di dominanza
> `dominance_cover.json` (massimo prodotto `2.5239348418e-67`, coda
> `4.7273098688e-766`), verificato da `check_dominance.py --tamper`.
> Restano comunque l'audit indipendente e la validazione delle componenti
> elencate qui sotto.

Il metodo descritto permette di lavorare su intervalli compatti.

Non fornisce ancora una dimostrazione per:

\[
t\to+\infty.
\]

Inoltre, i risultati attuali richiedono un audit indipendente delle seguenti componenti:

- maggiorante della coda theta;
- maggiorante complesso di \(\Phi\);
- propagazione dei maggioranti attraverso gli operatori di Laguerre;
- controllo del resto Taylor-Cauchy;
- copertura della suddivisione adattiva;
- correttezza delle operazioni Arb e della gestione della precisione.

---

## 17. Obiettivo della prossima fase

La priorità non è aumentare immediatamente il numero di intervalli.

Occorre prima verificare matematicamente e computazionalmente il metodo esistente.

Una volta validato:

1. riprodurre la certificazione su `[0, 0.01]` (fatto il 2026-12-03);
2. rifare lo scan su `[0.01, 0.2]`: il claim precedente non è supportato dai
   materiali recuperati (fatto il 2026-12-04 con il nuovo certificato
   compatto, vedi §13);
3. raccordare i risultati;
4. estendere il dominio compatto;
5. sviluppare una dimostrazione analitica per la coda \(t\geq T\) (fatto il
   2026-12-04 con il certificato di dominanza, vedi §16).

Solo dopo questi passaggi sarà possibile valutare una dimostrazione globale
della positività di \(f_4\). **Aggiornamento 2026-12-04:** i punti 2 e 5
sono stati completati dai certificati indicati; resta l'audit indipendente.