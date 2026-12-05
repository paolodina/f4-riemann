# REVIEW 01 — Audit della nuova catena globale (2026-12-04)

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

**Oggetto:** dossier `/home/paolo/ai/riemann`, tag `v0.1.0` (commit `c761774`).
**Ambito:** nuova catena che rivendica `f4(s)(t)>0` per ogni `t≥0`:
compatto `[0.01,0.2]`, propagazione logaritmica `[0.2,1]`, dominanza
`[1,∞)`, più i certificati P4 e i documenti di supporto.
**Metodo:** lettura di script e documenti, esecuzione dei run principali,
controlli indipendenti su alcune formule e su alcuni valori.

> **Natura della revisione.** È una revisione tecnica, non una modifica dei
> certificati. I problemi elencati vanno verificati e corretti prima di
> considerare il tag audit-ready. Il quadro numerico resta promettente: i
> margini sono ampi e nessuno dei problemi trovati, da solo, dimostra che la
> tesi sia falsa.

---

## 0. Sintesi

Il dossier ha fatto un salto notevole: i tre blocchi `[0,0.01]`,
`[0.01,0.2]`, `[0.2,1]` e la coda `[1,∞)` sono ora organizzati in una
architettura coerente, con certificati JSON, log e un audit challenge. Le
correzioni della review 00 (interezza/raggio `π²/64`, guardia `4ρ<π/2`,
esponenti della tabella, magnitudine del CSV fallito, SymPy, inventari) sono
state applicate.

Restano però alcuni problemi che impediscono di dichiarare il risultato
“audit-ready”:

- un **errore critico nella costruzione degli intervalli complessi**:
  `acb(c, r)` in python-flint è il punto `c + i r`, non un disco di raggio
  `r`; i certificati `[0.01,0.2]` e `[0.2,1]` usano valori puntuali come se
  fossero supremi su un disco, quindi i loro resti di Cauchy non sono
  validi; per il compatto un’enclosure grossolana non basta e serve un
  metodo diverso o un bound stretto;
- un **errore critico nella coda del compatto**:
  `certify_f4_local.py:161` applica `laguerre_ad` una sola volta, quindi
  usa il gradiente di `f1`, non di `f4`;
- un **`T_r` non maggiorante** in `certify_f4_local.py:95-100`: i
  coefficienti compositi vanno presi in valore assoluto;
- un **errore di riproducibilità critico**: `certify_local.py` non esegue la
  cella `[0.5,1]` con i parametri documentati;
- un **gap matematico nella dominanza `[1,∞)`**: le derivate `s_1^(r)` sono
  calcolate con il solo termine `j=r` dell’operatore esatto `D_t^r`, e la
  finestra `yi` non copre l’intervallo dichiarato `[ylo,yhi]`;
- un **bound `E_0` incompleto**: manca `r=0`;
- una **formula locale non allineata** tra `certify_local.py` e
  `certify_m0_s6.py`;
- numerosi **documenti di riferimento ancora fermo al “non supportato /
  coda aperta”**, in contraddizione con README e STATUS;
- i **pre-tag checks non rieseguono** gli script di certificazione.

**Verdetto informale:** *proof has a gap*, non *proof is incorrect*. I valori
numericamente riportati (`E_4` numerico `≈3e-2` contro `1`, dominanza
`8.9e-6` contro `1`) suggeriscono che le correzioni siano fattibili, ma i
certificati `[0.01,0.2]` e `[0.2,1]` non sono validi come scritti (vedi
§1.0) e vanno rigenerati; la documentazione va allineata.

---

## 1. Problemi critici

### 1.0 `acb(c, r)` non è un disco: i certificati `[0.01,0.2]` e `[0.2,1]` non sono certificati

**Dove:** `scripts/certify_f4_local.py:59,106`;
`scripts/certify_local.py:160-167`;
`scripts/certify_m0_s6.py:51-55`.

In python-flint, `acb(real, imag)` costruisce il numero complesso
`real + i*imag`, non una palla di raggio `imag` centrata in `real`.
Verifica diretta:

