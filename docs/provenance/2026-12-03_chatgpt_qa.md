> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

Di seguito una risposta da inoltrare direttamente all'LLM locale. Mi attengo alle informazioni effettivamente recuperabili dal contesto della nostra conversazione e distinguo i fatti dai dati mancanti. Non ricostruisco output o parametri non documentati.

# **Recupero fattuale del dossier**

## **PRIORITÀ ALTA**

### **1. Ponte RH**

**[CONVO] NESSUN PONTE.**

Nella conversazione non è stato individuato alcun teorema che stabilisca un'implicazione tra:

\\[ f_4(t)>0\quad \forall t>0 \\]

e l'ipotesi di Riemann.

È stato esplicitamente precisato di non affermare che la positività di \\(f_4\\) implichi RH.

È stata menzionata la relazione generale tra RH, la funzione \\(\Xi\\) e la classe di Laguerre-Pólya, ma senza ricavarne un'implicazione per \\(f_4\\).

**[NON PRESENTE]** Enunciato, ipotesi e fonte di un eventuale ponte RH.

### **2. Scan [0.01, 0.2]**

**[CONVO]** È stato riportato:

- uno scan Arb sull'intervallo \\([0.01,0.2]\\);
- esito dichiarato positivo;
- script e dati originali da recuperare.

**[NON PRESENTE]** Non sono disponibili nel contesto:

- nome certo dello script che ha prodotto lo scan;
- codice;
- precisione;
- numero di intervalli;
- raggi;
- \\(M_4\\);
- lower bound minimo;
- stdout.

**[CONVO]** È stato discusso il problema del maggiorante complesso

\\[ A(\rho)=e^{-4\rho}\cos(4\rho). \\]

Per \\(\rho\\) sufficientemente grande \\(A(\rho)\\) diventa negativo, rendendo inutilizzabile quella specifica maggiorazione.

**[NON PRESENTE]** Non risulta documentata la soluzione adottata per la regione \\(t>0.154\\), né è possibile confermare che sia stata gestita con un metodo alternativo.

### **3.&#x20;**\\(M_4=4.453\cdot10^{117}\\)

**[NON PRESENTE]** Non ho informazioni sufficienti per identificare l'esecuzione da cui proviene questo valore.

**[CONVO]** L'ultima configurazione riportata per `certify_f4_full_interval.py` utilizzava:

```
N_THETA=50
ctx.dps=800
T=0.01
rho_in=0.20
rho_out=0.30
R_in=0.04
R_out=0.09
K=160
J_MAX=168
MAX_K=336
N_CAUCHY=100
ctx.cap=169
```

Il valore riportato era:

\\[ M_s\simeq2929.156422 \\]

\\[ M_4\simeq1.5171716740070136\cdot10^{112}. \\]

Era riferito al calcolo del maggiorante nel contesto del disco e dei raggi indicati.

**[NON PRESENTE]** Non è documentata l'origine di \\(4.453\cdot10^{117}\\), né il confronto tra le due esecuzioni.

**[NON PRESENTE]** Non posso stabilire quale dei due valori sia valido senza recuperare codice, parametri e output delle rispettive esecuzioni.

### **4. Sra 2026**

**[CONVO]** Nella conversazione è stato citato il preprint:

*Suvrit Sra, Sharp order-four sign regularity of a Jacobi theta kernel* (2026).

È stato utilizzato come riferimento teorico per la sign-regularity fino all'ordine 4.

È stata fatta la distinzione tra risultati che supportano la positività degli iterati \\(f_1,f_2,f_3\\) e la positività di \\(f_4\\), che non risultava coperta dal risultato citato.

**[NON PRESENTE]** Non sono recuperabili dal contesto:

- titolo verificato bibliograficamente;
- elenco completo degli autori;
- identificativo arXiv;
- DOI;
- enunciato letterale del teorema;
- convenzione formale utilizzata dall'autore per «order-four».

Quindi la distinzione \\(f_1,f_2,f_3\\) rispetto a \\(f_4\\) è quanto discusso nella conversazione, non una trascrizione verificata del teorema originale.

## **PRIORITÀ MEDIA**

### **5. Tentativi falliti**

**[CONVO]** È stato riportato un problema con `N_THETA=20`: per gradi elevati, la coda theta maggiorata superava il bound di Cauchy.

Un esempio riportato era:

```
ratio j=120 ~ 2.62e194
```

La causa apparente era un maggiorante della coda troppo largo.

Con `N_THETA=50` la diagnostica risultava invece estremamente piccola:

```
j=80  ~ 6.18e-2959
j=100 ~ 9.92e-2819
j=110 ~ 8.20e-2749
j=120 ~ 7.49e-2679
j=140 ~ 1.01e-2537
j=160 ~ 4.75e-2399
j=168 ~ 1.94e-2343
```

**[NON PRESENTE]** Non è disponibile un elenco completo degli approcci abbandonati.

**[NON PRESENTE]** Non è documentato alcun punto in cui sia stato osservato numericamente \\(f_4(t)<0\\).

Non posso quindi affermare che non sia mai accaduto: posso solo dire che non è riportato nel contesto recuperabile.

### **6. Coda&#x20;**\\(t\to\infty\\)

**[CONVO]** La necessità di trattare analiticamente la regione asintotica è stata identificata come un punto aperto.

**[NON PRESENTE]** Non risultano recuperabili:

- una dimostrazione asintotica completata;
- un'espansione asintotica di \\(f_4\\);
- lemmi specifici già dimostrati;
- una soglia oltre la quale la positività sia stata provata.

