# AUDIT_PROMPT_TEMPLATE — independent audit of a computer-assisted proof

> **Status.** Generic template. The concrete instance for the
> \(f_4>0\) audit of 2026-12-04 is
> `docs/AUDIT_PROMPT_2026-12-04.md`. This file is post-target: it is
> not part of any audited checkout and is not a certificate. Adapt the
> placeholders and keep the report/rules sections.

You are an independent auditor. You did not write the code, certificates,
or documentation of the project, and you did not participate in previous
reviews. Your task is to try to falsify the claim, not to confirm it.

## 1. Frozen target

- Annotated tag: `{{TARGET_TAG}}`
- Peeled commit: `{{TARGET_COMMIT}}`

Work on a clean checkout of the tag, not on HEAD and not on the author's
worktree:

```bash
git worktree add /tmp/audit-{{AUDIT_SLUG}} {{TARGET_TAG}}
cd /tmp/audit-{{AUDIT_SLUG}}
git rev-parse '{{TARGET_TAG}}^{}'
git status --porcelain
git cat-file -t {{TARGET_TAG}}
```

Verify that the peeled hash is `{{TARGET_COMMIT}}`, that `git status
--porcelain` is empty, and that the tag is annotated (`tag`). If you do
not have access to the repository or the commit, stop and ask for
access: do not proceed on a different copy.

## 2. Materials, in this order

{{MATERIALS}}

Do not use `docs/review/` as proof and do not assume that previous
reviews are correct. Do not consult the authors to resolve steps: at
most, to clarify the material.

## 3. Environment

{{ENVIRONMENT}}

- Record versions, commands, and hashes of the files you use.
- You may run the provided checkers, but remember that they may be
  re-executions of the generator. Do not modify code or certificates in
  the target worktree; if you need to regenerate something, do it in a
  separate copy and report the results.
- If the manifest contains a `generated` field with the build date,
  regeneration is byte-identical only on the same date; otherwise
  compare artifacts and `file_sha256`, ignoring `generated`.

## 4. Audit in three phases

First produce a short plan and the list of components you intend to
reimplement independently. Then execute the phases in order, stopping
and reporting at the end of each.

{{PHASES}}

Phases A/B/C above are an example (tail/dominance, local majorant,
assembly). Adapt them to the proof: each phase must contain an
independent reimplementation, not only the execution of the checkers.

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
inspected. Final verdict among the five in `{{CHALLENGE_DOC}}` §7.

## 6. Rules

- Do not modify code or certificates during the audit: report fixes, do
  not apply them.
- Do not assume that previous reviews are correct.
- Do not infer or claim unproved consequences (for example, towards the
  Riemann Hypothesis).
- If you find a defect, stop and report it with a minimal reproduction,
  instead of silently fixing it.
- The target is frozen: later commits do not move it; if certificate
  fixes are needed, a new target is frozen and the delta is audited.

---

## Appendix A — post-target clarifications

{{POST_TARGET_ERRATA}}