```python
>>> from flint import acb, arb
>>> z = acb(arb("0.205"), arb("0.2"))
>>> z
[0.205000000000000 +/- 1.36e-22] + [0.200000000000000 +/- 8.49e-23]j
```

Il codice passa `acb(t0, r)` / `acb(c, r_big)` a `complex_bound`,
`complex_s_bound` e `m0_to_m3`, e poi usa `.abs_upper()` come se fosse il
supremo su un disco di raggio `r`. In realtà valuta la funzione nel solo
punto `t0 + i r`, sulla circonferenza del disco inteso, non nel disco.
Un valore puntuale è solo un **lower bound** del supremo, non un upper
bound: i resti di Cauchy `M(h/r)^(K+1)` e i bound `S_r`/`E_k` non sono
quindi validi.

**Impatto su `[0.01,0.2]`.** `M=complex_bound(...)` e
`M_s=complex_s_bound(...)` sono valori puntuali; `certify_f4_local.py:188-198`
li usa per il resto di Cauchy e per `s_interval` (righe 116-144). Le due
celle che ho rieseguito riproducono esattamente i lower del JSON, ma questo
non prova che siano lower bound.

Controesempio numerico alla cella peggiore `[0.199,0.2]`
(`certify_f4_local.py`):

```python
complex_bound(arb('0.1995'), arb('0.001'), 40)  # 2.339530e-45, punto t0+i r
complex_bound(arb('0.1985'), arb(0), 40)        # 7.429787e-45, bordo sinistro
```

Il punto `0.1985` sta sul disco `|t-0.1995|=0.001`, quindi il vero supremo
sul disco è almeno `3.18x` il valore usato. Il resto di Cauchy deve essere
almeno `7.0856e-51`, mentre il lower dichiarato è `5.0427607e-46`: un bound
valido da questo polinomio di Taylor non può superare circa
`5.042712e-46`. Resta positivo, ma il valore dichiarato è troppo alto.

**Non è banalmente riparabile.** Un bound di disco ottenuto con il
maggiorante assoluto del jet dà `log10 M≈-7.56` (circa `10^37` sopra il
valore puntuale); un AD intervallare `acb` sul rettangolo dà `log10 M≈-5.3`
(circa `10^39` sopra). Entrambi producono un resto di Cauchy dell’ordine
`1e-14`–`1e-12`, molto maggiore del lower `5e-46`. Serve un bound stretto
(entro circa `7e4` dal vero supremo) o un metodo diverso. Lo stesso problema
affligge `M_s` in `s_interval` (riga 154): i box `S_r(I)` non sono
garantiti contenere il jet troncato, anche se numericamente non ho trovato
fallimenti su 15 punti per cella. Il certificato compatto va quindi
ripensato, non solo riparato con una enclosure grossolana.

**Impatto su `[0.2,1]`.** `m0_to_m3(acb(c, R_BIG))` valuta `M_k` in
`c+iR_BIG`; i valori `S_6≤4963`, `E_1≤7.61e-3`, `E_4≤2.99e-2` non sono
supremi uniformi. I log mostrano raggi dell’ordine `1e-114`, coerenti con
un punto, non con un disco di raggio `0.155`. Un campione sul bordo del
disco dà, ad esempio, `1/|M_1|` circa `3.8x` il valore usato per la cella
`[0.2,0.21]`.

**Nota numerica.** Con un campionamento del bordo e una propagazione
corretta si ottiene `E_4≈0.111<1` per `[0.2,0.21]`: è un indizio, non un
certificato. La conclusione globale può sopravvivere, ma richiede una vera
enclosure.

**Correzione.** Costruire una palla o un rettangolo complesso che contenga
il disco — ad esempio `acb(arb(c, R), arb(0, R))`, che racchiude il disco
`|t-c|≤R` — e calcolare il supremo su quella enclosure. In alternativa,
usare una griglia di punti con un bound di Lipschitz che copra il disco.
`certify_tail_e0.py`, che usa solo `arb`, non è affetto da questo punto
specifico.

### 1.1 `certify_f4_local.py` propaga il gradiente di `f1`, non di `f4`

**Dove:** `scripts/certify_f4_local.py:161`.

