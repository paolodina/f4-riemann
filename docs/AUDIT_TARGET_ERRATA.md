# Errata — audit target `3cc32ad` (post-target)

These notes **do not change the frozen target** `audit-target-2026-12-04`
(peeled commit `3cc32ad`). They correct two minor documentation points
found by the reviewer after the tag was created. No certificate,
manifest, or code file is changed.

## 1. Maximum leaf-lower deficit after R1

`docs/checkpoints/47_r1_r2_chiusi.md` and `docs/review/REVIEW_06.md`
reported the maximum absolute deficit of the exported leaf lower as
\(\approx1.5\cdot10^{-20}\) / \(\approx10^{-21}\). The value in the
generator log is

\[
\max \approx 3.9\cdot10^{-20}
\]

(leaf 1, original lower minus recomputed lower on the exported
endpoints). The stored lower is below the recomputed one on all eight
leaves; the relative deficit is \(\sim4\cdot10^{-50}\), and the lower
bounds are \(\sim10^{27}\)–\(10^{30}\). The R1 fix and the certificate
are unaffected.

## 2. `canonical_sha256` for the historical `p4_shift_*` files

In `results/certificates/MANIFEST.json` v1.1, the field
`canonical_sha256` is the certificate's declared content hash:

- for the six current artifacts it is the canonical JSON hash with the
  `sha256` field removed;
- for the two historical files
  `p4_shift_coefficients.json` and `p4_shift_local_027.json` it is the
  generator's content hash of the coefficient payload
  (`export_p4_shift.py` / `export_p4_shift_local.py`), **not** the
  canonical JSON hash.

`file_sha256` is always the SHA-256 of the raw file bytes and matches.
The two historical files are not part of the final chain; an auditor
should not compare their `canonical_sha256` with a canonical-JSON
recomputation.

---

**Status of the target:** unchanged. The tag
`audit-target-2026-12-04` still peels to `3cc32ad`; `v0.1.0` remains
historical. The audited release `v0.1.1` was tagged after the audit and
contains the v2 target; see `docs/RELEASE_NOTES_v0.1.1.md`.
