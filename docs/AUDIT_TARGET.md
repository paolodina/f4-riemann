# Audit target — \(f_4>0\) on \([0,\infty)\)

**Target commit:** the commit that contains this file, `README.md` and
`MANIFEST.json` v1.1. It is frozen by the annotated tag
`audit-target-2026-12-04-v2`. This is the delta target after the v1
audit; the old tag `audit-target-2026-12-04` remains frozen and
historical. See `docs/AUDIT_DELTA_V2.md` for the changes. The delta
audit was completed on 2026-12-04 with verdict 2 (report:
`docs/audit/2026-12-04_delta_audit_report.md`). The release tag
`v0.1.1` points to `499323a`, which contains the audited certificates
and code plus the audit reports; `v0.1.0` is historical.

## Claim

\[
f_4(t)>0\qquad\forall t\ge0,
\]

where \(s(t)=\Phi(\sqrt t)\), \(f_0=s\), \(f_{k+1}=L[f_k]\),
\(L[g]=(g')^2-gg''\). The proof is computer-assisted (Arb/acb); no
formal proof assistant is used. No implication from \(f_4>0\) to the
Riemann Hypothesis is claimed.

## Certificates at the target

| Artifact | Canonical sha256 | Code commit | Artifact commit |
|---|---|---|---|
| `f_shift_all_030.json` | `10419755…` | `40c5dcd` | `971680b` |
| `f4_near_zero_cover.json` | `50d59ddd…` | `0c11ff5` | `6a1b3dc` |
| `f4_compact_001_02.json` | `8ebe9c68…` | `a447ac4` | `9993035` |
| `f4_vector_02_1.json` | `020d145e…` | `a447ac4` | `9993035` |
| `dominance_constants.json` | `a15750d0…` | `a447ac4` | `9993035` |
| `dominance_cover.json` | `ad37654a…` | `a447ac4` | `9993035` |

`MANIFEST.json` v1.1 (canonical sha256 `852649a3…`) records the same
six artifacts, plus three historical JSONs, with file hashes, code
commits and artifact commits. The manifest is reproducible with
`build_manifest.py`.

## Verification commands

From the repository root, with the `uv` environment:

```bash
uv run python scripts/check_f4_near_zero_cover.py --tamper
uv run python scripts/check_f4_compact.py --full
uv run python scripts/check_f4_vector.py --full
uv run python scripts/check_dominance.py --tamper
uv run python scripts/verify_shift_all.py
uv run python scripts/build_manifest.py
```

Expected: coverage \([0,0.01]\) with 8 leaves; 190 compact cells;
800 vector cells with \(E_4\le1.989201\cdot10^{-13}\); 109 dominance
intervals with max product \(2.5239348418\cdot10^{-67}\) and tail
\(4.7273098688\cdot10^{-766}\); shift identity ok; manifest
byte-identical.

## What the audit must distinguish

Read `docs/TRUSTED_CORE.md` first. The checkers are mostly
**re-executions of the generator code**, not independent
reimplementations. They verify data, provenance, coverage, directional
margins and monotonicity; they do not prove the generator's majorants.
The audit must include an independent reimplementation of the critical
bounds, especially:

1. the tail/dominance constants \(C_r,PR_r,B_r,K\) and the uniform
   \(B_{\max}(\log y)^8\) step;
2. \(M_4\) and the analytic facts behind it
   (`docs/M4_DERIVATION.md`);
3. the vector cell bound \(E_4\);
4. the compact cell lower;
5. the assembly of the four regions.

## Known limitations

- The PR grid in `certify_dominance_constants.py` uses `math.exp` in
  binary floating point; generator and checker share it, so the target
  is stable on one platform but not bit-portable across different
  `libm` implementations. The dominance cover uses \(C_{\max}\), not
  \(PR_{\max}\), so this is not soundness-critical.
- The evenness/analyticity of \(\Phi\) and the location of the nearest
  singularity are classical but not machine-checked.
- The adaptive leaves in \([0,0.01]\) depend on \(M_4\); the exported
  lower bounds are recomputed on the exported endpoints.

## Suggested order

1. Targeted audit of the tail and dominance (the most recently changed
   part).
2. Audit of \(M_4\) and the adaptive leaves.
3. Full audit against this target.
4. Release tag `v0.1.1` created on `499323a`; `v0.1.0` historical.
