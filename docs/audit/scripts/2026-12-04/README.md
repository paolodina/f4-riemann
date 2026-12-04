# Independent audit scripts — 2026-12-04

**Status:** archived audit evidence. These are the scripts written and
run by the independent auditor for the v1 target
`audit-target-2026-12-04` (peeled commit `3cc32ad`). They are **not**
part of the target, are not in `MANIFEST.json`, and are not executed by
the project's checkers. The audit report is
`docs/audit/2026-12-04_independent_audit_report.md`.

The auditor declared itself as a clean-context AI instance of the same
model family as the development assistant. See the report and
`docs/paper/manuscript/sections/11_provenance.tex` for the independence
caveat.

## Files

| Script | Phase | Purpose |
|---|---|---|
| `A1_symbolic.py` | A | symbolic identities, \(c_{r,j}\), \(D_t^r\), shifted coefficients |
| `A2_dominance.py` | A | independent \(C_r,PR_r,B_r,K,B_{\max}\), 109 products, tail |
| `A3_cert_structure.py` | A/C | hashes, coverage, directional products, provenance |
| `B1_M4.py` | B | \(M_s\), \(M_4\), remainder, parity checks |
| `B2_leaves.py` | B | Taylor coefficients of \(s\), series of \(f_4\), eight leaves |
| `B3_direct_eval.py` | B | direct \(f_4(s(t))\) evaluations at sample points |
| `C1_assembly.py` | C | interfaces, coverage, manifest reconstruction |
| `C2_sample_checks.py` | C | compact/vector direct sample checks |

`SHA256SUMS` records the SHA-256 of each file as archived.

## How they were run

The auditor worked on a checkout of the tag at `/tmp/audit-f4`, with
independent scripts and caches in `/tmp/audit-work`; the checkers and
manifest were run in separate worktrees (`/tmp/audit-run`,
`/tmp/audit-manifest`). The scripts contain those hardcoded paths, so
they do not run unchanged outside that layout.

Suggested order:

1. `A1_symbolic.py`, `A2_dominance.py`, `A3_cert_structure.py`;
2. `B1_M4.py`, `B2_leaves.py`, `B3_direct_eval.py`;
3. `C1_assembly.py`, `C2_sample_checks.py`.

`B2_leaves.py` builds `coeff_s.json` and `coeff_f.json` in
`/tmp/audit-work` if they are absent; `B3_direct_eval.py` expects those
caches, so run `B2` first. The large cache JSONs and the raw `.out`
files are not archived here.

## Caveats

- These scripts are evidence of an independent reimplementation; they
  are not a supported tool and have not been integrated into the project.
- They call `subprocess` for git/checker commands; inspect them before
  running.
- They are not a formal verification and do not claim any consequence
  for the Riemann Hypothesis.
- The archived target is the v1 tag; the post-audit v2 tag is
  `audit-target-2026-12-04-v2` (see `docs/AUDIT_DELTA_V2.md`).