La roadmap prevedeva lo sviluppo di stime analitiche per la regione asintotica.

### **7. Script e output canonici**

**[CONVO]** Sono stati elencati questi file:

```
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

Sono stati indicati come script principali da mantenere:

```
certify_f4_full_interval.py
certify_f4_near_zero.py
certify_m0_complex_bound.py
scan_f4_positive.py
```

Per i CSV è stato suggerito di conservarli in attesa di audit.

**[CONVO]** È stata riportata una configurazione di `certify_f4_full_interval.py` con `N_THETA=50`, descritta sopra.

**[NON PRESENTE]** Non sono disponibili date di creazione, cronologia Git, hash, stdout salvati o identificazione certa delle versioni canoniche.

**[NON PRESENTE]** Non posso confermare l'esistenza di script ulteriori non inclusi nell'elenco, in particolare quello per \\([0.01,0.2]\\).

### **8. I due CSV da 9500 righe**

**[CONVO]** È stato riportato uno scan Taylor-Cauchy su:

\\[ [0.0005,0.01] \\]

con 9500 intervalli, tutti dichiarati certificati.

Sono stati menzionati:

```
f4_scan_verified_0005_001.csv
f4_taylor_cauchy_0005_001.csv
```

**[NON PRESENTE]** Non è documentato quale esecuzione abbia prodotto ciascun CSV, né i rispettivi parametri e precisioni.

**[NON PRESENTE]** Non è documentata la causa della differenza MD5 a fronte di statistiche uguali.

### **9.&#x20;**`certify_f4_near_zero.py`

**[CONVO]** È stato riportato:

\\[ [0,0.0005] \\]

con lower bound approssimativo:

\\[ 3.9019\cdot10^{30}. \\]

Il risultato era descritto come certificazione Taylor-Cauchy.

**[NON PRESENTE]** Non è possibile stabilire se l'esecuzione utilizzasse `N_THETA=20` oppure `N_THETA=50`.

**[NON PRESENTE]** Lo stdout originale non è presente nel contesto recuperabile.

### **10. Definizione di&#x20;**\\(\Phi\\)

**[CONVO]** La funzione utilizzata è:

\\[ \Phi(x)= \sum\_{n\ge1} \pi n^2 \left(2\pi n^2e^{4x}-3\right) e^{5x-\pi n^2e^{4x}}. \\]

È stata definita:

\\[ s(t)=\Phi(\sqrt t). \\]

È stato inoltre riportato che \\(\Phi\\) è pari e intera e che \\(s\\) è intera.

**[NON PRESENTE]** Nel contesto non è documentata una fonte bibliografica precisa per la definizione, né una verifica esplicita della normalizzazione rispetto alla trasformata coseno di \\(\xi\\).

**[DERIVATO]** La formula è compatibile con la rappresentazione classica del kernel theta di Riemann, ma questa identificazione e la normalizzazione devono essere verificate sulle fonti originali prima di inserirle nel dossier come fatto bibliografico.

## **PRIORITÀ BASSA**

### **11. Cronologia essenziale**

**[CONVO]**

1. Definizione del problema: positività del quarto iterato \\(f_4\\).
2. Studio delle derivate di \\(\Phi\\) tramite la ricorrenza dei polinomi \\(Q_k\\).
3. Sviluppo delle formule per i coefficienti di Taylor degli iterati di Laguerre.
4. Sviluppo delle certificazioni numeriche con Arb e stime di Cauchy.
5. Individuazione di problemi nei maggioranti della coda con `N_THETA=20`.
6. Passaggio alla configurazione `N_THETA=50`, con risultati numerici migliori.
7. Riporto di certificazioni locali e di uno scan separato su \\([0.01,0.2]\\), ancora da recuperare e verificare.
8. Organizzazione del dossier in documenti matematici, computazionali, questioni aperte e struttura prevista della dimostrazione.

### **12. Obiettivo al termine della conversazione**

**[CONVO]** L'obiettivo matematico principale è rimasto:

\\[ \boxed{f_4(t)>0\quad\forall t>0.} \\]

Non era stato ridotto alla sola positività su un intervallo compatto.

Le certificazioni su intervalli compatti erano considerate componenti di una possibile dimostrazione globale.

**[CONVO]** Il ponte verso RH non era l'obiettivo dimostrativo stabilito e non era stata individuata alcuna implicazione.

## **Sintesi epistemica**

**[CONVO] Risultati numerici riportati, non ancora auditati indipendentemente:**

- \\(f_4(0)\simeq6.5197742712447968\cdot10^{30}\\);
- \\(f_4(0.01)\simeq1.2504935822433982\cdot10^{28}\\);
- certificazione dichiarata su \\([0,0.0005]\\);
- scan Taylor-Cauchy dichiarato su \\([0.0005,0.01]\\);
- certificazione dichiarata su \\([0,0.01]\\) con `N_THETA=50`;
- scan Arb dichiarato positivo su \\([0.01,0.2]\\), ma con script e dati da recuperare.

**[NON PRESENTE]** Una dimostrazione globale completa di \\(f_4(t)>0\\).

**[NON PRESENTE]** Una dimostrazione della positività nella regione asintotica.

**[NON PRESENTE]** Un'implicazione dimostrata verso RH.

**Conclusione:** il dossier documenta una ricerca computazionale avanzata e una strategia di dimostrazione, ma non permette ancora di certificare la correttezza dell'intera dimostrazione globale.