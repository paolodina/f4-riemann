# STATUS — Stato consolidato del dossier

**Data:** 2026-12-04
**Natura:** fotografia dello stato attuale. Non sostituisce `MATHEMATICS.md`,
`COMPUTATIONAL_METHOD.md` e `OPEN_ISSUES.md`; li collega e registra che cosa è
stato verificato, che cosa è assunto e che cosa manca. È stata costruita
consolidando i documenti esistenti, un controllo di lettura di script e CSV e,
dal 2026-12-03, la riproduzione dei tre run principali, la verifica del paper di
Sra e una valutazione diretta di `f4`.

Legenda:

- **[R]** riportato in documenti o script, non riprodotto in questa sessione.
- **[V]** verificato con controllo di lettura, sui dati o per riproduzione.
- **[A]** assunto, o dipendente da un maggiorante non verificato.
- **[M]** mancante.

> **Aggiornamento 2026-12-04 (dopo REVIEW_05).** Lo stato operativo è
> nei certificati: \([0,0.01]\) in `f4_near_zero_cover.json` (8 foglie
> adattive, \(M_4=1.5171716740070136\cdot10^{112}\), derivazione in
> `docs/M4_DERIVATION.md`); \([0.01,0.2]\) in `f4_compact_001_02.json`
> (190 celle, minimo lower \(5.042783\cdot10^{-46}\), \(K=160\),
> \(r=0.002\));
> \([0.2,1]\) in `f4_vector_02_1.json` (800 celle, massimo
> \(E_4=1.989201\cdot10^{-13}\)); \([1,\infty)\) in `dominance_cover.json`
> (109 intervalli, massimo prodotto \(2.5239348418\cdot10^{-67}\), coda
> \(4.7273098688\cdot10^{-766}\)), con regola del prodotto per \(C_r\)
> nella forma \(C_k e^{-3y}(y/Y_1)^k\), bound uniforme
> \(B_{\max}(\log y)^8\), coefficiente \(U_S\) \(S\)-pesato e fattore
> \((1+\varepsilon)^{15}\). Il manifest `MANIFEST.json` v1.1 registra
> sei artefatti correnti, artifact commit e scope;
> `check_dominance.py` è stato portato a M1–M3.
> Le sezioni §4.15 e §4.17 descrivono la versione `v0.1.0` (congelata) e
> sono in parte superate. Dettagli in
> `checkpoints/44_review_04_risolta.md`.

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

