# HANDOFF — Ricerca sulla positività del quarto iterato di Laguerre del kernel theta di Riemann

> **Aggiornamento 2026-12-03.** Questo documento è storico. Lo stato consolidato,
> l'inventario aggiornato e le verifiche di lettura sono in
> [`STATUS.md`](STATUS.md); le priorità di lavoro restano in
> [`OPEN_ISSUES.md`](OPEN_ISSUES.md).

## 1. Contesto e obiettivo

Questo progetto nasce dall'indagine sulla possibile positività globale del quarto iterato dell'operatore di Laguerre applicato al kernel theta di Riemann.

L'obiettivo è studiare e possibilmente dimostrare:

\[
\boxed{f_4(t)>0\qquad \forall t>0}
\]

Il lavoro è stato sviluppato attraverso calcoli simbolici, aritmetica intervallare ad alta precisione (Arb), maggioranti analitici e certificazioni numeriche basate su Taylor-Cauchy.

Il progetto è ancora in fase di verifica: non considerare acquisita una dimostrazione globale.

## 2. Definizioni fondamentali

Il kernel utilizzato è:

\[
\Phi(x)=\sum_{n=1}^{\infty}
\pi n^2(2\pi n^2e^{4x}-3)
e^{5x-\pi n^2e^{4x}}.
\]

Si definisce:

\[
s(t)=\Phi(\sqrt t).
\]

Il kernel \(\Phi\) è pari e analitico nella striscia \(|Im x|<\pi/8\)
(non intero: la serie ha una frontiera naturale); di conseguenza \(s(t)\)
ammette uno sviluppo in serie di Taylor con raggio \(\pi^2/64\):

\[
s(t)=\sum_{j=0}^{\infty}a_jt^j.
\]

L'operatore di Laguerre è:

