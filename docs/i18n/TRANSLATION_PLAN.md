# TRANSLATION PLAN — documentation only, no code

**Date:** 2026-12-04 (work completed 2026-12-05)
**HEAD:** `d10ab91` (at plan creation)
**Decision:** translate documentation, **not** the hash-bound files,
certificates, manifest, or audit reports. No regeneration and no new
audit are required for this operation.

## Scope

- **Do not touch:** `scripts/**`, `results/certificates/**`,
  `results/logs/**` (the Markdown summary is log evidence and stays as
  is), `MANIFEST.json`, tags, or commits cited by the certificates.
- **Do not translate:** audit reports and archived scripts under
  `docs/audit/**`; they are historical evidence and are already in
  English.
- **Do not translate the paper:** `docs/paper/manuscript/**` is already
  in English.
- The translation concerns Markdown documentation and README files only.

## High priority — public documentation

**Completed (2026-12-05):** `README.md`, `docs/STATUS.md`,
`docs/MATHEMATICS.md`, `docs/COMPUTATIONAL_METHOD.md`,
`docs/OPEN_ISSUES.md`, `docs/PROOF_STRUCTURE.md`, the index READMEs,
English historical summaries of `docs/ASYMPTOTIC.md` and
`docs/HANDOFF.md`, `docs/AUDIT_PROMPT_2026-12-04.md`,
`docs/AUDIT_PROMPT_TEMPLATE.md`, and updated status sections of
`docs/TRUSTED_CORE.md` and `docs/M4_DERIVATION.md`.

| File | Lines | Action |
|---|---:|---|
| `README.md` | 178 | Done 2026-12-05: translated and updated. |
| `docs/STATUS.md` | 822 | Done 2026-12-05: translated and updated. |
| `docs/MATHEMATICS.md` | 467 | Done 2026-12-05: translated and updated. |
| `docs/COMPUTATIONAL_METHOD.md` | 762 | Done 2026-12-05: translated and updated. |
| `docs/OPEN_ISSUES.md` | 594 | Done 2026-12-05: translated and updated. |
| `docs/PROOF_STRUCTURE.md` | 200 | Done 2026-12-05: translated and updated. |
| `docs/ASYMPTOTIC.md` | 698 | Done 2026-12-05: English historical summary. |
| `docs/HANDOFF.md` | 324 | Done 2026-12-05: English historical summary. |
| `docs/paper/README.md` | 50 | Done 2026-12-05: translated. |
| `docs/AUDIT_PROMPT_2026-12-04.md` | 162 | Done 2026-12-05: translated as historical prompt. |
| `docs/checkpoints/README.md` | 44 | Done 2026-12-05: translated. |
| `scripts/archive/README.md` | 29 | Done 2026-12-05: translated. |
| `results/logs/2026-12-04_tail_cover_02_1_summary.md` | 42 | Keep as is: log evidence, not translated. |

Approximate total: **4,400 lines**.

## Already in English — no translation needed

Two of these still describe the pre-audit state and need a status update,
not a translation: `docs/TRUSTED_CORE.md` and `docs/M4_DERIVATION.md`.

- `docs/M4_DERIVATION.md`
- `docs/TRUSTED_CORE.md`
- `docs/RELEASE_NOTES_v0.1.1.md`
- `docs/AUDIT_TARGET.md`
- `docs/AUDIT_TARGET_ERRATA.md`
- `docs/AUDIT_CHALLENGE_F4.md`
- `docs/AUDIT_DELTA_V2.md`
- `docs/AUDIT_PROMPT_TEMPLATE.md`
- `docs/audit/**`
- `docs/paper/NOTATION.md`, `docs/paper/OUTLINE.md`,
  `docs/paper/BIBLIOGRAPHY.md`
- `docs/paper/manuscript/**`
- `ROADMAP.md`, `TODO.md`, and this file.

## Historical material — recommend keeping it in Italian

- `docs/checkpoints/[0-9]*.md` — about 48 files, roughly 3,100 lines.
- `docs/review/*.md` — 8 files, roughly 2,500 lines.
- `docs/provenance/*.md` — 2 files, roughly 555 lines.

This is historical material; reviews and provenance are evidence and
should not be altered. Add an English note in `README.md` and
`docs/checkpoints/README.md`:

> Historical development records are kept in Italian; the paper,
> certificates, and audit reports are in English.

If “zero visible Italian” is required, these roughly 6,200 lines must be
translated too, with the risk of altering historical documents.

## Warning: translation is not the same as updating

The documents below were out of date with respect to the current state;
they were translated and updated on 2026-12-05. The list records what
had to be corrected, not current work.

- `README.md`: audit not yet performed, previous release;
- `docs/STATUS.md`: “audit pending”;
- `docs/MATHEMATICS.md`: “still to be submitted to an independent audit”;
- `docs/COMPUTATIONAL_METHOD.md`: “the independent audit remains”;
- `docs/PROOF_STRUCTURE.md`: “the global positivity result must not yet
  be asserted as proved”;
- `docs/OPEN_ISSUES.md`: audit still listed among the things to do.

Two English documents were also stale and needed a status update, not
a translation:

- `docs/TRUSTED_CORE.md`: §6 still said the proof was not globally
  audited and that no new tag existed before the audit;
- `docs/M4_DERIVATION.md`: the status paragraph still presented the
  note as a draft for the audit and listed the independent
  reimplementation as pending.

They were brought to the `v0.1.1` + delta-audit-closed state, not just
translated.

## Recommended order

1. `README.md`, `docs/paper/README.md`, `docs/checkpoints/README.md`,
   `scripts/archive/README.md`.
2. `docs/STATUS.md`, `docs/MATHEMATICS.md`,
   `docs/COMPUTATIONAL_METHOD.md`.
3. `docs/OPEN_ISSUES.md`, `docs/PROOF_STRUCTURE.md`,
   `docs/ASYMPTOTIC.md`, `docs/HANDOFF.md`.
4. Optional: `docs/AUDIT_PROMPT_2026-12-04.md`.
5. Only if “fully English” is chosen: checkpoints, reviews, provenance.

## Language, README, and paper

### Neutral note in the README

Added to `README.md`; replicate it in `docs/checkpoints/README.md` if
useful. The sentence is:

> Source comments and historical development records are in Italian;
> the paper, certificates, and audit reports are in English.

The note is factual and does not use the word “problem”: the language of
comments is not a scientific limitation. It needs updating only if the
code is translated in the future.

### Note for the paper

I would not add a sentence to the paper saying that comments and
internal documentation are in Italian. Scientific provenance concerns
commits, certificates, manifest, and audit, not the language of
comments. If a venue explicitly requires a statement about the language
of the materials, the neutral sentence belongs in the “Data and code
availability” section, not in the provenance appendix.