**Contesto esterno (2026-12-04).** Una dimostrazione di RH è stata annunciata
e formalizzata in Lean 4 (L. Alpöge con Claude, 20 novembre 2026) e dichiarata
verificata da Lean FRO/Mathlib; la comunità sta ancora discutendone portata e
leggibilità e non esiste un'esposizione in prosa completa. Questo **non**
cambia il lavoro locale: `f4>0` resta un problema indipendente e non è noto un
ponte `f4>0 ⟹ RH`. Fonti esterne, non verificate nel repo:
[Wikipedia](https://en.wikipedia.org/wiki/Alp%C3%B6ge%27s_proof_of_the_Riemann_hypothesis),
[Lean community blog](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/).

**Obiettivo strategico (chiarimento 2026-12-04).** L'obiettivo finale resta
dimostrare RH (vera o falsa) con una dimostrazione il più possibile leggibile,
compatta e non ermetica. `f4>0` è un subgoal indipendente, non un ponte
dimostrato. Se dopo `f4` non emergerà un ponte, cambieremo percorso, non
obiettivo.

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
| `ASYMPTOTIC.md` | bozza del lemma asintotico `f4>0` per `t≥0.2` | costanti base verificate; punto fisso da chiudere |
| `provenance/2026-12-03_chatgpt_qa.md` | risposte della sessione ChatGPT, primo giro | provenienza |
| `provenance/2026-12-03_chatgpt_qa_2.md` | risposte della sessione ChatGPT, secondo giro | formule, errata, bibliografia |

### 2.2 Script

| File | Ruolo | Parametri principali | Stato |
|---|---|---|---|
| `scripts/certify_f4_full_interval.py` | certificazione su `[0,0.01]`: Taylor globale in 0, resto di Cauchy, bisezione adattiva | `dps=800`, `K=160`, `N_THETA=50`, `N_CAUCHY=100`, `RHO_IN=0.20`, `RHO_OUT=0.30` | **[V]** eseguito 2026-12-03; log in `results/logs/` |
| `scripts/certify_f4_near_zero_cover.py` | copia strumentata: esporta foglie, \(M_s\), \(M_4\), stadi e provenance | stessi parametri | **[V]** 2026-12-04; 8 foglie, \(M_4=1.5172e112\) |
| `scripts/check_f4_near_zero_cover.py` | verifica schema/hash/provenienza, foglie contigue e \(M_s/M_4\) | `--tamper` | **[V]** 2026-12-04; copertura `[0,0.01]`, tamper ok |
| `scripts/certify_f4_near_zero.py` | certificazione su `[0,0.0005]` | `dps=300`, `K=50`, `DELTA=5e-4`, `N_THETA=20` | **[V]** eseguito 2026-12-03; log in `results/logs/` |
| `scripts/certify_m0_complex_bound.py` | `M0` su `|t|≤0.08` e propagazione `0.08→0.04` con `d=0.01` | `dps=120`, 50 termini | **[V]** eseguito 2026-12-03; `M4=4.45215307477032e117` |
| `scripts/audit_direct_eval.py` | valutazione diretta di `f1..f4` e `W1..W5` in un punto `t` dalla serie theta | `dps=300`, `N_THETA=30`, `MAX_DERIV=8` | **[V]** nuovo 2026-12-03; controllo numerico, non certificato |
| `scripts/archive/check_asymptotic_constants.py` | costanti di base del lemma asintotico a `T=0.2` (alternativa storica) | `dps=120` | **[V]** nuovo 2026-12-03; archiviato |
| `scripts/export_p4_shift.py` | genera i coefficienti shiftati di `P4` (SymPy) | — | **[V]** 2026-12-04; stesso hash `be8f64d4…` |
| `scripts/verify_p4_shift.py` | verifica il certificato dai coefficienti JSON (solo Arb) | `dps=220` | **[V]** 2026-12-04; 736 coefficienti, minimo `4.135e19` |
| `scripts/asymptotic_p4.py` | calcolo simbolico di `f4(s1)` e tabella diagnostica | SymPy | **[V]** riproduce il log 2026-12-03 |
| `scripts/check_tail_ratios.py` | rapporti `|ρ^(r)|/|s1^(r)|` dalla serie theta | `dps=300`, `N_THETA=40` | **[V]** 2026-12-04; max `2.556e-18` a `t=0.2` |
| `scripts/verify_tail_ratios.py` | bound intervallare dei rapporti su `[0.2,1]` | target `1e-15` | **[V]** 553 intervalli, max `3.489e-18` |
| `scripts/perturbation_bound.py` | AD gradiente/Hessiana di `f4` su box; stima perturbativa | `EPS=1e-15` | **[V]** primo ordine `≤9.51e-6` |
| `scripts/tail_propagation.py` | diagnostica di `δ_k=f_k(s)/f_k(s1)−1` e norme `E_k` | `dps=300`, `N_THETA=40`, `PREC=16` | **[V]** 2026-12-04; `E_0=1.81e-9`, `E_4=7.93e-16` a `t=0.2` |
| `scripts/verify_tail_recurrence.py` | verifica coefficiente-per-coefficiente della ricorrenza per `δ_k`, con `M_k` come serie | `dps=300`, `N_THETA=40`, `PREC=20` | **[V]** 2026-12-04; discrepanza relativa `<1e-295` a `t=0.2` |
| `scripts/tail_e0_bound.py` | bound uniforme di `E_0` su `[0.2,1]` con operatore esatto e coda theta | SymPy + mpmath, `dps=80` | **[V]** 2026-12-04; `E_0≤1.53e-6`; controllo operatore/serie `1.3e-18` |
| `scripts/verify_operator_coefficients.py` | verifica simbolica esatta della forma chiusa di `c_{r,j}` | SymPy, `r≤8` | **[V]** 2026-12-04; forma chiusa e ricorrenza verificate |
| `scripts/certify_tail_e0.py` | certificato Arb del bound uniforme `E_0` su `[0.2,1]`, con assert di grado e `b>0` | `dps=250`, `N_MAX=7`, coda esatta | **[V]** 2026-12-04; `E_0≤1.532e-6`, coda `n>7 <1e-485` |
| `scripts/check_m0_s6.py` | diagnostica di `M_0` e delle costanti `S_r^(0)` | `dps=300`, `PREC=14` | **[V]** 2026-12-04; `S_6` da `8.70` (`t=0.2`) a `0.27` (`t=1`) |
| `scripts/certify_m0_s6.py` | certificato uniforme di `S_r^(0)` su `[0.2,1]` via Cauchy complesso `acb` | `dps=100`, 14 dischi, `r_eff=0.12` | **[V]** 2026-12-04; `S_6≤4963`, `E_1≤7.61e-3<1` |
| `scripts/certify_local.py` | catena locale `E_0→…→E_4` su una cella, con serie complessa e dischi `acb` | `dps=120`, ordine 8, 11 dischi su `[0.5,1]` | **[V]** 2026-12-04; `E_4≤1.74e-45` su `[0.5,1]` |
| `scripts/check_tail_cover.py` | assemblatore d'integrità della copertura `[0.2,1]` | JSON con 31 celle | **[V]** 2026-12-04; copertura senza lacune, massimo `E_4=2.986903e-2` |
| `scripts/check_p4_shift_local.py` | shift locale di `N` e verifica di coefficienti positivi | `X0=27/100`, Arb `dps=200` | **[V]** 2026-12-04; 736 coefficienti positivi, minimo `1492` |
| `scripts/export_p4_shift_local.py` | esporta lo shift locale in JSON (`p4-shift-local` v1.0) | `--x0 27/100` | **[V]** 2026-12-04; SHA-256 `5a2bb709…` |
| `scripts/certify_f4_local.py` | certificato locale diretto `f4(s)>0`: Taylor + Cauchy | `h=5e-4`, `r=2e-3`, `K=160`, `N=40` | **[V]** 2026-12-04; 190 celle su `[0.01,0.2]`, minimo `5.0427829e-46` |
| `scripts/check_f4_compact.py` | assemblatore della copertura `[0.01,0.2]` | JSON con 190 celle | **[V]** 2026-12-04; copertura senza lacune |
| `scripts/certify_dominance_constants.py` | costanti certificate `C_r`, `PR_r`, `B_max`, `U_S`, `K` per `t≥1` | SymPy + Arb, `dps=200` | **[V]** 2026-12-04; `C_8≤6.2481e20`, `PR_max≤1.7537e7`, `B_max≤1.1494e23`, `U_S=2.7318e15`, `K≤3.977999e68` |
| `scripts/certify_dominance_t.py` | dominanza `|f4(s)-f4(s1)|<f4(s1)` per `t≥1` | 109 intervalli, `y≥1000` | **[V]** 2026-12-04; massimo prodotto `2.5239348418e-67`, coda `4.7273098688e-766` |
| `scripts/check_dominance.py` | verifica M1–M3 del certificato di dominanza | JSON, `dps=200`, `--tamper` | **[V]** 2026-12-04; 109 intervalli, monotonia, margini direzionali, tamper |
| `scripts/build_manifest.py` | manifest degli artefatti con artifact commit e scope | `MANIFEST.json` v1.1 | **[V]** 2026-12-04; 6 artefatti correnti + 3 storici |
| `scripts/verify_p4_shift_local.py` | verifica da JSON lo shift locale con soli Arb | `dps=200` | **[V]** 2026-12-04; 0 non positivi in 0,08 s |
| `scripts/archive/scan_f4_positive.py` | scan `[0.0005,0.01]`, passo `1e-6`, 9500 intervalli; scrive CSV | `dps=150`, `N_TAYLOR=50`, `M_TERMS=12`, `R_TAYLOR=0.02`, `M4_BOUND=4.453e117` | **[A]** archiviato; dipende da `M4_BOUND`; bug `rlo` (copia corretta sotto) |
| `scripts/scan_f4_positive_fixed.py` | copia corretta dello scan (`rhi`/`rlo`), output parametrico | stessi parametri, `--limit` per test | **[V]** 2026-12-04; 9500/9500 certificati; CSV identico all'originale alla precisione stampata |
| `scripts/archive/fa.py` | prototipo: singolo intervallo, Taylor e bound della derivata quinta via `T_interval` | `N=4` | **[R]** archiviato, fuori dalla catena |
| `scripts/archive/f4_foo.py` | predecessore di `certify_f4_full_interval.py` | `dps=800`, `K=160`, `N_THETA=20` | **[R]** archiviato |
| `scripts/archive/f4_0.py` | certificazione puntuale di `f4(0)` e diagnostica | `J_MAX=12`, 12 termini | **[R]** archiviato |

### 2.3 Risultati

| File | Righe | Contenuto | Stato |
|---|---:|---|---|
| `results/f4_scan_verified_0005_001.csv` | 9500 | scan `[0.0005,0.01]`, tutte `CONDITIONALLY_CERTIFIED`, min lower `1.250493e28`; run con `M4 ≈ 4.45215e117` | **[V]** struttura; **[A]** `M4` |
| `results/f4_scan_verified_fixed_0005_001.csv` | 9500 | rerun con `rhi`/`rlo` corretti; stessi status e stessi campi stampati del CSV originale | **[V]** 2026-12-04; **[A]** `M4` |
| `results/f4_taylor_cauchy_0005_001.csv` | 9500 | stesse colonne e statistiche, tranne `lower/upper/remainder`; run con `M4` implicito `≈ 1.51771e112` | **[V]** struttura; **[A]** `M4` |
| `results/f4_scan.csv` | 1 | `[1e-6,1.0001e-6]`, `NOT_CERTIFIED`, lower ≈ `-3.0e120`, resto ≈ `3.0e120` | **[V]** tentativo fallito |
| `results/f4_scan_0005_001.csv` | 1 | `[5e-4,5.01e-4]`, `NOT_CERTIFIED`, lower ≈ `-4.8e68`, resto ≈ `4.8e68` | **[V]** tentativo fallito |

I log delle valutazioni dirette sono in
`results/logs/2026-12-03_audit_direct_eval_{grid,fine,magnitudes}.log`.
Le costanti del lemma asintotico sono in
`results/logs/2026-12-03_asymptotic_constants_T0.2.log`.
Il certificato `P4` è in `results/logs/2026-12-04_verify_p4_shift.log`.
I 736 coefficienti shiftati esatti sono in
`results/certificates/p4_shift_coefficients.json` (schema
`p4-shift-coefficients` v1.0, SHA-256
`be8f64d4a5b5a2e9bd354257fd7e20b2e2561f5d032cc6726f58ebc2181f95d2`);
la verifica da file (0,41 s) è in
`results/logs/2026-12-04_verify_p4_shift_from_file.log`.

### 2.4 Mancanti

- **[M]** sorgente, metodo e CSV dello scan `[0.01,0.2]`: non recuperabili; il
  claim è declassato a non supportato.
- **[M]** export completo della conversazione ChatGPT; le risposte alle domande
  di provenienza sono in `docs/provenance/2026-12-03_chatgpt_qa.md`.
- **[M]** stdout delle esecuzioni precedenti al 2026-12-03; quelli del
  2026-12-03 sono in `results/logs/`.
- **[risolto 2026-12-04]** certificato di `f4>0` oltre `[0,0.01]`: coperto
  da `f4_compact_001_02.json`, `f4_vector_02_1.json` e
  `dominance_cover.json`; resta l'audit indipendente, non la certificazione.
- **[M]** il `fa.py` di primo livello e `src/fa/` citati da `HANDOFF` non sono
  presenti; `scripts/archive/fa.py` è un prototipo diverso e resta in archivio.
  I sorgenti originali del vecchio pacchetto esistono in `/tmp/fa`.

---

## 3. Risultati computazionali: riportati e riprodotti

| Dominio | Metodo | Parametri | Esito | Stato |
|---|---|---|---|---|
| `[0, 0.0005]` | Taylor + Cauchy | `K=50`, `N_THETA=20`, `dps=300` | lower `≈ 3.901919e30` | **[V]** riprodotto 2026-12-03 |
| `[0.0005, 0.01]` | scan Taylor–Cauchy, 9500 intervalli | `N_TAYLOR=50`, `M_TERMS=12`, `R_TAYLOR=0.02` | tutte condizionatamente certificate; min lower `≈ 1.250493e28` | **[A]** `M4_BOUND`; CSV non rieseguiti |
| `[0, 0.01]` | Taylor globale + Cauchy + bisezione, foglie esportate | `K=160`, `N_THETA=50`, `dps=800` | 15 elaborati, 8 foglie, 0 fallimenti; resto `≈ 2.3676e15`; min lower `≈ 9.890567e27`; certificato `f4_near_zero_cover.json` | **[V]** certificato esportato; \(M_4\) da auditare (`M4_DERIVATION.md`) |
| `[0.01, 0.2]` | 190 celle, Taylor + Cauchy, \(M\) sul rettangolo, `K=160` | `h=5e-4`, `r=2e-3`, `N=40` | min lower `5.0427829e-46` | **[V]** certificato; audit pendente |
| `[0.2, +∞)` | vettoriale su `[0.2,1]`; dominanza su `[1,∞)` | 800 celle; 109 intervalli | max `E4=1.989201e-13`; prodotto max `2.5239348418e-67`, coda `4.7273098688e-766` | **[V]** certificato; audit pendente |

Valori di riferimento riportati dal main script: `M_s ≈ 2929.156422`,
`M4 ≈ 1.5171716740070136e112`, `T/R_IN = 0.25`.

Valutazione diretta (non certificata, §4.13): `f4>0` su tutti i punti
campionati tra `0.0005` e `10`.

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

I due file differiscono **solo** nelle colonne `lower`, `upper` e `remainder`;
`index`, `A`, `B`, `center_value`, `variation` e `status` sono identici. Il
rapporto dei resti è costante su tutte le righe (`2.933465085639e5`), coerente
con il rapporto tra i due `M4` (`4.452153e117 / 1.517711e112 ≈ 2.9335e5`).
Quindi non sono due certificazioni indipendenti: sono due run dello stesso scan
con maggioranti diversi. `f4_scan_verified_0005_001.csv` corrisponde al `M4` più
grossolano (`≈ 4.45215e117`); `f4_taylor_cauchy_0005_001.csv` a quello più
stretto (`M4` implicito `≈ 1.51771e112`).

### 4.2 CSV piccoli [V]

Entrambi contengono una sola riga, `NOT_CERTIFIED`, con lower negativo e resto
di ordine `1e68–1e120`: sono tentativi falliti, da conservare come provenienza,
non come evidenza.

### 4.3 Copertura della certificazione adattiva [V: ispezione del codice]

`adaptive_certification` fa una visita DFS di `[0,T]`: se nessun intervallo
fallisce, le foglie certificate partizionano `[0,T]`. La copertura è quindi
corretta per costruzione. Il problema non è la copertura, ma l'auditabilità:
le foglie non vengono esportate. Consiglio: in una copia dello script, scrivere
`left,right,lower,depth` in un CSV.

### 4.4 `M_s` e `M4` [V: eseguiti il 2026-12-03]

- `M_s = 2929.156422384…` riprodotto da `certify_f4_full_interval.py` e
  `certify_f4_near_zero.py` con `ρ=0.3`. **[V]**
- `certify_m0_complex_bound.py` eseguito: `M0 = 1431.312467…`,
  `M1 = 6.145966137782152e10`, `M2 = 1.1331869930e26`,
  `M3 = 3.8523382833e56`, `M4 = 4.45215307477032e117` su `|z|≤0.04`.
  Il valore riportato `4.453e117` è quindi arrotondato. **[V]**
- `certify_f4_full_interval.py` (e `certify_f4_near_zero.py`) producono
  `M4 = 1.5171716740070136e112` sullo stesso disco `|t|≤0.04`, con una catena
  più stretta (maggioranti iniziali con `gap=0.05`, propagazione
  `9→7→5→3→1`). **[V]**
- I due valori sono entrambi plausibili e di origine diversa; la differenza tra
  i due CSV corrisponde esattamente a questo fattore (vedi §4.1). **[V]**
- La *validità matematica* delle derivazioni non è ancora formalizzata: la
  riproduzione conferma che gli script ristampano gli stessi numeri, non che i
  maggioranti siano corretti. **[A]**

### 4.5 Bug di rigore `rlo` [V]

In `scripts/archive/scan_f4_positive.py:160` (e nella copia
`scripts/archive/fa.py:125`), `compute_tail` usa

```python
rlo ** (ell - 2 * k)
```

per ogni esponente. Per `ell - 2k > 0` serve `rhi`, per `ell - 2k < 0` serve
`rlo`. È numericamente trascurabile (`T` è un intervallo largo circa `1e-150`),
ma la stima non è un upper bound rigoroso.

**Fix 2026-12-04.** La copia `scripts/scan_f4_positive_fixed.py` usa `rhi`
per esponenti positivi e `rlo` per negativi. Il rerun completo (9500
intervalli) certifica tutti gli intervalli; il CSV
`results/f4_scan_verified_fixed_0005_001.csv` coincide campo per campo
con `results/f4_scan_verified_0005_001.csv` alla precisione stampata
(min lower `1.250493e28`). Resta condizionato a `M4_BOUND` e non fa
parte della catena finale `[0,0.01]`, coperta da
`certify_f4_full_interval.py`.

### 4.6 Limite del maggiorante complesso [V]

Il maggiorante \(M_\Phi(\rho)\) richiede \(4\rho<\pi/2\), cioè
\(\rho<\pi/8\approx0.3927\) e \(|t|<\pi^2/64\approx0.1542\). Attenzione:
\(A(\rho)=e^{-4\rho}\cos(4\rho)>0\) da solo **non** è equivalente a
\(\rho<\pi/8\): \(A\) è positivo anche per \(3\pi/8<\rho<5\pi/8\), dove la
disuguaglianza \(\Re(e^{4z})\ge e^{-4\rho}\cos(4\rho)\) fallisce. Il codice
ora controlla esplicitamente \(4\rho<\pi/2\); i run attuali usano
\(\rho\le0.3\), quindi sono nel range valido.

Quindi la certificazione dichiarata su `[0.01,0.2]` non può usare un bound
globale centrato in 0 oltre \(t\approx0.1542\): serve un argomento locale per
centro, oppure una valutazione intervallare diretta di `Φ^(k)` su intervalli in
`x`. Il sorgente mancante deve chiarire quale metodo è stato usato.

### 4.7 `N_THETA = 20` in `certify_f4_near_zero.py` [V, eseguito]

Il main script è passato a `N_THETA=50` perché con 20 la coda era troppo larga
per gli ordini elevati. `certify_f4_near_zero.py` usa ancora 20 e si ferma a
`k=116` invece di 336. Eseguito il 2026-12-03: `POSITIVITA' CERTIFICATA` su
`[0,0.0005]` con lower `3.901919248920385e30`, resto `1.3455761626e15`,
`M4=1.5171716740070136e112`. Con questi parametri il bound della coda è quindi
sufficiente; le diagnostiche dettagliate restano da formalizzare.

### 4.8 Packaging [V, risolto 2026-12-03]

`pyproject.toml` dichiarava `build-system = uv_build` e
`[project.scripts] fa = "fa:main"`, ma nel repository non esiste `src/fa`; la
`.venv` conteneva un editable install che puntava a `/tmp/fa`. Decisione:
**progetto virtuale**. Rimossi `[build-system]` e `[project.scripts]`;
`uv.lock` rigenerato (`source = { virtual = "." }`) e `.venv` riallineata con
`uv sync`, che ha rimosso il pacchetto `fa` residuo. Gli script si eseguono con
`.venv/bin/python`; gli script principali dipendono da `python-flint`, mentre
`export_p4_shift.py`, `asymptotic_p4.py` e `perturbation_bound.py` richiedono
anche SymPy (dipendenza di sviluppo); `verify_p4_shift.py` usa solo
`python-flint`.

Nota: nella shell corrente `VIRTUAL_ENV` può puntare a `/tmp/fa/.venv`; uv lo
ignora. Per eseguire gli script usare il percorso esplicito `.venv/bin/python`.

### 4.9 Riferimento a Sra [V, verificato sulla fonte]

Il preprint esiste ed è stato letto:

- S. Sra, *Sharp order-four sign regularity of a Jacobi theta kernel*, v1,
  10 ottobre 2026, 11 pp., identificatore `hexagon:2610.00721v1`,
  <https://suvrit.github.io/papers/csordas/>. Nessun arXiv/DOI nella pagina.

Contenuto verificato:

- la `Φ` del paper è esattamente la (1.1) del progetto;
- `H(z)=∫_0^∞ Φ(t)cos(zt)dt = Ξ(z/2)/8`, con `Ξ(z)=ξ(1/2+iz)`;
- `s(t)=Φ(√t)`, `f=s'²−ss''`, kernel di Hankel `K(x,y)=Φ(√(x+y))`;
- **Theorem 1.1**: `W1>0`, `W2<0`, `W3<0`, `W4>0` per `t≥0` (sotto
  Assumption 1.5, modello di fiducia nell'aritmetica intervallare); il kernel è
  strict reverse-regular fino all'ordine quattro, ma **non RR5**:
  `W5[s](10⁻²)<0`;
- **Corollary 4.1**: `L(s)`, `L²(s)`, `L³(s)>0`, cioè `f1,f2,f3>0`. **`f4` non è
  trattato dal paper**;
- metodo: stime polinomiali esatte per `t≥1` e aritmetica intervallare su
  `[0,1]`; l'ordine quattro è sharp.

### 4.10 Riproduzione dei run principali (2026-12-03) [V]

| Script | Esito | Tempo | Log |
|---|---|---|---|
| `certify_m0_complex_bound.py` | `M0=1431.312467…`, `M4=4.45215307477032e117` | 0,03 s | `results/logs/2026-12-03_certify_m0_complex_bound.log` |
| `certify_f4_near_zero.py` | `POSITIVITA' CERTIFICATA` su `[0,0.0005]`, lower `3.9019192489e30` | 0,14 s | `results/logs/2026-12-03_certify_f4_near_zero.log` |
| `certify_f4_full_interval.py` | `POSITIVITA' CERTIFICATA SU [0,0.01]`, 15 elaborati / 8 certificati / 0 falliti, min lower `9.8905673426e27` | 6,7 s | `results/logs/2026-12-03_certify_f4_full_interval.log` |

La riproduzione conferma che gli script, eseguiti senza modifiche, producono gli
stessi valori riportati. Non sostituisce l'audit matematico delle derivazioni né
la verifica indipendente dell'aritmetica intervallare.

### 4.11 Interrogazione della sessione ChatGPT (2026-12-03)

Le risposte grezze sono in `docs/provenance/2026-12-03_chatgpt_qa.md`. Punti
salienti:

- **[CONVO] NESSUN PONTE** tra `f4>0` e RH. L'obiettivo finale resta `f4>0`
  globale; la relazione con Laguerre–Pólya è menzionata solo come contesto.
- **[M] `[0.01,0.2]` non supportato.** La sessione non ricorda script, metodo,
  parametri, `M4`, lower bound, né come sia stato trattato `t>0.154`. Il claim
  va rimosso dall'evidenza e rifatto.
- **`M4=4.453e117`**: la sessione non ne identifica la provenienza; localmente è
  stato ricondotto a `certify_m0_complex_bound.py` (§4.4).
- **Sra 2026**: la sessione non forniva DOI, arXiv né enunciato letterale; il
  preprint è stato poi reperito e verificato esternamente (§4.9).
- **Tentativi falliti**: l'unico documentato è il problema `N_THETA=20`; non
  risulta alcun punto con `f4<0`.
- **Coda `t→∞`**: nessuna dimostrazione, nessun lemma parziale.
- **Script/output**: nessuna versione canonica ulteriore; i file del repo sono
  byte-identici a `/tmp/fa` (§4.12).

Secondo giro (2026-12-03): nessuna formula nuova rispetto ai documenti; il
passaggio sign-regularity → `f1,f2,f3` non era documentato nella conversazione,
ma è ora verificato nel paper di Sra (§4.9). Risposte grezze in
`docs/provenance/2026-12-03_chatgpt_qa_2.md`.

### 4.12 Provenienza dei file [V]

Tutti gli script e i CSV del repo sono byte-identici alle copie originali in
`/tmp/fa` (sha256). Non esistono quindi versioni perdute nel passaggio; non
esiste però neanche lo script `[0.01,0.2]`, che non è mai stato salvato.

### 4.13 Valutazione diretta di `f4` (2026-12-03) [V: evidenza numerica]

Nuovo script `scripts/audit_direct_eval.py`: valuta `Φ^(l)(√t)` dalla serie
theta, applica la regola della catena e calcola `L^k(s)` e i Wronskiani, senza
usare la serie di Taylor in 0. Parametri: `dps=300`, `N_THETA=30`,
`MAX_DERIV=8`.

Punti scelti (`results/logs/2026-12-03_audit_direct_eval_magnitudes.log`):

| t | f4 (mid) | segno |
|---:|---:|---|
| 0.01 | `1.2504935822e28` | POS |
| 0.10 | `1.2066161703e-1` | POS |
| 0.11 | `1.7498962735e-5` | POS |
| 0.20 | `1.3082863667e-45` | POS |
| 0.50 | `2.9190320317e-265` | POS |
| 1 | `2.1715486955e-1065` | POS |
| 2 | `1.7983944191e-6089` | POS |
| 5 | `1.0023572349e-167075` | POS |
| 10 | `2.7683502741e-6799448` | POS |

Su tutti i punti campionati (`0.0005`–`10`) il segno è positivo. Il valore a
`t=0.01` coincide con `f4(0.01)=1.2504935822e28` del certificato del progetto.
Sui punti campionati la funzione decresce poi in modo super-esponenziale;
l'infimo su `[0,∞)` sembra `0`, non raggiunto.

Controlli di coerenza con il paper: a `t=0.01` si ha `W5[s]<0` e
`(log W4)''>0`; l'identità `(log W4)'' = W3·W5/W4²` è stata verificata
numericamente in una sessione non salvata: il controllo va aggiunto a uno
script e a un log. Quindi il fallimento del quinto ordine **non** contraddice
`f4>0`: la sign-regularity si ferma a `f3`, mentre `f4` resta positivo. La
positività di `f4` non è una conseguenza della gerarchia di sign-regularity del
kernel; richiede un argomento diverso.

La valutazione diretta è un controllo numerico, non un certificato formale: non
include una maggiorazione rigorosa della coda theta.

### 4.14 Certificato `P4` (2026-12-04) [V: computer-assisted]

Il numeratore `N` di `P4`, shiftato in `x=X+u`, `y=Y+z` con `X=√0.2`,
`Y=πe^{4X}`, ha 736 coefficienti in `u,z`. `scripts/export_p4_shift.py`
genera il file; `scripts/verify_p4_shift.py`
(`dps=220`) verifica che tutti i lower bound Arb siano strettamente positivi;
il minimo è `4.135e19`. Quindi `N>0` per `x≥X`, `y≥Y`; poiché
`y(x)=πe^{4x}≥Y`, si ha `P4(x,y(x))>0` per ogni `x≥X`. Segue
`f4(s_1)(t)>0` per ogni `t≥0.2`.

Riproducibilità: i 736 coefficienti shiftati sono esportati in
`results/certificates/p4_shift_coefficients.json` (6,5 MB, schema
`p4-shift-coefficients` v1.0, SHA-256 `be8f64d4…`).
`scripts/verify_p4_shift.py --coefficients` controlla schema e hash prima di
Arb e riproduce il certificato in 0,41 s (log
`results/logs/2026-12-04_verify_p4_shift_from_file.log`).

Resta la coda `s−s_1`: le derivate di `ε` fino all'ordine 8 vanno maggiorate
per concludere `f4(s)>0`. **[chiuso 2026-12-04]** La coda è ora coperta dal
certificato di dominanza `dominance_cover.json` (109 intervalli, coda
`4.7273e-766`), vedi §4.18–4.19; questa frase descrive il piano del
2026-12-03 ed è storica.

### 4.15 Bound della coda (2026-12-04) [V: parziale]

- `scripts/verify_tail_ratios.py` certifica su `[0.2,1]` (553 intervalli,
  passo `1e-3`) che
  `|ρ^(r)|/|s1^(r)| ≤ 1e-15` per `r=0..8`; massimo `3.489e-18`.
- Amplificazione misurata su `f4`: `|f4(s)−f4(s1)|/|f4(s1)| ≤ 7.93e-16` a
  `t=0.2`, `1.1e-35` a `0.36`, `1.4e-211` a `1`.
- `scripts/perturbation_bound.py` (AD, ε=1e-15, box intervallare che copre il
  segmento `s1→s`): primo ordine relativo `≤9.51e-6` (massimo a `t=1`),
  secondo ordine `≤1.00e-13` sul grid `t=0.2..1`.
- `scripts/tail_propagation.py` (diagnostica, 2026-12-04): con
  `δ_k=f_k(s)/f_k(s1)−1` e `E_k=max_{r≤8−2k}|δ_k^(r)|/r!`, a `t=0.2`
  `E_0=1.81e-9`, `E_1=5.35e-10`, `E_2=4.20e-11`, `E_3=6.44e-13`,
  `E_4=7.93e-16`; per `t≥0.2` le norme decrescono rapidamente.
- `scripts/verify_tail_recurrence.py` confronta `δ_{k+1}` con il membro
  destro della ricorrenza, con `M_k` come serie: a `t=0.2` la discrepanza
  relativa massima è `<1e-295` (caso peggiore `k=0`, `r=0`).
- `scripts/tail_e0_bound.py` (2026-12-04): bound uniforme
  `E_0≤1.53e-6` su `[0.2,1]`, coda `n≥3` inclusa (`2.3e-43` a `r=8`).
  Usa l'operatore esatto `D_t^8=Σ c_{8,j}L^j`; per ogni `n,j`,
  `T_n^jR_n=P/Q` con `deg P−deg Q=j`, e `j/(n²−1)<Y` dà la monotonia in
  `y`. Controllo operatore vs serie diretta: differenza relativa `1.3e-18`.
- `scripts/certify_tail_e0.py` (Arb, `dps=250`): certifica
  `E_0≤1.532129398e-6` su `[0.2,1]`, intervallo di ampiezza `2.9e-256`,
  coda `n>7 <1e-485` (derivate esplicite di `R_n`, espansione di `L_0^j`
  e assert di monotonia per ogni `(j,m,n)`). Verifica grado relativo `j`,
  `b_{n,j}>0` e
  costruzione algebrica del maggiorante.
- `scripts/check_m0_s6.py` (diagnostica): con la formula esplicita di `M_0`,
  `S_6^(0)` scende da `8.70` (`t=0.2`) a `0.27` (`t=1`); `S_4^(0)` da `0.74`
  a `0.13`. Primo passo `E_0→E_1`: lineare `≤1.64e-5`, quadratico
  `≈2.3e-9` (include il termine `δ_0 h δ_0''`).
- `scripts/certify_m0_s6.py` (2026-12-04): Cauchy complesso con `acb`.
  14 dischi di raggio `0.155` su `[0.2,1]`, `M_0≠0`, raggio interno
  `0.12`; `S_6^(0)≤4963`, `S_4^(0)≤71.4`, `S_2^(0)≤1.02`. Quindi
  `E_1(r)` calcolato per ogni `r≤6`, massimo a `r=6`:
  `E_1≤(2+S_6)E_0+1.35e-8≈7.61e-3<1`: **primo passo certificato**.
- `scripts/certify_local.py` (2026-12-04): catena locale completa su
  `[0.5,1]` con serie complessa di ordine 8 e 11 dischi `acb`:
  `E_1≤7.93e-48`, `E_2≤3.89e-46`, `E_3≤8.70e-46`, `E_4≤1.74e-45`.
  Quindi `f_4(s)>0` su `[0.5,1]` (cella facile).
- Cella decisiva `[0.2,0.21]` (2026-12-04): un disco centrato in `0.205`,
  `r_big=0.2`, `r_eff=0.19`; `E_1≤6.47e-4`, `E_2≤6.21e-3`,
  `E_3≤1.45e-2`, `E_4≤2.99e-2<1`. Quindi `f_4(s)>0` anche qui, con
  margine `≈33`.
- **Copertura completa di `[0.2,1]` (2026-12-04):** celle `[0.2,0.21]`,
  `[0.21,0.22]`, `[0.22,0.23],…,[0.49,0.5]`, `[0.5,1]`, tutte con
  `E_4<1`. Massimo globale `E_4≤2.99e-2` nella prima cella; per le celle
  oltre `0.3` il bound scende sotto `1e-15`. Quindi `f_4(s)>0` su
  `[0.2,1]`.
- `scripts/check_tail_cover.py` verifica il JSON
  `results/certificates/tail_cover_02_1.json`: 31 celle ordinate,
  copertura `[0.2,1]` senza lacune, massimo `E_4=2.986903e-2`.

### 4.16 Base `f4(s1)` nel compatto (2026-12-04) [V: numerico]

Valutando \(N(x,\pi e^{4x})\) con i coefficienti shiftati e, in modo
indipendente, con SymPy:
- \(N>0\) per \(x<0.117012\) (\(t<0.01369\));
- \(N<0\) per \(0.117012<x<0.208297\) (\(0.01369<t<0.04339\));
- \(N>0\) per \(x>0.208297\).

Uno shift locale a \(X_0=0.27\) ha tutti i 736 coefficienti positivi
(minimo lower bound \(\approx1492\)): quindi \(N>0\), e `f4(s1)>0`, per
\(x\ge0.27\) (\(t\ge0.0729\)). Lo scan \(0.22\)–\(0.26\) dà
\(170,96,61,14,7\) coefficienti non positivi: \(0.27\) è la soglia
semplice minima. Il certificato è esportato in
`results/certificates/p4_shift_local_027.json` (schema
`p4-shift-local` v1.0, SHA-256
`5a2bb709a615470d9b75863d2c7522a482e1db4c15d5b446e58213438d6beda2`);
il verificatore Arb lo riproduce in 0,08 s.
Quindi `f4(s1)` è **negativa** su \(t\in(0.01369,0.04339)\). La
propagazione logaritmica non può partire da `f4(s1)>0` su tutto
`[0.01,0.2]`; il compatto richiede un certificato diretto di `f4(s)` in
quella zona. La valutazione diretta dà comunque `f4(s)>0` a `t=0.0144`,
`0.02`, `0.03`, `0.04`, `0.05`: la coda compensa la negatività della
base. La via AD non è un certificato (resto di ordine ≥3, copertura
uniforme in `x`).

### 4.17 Compatto `[0.01,0.2]` certificato (2026-12-04)

`scripts/certify_f4_local.py` certifica direttamente `f4(s)>0` su 190
celle di ampiezza `0.001` che coprono `[0.01,0.2]`, con
`h=0.0005`, `r=0.002`, `K=160`, `N_THETA=40`:
- Taylor di `f4(s)` in `t0` dalla serie theta;
- Horner intervallare su `[t0-h,t0+h]`;
- resto di Cauchy con \(M\) sul rettangolo `[t0-r,t0+r]×[-r,r]`;
- coda theta `n>40` maggiorata separatamente, con gradiente della
  quarta iterata di Laguerre e \(|A[r][l]|\).

Minimo lower bound: `5.0427829e-46` (cella `[0.199,0.2]`). Il JSON
`results/certificates/f4_compact_001_02.json` e il checker rafforzato
`check_f4_compact.py` verificano copertura, geometria, parametri,
provenienza (`code_sha256`, commit, log) e positività in Arb.

Insieme a `[0,0.01]` (certificato principale) e `[0.2,1]` (catena
asintotica), si otterrebbe
\[
f_4(s)(t)>0\qquad\forall t\in[0,1].
\]
**Coda propagata uniformemente.** `certify_f4_local.py` maggiora le
derivate `0..8` della coda con `T_r<10^{-1000}` (uniforme su
`[0.01,0.2]`). Per ogni cella calcola un enclosure `S_r(I)` delle
derivate troncate su tutta la cella (Horner intervallare della serie di
Taylor di `s`, più resto di Cauchy), valuta il gradiente di `f_4` sulla
box `S_r(I)±T_r` con l'AD intervallare, e usa direttamente
\(\sum_r\sup|\partial f_4/\partial s^{(r)}|T_r\), senza fattori
empirici. Contributo: \(<10^{-3399}\). Le 190 celle passano ancora
(`fail=0`, minimo lower `5.0427829e-46`). Il claim `[0,1]` è quindi
chiuso nel modello di aritmetica intervallare adottato; la coda
`t\ge1` è certificata separatamente in §4.18.

### 4.18 Coda `t≥1` certificata (2026-12-04, corretta dopo REVIEW_05)

`scripts/certify_dominance_constants.py` e
`scripts/certify_dominance_t.py` certificano
\[
|f_4(s)-f_4(s_1)|<f_4(s_1)\qquad(t\ge1).
\]
Per \(y=\pi e^{4x}\in[Y_1,1000]\), \(Y_1=\pi e^4\), con
\(\rho=s-s_1\), \(\delta_0=\rho/s_1\):
- \(C_k\) maggiora
  \(|\delta_0^{(k)}(y)|/k!\le C_k e^{-3y}(y/Y_1)^k\), con
  l'operatore completo \(D_t^r\);
- **regola del prodotto**:
  \[
  \frac{\rho^{(r)}}{s_1^{(r)}}=
  \sum_{k=0}^r\binom rk\frac{s_1^{(r-k)}}{s_1^{(r)}}\delta_0^{(k)},
  \]
  quindi \(|\rho^{(r)}/s_1^{(r)}|\le e^{-3y}PR_r\), dove \(PR_r\) è
  valutato con i \(Q_m\) intervallari su 300 intervalli log di
  \([Y_1,1000]\) e con un bound uniforme
  \(B_r e^{-3y}(\log y)^r\) su \([1000,+\infty)\), con
  \(B_{\max}=\max_r B_r=1.1494\cdot10^{23}\); per \(r\le8\) si usa
  \(B_{\max}e^{-3y}(\log y)^8\). Il massimo finito è
  \(PR_{\mathrm{finite,max}}=1.3448\cdot10^7\); il massimo globale è
  \(PR_{\max}=1.7537\cdot10^7\le C_{\max}=6.2481\cdot10^{20}\).
  In particolare \(\varepsilon=|\rho^{(8)}/s_1^{(8)}|\le
  C_{\max}e^{-3y}\) su \([Y_1,1000]\);
- \(M_r=e^{5x-y}\sum_{j=1}^r|c_{r,j}(x)|\,|T^jP_1(y)|\) racchiude
  \(|s_1^{(r)}|\) sull'intervallo, con
  \(T[P]=2yP'+(5/2-2y)P\);
- \(A\) è la somma dei monomiali assoluti, con la ricorrenza
  maggiorante di \(L\);
- \(f_4(s_1)\ge e^{80x-16y}N_{4,00}/(2^{25}x^{52})\), dove
  \(N_{4,00}=N_4(X_0,Y_0)>0\) dal certificato shiftato;
- il coefficiente \(S\)-pesato è
  \(U_S=2.73179368174387\cdot10^{15}\) (raggi iniziali
  \(S_r=\sum_j|c_{r,j}(1)|\)), e
  \(K=U_S A_{\max}^{16}\le3.9779993711\cdot10^{68}\);
- \(16\varepsilon(1+\varepsilon)^{15}A/f_4(s_1)<1\).

Risultati: 109 intervalli, prodotto massimo \(2.5239348418\cdot10^{-67}<1\);
coda \(y\ge1000\): \(4.7273098688\cdot10^{-766}\), con il fattore
\((1+\varepsilon)^{15}\) incluso. Segue \(f_4(s)>0\) per \(t\ge1\).
Insieme a \([0,1]\), si ha
\[
f_4(s)(t)>0\qquad\forall t\ge0.
\]
`scripts/check_dominance.py` ricostruisce le costanti dal codice
(compresi \(PR_r\), \(B_{\max}\), \(U_S\), \(K\), \(N_{4,00}\)),
verifica copertura direzionale su `D.partition()`, prodotti e coda
con margini outward, monotonia della coda e provenienza, e con
`--tamper` controlla che certificati alterati (micro-lacune, midpoint,
path, margine direzionale, \(X_0\times10\)) vengano rifiutati. I log dei
checker sono in `results/logs/2026-12-04_check_dominance.log`,
`2026-12-04_check_f4_vector_full.log`,
`2026-12-04_check_f4_compact_full.log` e
`2026-12-04_verify_shift_all.log`.

### 4.19 Certificato vettoriale `[0.2,1]` (2026-12-04)

`scripts/certify_vector_cover.py` copre \([0.2,1]\) con 800 celle di
ampiezza \(0.001\). Per ogni cella:
- i numeratori shiftati \(N_1,\dots,N_4\) (certificato
  `f_shift_all_030.json`, \(X_0=3/10\), coefficienti positivi) danno
  \(|G_k|\) dal basso;
- un Taylor model di \(N_k\) e il bound polare armonico per il
  denominatore danno \(M_k=\sup|1/M_k|\) sul disco \(\rho=0.002\),
  senza zeri;
- \(H_j=(1/M_k)^{(j)}/j!\), \(j\le80\), sono resi uniformi sulla cella
  con correzione binomiale e coda di Cauchy;
- \(e_0\) è vettoriale, dalla serie theta intervallare;
- la ricorrenza di \(\delta_k\) è propagata per-derivata.

Massimo \(E_4=1.9892\cdot10^{-13}\) (cella \([0.2,0.201]\)); ultima
cella \(1.36\cdot10^{-207}\). Certificato
`results/certificates/f4_vector_02_1.json` (sha256 `88df53c6…`),
checker `check_f4_vector.py`. I vecchi `tail_cover_02_1.json`,
`certify_local.py` e `certify_m0_s6.py` sono superati.

---

## 5. Priorità

1. **[fatto 2026-12-03]** Eseguire i tre script principali senza modifiche e
   salvare stdout/stderr completi; log in `results/logs/`. Versioni: Python
   3.14.4, `python-flint` 0.9.0.
2. Verificare formalmente `M0`/`M4`: disuguaglianze complesse, ramo di `sqrt`,
   propagazione. I valori sono riprodotti e riconciliati (§4.4), non ancora
   dimostrati.
3. Verificare formalmente il bound della coda theta (maggiorazione polinomiale,
   monotonia del rapporto, `N_THETA`).
4. Correggere `rlo/rhi` in una copia e riprodurre lo scan; confrontare il CSV.
5. Esportare le foglie adattive e verificare la copertura a livello di artefatto.
6. **[fatto 2026-12-04]** Rifatto `[0.01,0.2]` da zero con un metodo valido
   oltre `t≈0.154`: 190 celle, minimo lower `5.0427829e-46`
   (`certify_f4_local.py`).
7. **[fatto 2026-12-04]** Coda `t→+∞` chiusa per dominanza su `[1,∞)`
   (`certify_dominance_t.py`, operatore completo). Resta come via
   alternativa l'idea `L[g]=-g^2(\log g)''`: per `t` grande
   `\log s ≈ 5\sqrt t-\pi e^{4\sqrt t}`, e se
   `\log f_k ≈ -c_k e^{4\sqrt t}` allora `f_{k+1}>0` e `c_{k+1}=2c_k`.
8. Verificare che `uv sync` ricrei l'ambiente da zero (progetto virtuale).
9. Valutare Lean 4 solo dopo la stabilizzazione.
10. **[fatto 2026-12-04]** Valutazione diretta trasformata in certificati su
    `[0.01,1]`; la coda `t≥1` è coperta dalla dominanza.
11. Usare il paper di Sra come riferimento metodologico (stime polinomiali
    esatte per `t≥1` + aritmetica intervallare su `[0,1]`).
12. **[fatto 2026-12-04]** `docs/ASYMPTOTIC.md` aggiornato con la chiusura
    (via diretta `P4`, certificato vettoriale, dominanza).
13. Aggiungere script/log per l'identità `(log W4)''=W3·W5/W4²` e per i bound
    `ε'`,`ε''` (review 00 §4.1–4.2).

---

## 6. Criteri per considerare il dossier consolidato

- [x] `README.md` scritto.
- [x] `STATUS.md` scritto.
- [x] documenti più vecchi allineati a STATUS.
- [x] baseline git committata.
- [x] decisione sul packaging: progetto virtuale (2026-12-03).
- [x] provenienza dei due CSV da 9500 righe documentata.
- [x] script eseguiti e output conservati (`results/logs/`).
- [x] `M4` riprodotto e riconciliato.
- [ ] derivazione di `M4` verificata formalmente: nota di derivazione in
      `docs/M4_DERIVATION.md`; resta l'audit indipendente del codice e
      dei lemmi analitici (evenezza/analyticità).
- [x] bug `rlo/rhi` corretto in una copia e scan riprodotto
      (`scripts/scan_f4_positive_fixed.py`; 9500/9500, CSV identico).
- [x] foglie adattive esportate in `f4_near_zero_cover.json` con
      checker `check_f4_near_zero_cover.py`.
- [x] `[0.01,0.2]` rifatto: 190 celle, minimo lower `5.0427829e-46`.
- [x] coda `t→+∞` coperta dalla dominanza su `[1,∞)`.
- [x] risposte ChatGPT acquisite (`docs/provenance/`).
- [x] paper di Sra reperito e verificato.
- [x] valutazione diretta di `f4` su griglia `[0.0005,10]` (evidenza numerica).
- [x] certificato formale di `f4>0` per `[0.01,1]` (compatto + vettoriale).
- [x] bozza del lemma asintotico `T=0.2`; costanti base verificate.
- [x] certificato `P4>0` per `x≥√0.2` (736 coefficienti, Arb).
- [x] coefficienti shiftati esportati con schema e hash (`results/certificates/`).
- [x] bound intervallare dei rapporti della coda su `[0.2,1]` (`≤3.49e-18`).
- [x] stima perturbativa AD su `f4`, box che copre il segmento (`≤9.51e-6`).
- [x] diagnostica della propagazione logaritmica `δ_k` e norme `E_k`
      (`E_0=1.81e-9`, `E_4=7.93e-16` a `t=0.2`).
- [x] bound uniforme `E_0≤1.53e-6` su `[0.2,1]`, certificato Arb.
- [x] versione intervallare Arb del bound `E_0` (`certify_tail_e0.py`).
- [x] costanti uniformi `S_r^(0)` per il passo `E_0→E_1` (Cauchy `acb`).
- [x] catena locale `E_0→…→E_4` su `[0.5,1]` (`E_4≤1.74e-45`).
- [x] catena locale sulla cella decisiva `[0.2,0.21]` (`E_4≤2.99e-2`).
- [x] estensione a `[0.21,0.5]` (28 celle da `0.01`).
- [x] copertura completa di `[0.2,1]` senza lacune.
- [x] compatto `[0.01,0.2]`: 190 celle dirette, minimo lower `5.04e-46`.
- [x] `f4(s)>0` su `[0,1]` (unione di `[0,0.01]`, `[0.01,0.2]`,
      `[0.2,1]`); coda theta propagata alle 8 derivate e a `f4` con
      gradiente uniforme sulla cella (`T_r<1e-1000`, contributo
      `<1e-3399`, nessun fattore empirico).
- [x] bound rigoroso della coda `n>40` per `E_0` (`n>7 <1e-485`).
- [x] coda `t≥1` certificata per dominanza (109 intervalli, massimo
      `2.5239348418e-67`, coda `4.7273098688e-766`; dopo REVIEW_05 con
      regola del prodotto \((y/Y_1)^k\), \(U_S\), bound uniforme
      \(B_{\max}(\log y)^8\) e fattore \((1+\varepsilon)^{15}\)).
- [x] lemma asintotico completo: `f4(s)>0` su `[0,∞)`. 
- [ ] audit indipendente di codice e bound.
- [x] nessuna affermazione su RH senza teorema esplicito.

---

## 7. Changelog

- **2026-12-03** — creato questo documento consolidando `HANDOFF.md`,
  `OPEN_ISSUES.md`, `COMPUTATIONAL_METHOD.md` e un controllo di lettura di
  script e CSV. Nessuno script è stato eseguito; nessun file di codice è stato
  modificato.
- **2026-12-03** — progetto virtuale: rimossi `[build-system]` e
  `[project.scripts]`; `uv.lock` rigenerato; `.venv` riallineata con `uv sync`
  (`fa` rimosso). README e STATUS aggiornati.
- **2026-12-03** — eseguiti e riprodotti i tre run principali; log in
  `results/logs/`; risolte la provenienza di `M4` e la differenza tra i due CSV;
  acquisite le risposte ChatGPT in `docs/provenance/`; `[0.01,0.2]` declassato a
  non supportato.
- **2026-12-03** — allineati `MATHEMATICS.md`, `COMPUTATIONAL_METHOD.md` e
  `OPEN_ISSUES.md`: `[0.01,0.2]` marcato non supportato; rimandi a STATUS.
- **2026-12-03** — reperito e verificato il paper di Sra; aggiunto
  `scripts/audit_direct_eval.py` e le griglie dirette; `f4>0` su `[0.0005,10]`
  (evidenza numerica); secondo giro di risposte ChatGPT archiviato.
- **2026-12-03** — bozza del lemma asintotico `docs/ASYMPTOTIC.md` e
  `scripts/archive/check_asymptotic_constants.py`; a `T=0.2` il rapporto
  critico stimato è `≈0.51<1`.
- **2026-12-04** — certificato `P4>0` per `x≥√0.2`: 736 coefficienti shiftati,
  tutti positivi (minimo `4.135e19`), `scripts/verify_p4_shift.py`. Resta la
  coda `s−s_1`.
- **2026-12-04** — reso riproducibile il certificato `P4`: esportati i 736
  coefficienti shiftati (schema `p4-shift-coefficients` v1.0, SHA-256
  `be8f64d4…`) e verificato il caricamento da file in 0,6 s
  (`2026-12-04_verify_p4_shift_from_file.log`).
- **2026-12-04** — bound intervallare dei rapporti della coda su `[0.2,1]`
  (553 intervalli, massimo `3.489e-18`); amplificazione misurata su `f4`
  (`≤7.93e-16` a `t=0.2`).
- **2026-12-04** — stima perturbativa AD con `ε=1e-15` su box intervallare
  (segmento `s1→s`): primo ordine `≤9.51e-6`, secondo ordine `≤1.00e-13` sul
  grid `t=0.2..1`.
- **2026-12-04** — correzioni dalla review 00: `Φ`/`s` non intere, striscia
  `|Im x|<π/8` e raggio `π²/64`; guardia `4ρ<π/2` in `cauchy_bound_s`;
  esponenti della tabella e magnitudine del CSV fallito; dipendenze SymPy,
  inventari, fonti RH; overlap nella copertura del bound della coda.
- **2026-12-04** — prima versione della coda `t≥1` per dominanza, poi
  superata da REVIEW_04 (regola del prodotto, \(U_S\), fattore
  \((1+\varepsilon)^{15}\)).
- **2026-12-04** — coda `t≥1` riverificata dopo REVIEW_04: 109
  intervalli, massimo `2.5239e-67`, coda `4.9566e-775`; quindi
  `f4(s)>0` per ogni `t≥0`. (Superata dopo REVIEW_05: massimo
  `2.5239348418e-67`, coda `4.7273098688e-766`.)
- **2026-12-04** — compatto `[0.01,0.2]` certificato con 190 celle
  dirette (Taylor + Cauchy), minimo lower `5.04e-46`; quindi
  `f4(s)>0` su `[0,1]`.
- **2026-12-04** — shift locale `X0=0.27` esportato in JSON
  (`p4-shift-local` v1.0, SHA-256 `5a2bb709…`) e verificato in Arb;
  scan `0.22`–`0.26`: `170,96,61,14,7` coefficienti non positivi.
- **2026-12-04** — shift locale `X0=0.27`: tutti i 736 coefficienti di
  `N(X0+u,Y0+z)` positivi (minimo `1492`), quindi `f4(s1)>0` certificato
  per `x≥0.27` (`t≥0.0729`); a `0.26` fallisce con 7 negativi.
- **2026-12-04** — assemblatore `check_tail_cover.py`: 31 celle,
  copertura `[0.2,1]` senza lacune, massimo `E_4=2.986903e-2`.
- **2026-12-04** — `f4(s1)` è negativa su `t∈(0.01369,0.04339)`
  (radici `x≈0.117012`, `0.208297`); il compatto richiede un certificato
  diretto di `f4(s)` in quella zona.
- **2026-12-04** — coda asintotica certificata: copertura completa di
  `[0.2,1]` con 31 celle, massimo `E_4≤2.99e-2` nella prima; per
  `t≥0.3` il bound scende sotto `1e-15`. Quindi `f_4(s)>0` su `[0.2,1]`.
- **2026-12-04** — cella decisiva `[0.2,0.21]` certificata:
  `E_4≤2.99e-2<1` (margine `≈33`), con disco `r_eff=0.19`; log con
  versioni, commit, enclosure di `M_k`, copertura e contributi per `r`.
- **2026-12-04** — catena locale completa su `[0.5,1]`: `E_1≤7.93e-48`,
  `E_2≤3.89e-46`, `E_3≤8.70e-46`, `E_4≤1.74e-45`; `f_4(s)>0` sulla cella
  facile (`certify_local.py`).
- **2026-12-04** — `E_0→E_1` certificato per ogni `r≤6` (massimo a `r=6`):
  `S_6^(0)≤4963` via Cauchy
  complesso su 14 dischi (`certify_m0_s6.py`), `E_1≤7.61e-3<1`.
- **2026-12-04** — primo passo `E_0→E_1`: `S_6^(0)` misurato decrescente da
  `8.70` a `0.27`; stima lineare `E_1≤1.64e-5`, quadratica `≈2.3e-9`
  (`check_m0_s6.py`).
- **2026-12-04** — certificato Arb del bound uniforme `E_0`:
  `E_0≤1.532129398e-6` su `[0.2,1]`, coda `n>7 <1e-485` (derivate
  esplicite, espansione `L_0^j` verificata su `y^k`, assert di monotonia
  per ogni `(j,m,n)`); assert di grado,
  `b>0` e costruzione algebrica del maggiorante (`certify_tail_e0.py`).
- **2026-12-04** — forma chiusa dei coefficienti dell'operatore
  \(c_{r,j}=(-1)^{r-j}\frac{(2r-j-1)!}{(r-j)!(j-1)!}4^{-(r-j)}
  x^{-(2r-j)}\), verificata simbolicamente per `r≤8`; dimostrazione
  algebrica di `deg P−deg Q=j` per i maggioranti `T_n^j R_n`; corretto
  il massimo `j/(n²−1)=8/3` (non `8/8`).
- **2026-12-04** — bound uniforme di `E_0` su `[0.2,1]`:
  `E_0≤1.53e-6`, coda `n≥3` inclusa; il maggiorante razionale a `Y` si
  propaga come `(y/Y)^j`, e `j/(n²−1)<Y` dà la monotonia. Controllo
  indipendente operatore/serie `1.3e-18`; script `tail_e0_bound.py`.
- **2026-12-04** — correzione dell'operatore \(D_t^r=\sum_j c_{r,j}L^j\)
  (le derivate di \(1/x\) contano): il bound per \(E_0\) passa da
  \(1.4\cdot10^{-6}\) a \(1.53\cdot10^{-6}\), con correzioni \(<1\%\);
  ricorrenza verificata coefficiente per coefficiente
  (`verify_tail_recurrence.py`, discrepanza \(<10^{-295}\) a \(t=0.2\)).
- **2026-12-04** — nuova via per la coda: propagazione logaritmica
  `δ_{k+1}=2δ_k+δ_k²+[(δ_k')²−(1+δ_k)δ_k'']/M_k`; a `t=0.2` le norme
  `E_k` scendono da `1.81e-9` (`E_0`) a `7.93e-16` (`E_4`). Restano il bound
  uniforme di `E_0` e le costanti della ricorrenza.
- **2026-12-04** — chiusura della review 00: separato il generatore SymPy
  `export_p4_shift.py` dal verificatore Arb `verify_p4_shift.py`; overlap
  portato a `1e-12`; asserzione sul disco di Taylor nello scan archiviato;
  etichette AD da "bound" a "stima"; tempi e inventari allineati.
- **2026-12-04** — REVIEW_05 (matematica): bound puntuale
  \(C_k e^{-3y}(y/Y_1)^k\), \(PR_r\) con fattore \((y/Y_1)^k\), coda
  uniforme \(B_{\max}(\log y)^8\), prova esplicita del rapporto
  \(n\ge21\), costanti outward; rigenerati `dominance_constants.json` e
  `dominance_cover.json` (prodotto max `2.5239348418e-67`, coda
  `4.7273098688e-766`).
- **2026-12-04** — REVIEW_05 (revisore): `check_dominance.py` portato a
  M1–M3 (partizione esatta, margini direzionali, monotonia della coda,
  tamper estesi); `MANIFEST.json` v1.1 con artifact commit e sezione
  `historical`; aggiornati README, AUDIT_CHALLENGE, ASYMPTOTIC,
  COMPUTATIONAL_METHOD, STATUS e checkpoint 44.
