# Riemann theta kernel — positività del quarto iterato di Laguerre

Dossier di ricerca sulla congettura

\[
f_4(t) > 0 \qquad \forall t>0,
\]

dove

\[
s(t)=\Phi(\sqrt t),\qquad
\Phi(x)=\sum_{n\ge1}\pi n^2\left(2\pi n^2e^{4x}-3\right)e^{5x-\pi n^2e^{4x}},
\]

e

\[
f_0=s,\qquad f_{k+1}=L[f_k],\qquad L[g]=(g')^2-gg''.
\]

> **Stato.** Congettura supportata da certificazioni intervallari locali ancora da
> sottoporre ad audit indipendente. Non esiste nel dossier una dimostrazione
> globale per \(t\to+\infty\). **Non** è noto un teorema che deduca RH da
> \(f_4>0\): il progetto non va presentato come dimostrazione dell'ipotesi di
> Riemann.
>
> **Nota (2026-12-04).** Una dimostrazione di RH è stata annunciata e
> formalizzata in Lean (Alpöge/Claude, 20 novembre 2026); la comunità ne sta
> ancora discutendo portata e leggibilità. Il progetto su \(f_4\) resta
> indipendente: non è noto un ponte \(f_4>0\Longrightarrow RH\). Fonti esterne,
> non verificate nel repo:
> [Wikipedia](https://en.wikipedia.org/wiki/Alp%C3%B6ge%27s_proof_of_the_Riemann_hypothesis),
> [Lean community blog](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/).

## Stato in breve

| Dominio | Metodo | Esito riportato | Stato |
|---|---|---|---|
| `[0, 0.0005]` | Taylor + Cauchy, `certify_f4_near_zero.py` | lower ≈ `3.901919e30` | riprodotto 2026-12-03; derivazioni da auditare |
| `[0.0005, 0.01]` | scan Taylor–Cauchy, 9500 intervalli | tutti condizionatamente certificati, min lower ≈ `1.250493e28` | CSV verificato strutturalmente; dipende da `M4_BOUND`; non rieseguito |
| `[0, 0.01]` | Taylor globale + Cauchy + suddivisione adattiva | 8 foglie certificate, min lower ≈ `9.890567e27` | riprodotto 2026-12-03; derivazioni da auditare |
| `[0.01, 0.2]` | scan Arb (dichiarato) | non recuperabile | **non supportato: metodo, parametri e dati mancanti; da rifare** |
| `[0.2, +∞)` | via diretta `P4` + Arb, `docs/ASYMPTOTIC.md` | `P4>0` certificato; rapporti coda `≤3.49e-18` su `[0.2,1]` | **coda quasi chiusa** |

## Contesto teorico

S. Sra, *Sharp order-four sign regularity of a Jacobi theta kernel* (v1,
10 ottobre 2026, Hexagon:2610.00721v1,
<https://suvrit.github.io/papers/csordas/>) dimostra `f1,f2,f3>0` via
sign-regularity del kernel `Φ(√(x+y))`; l'ordine quattro è sharp
(`W5[s](10⁻²)<0`). **Non dimostra `f4>0`**: il quarto iterato resta il
problema aperto.

Una valutazione diretta (non certificata) del 2026-12-03 dà `f4>0` su tutti i
punti campionati tra `0.0005` e `10`, con decadimento super-esponenziale;
dettagli in `docs/STATUS.md` §4.13.

Il 2026-12-04 il polinomio `P4` per il termine `n=1` è stato certificato
positivo per `x≥√0.2` (736 coefficienti shiftati, tutti positivi in Arb);
resta la coda `s−s_1`. I 736 coefficienti shiftati esatti sono in
`results/certificates/p4_shift_coefficients.json` (schema
`p4-shift-coefficients` v1.0, SHA-256 `be8f64d4…`).
Dettagli in `docs/ASYMPTOTIC.md`.

Dettaglio, inventario e verifiche: [`docs/STATUS.md`](docs/STATUS.md).

## Struttura del repository

```text
docs/       documenti matematici e di progetto
scripts/    script di certificazione (main) e prototipi
results/    CSV prodotti dagli scan
```

- `docs/`: `STATUS.md`, `HANDOFF.md`, `MATHEMATICS.md`, `COMPUTATIONAL_METHOD.md`,
  `OPEN_ISSUES.md`, `PROOF_STRUCTURE.md`.
- `scripts/`: `certify_f4_full_interval.py`, `certify_f4_near_zero.py`,
  `certify_m0_complex_bound.py`, `audit_direct_eval.py`,
  `export_p4_shift.py`, `verify_p4_shift.py`, `asymptotic_p4.py`,
  `check_tail_ratios.py`, `verify_tail_ratios.py`,
  `perturbation_bound.py`, `tail_propagation.py`,
  `verify_tail_recurrence.py`, `tail_e0_bound.py`,
  `certify_tail_e0.py`, `verify_operator_coefficients.py`,
  `check_m0_s6.py`, `certify_m0_s6.py`, `certify_local.py`,
  `check_tail_cover.py`, `check_p4_shift_local.py`,
  `export_p4_shift_local.py`, `verify_p4_shift_local.py`,
  `certify_f4_local.py`, `check_f4_compact.py`,
  `certify_dominance_constants.py`, `certify_dominance_t.py`.
- `scripts/archive/`: prototipi storici (`scan_f4_positive.py`, `fa.py`,
  `f4_foo.py`, `f4_0.py`, `check_asymptotic_constants.py`), con README di
  provenienza; non fanno parte della catena attuale.
- `results/`: due scan completi da 9500 righe, due tentativi falliti e
  `results/logs/` con gli stdout dei run di riproduzione; vedi `docs/STATUS.md`
  per la provenienza.

## Esecuzione

Il progetto è **virtuale**: `uv sync` installa le dipendenze
(`python-flint`; `sympy` è nel gruppo `dev`, richiesto da
`export_p4_shift.py`, `asymptotic_p4.py` e `perturbation_bound.py`), non un
pacchetto locale. `verify_p4_shift.py` usa solo `python-flint`. L'ambiente
`.venv` è già pronto (Python 3.14, `python-flint` 0.9.0, `sympy` 1.14.0).

```bash
uv sync  # opzionale: riallinea .venv a uv.lock
.venv/bin/python scripts/certify_m0_complex_bound.py
.venv/bin/python scripts/certify_f4_full_interval.py
.venv/bin/python scripts/certify_f4_near_zero.py
```

Avvertenze:

- `scripts/archive/scan_f4_positive.py` apre `f4_scan_verified_0005_001.csv`
  in **scrittura** nella directory corrente: non eseguirlo da `results/` senza
  backup.
- `certify_f4_full_interval.py` non salva le foglie certificate su file; per ora
  stampa solo il riepilogo.

`certify_m0_complex_bound.py`, `certify_f4_near_zero.py` e
`certify_f4_full_interval.py` sono stati rieseguiti il 2026-12-03: i valori
riportati sono riprodotti; i log sono in `results/logs/`. La correttezza
matematica delle derivazioni resta da auditare.

## Documenti

| File | Contenuto |
|---|---|
| `docs/STATUS.md` | stato consolidato al 2026-12-03, inventario, verifiche, priorità |
| `docs/provenance/2026-12-03_chatgpt_qa.md` | risposte della sessione ChatGPT sulle questioni di provenienza |
| `docs/MATHEMATICS.md` | definizioni, ricorrenza \(Q_k\), operatore \(L\), formule |
| `docs/ASYMPTOTIC.md` | bozza del lemma asintotico `f4>0` per `t≥0.2` |
| `docs/checkpoints/` | aggiornamenti numerati passati all'LLM esterno, con indice |
| `docs/COMPUTATIONAL_METHOD.md` | metodo di certificazione, parametri, maggioranti |
| `docs/HANDOFF.md` | handoff dalla sessione ChatGPT; documento storico |
| `docs/OPEN_ISSUES.md` | roadmap e criteri di completamento |
| `docs/PROOF_STRUCTURE.md` | struttura editoriale della futura dimostrazione |

## Regole epistemiche

1. Distinguere sempre: evidenza numerica, certificato intervallare, dimostrazione
   analitica.
2. Un certificato è "condizionato" finché dipende da un maggiorante non
   verificato (es. `M4_BOUND`).
3. Nessun risultato computazionale è una dimostrazione globale: manca la coda
   \(t\to+\infty\).
4. Nessuna affermazione su RH senza un teorema esplicito e verificato.