```python
_, Jg, _ = laguerre_ad(box, J, H)
grad = Jg[0]
```

`laguerre_ad` applica `L` **una sola volta**: `Jg[0]` è il gradiente di
`f1=(s')²-ss''`, non di `f4`. Quindi

\[
\text{tail}=\sum_j |\partial f_1/\partial s^{(j)}|T_j
\]

non è un bound di `|f4(s)-f4(s_N)|`; il docstring (riga 152), `STATUS §4.17`
e il checkpoint 32 parlano invece di gradiente di `f4`.

**Impatto numerico.** Con quattro iterazioni di `laguerre_ad` il tail
corretto è più grande fino a `10^83`; ho rieseguito tutte le 190 celle con
il gradiente di `f4`: restano tutte positive, il caso peggiore è
`[0.199,0.2]` con `low/lower_poly≈0.9999956`. È quindi un bug riparabile
(ciclo di quattro iterazioni), ma il certificato attuale non prova ciò che
dichiara.

### 1.2 `certify_local.py` non riproduce la cella `[0.5,1]`

**Dove:** `scripts/certify_local.py:238-243`.

Con i parametri documentati in `docs/STATUS.md` §4.15 e in
`results/logs/2026-12-04_certify_local_05_1.log`:

```bash
.venv/bin/python scripts/certify_local.py 0.5 1 0.05 0.1 0.13
```

lo script termina con:

```text
ArithmeticError: disco grande troppo piccolo
```

Il controllo:

```python
half = (T_MAX - T_MIN) / 2          # 0.25 per [0.5,1]
...
if not (R_BIG >= R_EFF + half):
    raise ArithmeticError("disco grande troppo piccolo")
```

usa il semiampiezza dell’**intera cella**, ma `[0.5,1]` è coperta da 11 dischi
di raggio `STEP=0.05`; il controllo corretto per una cella multi-disco è

```python
half = min((T_MAX - T_MIN) / 2, STEP / 2)   # 0.025 per [0.5,1]
```

Con questa correzione la cella rigira e riproduce il valore del log:
`E_4≤1.7403996101e-45`.

**Perché è critico.** Il log `certify_local_05_1.log` non contiene la riga
`git:` e proviene dal commit precedente `0b6f3e2`; il JSON
`results/certificates/tail_cover_02_1.json` dichiara commit `8e2d611`.
La cella `[0.5,1]` del certificato `[0.2,1]` non è quindi riproducibile con
il codice del tag. Non è un errore di matematica — la cella, corretta la
guardia, passa — ma è un errore di **riproducibilità** e il certificato va
rigenerato con il codice corretto.

### 1.3 La dominanza `[1,∞)` usa solo il termine `j=r` dell’operatore esatto

**Dove:** `scripts/certify_dominance_t.py:40-45,77-82`;
`scripts/certify_dominance_constants.py:50-67`;
`docs/checkpoints/38_dominanza_fatta.md:28`.

Il codice costruisce le derivate del termine `n=1` come

\[
M_r = \left|x^{-r}(L^rP)(y)e^{5x-y}\right|,
\qquad L=\frac12\frac{d}{dx},
\]

cioè il solo termine `j=r` dello sviluppo. Ma l’operatore corretto, già
documentato in `docs/ASYMPTOTIC.md:296-317` e usato in
`scripts/certify_tail_e0.py`, è

\[
D_t^r=\sum_{j=1}^r c_{r,j}(x)L^j,
\qquad
c_{r,j}=(-1)^{r-j}\frac{(2r-j-1)!}{(r-j)!(j-1)!}
4^{-(r-j)}x^{-(2r-j)}.
\]

I termini `j<r` non sono trascurabili. A `t=1` ho misurato, confrontando con
la valutazione diretta della serie theta:

\[
\frac{|s_1^{(8)}|_{\text{full}}}{|x^{-8}L^8P|}\approx1.0441,
\qquad
\frac{A_{\text{full}}}{A_{\text{top}}}\approx1.0346.
\]