\[
L[g]=(g')^2-gg''.
\]

Gli iterati sono:

\[
f_1=L[s],
\]

\[
f_2=L[f_1],
\]

\[
f_3=L[f_2],
\]

\[
f_4=L[f_3].
\]

La proprietà oggetto della ricerca è la positività stretta di \(f_4\) sull'intero semiasse positivo.

## 3. Stato attuale del lavoro

### 3.1 Valutazioni numeriche puntuali

Sono stati riportati i seguenti risultati ottenuti con Arb:

\[
f_4(0)\approx
6.5197742712447968\cdot10^{30}.
\]

\[
f_4(0.01)\approx
1.2504935822433982\cdot10^{28}.
\]

Entrambi i valori sono positivi e sono stati accompagnati da intervalli Arb molto stretti.

### 3.2 Certificazione vicino a zero

Lo script:

`certify_f4_near_zero.py`

ha riportato una certificazione di positività su:

\[
[0,0.0005].
\]

La certificazione utilizza uno sviluppo di Taylor e un controllo del resto tramite maggioranti di Cauchy.

### 3.3 Certificazione su [0, 0.01]

Lo script principale:

`certify_f4_full_interval.py`

è stato modificato portando:

```python
N_THETA = 50
```

La precedente configurazione con `N_THETA = 20` aveva prodotto problemi nei controlli dei coefficienti di Taylor di ordine elevato, a causa di un maggiorante della coda della serie theta troppo largo.

Con `N_THETA = 50` i controlli diagnostici sono risultati compatibili con i maggioranti di Cauchy.

L'ultima esecuzione riportata ha prodotto:

- `M_s ≈ 2929.156422`
- `M4 ≈ 1.5171716740070136e112`
- `T/R_IN = 0.25`
- resto globale ≈ `2.3676355840691386e15`
- intervalli elaborati: 15
- intervalli certificati: 8
- intervalli non certificati: 0
- minimo dei limiti inferiori ≈ `9.890567342621373e27`

Messaggio finale dello script:

```text
POSITIVITA' CERTIFICATA SU [0, 0.01].
```

**ATTENZIONE:** questo è il risultato riportato dall'esecuzione dello script, non una certificazione sottoposta a verifica indipendente. In particolare, deve ancora essere controllato che gli intervalli terminali dell'algoritmo adattivo coprano effettivamente tutto `[0, 0.01]` senza lacune.

### 3.4 Certificazione su [0.0005, 0.01]

È stato eseguito anche uno scan Taylor-Cauchy su questo intervallo.

Lo scan ha riportato 9500 intervalli certificati.

Il risultato dipende dal maggiorante complesso calcolato da:

`certify_m0_complex_bound.py`

La correttezza del maggiorante è stata sottoposta a controlli preliminari, ma non ancora a un audit indipendente completo.

### 3.5 Scan su intervalli più ampi

È stato eseguito uno scan Arb che ha riportato positività certificata su:

\[
[0.01,0.2].
\]

Occorre recuperare lo script e i risultati originali per verificare la copertura e la natura esatta di questa certificazione.

Non considerare ancora raccordati formalmente tutti i risultati.

## 4. Struttura attuale del progetto

I file individuati sono:

```text
certify_f4_full_interval.py
certify_f4_near_zero.py
certify_m0_complex_bound.py
f4_0.py
f4_foo.py
f4_scan_0005_001.csv
f4_scan.csv
f4_scan_verified_0005_001.csv
f4_taylor_cauchy_0005_001.csv
fa.py
pyproject.toml
README.md
scan_f4_positive.py
```

Gli script principali da preservare sono:

```text
certify_f4_full_interval.py
certify_f4_near_zero.py
certify_m0_complex_bound.py
scan_f4_positive.py
```

I CSV da preservare in attesa di un audit della provenienza sono:

```text
f4_scan_verified_0005_001.csv
f4_taylor_cauchy_0005_001.csv
```

Non eliminare gli altri file prima di averne verificato il contenuto.

## 5. Risultati teorici di contesto

Durante il lavoro è stato esaminato il preprint di Suvrit Sra del 2026:

*Sharp order-four sign regularity of a Jacobi theta kernel*.

Il risultato discusso stabilisce sign-regularity fino all'ordine quattro, ma non dimostra la positività del quarto iterato \(f_4\).

Nel quadro esaminato, il risultato sostiene la positività dei primi tre iterati, non quella del quarto.

È inoltre importante non confondere la positività di \(f_4\) con una dimostrazione dell'ipotesi di Riemann.

Non è stato individuato un teorema che permetta di dedurre RH dalla sola condizione:

\[
f_4(t)>0\quad \forall t>0.
\]

La relazione con RH rimane quindi un possibile contesto teorico, non una conseguenza dimostrata del risultato cercato.

## 6. Strategia computazionale adottata

Il metodo utilizza:

1. Calcolo delle derivate pari di \(\Phi\) nel punto zero.
2. Generazione dei coefficienti della serie di Taylor di \(s(t)\).
3. Applicazione iterata dell'operatore di Laguerre.
4. Aritmetica intervallare Arb ad alta precisione.
5. Maggioranti complessi per il controllo delle derivate.
6. Stime di Cauchy per controllare i coefficienti e il resto.
7. Espansioni di Taylor traslate e suddivisione adattiva degli intervalli.
8. Certificazione della positività attraverso lower bound strettamente positivi.

La precisione utilizzata nell'ultima esecuzione principale era:

```python
ctx.dps = 800
```

La configurazione dei raggi era:

```python
RHO_IN = arb("0.20")
RHO_OUT = arb("0.30")

R_IN = RHO_IN**2
R_OUT = RHO_OUT**2
```

Ulteriori dettagli matematici e computazionali sono demandati ai documenti:

- `MATHEMATICS.md`
- `COMPUTATIONAL_METHOD.md`

## 7. Priorità immediate

Il lavoro deve riprendere da un audit indipendente della certificazione già ottenuta, non da una nuova implementazione da zero.

Ordine consigliato:

1. Recuperare tutti i sorgenti effettivi degli script.
2. Verificare il maggiorante complesso di `certify_m0_complex_bound.py`.
3. Verificare la ricorrenza dei polinomi delle derivate theta.
4. Verificare i maggioranti delle code della serie.
5. Verificare la propagazione dei maggioranti attraverso gli operatori di Laguerre.
6. Verificare il calcolo del resto Taylor-Cauchy.
7. Verificare la copertura integrale di `[0, 0.01]`.
8. Riprodurre indipendentemente la certificazione.
9. Verificare lo scan su `[0.01, 0.2]`.
10. Estendere progressivamente l'intervallo certificato.

Successivamente sarà necessario affrontare il comportamento per:

\[
t\longrightarrow+\infty.
\]

Una certificazione su un intervallo compatto non dimostra infatti la positività globale su tutto \(t>0\).

## 8. Lean 4

È stata discussa la possibilità di utilizzare Lean 4.

La decisione attuale è di non introdurlo immediatamente.

Prima è necessario stabilizzare la certificazione Arb e verificarne la correttezza matematica.

Lean potrà essere valutato successivamente per formalizzare le identità analitiche, le ricorrenze e, se possibile, il certificato numerico.

## 9. Istruzioni per la nuova sessione

Agisci come assistente matematico e computazionale incaricato di proseguire questa ricerca.

Requisiti:

- Non ripartire da zero: preserva il lavoro già svolto.
- Non assumere che i risultati riportati siano automaticamente corretti.
- Verifica il codice effettivo prima di proporre modifiche.
- Non inventare risultati o certificazioni.
- Distingui sempre tra calcolo numerico, certificazione intervallare e dimostrazione analitica.
- Preferisci controlli rigorosi e riproducibili.
- Quando proponi modifiche agli script, indica esattamente quali funzioni e quali formule cambiare.
- Non suggerire che la positività di \(f_4\) implichi RH senza un teorema esplicito.

### Primo compito della nuova sessione

Richiedere i sorgenti di:

```text
certify_f4_full_interval.py
certify_m0_complex_bound.py
certify_f4_near_zero.py
```

e procedere con un audit matematico e computazionale, iniziando dal maggiorante complesso e dalla copertura effettiva di `[0, 0.01]`.

---

## 10. Avvertenza sulla provenienza

Questo handoff è stato costruito sulla base delle informazioni disponibili nella sessione di ChatGPT corrente.

Non contiene ancora la ricostruzione integrale delle circa 40 conversazioni precedenti, né i sorgenti completi degli script.

Dopo aver recuperato la cronologia esportata e i file locali, aggiornare questo documento con eventuali dettagli, correzioni, risultati e decisioni mancanti.