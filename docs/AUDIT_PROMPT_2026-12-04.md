# Prompt for the independent auditor — f4(t) > 0 on [0, +∞)

> **Status.** Concrete instance of the operational prompt used for the
> independent audit of tag `audit-target-2026-12-04` (commit `3cc32ad`).
> It is post-target: it is not part of the audited checkout and is not a
> certificate. The reusable template is in
> `docs/AUDIT_PROMPT_TEMPLATE.md`. This English version is a translation
> of the historical prompt; the audit reports in `docs/audit/` are the
> evidence.

You are an independent auditor. You did not write the code,
certificates, or documentation of the project, and you did not
participate in previous reviews. Your task is to try to falsify the
claim, not to confirm it.

## 1. Frozen target

- Annotated tag: `audit-target-2026-12-04`
- Peeled commit: `3cc32adca6c320734e6cdec03d9e530bf84954c1`

Work on a clean checkout of the tag, not on HEAD and not on the
author's worktree:

```bash
git worktree add /tmp/audit-f4 audit-target-2026-12-04
cd /tmp/audit-f4
git rev-parse 'audit-target-2026-12-04^{}'
git status --porcelain
git cat-file -t audit-target-2026-12-04
```

Verify that the peeled hash is `3cc32ad...`, that `git status
--porcelain` is empty, and that the tag is annotated (`tag`). If you do
not have access to the repository or the commit, stop and ask for
access: do not proceed on a different copy.

## 2. Materials, in this order

1. `docs/TRUSTED_CORE.md` — read it first: it distinguishes
   re-execution, structure, assumptions, and what the audit must redo
   independently.
2. `docs/AUDIT_TARGET.md` — artifacts, commands, known limits.
3. `docs/AUDIT_CHALLENGE_F4.md` — goals, areas, report format.
4. `docs/M4_DERIVATION.md` — derivation of the M4 majorant.
5. The certificates and checkers listed in
   `results/certificates/MANIFEST.json` v1.1.
6. Appendix A of this prompt (post-target clarifications): it is not in
   the tag checkout and must not be looked for there.

Do not use `docs/review/` as proof and do not assume that previous
reviews are correct. Do not consult the authors to resolve steps: at
most, to clarify the material.

## 3. Environment

- Python 3.14.4, python-flint 0.9.0, SymPy 1.14.0.
- `uv sync` to align the environment; the verification commands are in
  `docs/AUDIT_TARGET.md`.
- Record versions, commands, and hashes of the files you use.
- You may run the provided checkers, but remember that most of them
  re-execute the generator. Do not modify code or certificates in the
  target worktree; if you need to regenerate something, do it in a
  separate copy and report the results.
- The manifest contains a `generated` field with the build date.
  Regeneration is byte-identical only on the same date as the target;
  otherwise compare artifacts and `file_sha256`, ignoring `generated`
  (the canonical `sha256` changes with the date).

## 4. Audit in three phases

First produce a short plan and the list of components you intend to
reimplement independently. Then execute the phases in order, stopping
and reporting at the end of each.

### Phase A — Tail and dominance [1, +∞)

- Derive or reimplement independently the constants C_r, PR_r, B_r, K,
  the uniform bound B_max (log y)^8, and the tail monotonicity.
- Verify the 109 products and the cover of [πe^4, 1000], the passage to
  y ≥ 1000, and the final bound.
- Do not trust `check_dominance.py`: it re-executes the generator.

### Phase B — M4 and leaves [0, 0.01]

- Verify `docs/M4_DERIVATION.md` against the code: theta bound on the x
  disk, passage to the t disk and Cauchy estimates, propagation through
  L, Taylor remainder.
- Check the 8 adaptive leaves, the cover of [0, 0.01], the validity of
  the lower bounds on the exported endpoints, and the dependence on M4.
- The stated assumptions (evenness/analyticity of Phi, location of the
  singularity, correctness of Arb/acb) must be treated as assumptions to
  verify or declare, not as already proved facts.

### Phase C — Assembly [0, +∞)

- Verify the interfaces between regions, the global cover, and the
  absence of gaps.
- Verify manifest, provenance, code commit, and artifact commit.
- Verify that the current certificates are those of the target and that
  the manifest is reproducible. The target manifest has canonical
  `sha256` `de60ba437012…`; regeneration is byte-identical only on the
  same date (see §3). To avoid polluting the target worktree, run
  `build_manifest.py` in a separate copy and compare there.

## 5. Report format

For each component classify:

- VERIFIED — independently derived or reproduced;
- VERIFIED WITH CONDITIONS — valid under explicit assumptions;
- NOT VERIFIED — insufficient evidence;
- INCORRECT — concrete defect.

For each problem report:

- severity (Critical / Major / Minor / Informational);
- location (formula, lemma, script, function, or certificate);
- precise problem;
- consequence (whether it invalidates a local bound or the global
  conclusion);
- minimal reproduction (calculation, counterexample, or command);
- correction, if known.

State explicitly what you reimplemented independently and what you only
inspected. Final verdict among the five in `AUDIT_CHALLENGE_F4.md` §7.

## 6. Rules

- Do not modify code or certificates during the audit: report fixes, do
  not apply them.
- Do not assume that previous reviews are correct.
- Do not infer or claim any consequence for the Riemann Hypothesis.
- If you find a defect, stop and report it with a minimal reproduction,
  instead of silently fixing it.
- The target is frozen: later commits do not move it; if certificate
  fixes are needed, a new target is frozen and the delta is audited.

---

## Appendix A — post-target clarifications (not part of the tag)

These two points are later than tag `audit-target-2026-12-04` and do not
change the target or the certificates. They are reproduced from
`docs/AUDIT_TARGET_ERRATA.md`, which is at HEAD `740bb68` but **not** in
the tag checkout: do not look for it there. They are only meant to avoid
misreading the documentation.

1. **Maximum deficit of the leaf lower bounds.** In the target
   documents the maximum absolute deficit was reported as ~1.5e-20
   (checkpoint 47) or ~1e-21 (REVIEW_06). The correct value, from the
   generator log, is ~3.9e-20 (leaf 1; the stored-vs-recomputed
   comparison gives ~2.9e-20). The relative deficit is ~4e-50 and the
   lower bounds are ~1e27–1e30: the conclusion is unchanged. The leaf
   certificate is already the corrected one (lower bounds recomputed on
   the exported endpoints).

2. **`canonical_sha256` of the two historical JSON files.** In
   `MANIFEST.json` v1.1 the `canonical_sha256` field is the hash declared
   by the certificate. For the six current artifacts it is the canonical
   hash of the JSON without `sha256`; for the two historical files
   `p4_shift_coefficients.json` and `p4_shift_local_027.json` it is the
   hash of the coefficient payload produced by their generators, not the
   canonical hash of the JSON. `file_sha256` is always the SHA-256 of the
   file bytes and coincides. The two historical files are not part of
   the final chain: do not compare their `canonical_sha256` with a
   canonical recomputation.