Quindi `M_r`, `A` e `C_r` **non sono upper bound** delle quantità che
dovrebbero maggiorare; il massimo `8.901235e-6` non è una stima del vero
prodotto. Con l’operatore completo e il jet vero il prodotto è circa
`6.25e-174` a `y=Y_1`, `4.39e-210` a `y=200` e `2.41e-1242` a `y=1000`:
il target è comodamente vero, ma il certificato come scritto non lo prova.

**Correzione:** includere tutti i `c_{r,j}` in `M_r` e in `C_r`, oppure
riscrivere la dominanza usando la forma chiusa completa; rigenerare log e
costanti.

### 1.4 La finestra `yi` in `certify_dominance_t.py` non copre `[ylo,yhi]`

**Dove:** `scripts/certify_dominance_t.py:73`.

```python
yi = arb(ylo, (yhi - ylo) / 2)
```

In python-flint `arb(mid, rad)` è la palla `mid ± rad`; qui il centro è
`ylo`, quindi la palla è `[ylo-h, ylo+h]` con `h=(yhi-ylo)/2`, cioè la
**metà inferiore** dell’intervallo, e non copre `(ylo+h, yhi]`.
Esempio: `arb(200,5)` è `[195,205]`, non `[200,210]`.

La forma corretta è

```python
yi = arb((ylo + yhi) / 2, (yhi - ylo) / 2)
```

Quindi `M_r` non è garantito contenere `|s_1^(r)|` su tutto `[ylo,yhi]`.
Il bound resta conservativo solo se `M_r` è decrescente su `[Y_1,1000]`
(verificato numericamente, non nel codice); il massimo `8.9e-6` è in parte
un artefatto di questo centraggio: su `[200,210]` il codice valuta `M` a
`y=195` e la base a `y=210`, gonfiando il prodotto di circa `e^240`; il
prodotto vero lì è `~4.4e-210`. Il certificato va rigenerato con la palla
centrata correttamente.

---

## 2. Problemi importanti

### 2.1 `E_0` non include `r=0`

**Dove:** `scripts/certify_tail_e0.py:241`;
`scripts/tail_e0_bound.py:31,109`.

Il certificato fa

```python
for r in range(1, R_MAX + 1):
```

ma `E_0` è definito come

\[
E_0=\max_{0\le r\le 8}\frac{|\delta_0^{(r)}|}{r!},
\]

e la catena locale usa `E_0` anche a `r=0`
(`scripts/certify_local.py:232`, `scripts/certify_m0_s6.py:26`). Il valore
`r=0` è piccolissimo (`|\delta_0|\approx5.5e-24` a `t=0.2`), quindi il bound
`1.53e-6` non è in pericolo, ma **non è certificato** dal file che dice di
certificarlo. Aggiungere `r=0` è semplice; in alternativa usare
esplicitamente il bound `r=0` di `verify_tail_ratios.py`.

### 2.2 Formula quadratica incoerente in `certify_local.py`

**Dove:** `scripts/certify_local.py:190-195` vs
`scripts/certify_m0_s6.py:98-105`.

In `propagate()` il termine quadratico `δ H δ''` usa

```python
(j + 2) * (j + 1) * Mbound ** (r - i - j)
```

mentre la forma corretta, già usata in `certify_m0_s6.py`, è

```python
(j + 2) * (j + 1) * Mmax / R_EFF ** (r - i - j)
```

cioè `M/R^j`, non `M^j`. Ho provato una copia corretta in `/tmp` (senza
modificare il repo):

- `[0.2,0.21]`: `E_4` passa da `2.986903e-2` (log) a `2.775128e-2`;
- `[0.21,0.22]`: da `1.641074e-4` a `1.640306e-4`.

Nel caso peggiore il bound del codice è conservativo, ma **non è derivato
dalla formula scritta**; la formula va allineata a `certify_m0_s6.py` e i
certificati locali rigenerati.

Inoltre il termine `(δ')² h` (con `h=1/M_k`) è differenziato come se `h`
fosse costante: la forma corretta contiene la tripla convoluzione

\[
\sum_{i+j+k=r}(i+1)(j+1)e(i+1)e(j+1)|H_k|,
\]

