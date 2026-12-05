# scripts/archive — historical prototypes

This directory contains historical scripts that are **not part of the
current certification chain**. They are kept for provenance and for
reconstructing how intermediate results were obtained.

| File | Origin / role | Status |
|---|---|---|
| `scan_f4_positive.py` | Taylor–Cauchy scan on `[0.0005,0.01]`, 9500 intervals; produced `results/f4_scan_verified_0005_001.csv` | conditional on `M4_BOUND`; rigor bug `rlo/rhi` at `scan_f4_positive.py:160`; do not rerun as is |
| `f4_foo.py` | predecessor of `certify_f4_full_interval.py`; `N_THETA=20` | superseded by the main script |
| `f4_0.py` | pointwise diagnostic of `f4(0)` and a single interval | superseded |
| `fa.py` | first single-interval certification prototype | superseded |
| `check_asymptotic_constants.py` | base constants of the logarithmic induction (alternative in `docs/ASYMPTOTIC.md`) | superseded by the direct `P4` route; kept for the alternative |

Notes:

- On 2026-12-03 the scripts were byte-identical to the copies in
  `/tmp/fa` (sha256); the produced CSV files are in `results/`.
- `scan_f4_positive.py` writes `f4_scan_verified_0005_001.csv` in the
  current directory: do not run it from `results/` without a backup.
- The corrected copy is `../scan_f4_positive_fixed.py` (`rhi` for
  positive exponents, `rlo` for negative ones): the 2026-12-04 rerun
  certifies 9500/9500 intervals and produces
  `results/f4_scan_verified_fixed_0005_001.csv`, identical to the
  original at printed precision.
- `scan_f4_positive.py` uses an `M4_BOUND` valid for `|z|≤0.04`; the
  centres are `≤0.01` and `R_TAYLOR=0.02`, so the local disk is contained
  in `|z|≤0.03<0.04`. Since 2026-12-04 the code checks this with an
  assertion in `certify_interval`.
- For new certificates use the scripts in `scripts/`, not these.
