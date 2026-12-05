# Release v0.1.1 — \(f_4>0\), audits closed

**Tag:** annotated `v0.1.1` \(\to\) commit
`499323a0b69cadb7bb1f0f062a1a74b706533e3c`.

**Audited certificate/code target:**
`audit-target-2026-12-04-v2` (`aaaf04c`). The release commit contains
the same certificates and code as the audited target, plus the v1 and
delta audit reports and the updated documentation.

## Contents

- Six current certificates (shift, near-zero cover, compact, vector,
  dominance constants, dominance cover) and the manifest v1.1
  (canonical SHA-256
  `852649a31b6e230c369d56f090ee69a6d4e3bfe11647d280b888ab09dac8d513`).
- The independent v1 audit report and the v2 delta audit report:
  - `docs/audit/2026-12-04_independent_audit_report.md`
    (verdict 2);
  - `docs/audit/2026-12-04_delta_audit_report.md`
    (verdict 2).
- The archived independent audit scripts in
  `docs/audit/scripts/2026-12-04/`.
- The paper skeleton and drafts under `docs/paper/`, as they stood at
  this computational release. The final paper was released separately
  as `paper-v1.0`; see `docs/RELEASE_NOTES_paper-v1.0.md`.

## Audits

Both audits returned **verdict 2 — “Proof survives with conditions”**.
The v1 audit found one Minor check gap (F1) and informational notes
F2–F5; F1–F3 were corrected in `a447ac4`, the certificates were
regenerated with identical numerical payloads in `9993035`, and the v2
delta audit verified the correction, the invariance and the new
provenance. The delta audit recorded no Critical, Major or Minor
finding; its two informational findings are D1 (an inexact closed form
in the F1 docstring; the degree and the check are correct) and D2 (the
manifest `generated` field makes byte-identical reproduction
date-conditional).

## Residual conditions

The conditions declared by the audits remain:

1. classical parity/analyticity of \(\Phi\) and the location of the
   nearest singularity are assumed, not formalized;
2. Arb/acb (including `arb_series`) is the trusted computing base;
3. the compact and vector cell bounds were re-executed and sampled but
   not independently reimplemented cell-by-cell for all 190/800 cells;
4. the PR grid uses binary floating point and is not bit-portable
   across different `libm` implementations (not soundness-critical:
   the cover uses \(C_{\max}\), not \(PR_{\max}\));
5. manifest byte-identical reproduction is date-conditional.

## What is not claimed

This is not a formal verification in a proof assistant. No implication
for the Riemann Hypothesis is claimed or inferred. The result is a
standalone computer-assisted positivity theorem for the fourth
Laguerre iterate of the Riemann theta kernel, on the stated audited
target.