mentre codice e formula in `docs/ASYMPTOTIC.md:414-420` includono solo
`k=0`. Il contributo omesso è `≈4e-10` a `r=6` per `[0.2,0.21]`; `E_4`
passerebbe da `2.9869e-2` a `≈2.991e-2`, ancora `<1`, ma il bound non è
quello dichiarato.

### 2.3 Documentazione non allineata al risultato globale

Il README e `STATUS.md` dichiarano `f4(s)>0` per ogni `t≥0`, ma i documenti
di riferimento dicono ancora il contrario:

- `docs/MATHEMATICS.md:404-411` e `:424`: `[0.01,0.2]` non supportato,
  coda ancora aperta.
- `docs/OPEN_ISSUES.md:26-28` e `:403`: nessuna dimostrazione globale,
  `[0.01,0.2]` da rifare.
- `docs/COMPUTATIONAL_METHOD.md:621-624`, `:704-710`, `:723-738`:
  `[0.01,0.2]` non supportato, nessuna dimostrazione per `t→∞`, fase
  successiva.
- `docs/PROOF_STRUCTURE.md:201`: non affermare la positività globale.
- `README.md:151-152` (regole epistemiche): «manca la coda `t→+∞`».
- `docs/STATUS.md:149-155` (tabella §3) e `:530-555` (§5):
  `[0.01,0.2]` non recuperabile, `[0.2,+∞)` aperto, priorità di rifare cose
  già fatte.
- `docs/STATUS.md:574-575` vs `:594-602`: la checklist segna
  contemporaneamente `[ ] coda t→∞ dimostrata` e
  `[x] lemma asintotico completo: f4(s)>0 su [0,∞)`.
- `docs/STATUS.md:139-140`: dice che oltre `[0,0.01]` esiste solo la
  valutazione numerica diretta, ma ci sono i certificati `[0.01,0.2]`,
  `[0.2,1]` e `[1,∞)`.
- `docs/checkpoints/README.md:24-28`: l’indice si ferma a `25`, ma esistono
  i checkpoint `26`–`38`.

Per un audit indipendente questo è grave: l’auditor riceve documenti che si
contraddicono. Le fonti aggiornate sono README/STATUS §4; MATHEMATICS,
OPEN_ISSUES e COMPUTATIONAL_METHOD vanno allineati o marcati come storici.

### 2.4 I pre-tag checks non rieseguono gli script di certificazione

**Dove:** `results/logs/2026-12-04_pre_tag_checks.log`.

Il log esegue:

- `verify_p4_shift.py`
- `verify_p4_shift_local.py`
- `check_tail_cover.py`
- `check_f4_compact.py`
- `certify_dominance_t.py`

Non esegue `certify_f4_local.py`, `certify_local.py`,
`certify_tail_e0.py` o `certify_m0_s6.py`: per questo il fallimento
`[0.5,1]` non è stato rilevato. Un controllo pre-tag dovrebbe rigenerare
almeno una cella per certificato, non solo leggere i JSON.

---

### 2.5 `T_r` usa i coefficienti compositi con segno

**Dove:** `scripts/certify_f4_local.py:95-100,193`.

`tail_derivative_bounds` somma `COMPOSITE_A[r][l] * phi[l] * xpow` con i
coefficienti **con segno**. Per `r≥2` non sono tutti positivi
(`A[2]=[0,-1/4,1/4]`, `A[8]` alterna), quindi la somma non è un maggiorante
di `|rho^(r)|`; serve `|A[r][l]|`. La correzione `T_abs` è solo lo `0.08%`
più grande (max `log10(T_abs/T_code)≈3.45e-4`) e resta `<1e-3360`: è una
modifica di una riga. Inoltre il controllo `tr < 1e-1000` (riga 193) non
richiede `tr > 0`: un `T` negativo passerebbe e contribuirebbe
negativamente al tail. Con i parametri attuali tutti i `T` sono positivi,
ma il controllo va aggiunto.

## 3. Problemi minori

