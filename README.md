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

## Stato in breve

| Dominio | Metodo | Esito riportato | Stato |
|---|---|---|---|
| `[0, 0.0005]` | Taylor + Cauchy, `certify_f4_near_zero.py` | lower ≈ `3.9019e30` | riportato, da auditare |
| `[0.0005, 0.01]` | scan Taylor–Cauchy, 9500 intervalli | tutti condizionatamente certificati, min lower ≈ `1.250493e28` | CSV verificato strutturalmente; dipende da `M4_BOUND` |
| `[0, 0.01]` | Taylor globale + Cauchy + suddivisione adattiva | 8 foglie certificate, min lower ≈ `9.89e27` | riportato, da auditare |
| `[0.01, 0.2]` | scan Arb (dichiarato) | positivo | **sorgente e CSV mancanti** |
| `[0.2, +∞)` | — | — | **aperto** |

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
  `certify_m0_complex_bound.py`; in `script_non_so_a_cosa_e_se_servono/` i
  prototipi (`scan_f4_positive.py`, `fa.py`, `f4_foo.py`, `f4_0.py`).
- `results/`: due scan completi da 9500 righe e due tentativi falliti; vedi
  `docs/STATUS.md` per la provenienza.

## Esecuzione

Il progetto è **virtuale**: `uv sync` installa solo le dipendenze
(`python-flint`), non un pacchetto locale. L'ambiente `.venv` è già pronto
(Python 3.14, `python-flint` 0.9.0).

```bash
uv sync  # opzionale: riallinea .venv a uv.lock
.venv/bin/python scripts/certify_m0_complex_bound.py
.venv/bin/python scripts/certify_f4_full_interval.py
.venv/bin/python scripts/certify_f4_near_zero.py
```

Avvertenze:

- `scan_f4_positive.py` apre `f4_scan_verified_0005_001.csv` in **scrittura**
  nella directory corrente: non eseguirlo da `results/` senza backup.
- `certify_f4_full_interval.py` non salva le foglie certificate su file; per ora
  stampa solo il riepilogo.

## Documenti

| File | Contenuto |
|---|---|
| `docs/STATUS.md` | stato consolidato al 2026-12-03, inventario, verifiche, priorità |
| `docs/MATHEMATICS.md` | definizioni, ricorrenza \(Q_k\), operatore \(L\), formule |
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
