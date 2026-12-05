# Audit delta — target v2 (`audit-target-2026-12-04-v2`)

**Purpose.** This note defines the delta audit between the audited target
`audit-target-2026-12-04` (peeled `3cc32ad`) and the new target
`audit-target-2026-12-04-v2` (annotated; peeled commit in the tag). The
v1 audit report is `docs/audit/2026-12-04_independent_audit_report.md`
(verdict 2, one Minor finding F1 plus informational F2–F5).

The delta is limited to the F1 correction, the F2 consistency fix, the
F3 wording, and the regeneration/provenance consequences. No numerical
value of the mathematical bounds changes.

## Changes since v1

1. **F1 — monotonicity check.**
   - `scripts/certify_tail_e0.py`, `verify_monotonicity()`: for every
     `m`, including `m=0`, the effective \(y\)-degree is computed from
     `L0_COEFF[j][m]`; for \(m=0\) this is \(d=j\), not \(0\).
   - `scripts/certify_dominance_constants.py`, `C_values()`: the
     corrected check is invoked in the dominance path with
     \(Y=Y_1\).
   - The needed inequalities \(j/Y-\lambda<0\) hold; the bound is
     unchanged.
2. **F2 — tail generator.**
   - `scripts/certify_dominance_t.py`: the generator now uses
     `eps_max = eps0 * (log y0)^8` in the factor
     \((1+\varepsilon_{\max})^{15}\), matching the checker. The
     numerical change is below the stored 30-digit precision.
3. **F3 — wording.**
   - `docs/M4_DERIVATION.md` §4: Cauchy's estimate is stated on the
     circle of radius \(R_{\mathrm{OUT}}-R_{\mathrm{IN}}\) centered at
     \(t\), not on an “annulus”.
4. **Regeneration.**
   - `dominance_constants.json`, `dominance_cover.json`,
     `f4_compact_001_02.json`, `f4_vector_02_1.json` are regenerated
     because `certify_tail_e0.py` is in their `CODE_FILES`.
   - The numerical payloads are unchanged. A field-by-field comparison
     of the old and new JSONs, excluding the provenance fields
     (`commit`, `code_sha256`, `sha256`, `constants_sha256`,
     `dirty_code`, `source`), reports **zero differences** (see
     “Numerical invariance” below).
   - `f_shift_all_030.json` and `f4_near_zero_cover.json` are
     unchanged.

## Numerical invariance

A recursive comparison of the old target JSONs and the regenerated ones,
ignoring `commit`, `code_sha256`, `sha256`, `constants_sha256`,
`dirty_code` and `source`, gives zero differences for
`dominance_constants.json`, `dominance_cover.json`,
`f4_compact_001_02.json` and `f4_vector_02_1.json`. In particular the
`C`/`PR` values, the 109 products, the tail strings, the 190 compact
cells and the 800 vector cells are identical. Only the provenance fields
and the manifest hashes changed.

## New artifacts

| Artifact | Canonical sha256 | Code commit | Artifact commit |
|---|---|---|---|
| `dominance_constants.json` | `a15750d0…` | `a447ac4` | `9993035` |
| `dominance_cover.json` | `ad37654a…` | `a447ac4` | `9993035` |
| `f4_compact_001_02.json` | `8ebe9c68…` | `a447ac4` | `9993035` |
| `f4_vector_02_1.json` | `020d145e…` | `a447ac4` | `9993035` |
| `f_shift_all_030.json` | `10419755…` | `40c5dcd` | `971680b` |
| `f4_near_zero_cover.json` | `50d59ddd…` | `0c11ff5` | `6a1b3dc` |

`MANIFEST.json` v1.1: canonical sha256 `852649a3…`, reproducible.

## Delta audit scope

1. Verify the code diff for F1/F2/F3 and the corrected inequality
   \(j/Y_1-\lambda<0\) (including \(m=0\), \(j=8\), \(\lambda=63\)).
2. Verify that the regenerated numerical payloads are identical to v1
   outside provenance fields, or independently recompute the affected
   constants/products/Taylor data.
3. Verify `code_sha256`, `code_sha256_at_commit`, artifact commits and
   manifest reproducibility for the new target.
4. Re-run the checkers: `check_dominance.py --tamper`,
   `check_f4_compact.py --full`, `check_f4_vector.py --full`,
   `check_f4_near_zero_cover.py --tamper`, `verify_shift_all.py`,
   `build_manifest.py`.
5. Confirm that the residual conditions of the v1 audit are unchanged
   (classical parity/analyticity, Arb/acb TCB, compact/vector cell
   coverage, PR grid portability).

The audit is not a formal verification and must not infer any consequence
for the Riemann Hypothesis.

## Status

The delta audit was completed on 2026-12-04. Verdict: **2 — Proof
survives with conditions**; no Critical, Major or Minor finding. The two
informational findings are D1 (an inexact closed form in the F1
docstring; the degree and the check are correct) and D2 (the manifest
`generated` field makes byte-identical reproduction date-conditional).
The report is
`docs/audit/2026-12-04_delta_audit_report.md`. The residual conditions
are unchanged. The v1 tag remains frozen and historical; the v2 tag is
the audited target. The release `v0.1.1` was tagged on 2026-12-04 after
the audit; see `docs/RELEASE_NOTES_v0.1.1.md`.