1. **`K` e `U` in `certify_dominance_constants.py:81-97`.**
   `arb(-1,1)` è la palla `[-2,0]`, non `[-1,1]`; quindi `U` è una
   valutazione intervallare di `f4` su `[-2,0]^9`, non la somma dei
   coefficienti assoluti. La somma assoluta esatta (ricorrenza con tutti
   gli `M_r=1`) è `137438953472`; `U=901737101656064=6561·U_coef`. Il `K`
   esatto è `2.00137e64`, mentre il log dà `K≤1.3130968e68` e
   `certify_dominance_t.py:27` usa `K=1.313e68`, che è `0.00737%` sotto il
   bound stampato dallo script. Poiché `K_true` è 6560 volte più piccolo,
   il `K` hardcoded resta un upper bound valido per il `K` vero e la coda
   non è in pericolo; ma la derivazione va sistemata (usare `U_coef` e
   arrotondare per eccesso).

2. **`C_8` in `docs/STATUS.md:102`.**
   Il documento riporta `C_8<1.6206e6`, ma il log dà
   `C_8=1.6206331707e6`: è un arrotondamento per difetto di un upper bound.
   `certify_dominance_t.py:27` usa `1.6206331708e6` (corretto).

3. **`e4_upper` troncato.** In `tail_cover_02_1.json` il primo valore è
   `2.986903e-2`, mentre il bound Arb è `2.9869030345...e-2`: è troncato per
   difetto. Resta `<1`, ma non è un upper bound formale; arrotondare per
   eccesso.

4. **Assembler vs verificatori.** `check_f4_compact.py` e
   `check_tail_cover.py` verificano hash, schema e copertura dei JSON, ma
   non ricostruiscono i certificati. Sono assembler, non verificatori
   indipendenti; l’audit challenge richiede almeno una riesecuzione
   campione.

5. **Provenienza per cella.** `tail_cover_02_1.json` dichiara commit
   `8e2d611`, ma la cella `[0.5,1]` proviene dal log vecchio `0b6f3e2`.
   Registrare per ogni cella commit, parametri e log renderebbe l’audit più
   solido.

6. **`STATUS §2.4` e `§2.3`.** Mancano i nuovi JSON
   (`f4_compact_001_02.json`, `tail_cover_02_1.json`,
   `p4_shift_local_027.json`) e la frase «oltre `[0,0.01]` c’è solo la
   valutazione numerica diretta» è ormai falsa.

7. **Monotonicità `m=0` in `certify_tail_e0.py:132-139`.** Per `m=0` il
   codice usa `d,q=0,1`, ma `a_{j,0}(y)` ha grado `j` (ad esempio
   `a_{1,0}=-2λy`, e per `j=8` grado 8). La condizione vera `d/Y-λ<0` vale
   abbondantemente (`8/18.79-63≈-62.6<0`), quindi il bound non è falso, ma
   il controllo non verifica la condizione che dichiara.

8. **Ratio test `n>30` in `certify_tail_e0.py:214-221`.** Il test
   `T_{n+1}≤T_n/2` è verificato solo per `n=21..30`; la coda usa poi
   `2T_21` per ogni `n≥21`. La struttura `e^{-(n²-1)Y}` rende il rapporto
   decrescente, ma la verifica per ogni `n≥21` manca.

9. **Uniformità `n≤7` in `certify_tail_e0.py:97-107`.** Il bound
   `B(y/Y)^j e^{-λy}` richiede `j/λ<Y` per `n=2..7`; il certificato Arb non
   lo asserisce (lo fa solo il diagnostico `tail_e0_bound.py`). La
   condizione è vera (`8/3<18.79`), ma va aggiunta.

10. **Diagnostico `tail_e0_bound.py`.** Somma solo `n=2` e `n=3..7` e parte
    da `r=1`; la frase «poi decrescono» non è un bound. Il certificato Arb
    include `n=8..20` e la coda geometrica, quindi è solo un’incoerenza del
    diagnostico, ma il valore stampato non è da solo un certificato
    uniforme.

---

11. **`check_f4_compact.py` non valida `t0`/`h`.** Il checker controlla
    contiguità di `a,b`, estremi e `lower>0`, ma non che
    `t0=(a+b)/2` o che `[a,b]=[t0-h,t0+h]`; usa `float` per il test di
    segno. In una copia temporanea ho cambiato il primo `t0` in `0.1005`
    lasciando `a,b,lower,rad`, ricalcolato l’hash e il checker ha comunque
    stampato «COPERTURA CERTIFICATA». Il JSON reale è corretto (ho
    verificato 190 celle con aritmetica razionale), ma il checker non è una
    verifica delle ipotesi di copertura.

