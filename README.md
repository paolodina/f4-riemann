# Riemann theta kernel — positività del quarto iterato di Laguerre

Dossier di ricerca sulla congettura

\[
f_4(t) > 0 \qquad \forall t\ge0,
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

> **Stato (2026-12-04).** Risultato **computer-assisted** in Arb/acb:
> \(f_4(s)(t)>0\) per ogni \(t\ge0\), in due parti — \([0,1]\) con Taylor
> model e propagazione intervallare, \([1,\infty)\) con la dominanza
> rispetto al termine theta \(n=1\). Il risultato **non è ancora stato
> sottoposto ad audit indipendente**: l'audit target è il commit di
> `main` che contiene questo README e `MANIFEST.json` v1.1
> (`git log -1 -- README.md`), congelato dal tag annotato
> `audit-target-2026-12-04-v2` e descritto in `docs/AUDIT_TARGET.md`.
> Il tag `v0.1.0` è storico e non contiene i certificati attuali;
> `v0.1.1` è il tag della release corrente (certificati v2, audit
> chiusi; vedi `docs/RELEASE_NOTES_v0.1.1.md`). **Non** è noto un teorema
> che deduca RH da \(f_4>0\): il progetto non va presentato come
> dimostrazione dell'ipotesi di Riemann.
>
> **Nota (2026-12-04).** Una dimostrazione di RH è stata annunciata e
> formalizzata in Lean (Alpöge/Claude, 20 novembre 2026); la comunità ne sta
> ancora discutendo portata e leggibilità. Il progetto su \(f_4\) resta
> indipendente: non è noto un ponte \(f_4>0\Longrightarrow RH\). Fonti esterne,
> non verificate nel repo:
> [Wikipedia](https://en.wikipedia.org/wiki/Alp%C3%B6ge%27s_proof_of_the_Riemann_hypothesis),
> [Lean community blog](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/).

> **Language note.** Source comments and historical development records are
> in Italian; the paper, certificates, and audit reports are in English.

**Author:** Paolo E Basta.

**License:** code is Apache-2.0; paper and documentation are CC BY 4.0;
certificates and data are CC BY 4.0. See `LICENSE`, `LICENSE-docs`,
`LICENSE-data`, and `CITATION.cff`.

## Stato in breve

| Dominio | Metodo | Esito riportato | Stato |
|---|---|---|---|
| `[0, 0.0005]` | Taylor + Cauchy, `certify_f4_near_zero.py` | lower ≈ `3.901919e30` | riprodotto 2026-12-03; derivazioni da auditare |
| `[0.0005, 0.01]` | scan Taylor–Cauchy, 9500 intervalli | tutti condizionatamente certificati, min lower ≈ `1.250493e28` | CSV verificato strutturalmente; dipende da `M4_BOUND`; non rieseguito |
| `[0, 0.01]` | Taylor globale + Cauchy + suddivisione adattiva | 8 foglie certificate, min lower ≈ `9.890567e27`; certificato `f4_near_zero_cover.json` | esportato; \(M_4\) derivato in `docs/M4_DERIVATION.md`, da auditare |
| `[0.01, 0.2]` | 190 celle, Taylor + Cauchy, \(M\) sul rettangolo, \(K=160\) | minimo lower `5.042783e-46` | certificato; audit pendente |
| `[0.2, 1]` | Taylor model shiftato + propagazione vettoriale | massimo `E_4≤1.989e-13` | certificato; audit pendente |
| `[1, +∞)` | dominanza con `D_t^r` completo, `yi` centrato, `N4` shiftato | massimo prodotto `2.523935e-67`; coda `4.727310e-766` | certificato; audit pendente |
| `[0, +∞)` | unione dei certificati | \(f_4(s)>0\) | **computer-assisted; audit indipendente da svolgere** |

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
positivo per `x≥√0.2` (736 coefficienti shiftati, tutti positivi in Arb),
e in seguito per `x≥0.27` con uno shift locale (storico). Lo shift finale
della catena è a `X0=3/10` (`f_shift_all_030.json`). La coda `s−s_1` è
stata poi chiusa: su `[0.2,1]` con la propagazione `E_k`, su `[1,∞)` con
la dominanza del termine principale. I certificati sono in
`results/certificates/`, con artifact commit e code commit registrati in
`results/certificates/MANIFEST.json` v1.1; dettagli in
`docs/ASYMPTOTIC.md` e nei checkpoint 32–44.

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
  `certify_f4_near_zero_cover.py`, `check_f4_near_zero_cover.py`,
  `scan_f4_positive_fixed.py`, `certify_m0_complex_bound.py`,
  `audit_direct_eval.py`,
  `export_p4_shift.py`, `verify_p4_shift.py`, `asymptotic_p4.py`,
  `check_tail_ratios.py`, `verify_tail_ratios.py`,
  `perturbation_bound.py`, `tail_propagation.py`,
  `verify_tail_recurrence.py`, `tail_e0_bound.py`,
  `certify_tail_e0.py`, `verify_operator_coefficients.py`,
  `check_m0_s6.py`, `certify_m0_s6.py`, `certify_local.py`,
  `check_tail_cover.py`, `check_p4_shift_local.py`,
  `export_p4_shift_local.py`, `verify_p4_shift_local.py`,
  `certify_f4_local.py`, `certify_f4_compact.py`, `check_f4_compact.py`,
  `export_shift_all.py`, `verify_shift_all.py`,
  `certify_vector_cover.py`, `check_f4_vector.py`, `provenance.py`,
  `certify_dominance_constants.py`, `certify_dominance_t.py`,
  `check_dominance.py`, `build_manifest.py`.
  `certify_local.py`, `certify_m0_s6.py` e `check_tail_cover.py` sono
  storici: \([0.2,1]\) è coperto da `certify_vector_cover.py`.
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
- `certify_f4_full_interval.py` non salva le foglie certificate su file; la
  copia strumentata `certify_f4_near_zero_cover.py` le esporta in
  `results/certificates/f4_near_zero_cover.json`.

`certify_m0_complex_bound.py`, `certify_f4_near_zero.py` e
`certify_f4_full_interval.py` sono stati rieseguiti il 2026-12-03: i valori
riportati sono riprodotti; i log sono in `results/logs/`. La correttezza
matematica delle derivazioni resta da auditare.

## Documenti

| File | Contenuto |
|---|---|
| `docs/STATUS.md` | stato consolidato al 2026-12-04, inventario, verifiche, priorità |
| `docs/provenance/2026-12-03_chatgpt_qa.md` | risposte della sessione ChatGPT sulle questioni di provenienza |
| `docs/MATHEMATICS.md` | definizioni, ricorrenza \(Q_k\), operatore \(L\), formule |
| `docs/M4_DERIVATION.md` | derivazione del maggiorante \(M_4\) su `[0,0.01]` e mappa del codice |
| `docs/AUDIT_CHALLENGE_F4.md` | sfida di audit indipendente: aree, formato del report, verdetti |
| `docs/AUDIT_TARGET.md` | target congelato, tabella artefatti, comandi e limiti noti |
| `docs/TRUSTED_CORE.md` | TCB, tassonomia dei checker, cosa l'audit deve rifare |
| `docs/AUDIT_PROMPT_TEMPLATE.md` | template riutilizzabile del prompt operativo di audit |
| `docs/AUDIT_PROMPT_2026-12-04.md` | istanza concreta del prompt per il target `audit-target-2026-12-04` |
| `docs/paper/` | outline e preparazione del paper (pre-audit, non definitivo) |
| `docs/ASYMPTOTIC.md` | derivazione asintotica storica per `t≥0.2`; stato attuale nei certificati |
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
3. La catena di certificati copre \([0,+\infty)\), ma resta un risultato
   computer-assisted: l'audit indipendente è pendente.
4. Nessuna affermazione su RH senza un teorema esplicito e verificato.
