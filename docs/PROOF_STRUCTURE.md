# PROOF_STRUCTURE.md

# Struttura prevista della dimostrazione finale

## 1. Obiettivo

Organizzare la dimostrazione della positività globale del quarto iterato di Laguerre del kernel theta di Riemann:

\[
f_4(t)>0 \qquad \forall t>0.
\]

Il documento definisce una possibile struttura editoriale e matematica del risultato finale.

**Stato:** pianificazione preliminare. Non costituisce una dimostrazione né presuppone che i risultati computazionali attualmente disponibili siano già stati verificati indipendentemente.

## 2. Struttura prevista dell'articolo

### 2.1 Introduzione e risultato principale

- Presentazione del kernel theta di Riemann.
- Definizione dell'operatore di Laguerre.
- Definizione degli iterati \(f_0,\ldots,f_4\).
- Enunciato preciso del risultato da dimostrare.
- Sintesi della strategia analitica e computazionale.
- Relazione con i risultati noti sulla sign-regularity.

### 2.2 Preliminari analitici

- Definizione della funzione \(\Phi\) e della funzione \(s\).
- Regolarità e proprietà di simmetria.
- Ricorrenza per i polinomi \(Q_k\).
- Relazione tra derivate di \(\Phi\) e serie theta.
- Definizione e proprietà dell'operatore di Laguerre.

### 2.3 Rappresentazione mediante serie

- Sviluppo di Taylor di \(s(t)\).
- Calcolo dei coefficienti mediante le derivate di \(\Phi\).
- Formula per i coefficienti dell'operatore di Laguerre.
- Formula per le derivate degli iterati mediante Leibniz.
- Giustificazione delle operazioni sulle serie.

### 2.4 Maggioranti analitici

Questa sezione dovrà dimostrare rigorosamente tutte le stime utilizzate dal programma.

In particolare:

1. Maggiorazione della coda della serie theta.
2. Maggiorazione di \(\Phi\) su dischi complessi.
3. Applicazione delle stime di Cauchy ai coefficienti.
4. Costruzione dei maggioranti per le derivate.
5. Propagazione dei maggioranti attraverso gli operatori di Laguerre.
6. Controllo rigoroso del resto delle espansioni di Taylor.

Ogni stima dovrà indicare chiaramente ipotesi, dominio di validità e costanti utilizzate.

### 2.5 Certificazione numerica degli intervalli

Descrizione del metodo di aritmetica intervallare, basato su Arb tramite `python-flint`.

La dimostrazione dovrà documentare:

- precisione utilizzata;
- arrotondamenti diretti;
- intervalli certificati;
- criterio di suddivisione adattiva;
- limite inferiore certificato per \(f_4\);
- verifica che l'unione degli intervalli copra effettivamente il dominio dichiarato.

I risultati numerici dovranno essere riproducibili.

### 2.6 Raccordo globale

La dimostrazione dovrà suddividere il dominio in regioni e fornire per ciascuna una prova di positività.

La copertura attualmente ipotizzata è:

| Regione | Metodo previsto | Stato |
|---|---|---|
| Vicinanza di \(t=0\) | Taylor-Cauchy | Da verificare |
| Intervallo intermedio | Certificazione intervallare | Da verificare |
| Regione successiva | Certificazione numerica o stime analitiche | Da verificare |
| Regione asintotica | Stime analitiche | Da sviluppare |

Gli estremi delle regioni e i relativi metodi dovranno essere fissati solo dopo l'audit dei risultati.

### 2.7 Dimostrazione del teorema principale

Combinazione dei risultati precedenti:

- copertura completa di \(t>0\);
- positività certificata in ogni regione;
- validità di tutte le stime utilizzate;
- conclusione \(f_4(t)>0\) per ogni \(t>0\).

## 3. Appendici previste

**Appendice A — Dettagli analitici**

Dimostrazioni complete delle stime della coda theta, dei maggioranti complessi e delle disuguaglianze di Cauchy.