12. **Provenienza del JSON compatto.** Non esiste uno script committato che
    generi `results/certificates/f4_compact_001_02.json` (solo
    `check_f4_compact.py` lo legge); il log
    `2026-12-04_certify_f4_compact_001_02.log` non riporta `h`, `r`, `K`,
    `N_THETA`; il checkpoint 28 cita un SHA-256 vecchio (`9cc4edcf…`)
    diverso da quello attuale (`c1625f5f…`). Il campo JSON `lower` è il
    midpoint dell’enclosure, non l’estremo inferiore: il checker sottrae
    `rad`, ma il nome è ambiguo.

13. **Hash dello shift locale P4 non lega `x0`.** In
    `export_p4_shift_local.py:63-64,78` e `verify_p4_shift_local.py:39-45`
    lo SHA-256 copre solo `coefficients`, non `x0`, schema o versione.
    Cambiando `x0` in memoria da `27/100` a `0.30`, `0.40` o `0.45` il
    verifier accetta: valuta i coefficienti dello shift a 0.27 in un punto
    diverso e certifica un polinomio diverso. Il file committato è corretto
    e rigenera lo stesso hash `5a2bb709…`, ma il certificato non è
    logicamente legato al suo punto di shift. Includere `x0` nell’hash.

14. **`STATUS §4.16` salta una radice di `N`.** Il documento dice
    `N>0` per `x<0.117012`; con i coefficienti esatti ci sono tre radici:
    `x=0.0834808`, `0.1170120`, `0.2082967`. Il segno è
    `N<0` per `x<0.0834808`, `N>0` su `(0.0834808,0.1170120)`, `N<0` su
    `(0.1170120,0.2082967)`, `N>0` per `x>0.2082967`. La regione negativa
    `t∈(0.01369,0.04339)` citata è giusta, ma la frase su `x<0.117012` no.
    Nessun passo della prova usa `f4(s1)>0` nella regione mancante; va
    corretta solo la documentazione.

15. **Fattori omessi nella coda e in `C_r`.** La coda `y≥1000` usa
    `16 C e^{-3y}` e omette `(1+ε)^15` (a `y=1000` il fattore mancante è
    `1+2.4e-1296`, innocuo ma non è la quantità dichiarata). La somma
    `S` in `certify_dominance_constants.py:57-62` si ferma a `n=11` senza
    maggiorare esplicitamente la coda `n≥12` (che è `<1e-10413`). Inoltre
    la coda usa `(log y)^52` invece di `(log(y/π)/4)^52`: è conservativa,
    ma va dichiarato.

16. **Incoerenze nei checkpoint 37/38.** Il checkpoint 37 riporta i `b_r`
    con un fattore `π` che non c’è (i valori dello script sono
    `6.228…, 12.290…, …`, non `1.983…`), `C_8<1.6206331707e6` non è
    letteralmente vero per il bound calcolato `1.620633170707630…e6`, e
    `max A_r≤2102.33` va arrotondato per eccesso. Il minimo `1492` dello
    shift locale è il minimo coefficiente, non il valore di `N`; il termine
    costante è `c_{00}=5.5648588e41`. La base `f4(s1)≥…` usa la monotonia
    di `e^{80x-16y}/x^52`, verificata numericamente ma non nel codice.

## 4. Cosa torna

- **Compatto `[0.01,0.2]`.** Ho rieseguito due celle con
  `certify_f4_local.py`:

  ```bash
  .venv/bin/python scripts/certify_f4_local.py 0.0105 0.0005 --r 0.001 --k 20 --n-theta 40
  .venv/bin/python scripts/certify_f4_local.py 0.1995 0.0005 --r 0.001 --k 20 --n-theta 40
  ```

  e ritrovo esattamente i lower del JSON:
  `6.004293295e27` e `5.042760697e-46`. La coda theta è `~2.3e-3400`, il
  contributo del gradiente è trascurabile. **Ma** `M` e `M_s` vengono da
  `acb(t0,r)`, cioè da un punto e non da un disco (§1.0); inoltre il tail
  usa il gradiente di `f1` invece di `f4` (§1.1) e `T_r` usa coefficienti
  con segno (§2.5). I numeri si riproducono, non sono certificati. Con il
  gradiente corretto le 190 celle restano positive (caso peggiore
  `low/lower_poly≈0.9999956`), ma l’enclosure del disco resta un problema
  non banale; non considero la parte verificata.

