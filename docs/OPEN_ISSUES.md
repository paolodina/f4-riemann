# OPEN ISSUES — Questioni aperte e roadmap della ricerca

> **Aggiornamento 2026-12-03.** Stato consolidato e verifiche di lettura:
> [`STATUS.md`](STATUS.md). Questo documento resta la roadmap di lavoro.
>
> **Aggiornamento 2026-12-04.** La catena \([0,\infty)\) è ora coperta dai
> certificati: compatto \([0.01,0.2]\), vettoriale \([0.2,1]\), dominanza
> \([1,\infty)\); vedi `STATUS.md` e checkpoint 44. Questo documento resta
> la roadmap storica: le sezioni con "Stato 2026-12-03", comprese le
> frasi "non è ancora disponibile una dimostrazione" e "\([0.01,0.2]\) è
> ancora da rifare", vanno lette come stato di quella data. Resta aperto
> l'audit indipendente.

## 1. Obiettivo generale

La ricerca mira a dimostrare:

\[
\boxed{f_4(t)>0\qquad\forall t>0}
\]

dove:

\[
s(t)=\Phi(\sqrt t)
\]

e:

\[
f_0=s,\qquad f_{k+1}=(f_k')^2-f_kf_k''.
\]

Sono già disponibili risultati computazionali positivi su intervalli limitati.

Non è ancora disponibile una dimostrazione rigorosa della positività globale.

Questo documento raccoglie le questioni ancora aperte e stabilisce un ordine di lavoro.

---

# PARTE I — AUDIT DELLA CERTIFICAZIONE COMPUTAZIONALE

## 2. Verifica del codice sorgente

**Priorità: massima**

Prima di proseguire è necessario recuperare e verificare i sorgenti effettivi dei seguenti script:

```text
certify_f4_full_interval.py
certify_f4_near_zero.py
certify_m0_complex_bound.py
scripts/archive/scan_f4_positive.py
```

La verifica deve riguardare:

- correttezza delle formule matematiche;
- correttezza delle operazioni Arb;
- gestione degli intervalli;
- precisione numerica;
- troncamento delle serie;
- controllo delle code;
- propagazione dei maggioranti;
- logica della suddivisione adattiva.

Non modificare gli script prima di averne salvato una copia originale.

Conservare anche gli output completi delle esecuzioni.

## 3. Audit della ricorrenza dei polinomi theta

La ricorrenza utilizzata è:

\[
Q_0(y)=2y-3,
\]

\[
Q_{k+1}(y)=4yQ_k'(y)+(5-4y)Q_k(y).
\]

L'implementazione riportata è:

```python
new[j] += (4*j+5)*v
new[j+1] -= 4*v
```

La formula è coerente con la derivazione analitica.

Occorre comunque verificare:

- che la lista dei coefficienti sia dimensionata correttamente;
- che non vengano persi termini di grado elevato;
- che la precisione Arb sia sufficiente;
- che i polinomi siano generati fino all'ordine massimo effettivamente richiesto.

Test minimo:

\[
Q_1(y)=-8y^2+30y-15.
\]

È consigliabile confrontare i primi polinomi con una seconda implementazione simbolica indipendente.

## 4. Audit della coda della serie theta

**Priorità: massima**

La serie utilizzata per le derivate è:

\[
\Phi^{(k)}(0)=
\sum_{n=1}^{\infty}
\pi n^2e^{-\pi n^2}Q_k(\pi n^2).
\]

Il codice tronca la serie a:

```python
N_THETA = 50
```

La coda viene controllata attraverso:

\[
C_k=\sum_j|q_{k,j}|
\]

e:

\[
|Q_k(y)|\leq C_ky^{k+1},
\qquad y\geq1.
\]

Il maggiorante del termine è:

\[
B_n=C_k\pi^{k+2}n^{2k+4}e^{-\pi n^2}.
\]

Il rapporto consecutivo è:

\[
r_n=
\left(\frac{n+1}{n}\right)^{2k+4}
e^{-\pi(2n+1)}.
\]

Il controllo della coda utilizza:

\[
R_k\leq\frac{B_{N_{\mathrm{THETA}}+1}}{1-r_{N_{\mathrm{THETA}}+1}}.
\]

Verifiche richieste:

1. Dimostrare formalmente la maggiorazione polinomiale.
2. Dimostrare che il rapporto consecutivo è inferiore a uno.
3. Verificare che il rapporto sia decrescente nel dominio considerato.
4. Verificare che la coda venga aggiunta correttamente all'intervallo Arb.
5. Verificare che la maggiorazione sia valida per tutti gli ordini utilizzati.

Il passaggio da `N_THETA = 20` a `N_THETA = 50` ha risolto i problemi diagnostici osservati, ma non sostituisce la verifica matematica della formula.

## 5. Audit del maggiorante complesso

**Priorità: massima**

Lo script:

```text
certify_m0_complex_bound.py
```

calcola un maggiorante complesso per \(\Phi\).

La formula utilizzata è:

\[
A(\rho)=e^{-4\rho}\cos(4\rho).
\]

Il maggiorante è:

\[
M_\Phi(\rho)=
\sum_{n=1}^{\infty}
\pi n^2
\left(2\pi n^2e^{4\rho}+3\right)
e^{5\rho-\pi n^2A(\rho)}.
\]

La configurazione esaminata utilizza:

\[
\rho=0.30.
\]

Valore riportato:

\[
M_\Phi(0.30)\approx2929.156422.
\]

Occorre verificare:

- la disuguaglianza sul modulo dell'esponenziale;
- la disuguaglianza sul fattore polinomiale;
- la positività di \(A(\rho)\);
- il controllo della coda della somma;
- la correttezza dell'aritmetica intervallare;
- l'eventuale uso di arrotondamenti non certificati.

È particolarmente importante controllare che il maggiorante calcolato sia effettivamente un upper bound, non una semplice approssimazione.

## 6. Audit della propagazione dei maggioranti

La formula utilizzata è:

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

Il maggiorante viene ottenuto sostituendo ogni derivata con il relativo limite superiore e applicando la disuguaglianza triangolare.

Verificare:

- gli indici delle derivate;
- gli indici degli array;
- i coefficienti binomiali;
- la lunghezza delle liste;
- la riduzione del numero di derivate disponibili;
- la propagazione fino al quarto iterato.

La sequenza riportata è:

```text
9 → 7 → 5 → 3 → 1
```

Verificare che il maggiorante finale sia valido per l'intero dominio complesso richiesto.

Valore riportato:

\[
M_4\approx1.51717\cdot10^{112}.
\]

Questo valore deve essere considerato un maggiorante da verificare, non un risultato matematico indipendentemente confermato.

## 7. Audit del resto Taylor-Cauchy

**Priorità: massima**

La certificazione utilizza espansioni di Taylor traslate:

\[
f_4(c+h)=
\sum_{k=0}^{K}b_kh^k+R_K(h).
\]

Occorre verificare:

- il calcolo dei coefficienti;
- il raggio di convergenza utilizzato;
- il maggiorante delle derivate;
- la formula del resto;
- il dominio sul quale il resto è valido;
- l'inclusione degli errori di arrotondamento.

In particolare, verificare che il maggiorante \(M_4\) sia valido sul disco complesso utilizzato per ogni espansione locale.

Una maggiorazione valida soltanto sul disco iniziale non può essere automaticamente riutilizzata per dischi traslati senza dimostrare che questi siano contenuti nel dominio controllato.

---

# PARTE II — VERIFICA DELLA COPERTURA DEGLI INTERVALLI

## 8. Certificazione su [0, 0.01]

**Priorità: massima**

L'ultima esecuzione riportata di:

```text
certify_f4_full_interval.py
```

ha prodotto:

```text
Intervalli elaborati: 15
Intervalli certificati: 8
Intervalli non certificati: 0

POSITIVITA' CERTIFICATA SU [0, 0.01].
```

Minimo lower bound riportato:

\[
9.890567342621373\cdot10^{27}.
\]

Occorre verificare la copertura effettiva.

Non è sufficiente controllare il numero di intervalli certificati.

È necessario ricostruire la lista degli intervalli terminali e verificare che:

1. il primo inizi esattamente da zero;
2. l'ultimo termini esattamente a \(0.01\);
3. ogni intervallo sia contenuto nel successivo dominio di analisi;
4. non esistano lacune;
5. tutti i lower bound siano strettamente positivi;
6. la suddivisione non scarti silenziosamente intervalli non certificati.

È consigliabile modificare lo script affinché produca un CSV dettagliato contenente:

```text
left,right,lower_bound,upper_bound,status,depth
```

La copertura deve essere verificata con un controllo indipendente.

## 9. Certificazione su [0, 0.0005]

Lo script:

```text
certify_f4_near_zero.py
```

ha riportato una certificazione su:

\[
[0,0.0005].
\]

Lower bound riportato:

\[
3.9019\cdot10^{30}.
\]

Occorre verificare il codice e confrontare il risultato con quello ottenuto da `certify_f4_full_interval.py`.

L'obiettivo è ottenere due certificazioni indipendenti e compatibili sul dominio comune.

## 10. Certificazione su [0.0005, 0.01]

Lo scan Taylor-Cauchy ha riportato 9500 intervalli certificati.

File coinvolti:

```text
f4_scan_verified_0005_001.csv
f4_taylor_cauchy_0005_001.csv
```

Occorre verificare:

- che ogni intervallo abbia un lower bound positivo;
- che gli intervalli siano contigui;
- che il primo e l'ultimo estremo coincidano con quelli richiesti;
- che non ci siano righe duplicate o intervalli mancanti;
- che il maggiorante utilizzato sia quello effettivamente certificato.

## 11. Certificazione su [0.01, 0.2]

**Aggiornamento 2026-12-03.** Il claim non è supportato: codice, parametri e CSV
non sono recuperabili (vedi `STATUS.md` §4.11). Questa parte deve essere
**rifatta da zero** con un metodo valido oltre `t≈0.154`; non basta recuperare
un ipotetico script.

Requisiti per il nuovo scan:

- codice e parametri espliciti;
- precisione Arb;
- numero di intervalli e copertura;
- lower bound minimo;
- metodo di controllo (in particolare per `t>0.154`);
- CSV degli intervalli.

## 12. Raccordo degli intervalli

Una volta verificati separatamente i risultati, occorre dimostrare:

\[
[0,0.01]\cup[0.01,0.2]=[0,0.2].
\]

L'obiettivo della prima fase è ottenere una certificazione computazionale verificata su:

\[
\boxed{f_4(t)>0\qquad t\in[0,0.2].}
\]

**Stato 2026-12-03:** la parte `[0,0.01]` è riprodotta; `[0.01,0.2]` è ancora da
rifare, quindi il raccordo non è disponibile.

---

# PARTE III — ESTENSIONE DEL DOMINIO

## 13. Estensione oltre 0.2

Una volta completato l'audit, estendere progressivamente l'intervallo.

Non aumentare arbitrariamente il numero di intervalli: scegliere i parametri in funzione dei lower bound e dei maggioranti disponibili.

Per ogni nuova estensione conservare:

- script;
- parametri;
- output completo;
- CSV degli intervalli;
- versione delle dipendenze;
- precisione utilizzata.

## 14. Studio asintotico per t → +∞

**Questione matematica ancora irrisolta.**

Una certificazione su un intervallo compatto non dimostra:

\[
f_4(t)>0\qquad\forall t>0.
\]

È necessario studiare il comportamento asintotico di:

\[
s(t)=\Phi(\sqrt t)
\]

e dei suoi iterati.

Possibili direzioni:

1. Analizzare asintoticamente il termine dominante della serie theta.
2. Derivare espansioni asintotiche delle derivate.
3. Studiare il comportamento di \(f_1,f_2,f_3,f_4\).
4. Cercare una forma fattorizzata o una rappresentazione con segno controllabile.
5. Identificare un valore \(T\) oltre il quale si possa dimostrare analiticamente la positività.

Non assumere che il termine dominante di \(\Phi\) determini automaticamente il segno degli iterati: le operazioni differenziali possono modificare la struttura asintotica.

---

# PARTE IV — CONTESTO TEORICO

## 15. Relazione con sign-regularity

**Aggiornamento 2026-12-03.** Il testo è stato reperito e verificato:
S. Sra, *Sharp order-four sign regularity of a Jacobi theta kernel*, v1,
10 ottobre 2026, Hexagon:2610.00721v1,
<https://suvrit.github.io/papers/csordas/>.

- Theorem 1.1: `W1>0`, `W2<0`, `W3<0`, `W4>0`; il kernel `Φ(√(x+y))` è
  strict reverse-regular fino all'ordine quattro, ma non RR5
  (`W5[s](10⁻²)<0`);
- Corollary 4.1: `f1,f2,f3>0`; `f4` non è trattato;
- metodo: stime polinomiali esatte per `t≥1` e aritmetica intervallare su
  `[0,1]`.

Non attribuire al risultato la positività di \(f_4\): il risultato sostiene la
positività dei primi tre iterati, non del quarto.

## 16. Relazione con RH

Non è stato individuato un teorema che dimostri:

\[
f_4(t)>0\quad\forall t>0
\Longrightarrow RH.
\]

Non presentare la ricerca come una dimostrazione dell'ipotesi di Riemann.

Un eventuale collegamento teorico richiederà un risultato indipendente.

---

# PARTE V — LEAN 4

## 17. Eventuale formalizzazione

Lean 4 è stato considerato come possibile strumento di formalizzazione.

Decisione attuale:

**Non introdurre Lean nella fase immediata.**

Prima occorre stabilizzare e verificare la certificazione Arb.

Successivamente si potrà valutare la formalizzazione di:

- definizione del kernel;
- convergenza della serie;
- derivazione termine a termine;
- ricorrenza dei polinomi;
- identità degli iterati;
- maggioranti analitici;
- certificato numerico.

La formalizzazione completa dell'aritmetica intervallare potrebbe richiedere un lavoro specifico.

---

# ROADMAP — ORDINE DI LAVORO

## Fase 1 — Recupero

- [ ] Recuperare tutti gli script originali.
- [ ] Recuperare tutti i CSV.
- [ ] Recuperare gli output completi delle esecuzioni.
- [ ] Conservare copie immutabili dei file originali.
- [ ] Registrare versioni Python e python-flint.

## Fase 2 — Audit matematico

- [ ] Verificare la ricorrenza \(Q_k\).
- [ ] Verificare il maggiorante della coda theta.
- [ ] Verificare il maggiorante complesso di \(\Phi\).
- [ ] Verificare la propagazione dei maggioranti.
- [ ] Verificare il resto Taylor-Cauchy.
- [ ] Verificare la correttezza degli intervalli Arb.

## Fase 3 — Audit della certificazione

- [ ] Verificare la copertura di `[0, 0.0005]`.
- [ ] Verificare la copertura di `[0.0005, 0.01]`.
- [ ] Verificare la copertura di `[0, 0.01]`.
- [ ] Verificare la copertura di `[0.01, 0.2]`.
- [ ] Verificare il raccordo senza lacune.
- [ ] Riprodurre indipendentemente i risultati.

## Fase 4 — Estensione

- [ ] Estendere progressivamente l'intervallo certificato.
- [ ] Monitorare l'andamento dei lower bound.
- [ ] Ottimizzare i raggi di Taylor e la suddivisione.
- [ ] Individuare una regione adatta all'analisi asintotica.

## Fase 5 — Dimostrazione globale

- [ ] Derivare una stima asintotica rigorosa.
- [ ] Dimostrare la positività per \(t\geq T\).
- [ ] Raccordare la dimostrazione asintotica con quella compatta.
- [ ] Formulare il risultato globale.

## Fase 6 — Formalizzazione e pubblicazione

- [ ] Valutare Lean 4.
- [ ] Preparare un pacchetto riproducibile.
- [ ] Documentare tutte le dipendenze.
- [ ] Preparare una relazione matematica.
- [ ] Distinguere chiaramente risultati teorici e computazionali.

---

# CRITERI PER CONSIDERARE COMPLETATA LA RICERCA

La ricerca potrà considerarsi conclusa con una dimostrazione globale soltanto quando saranno soddisfatte tutte queste condizioni:

1. La definizione di \(f_4\) sarà formalmente stabilita.
2. Le identità analitiche utilizzate saranno dimostrate.
3. La certificazione su ogni intervallo compatto sarà verificabile.
4. La copertura degli intervalli sarà completa.
5. I maggioranti e i resti saranno rigorosi.
6. La positività nella regione asintotica sarà dimostrata.
7. Le due regioni saranno raccordate senza lacune.

Il risultato finale desiderato è:

\[
\boxed{
\forall t>0,\quad f_4(t)>0.
}
\]

Fino al raggiungimento di queste condizioni, il risultato deve essere descritto come una congettura supportata da evidenze computazionali, con eventuali certificazioni intervallari locali ancora soggette ad audit.