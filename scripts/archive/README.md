# scripts/archive — prototipi storici

Questa cartella contiene script storici, **non facenti parte della catena di
certificazione attuale**. Sono conservati per provenienza e per poter
ricostruire come sono stati ottenuti i risultati intermedi.

| File | Origine / ruolo | Stato |
|---|---|---|
| `scan_f4_positive.py` | scan Taylor–Cauchy su `[0.0005,0.01]`, 9500 intervalli; ha prodotto `results/f4_scan_verified_0005_001.csv` | condizionato a `M4_BOUND`; bug di rigore `rlo/rhi` a `scan_f4_positive.py:160`; non rieseguire as-is |
| `f4_foo.py` | predecessore di `certify_f4_full_interval.py`; `N_THETA=20` | superato dal main script |
| `f4_0.py` | diagnostica puntuale di `f4(0)` e di un singolo intervallo | superato |
| `fa.py` | primo prototipo di certificazione su un singolo intervallo | superato |
| `check_asymptotic_constants.py` | costanti di base dell'induzione sui logaritmi (alternativa in `docs/ASYMPTOTIC.md`) | superato dalla via diretta `P4`; conservato per l'alternativa |

Note:

- Il 2026-12-03 gli script erano byte-identici alle copie in `/tmp/fa`
  (sha256); i CSV prodotti sono in `results/`.
- `scan_f4_positive.py` scrive `f4_scan_verified_0005_001.csv` nella directory
  corrente: non eseguirlo da `results/` senza backup.
- La copia corretta è `../scan_f4_positive_fixed.py` (`rhi` per esponenti
  positivi, `rlo` per negativi): il rerun 2026-12-04 certifica 9500/9500
  intervalli e produce `results/f4_scan_verified_fixed_0005_001.csv`, identico
  all'originale alla precisione stampata.
- `scan_f4_positive.py` usa `M4_BOUND` valido per `|z|≤0.04`; i centri sono
  `≤0.01` e `R_TAYLOR=0.02`, quindi il disco locale è contenuto in
  `|z|≤0.03<0.04`. Dal 2026-12-04 il codice lo verifica con un assert in
  `certify_interval` (2026-12-04).
- Per nuovi certificati usare gli script in `scripts/`, non questi.
