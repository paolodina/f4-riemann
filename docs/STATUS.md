# STATUS — Stato consolidato del dossier

**Data:** 2026-12-03
**Natura:** fotografia dello stato attuale. Non sostituisce `MATHEMATICS.md`,
`COMPUTATIONAL_METHOD.md` e `OPEN_ISSUES.md`; li collega e registra che cosa è
stato verificato, che cosa è assunto e che cosa manca. È stata costruita
consolidando i documenti esistenti e un controllo di lettura di script e CSV;
gli script non sono stati eseguiti.

Legenda:

- **[R]** riportato in documenti o script, non riprodotto in questa sessione.
- **[V]** verificato in questa sessione con controllo di lettura o sui dati.
- **[A]** assunto, o dipendente da un maggiorante non verificato.
- **[M]** mancante.

---

## 1. Obiettivo

Dimostrare

\[
f_4(t)>0\qquad\forall t>0,
\]

con

\[
s(t)=\Phi(\sqrt t),\qquad f_0=s,\qquad f_{k+1}=L[f_k],\qquad L[g]=(g')^2-gg''.
\]

Definizioni e formule: `MATHEMATICS.md`.

**RH.** Il dossier non contiene alcun teorema `f_4>0 ⟹ RH`; `MATHEMATICS.md §9`,
`HANDOFF.md §5` e `OPEN_ISSUES.md §16` lo dichiarano esplicitamente. La ricerca
riguarda una proprietà di sign-regularity del kernel; non è una dimostrazione
dell'ipotesi di Riemann.

---

## 2. Inventario

### 2.1 Documenti

| File | Ruolo | Note |
|---|---|---|
| `HANDOFF.md` | handoff dalla sessione ChatGPT | dichiara di essere parziale; storico |
| `MATHEMATICS.md` | definizioni, ricorrenze, formule | riferimento analitico |
| `COMPUTATIONAL_METHOD.md` | metodo, parametri, maggioranti | riferimento computazionale |
| `OPEN_ISSUES.md` | roadmap e criteri di completamento | da aggiornare dopo l'audit |
| `PROOF_STRUCTURE.md` | struttura editoriale della futura dimostrazione | pianificazione preliminare |
| `STATUS.md` | questo documento | stato consolidato |

### 2.2 Script

| File | Ruolo | Parametri principali | Stato |
|---|---|---|---|
| `scripts/certify_f4_full_interval.py` | certificazione su `[0,0.01]`: Taylor globale in 0, resto di Cauchy, bisezione adattiva | `dps=800`, `K=160`, `N_THETA=50`, `N_CAUCHY=100`, `RHO_IN=0.20`, `RHO_OUT=0.30` | **[R]** non eseguito; non salva le foglie |
| `scripts/certify_f4_near_zero.py` | certificazione su `[0,0.0005]` | `dps=300`, `K=50`, `DELTA=5e-4`, `N_THETA=20` | **[R]** non eseguito |
| `scripts/certify_m0_complex_bound.py` | `M0` su `|t|≤0.08` e propagazione `0.08→0.04` con `d=0.01` | `dps=120`, 50 termini | **[R]** non eseguito; valore `M4` da confermare |
| `scripts/script_non_so_a_cosa_e_se_servono/scan_f4_positive.py` | scan `[0.0005,0.01]`, passo `1e-6`, 9500 intervalli; scrive CSV | `dps=150`, `N_TAYLOR=50`, `M_TERMS=12`, `R_TAYLOR=0.02`, `M4_BOUND=4.453e117` | **[A]** dipende da `M4_BOUND`; bug `rlo` |
| `scripts/script_non_so_a_cosa_e_se_servono/fa.py` | prototipo: singolo intervallo, Taylor e bound della derivata quinta via `T_interval` | `N=4` | **[R]** prototipo, fuori dalla catena |
| `scripts/script_non_so_a_cosa_e_se_servono/f4_foo.py` | predecessore di `certify_f4_full_interval.py` | `dps=800`, `K=160`, `N_THETA=20` | **[R]** prototipo |
| `scripts/script_non_so_a_cosa_e_se_servono/f4_0.py` | certificazione puntuale di `f4(0)` e diagnostica | `J_MAX=12`, 12 termini | **[R]** prototipo |

### 2.3 Risultati

| File | Righe | Contenuto | Stato |
|---|---:|---|---|
| `results/f4_scan_verified_0005_001.csv` | 9500 | scan `[0.0005,0.01]`, tutte `CONDITIONALLY_CERTIFIED`, min lower `1.250493e28` | **[V]** struttura; **[A]** `M4` |
| `results/f4_taylor_cauchy_0005_001.csv` | 9500 | stesse statistiche di sintesi, md5 diverso | **[V]** struttura; provenienza della differenza da documentare |
| `results/f4_scan.csv` | 1 | `[1e-6,1.0001e-6]`, `NOT_CERTIFIED`, lower ≈ `-3.0e120`, resto ≈ `3.0e120` | **[V]** tentativo fallito |
| `results/f4_scan_0005_001.csv` | 1 | `[5e-4,5.01e-4]`, `NOT_CERTIFIED`, lower ≈ `-4.8e114`, resto ≈ `4.8e114` | **[V]** tentativo fallito |

### 2.4 Mancanti

- **[M]** sorgente e CSV dello scan `[0.01,0.2]`.
- **[M]** export della conversazione ChatGPT.
- **[M]** stdout completi delle esecuzioni precedenti.
- **[M]** provenienza della differenza tra i due CSV da 9500 righe.
- **[M]** `fa.py` e `src/fa/` citati da `HANDOFF`: non presenti nel worktree.
  I sorgenti originali del vecchio pacchetto esistono in `/tmp/fa` (fuori dal
  repo); non sono più richiesti dopo la decisione di progetto virtuale.

---

## 3. Risultati computazionali riportati

| Dominio | Metodo | Parametri | Esito riportato | Stato |
|---|---|---|---|---|
| `[0, 0.0005]` | Taylor + Cauchy | `K=50`, `N_THETA=20`, `dps=300` | lower `≈ 3.9019e30` | **[R]** da auditare |
| `[0.0005, 0.01]` | scan Taylor–Cauchy, 9500 intervalli | `N_TAYLOR=50`, `M_TERMS=12`, `R_TAYLOR=0.02` | tutte condizionatamente certificate; min lower `≈ 1.250493e28` | **[A]** `M4_BOUND` |
| `[0, 0.01]` | Taylor globale + Cauchy + bisezione | `K=160`, `N_THETA=50`, `dps=800` | 15 elaborati, 8 foglie, 0 fallimenti; resto `≈ 2.3676e15`; min lower `≈ 9.89e27` | **[R]** da auditare |
| `[0.01, 0.2]` | scan Arb dichiarato | sconosciuti | positivo | **[M]** sorgente/CSV |
| `[0.2, +∞)` | — | — | — | aperto |

Valori di riferimento riportati dal main script: `M_s ≈ 2929.156422`,
`M4 ≈ 1.5171716740070136e112`, `T/R_IN = 0.25`.

---

## 4. Verifiche fatte il 2026-12-03

### 4.1 CSV grandi [V]

Ho parsato i centri degli intervalli Arb e verificato, per entrambi i file da
9500 righe:

- 9500 righe, indici presenti;
- primo `A = 5e-4`, ultimo `B = 0.01`;
- nessuna discontinuità: `A_i = B_{i-1}` entro `1e-60`;
- tutte le righe hanno stato `CONDITIONALLY_CERTIFIED`;
- minimo lower `1.250493e28`, coerente con `f4(0.01) ≈ 1.2504935822e28`.

I due file hanno md5 diverso ma le stesse statistiche di sintesi; la differenza
non è documentata (formattazione o run diverso). Va chiarita prima di citarli
come due certificazioni indipendenti.

### 4.2 CSV piccoli [V]

Entrambi contengono una sola riga, `NOT_CERTIFIED`, con lower negativo e resto
di ordine `1e114–1e120`: sono tentativi falliti, da conservare come provenienza,
non come evidenza.

### 4.3 Copertura della certificazione adattiva [V: ispezione del codice]

`adaptive_certification` fa una visita DFS di `[0,T]`: se nessun intervallo
fallisce, le foglie certificate partizionano `[0,T]`. La copertura è quindi
corretta per costruzione. Il problema non è la copertura, ma l'auditabilità:
le foglie non vengono esportate. Consiglio: in una copia dello script, scrivere
`left,right,lower,depth` in un CSV.

### 4.4 `M_s` e `M4` [V: aritmetica a mano; A: non eseguiti]

- `M_s ≈ 2929.156` con `ρ=0.3`: la formula `M_Φ(ρ)` e i termini dominanti sono
  coerenti con un calcolo manuale (≈ 2927). **[V]**
- `M4 ≈ 1.517e112` è il risultato della propagazione dei maggioranti
  `9→7→5→3→1` sul disco `|t|≤R_IN=0.04`; non è stato eseguito. **[R]**
- `certify_m0_complex_bound.py` produce un `M4` diverso, dell'ordine di
  `4.453e117`, sullo stesso disco `|t|≤0.04`, con una catena più grossolana
  (`M0` su `|t|≤0.08`, quattro passi con `d=0.01`). La catena manuale
  `M0≈1426 → M1≈6.1e10 → … → M4≈4e117` è coerente con il valore dichiarato.
  **[V: plausibilità; A: valore da eseguire]**
- I due `M4` vanno riconciliati: se `1.517e112` è valido, lo scan può usarlo e
  guadagnare circa cinque ordini di grandezza nel resto.

### 4.5 Bug di rigore `rlo` [V]

In `scan_f4_positive.py:160` (e nella copia `fa.py:125`), `compute_tail` usa

```python
rlo ** (ell - 2 * k)
```

per ogni esponente. Per `ell - 2k > 0` serve `rhi`, per `ell - 2k < 0` serve
`rlo`. È numericamente trascurabile (`T` è un intervallo largo circa `1e-150`),
ma la stima non è un upper bound rigoroso. Correggere in una copia e riprodurre
lo scan.

### 4.6 Limite del maggiorante complesso [V]

\[
A(\rho)=e^{-4\rho}\cos(4\rho)>0
\iff \rho<\pi/8\approx0.3927
\iff |t|<\pi^2/64\approx0.1542.
\]

Quindi la certificazione dichiarata su `[0.01,0.2]` non può usare un bound
globale centrato in 0 con questo maggiorante: serve un argomento locale per
centro, oppure una valutazione intervallare diretta di `Φ^(k)` su intervalli in
`x`. Il sorgente mancante deve chiarire quale metodo è stato usato.

### 4.7 `N_THETA = 20` in `certify_f4_near_zero.py` [V]

Il main script è passato a `N_THETA=50` perché con 20 la coda era troppo larga
per gli ordini elevati. `certify_f4_near_zero.py` usa ancora 20, ma si ferma a
`k=116` invece di 336; può bastare, ma le diagnostiche coda/derivata vanno
rifatte.

### 4.8 Packaging [V, risolto 2026-12-03]

`pyproject.toml` dichiarava `build-system = uv_build` e
`[project.scripts] fa = "fa:main"`, ma nel repository non esiste `src/fa`; la
`.venv` conteneva un editable install che puntava a `/tmp/fa`. Decisione:
**progetto virtuale**. Rimossi `[build-system]` e `[project.scripts]`;
`uv.lock` rigenerato (`source = { virtual = "." }`) e `.venv` riallineata con
`uv sync`, che ha rimosso il pacchetto `fa` residuo. Gli script si eseguono con
`.venv/bin/python` e dipendono solo da `python-flint`.

Nota: nella shell corrente `VIRTUAL_ENV` può puntare a `/tmp/fa/.venv`; uv lo
ignora. Per eseguire gli script usare il percorso esplicito `.venv/bin/python`.

### 4.9 Riferimento a Sra [R]

Il riferimento a *Sharp order-four sign regularity of a Jacobi theta kernel*
(2026) non è verificato. In particolare va chiarita la convenzione: il dossier
dice "ordine quattro" ma attribuisce al risultato solo `f1,f2,f3>0`. Da
controllare sulla fonte originale prima di citarlo.

---

## 5. Priorità

1. Eseguire i tre script principali **senza modifiche**, salvare stdout/stderr
   completi, versioni di Python e `python-flint`.
2. Verificare `M0`/`M4`, riconciliare `1.517e112` e `4.453e117`.
3. Verificare formalmente il bound della coda theta (maggiorazione polinomiale,
   monotonia del rapporto, `N_THETA`).
4. Correggere `rlo/rhi` in una copia e riprodurre lo scan; confrontare il CSV.
5. Esportare le foglie adattive e verificare la copertura a livello di artefatto.
6. Recuperare o rifare `[0.01,0.2]` con un metodo valido oltre `t≈0.154`.
7. Dimostrare la coda `t→+∞`. Direzione promettente:
   `L[g]=-g^2(\log g)''`; per `t` grande `\log s ≈ 5\sqrt t-\pi e^{4\sqrt t}`,
   e se `\log f_k ≈ -c_k e^{4\sqrt t}` allora `f_{k+1}>0` e `c_{k+1}=2c_k`.
8. Verificare che `uv sync` ricrei l'ambiente da zero (progetto virtuale).
9. Valutare Lean 4 solo dopo la stabilizzazione.

---

## 6. Criteri per considerare il dossier consolidato

- [x] `README.md` scritto.
- [x] `STATUS.md` scritto.
- [ ] baseline git committata.
- [x] decisione sul packaging: progetto virtuale (2026-12-03).
- [ ] provenienza dei due CSV da 9500 righe documentata.
- [ ] script eseguiti e output conservati.
- [ ] `M4` verificato e riconciliato.
- [ ] bug `rlo/rhi` corretto in una copia e scan riprodotto.
- [ ] foglie adattive esportate.
- [ ] `[0.01,0.2]` recuperato o rifatto.
- [ ] coda `t→+∞` dimostrata.
- [ ] nessuna affermazione su RH senza teorema esplicito.

---

## 7. Changelog

- **2026-12-03** — creato questo documento consolidando `HANDOFF.md`,
  `OPEN_ISSUES.md`, `COMPUTATIONAL_METHOD.md` e un controllo di lettura di
  script e CSV. Nessuno script è stato eseguito; nessun file di codice è stato
  modificato.
- **2026-12-03** — progetto virtuale: rimossi `[build-system]` e
  `[project.scripts]`; `uv.lock` rigenerato; `.venv` riallineata con `uv sync`
  (`fa` rimosso). README e STATUS aggiornati.
