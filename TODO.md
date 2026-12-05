# TODO — documentation translation (public docs complete)

**Date:** 2026-12-04 (updated 2026-12-05)
**HEAD:** `47f2993`
**Status (2026-12-05):** public documentation complete; the optional
full-English translation of historical records remains deferred.
**Decision:** translate documentation only. No changes to the 13
hash-bound files, certificates, manifest, logs, or audit reports.
`v0.1.1` remains the audited target.

**Operational reference:** `docs/i18n/TRANSLATION_PLAN.md`.
**Project plan:** `ROADMAP.md`.

## Done

- [x] Added the neutral language note to `README.md`.
- [x] Created `docs/i18n/TRANSLATION_PLAN.md` with scope, priorities,
      and order.
- [x] Moved `ROADMAP.md` and `TODO.md` to the project root and wrote
      them in English.
- [x] Decided not to mention code-comment language in the paper's
      provenance section.
- [x] Decided that `v0.1.1` and its certificates are not regenerated.
- [x] Added `LICENSE`, `LICENSE-docs`, `LICENSE-data`, `NOTICE`, and
      `CITATION.cff` with the author name “Paolo E Basta”.
- [x] Added author and license information to `README.md`.
- [x] Decided that the GitHub repository will be public, so Zenodo can
      archive its releases.
- [x] Reviewed the plan for consistency: corrected the review file count,
      kept the log summary as evidence, and flagged the already-English
      but stale status sections of `TRUSTED_CORE.md` and
      `M4_DERIVATION.md`.
- [x] Translated `README.md` into English and updated the status to
      `v0.1.1` (audits closed, paper complete, current chain).
- [x] Translated and updated `docs/STATUS.md` to the `v0.1.1` state.
- [x] Translated and updated `docs/MATHEMATICS.md`, including the current
      proof status and the corrected analyticity statement.
- [x] Translated and updated `docs/COMPUTATIONAL_METHOD.md`, including
      the current four-region chain and the audited v0.1.1 status.
- [x] Translated and updated `docs/OPEN_ISSUES.md` and
      `docs/PROOF_STRUCTURE.md`, marking the completed roadmap phases.
- [x] Translated the index READMEs: `docs/paper/README.md`,
      `docs/checkpoints/README.md`, `scripts/archive/README.md`.
- [x] Summarized in English `docs/ASYMPTOTIC.md` and `docs/HANDOFF.md`,
      marking them as historical and pointing to the current closure.
- [x] Translated `docs/AUDIT_PROMPT_2026-12-04.md` as a historical
      English prompt.
- [x] Updated the status sections of `docs/TRUSTED_CORE.md` and
      `docs/M4_DERIVATION.md` to the audited `v0.1.1` state.

## To do

### Public documentation

- [x] Swept the public documentation on 2026-12-05: no document still
      says “audit pending” or that the global positivity result is not
      yet proved. Superseded planning documents are marked historical.

### Historical documents

- [x] Kept `docs/checkpoints/[0-9]*.md`, `docs/review/*.md`, and
      `docs/provenance/*.md` in Italian, with an English note in
      `docs/checkpoints/README.md`; Italian index READMEs were added to
      `docs/review/` and `docs/provenance/` on 2026-12-05.
- [ ] If “fully English” is chosen, translate those roughly 6,200 lines
      as well, with manual review.

### Final checks

- [x] `git diff --name-only main..docs/i18n` shows no code or
      certificate files; the only file under `scripts/` is the
      documentation `scripts/archive/README.md`.
- [x] The paper's references to `3cc32ad`, `aaaf04c`, `852649a3`,
      `de60ba43`, and `v0.1.1` are unchanged (the paper is not modified
      on this branch).
- [x] `README.md` contains the note:
      “Source comments and historical development records are in Italian;
      the paper, certificates, and audit reports are in English.”
- [x] No new audit or certificate regeneration is required for this
      operation.

## Open decisions

1. Keep checkpoints, reviews, and provenance in Italian (decision:
   yes, as historical records; reconsider only if zero visible Italian
   is required).
2. Should a documentation-only release be made, or are commits enough?
3. Publication route: GitHub release + Zenodo DOI is the default; is
   arXiv or journal submission wanted later?

## Not applicable in this plan

The following belong to the full code translation, now deferred:

- translation of the 13 hash-bound files;
- certificate regeneration;
- numerical payload comparison;
- a new target and delta audit;
- a new `v0.1.2` release.

If the option is revived, see the “Deferred option” section of
`ROADMAP.md`.