**Appendice B — Dettagli computazionali**

Ricorrenze implementate, parametri, precisioni, algoritmi di suddivisione e criteri di arresto.

**Appendice C — Tabelle dei certificati**

Intervalli verificati, limiti inferiori, parametri locali e risultati numerici.

**Appendice D — Riproducibilità**

Istruzioni per installare le dipendenze, eseguire gli script e rigenerare i certificati.

## 4. Repository computazionale

Il codice dovrebbe essere mantenuto separato dal testo dell'articolo.

Struttura indicativa:

```text
project/
├── README.md
├── pyproject.toml
├── docs/
│   ├── HANDOFF.md
│   ├── MATHEMATICS.md
│   ├── COMPUTATIONAL_METHOD.md
│   ├── OPEN_ISSUES.md
│   └── PROOF_STRUCTURE.md
├── src/
│   ├── certify_f4_full_interval.py
│   ├── certify_f4_near_zero.py
│   ├── certify_m0_complex_bound.py
│   └── scan_f4_positive.py
├── results/
│   ├── certificates/
│   └── tables/
└── paper/
    ├── main.tex
    └── appendices.tex
```

La struttura è indicativa e potrà essere adattata ai file effettivamente presenti.

## 5. Dimensioni editoriali previste

Stima orientativa, non vincolante:

| Componente | Lunghezza prevista |
|---|---:|
| Testo principale | 15–25 pagine |
| Appendici matematiche | 10–20 pagine |
| Appendici computazionali | 5–10 pagine |
| Codice e certificati | Repository separato |

L'obiettivo è mantenere il testo principale leggibile e concentrato sulle idee matematiche, lasciando i dettagli tecnici nelle appendici.

## 6. Principi di rigore

La versione finale dovrà rispettare questi criteri:

1. Nessuna stima numerica potrà essere presentata come rigorosa senza una giustificazione matematica.
2. Ogni maggiorante dovrà essere dimostrato e non semplicemente verificato sperimentalmente.
3. La precisione arbitraria non sarà considerata, da sola, garanzia di correttezza.
4. La copertura degli intervalli dovrà essere dimostrata senza lacune.
5. Tutti i risultati computazionali dovranno essere riproducibili.
6. Le ipotesi e le dipendenze logiche di ogni lemma dovranno essere esplicite.
7. Le eventuali affermazioni sul legame con RH dovranno essere separate dal teorema di positività, salvo l'individuazione di un'implicazione matematica dimostrata.

## 7. Possibile formalizzazione Lean 4

La formalizzazione Lean 4 potrà essere considerata come attività complementare.

Possibili obiettivi:

- formalizzare definizioni e ricorrenze;
- verificare identità algebriche;
- formalizzare lemmi analitici selezionati;
- verificare certificati razionali o intervallari importati in una forma adatta alla verifica.

Non è necessario che l'intero programma Python venga tradotto in Lean per ottenere una dimostrazione rigorosa, purché il percorso di certificazione sia matematicamente giustificato e verificabile.

## 8. Criteri di completamento

La dimostrazione potrà essere considerata pronta per la stesura finale quando:

- [ ] Le identità analitiche saranno verificate.
- [ ] Le stime della coda theta saranno dimostrate.
- [ ] Il maggiorante complesso sarà giustificato.
- [ ] La propagazione dei maggioranti sarà verificata.
- [ ] Il resto Taylor-Cauchy sarà controllato rigorosamente.
- [ ] Tutti gli intervalli saranno coperti senza lacune.
- [ ] La regione asintotica sarà trattata.
- [ ] I certificati saranno riproducibili.
- [ ] Il teorema finale seguirà formalmente dai lemmi precedenti.

---

**Nota sullo stato della ricerca:** questo documento definisce la forma auspicata della futura dimostrazione. I risultati numerici attualmente riportati nel dossier restano da sottoporre ad audit indipendente. Non si deve ancora affermare che la positività globale di \(f_4\) sia stata dimostrata.