- **P4 globale e locale.** `verify_p4_shift.py` e
  `verify_p4_shift_local.py` verificano da file, hashes corretti, minimi
  `4.135e19` e `1492`.

- **Vecchio `[0,0.01]`.** Le correzioni della review 00 sono state
  applicate; i valori si riproducono; il raggio `π²/64` e la guardia
  `4ρ<π/2` sono ora documentati.

- **Celle locali corrette (ma ancora puntuali).** Con la guardia
  `half=min(..., STEP/2)` la cella `[0.5,1]` dà `E_4=1.7404e-45`; con la
  formula `M/R_EFF` la cella `[0.2,0.21]` dà `E_4=2.775e-2<1`. Restano
  però valori calcolati con `acb(c,r)` puntuale, quindi non sono certificati
  (§1.0).

- **Dominanza: il target vero è comodamente soddisfatto.** Con l’operatore
  completo e il jet vero il prodotto è `≈6.25e-174` a `y=Y_1`,
  `≈4.39e-210` a `y=200`, `≈2.41e-1242` a `y=1000`: molto sotto `1`. Il
  valore `8.9e-6` del codice è un bound molto conservativo/artefatto, non
  una stima del prodotto vero. I due certificati P4 sono solidi.

---

## 5. Ordine di correzione suggerito

1. Sostituire gli `acb(c,r)` puntuali con vere palle/rettangoli complessi in
   `certify_f4_local.py`, `certify_local.py` e `certify_m0_s6.py`;
   rigenerare `[0.01,0.2]` e `[0.2,1]` (e i JSON/log). Per il compatto
   verificare se un’enclosure grossolana basta: i conti indicano di no, e
   potrebbe servire un metodo diverso.
2. In `certify_f4_local.py` eseguire `laguerre_ad` quattro volte (gradiente
   di `f4`, non di `f1`) e usare `|A[r][l]|` in `tail_derivative_bounds`;
   aggiungere `tr>0`.
3. Correggere la guardia `half` in `certify_local.py` e rigenerare
   `[0.5,1]` (e i log delle 31 celle) con il commit corrente.
4. Correggere `M_r`/`C_r` nella dominanza includendo tutti i `c_{r,j}`;
   correggere `yi=arb((ylo+yhi)/2,(yhi-ylo)/2)` in
   `certify_dominance_t.py:73`; rieseguire i due script.
5. Aggiungere `r=0` in `certify_tail_e0.py` (e in `tail_e0_bound.py`) o
   citare esplicitamente il bound `r=0` di `verify_tail_ratios.py`.
6. Allineare la formula quadratica di `certify_local.py` a
   `certify_m0_s6.py` e rigenerare il `tail_cover`.
7. Allineare MATHEMATICS, OPEN_ISSUES, COMPUTATIONAL_METHOD, PROOF_STRUCTURE,
   README (regola 3) e STATUS §3/§5/§6 al risultato globale; correggere
   `STATUS §4.16` (radice mancante), aggiornare l’indice dei checkpoint e
   includere `x0`/schema/versione nell’hash dello shift locale P4.
8. Aggiornare il pre-tag check perché riesegua almeno una cella per
   certificato.
9. Arrotondare per eccesso `K`, `C_8` e `e4_upper` nei documenti e nei JSON.

Fatto questo, il tag può essere ripresentato all’audit indipendente; il
verdetto probabile è **“proof survives with conditions”**, non “proof is
incorrect”. Nello stato attuale il verdetto dell’audit sarebbe
**“proof has a gap”** (certificati non validi come scritti), non
“proof is incorrect”.
