# ROADMAP — paper, documentation, and publication

**Date:** 2026-12-04
**Status:** paper complete (40 pages, English), v1 and delta audits
closed, release `v0.1.1`, HEAD `d10ab91`.
**Current decision:** documentation-only translation. No changes to
code, certificates, manifest, logs, or audit reports. `v0.1.1` remains
the audited target.

## Principles

1. The release `v0.1.1` and the audited target `aaaf04c` remain frozen
   and historical.
2. No rewriting of history, tags, or commits cited by the certificates.
3. The mathematics does not change: translation is a presentation
   change.
4. No RH claim; the paper remains a standalone result about \(f_4\).
5. The 13 hash-bound files are not touched. Translating them would
   require regeneration and a new audit: that is a deferred option, not
   part of this plan.

## Phases

### M0 — Paper review (completed)

**Goal:** a stable paper in the current English version.

- Review of appendices A–H and of the sections.
- Reviewer corrections integrated and committed (`740517c`).
- Paper: 40 pages, English.

**Gate:** no open blocking comments.

### M1 — Documentation translation

**Goal:** English public documentation without touching the
certification chain.

**Status (2026-12-05):** completed for public documentation. Historical
checkpoints, reviews, and provenance remain in Italian by decision, with
an English note in `docs/checkpoints/README.md`.

Operational reference: `docs/i18n/TRANSLATION_PLAN.md`.

- Translate the documents listed in `TRANSLATION_PLAN.md` (high
  priority).
- Update documents that are stale on audit status (`README.md`,
  `STATUS.md`, `MATHEMATICS.md`, `COMPUTATIONAL_METHOD.md`,
  `OPEN_ISSUES.md`, `PROOF_STRUCTURE.md`); in the already-English
  `TRUSTED_CORE.md` and `M4_DERIVATION.md`, update the status sections
  even though no translation is needed.
- Keep historical documents in Italian, with an explicit language note:
  checkpoints, reviews, provenance.
- Do not touch `scripts/**`, `results/certificates/**`,
  `results/logs/**`, `MANIFEST.json`, audit reports, or tags.

**Gate:** public documentation translated and consistent with `v0.1.1`;
no changes to code, certificates, or manifest.

### M2 — Paper finalization

**Goal:** remove “Draft” and prepare a clean, citable version.

- Bibliographic check of the `[S]` and `[C]` entries in
  `docs/paper/BIBLIOGRAPHY.md`.
- Metadata: author name `Paolo E Basta`, date/version, affiliation,
  email, MSC/keywords, acknowledgments, funding/conflict, data/code
  availability.
- Remove `Draft ---` from `main.tex`.
- Final abstract/conclusion; verified `make arxiv`.
- Hash/commit/target references remain those of `v0.1.1`: they do not
  change with documentation translation.

**Gate:** non-draft PDF ready for a GitHub/Zenodo release; arXiv or
journal submission is optional.

### M3 — Archiving and publication

**Goal:** a citable, archived version. arXiv and journal submission are
optional.

- Tag the manuscript (e.g. `paper-v1.0`).
- The GitHub repository is public, so Zenodo can archive its releases.
- Create a GitHub release containing `main.pdf`, `main-arxiv.tex`, the
  code, the certificates, and the audit reports.
- Connect Zenodo to the repository and mint a DOI for the release.
- Include `LICENSE` (Apache-2.0 for code), `LICENSE-docs` and
  `LICENSE-data` (CC BY 4.0), `NOTICE`, and `CITATION.cff`; keep the
  author name `Paolo E Basta` in all of them.
- Optionally add GitHub Pages for a readable HTML/PDF entry point.
- Optional: arXiv submission and/or journal submission, if academic
  credit or peer review is wanted.
- Optional second audit by a human or another provider, if required by
  a venue or reviewer.

**Gate:** tagged GitHub release with a Zenodo DOI; the result is
citable without arXiv.

### M4 — RH programme (separate)

**Goal:** subsequent research, without changing the paper's claims.

- Generalization to \(f_k\), \(k\ge5\).
- Structural study: Laguerre–Pólya, total positivity, Turán/Jensen.
- Possible characterization of kernel properties equivalent to RH.
- Formalization (Lean/Coq) as a separate project, not required for the
  paper.

**Gate:** none; this is a distinct research programme.

## Deferred option — full code translation

Not part of the current plan. If the repository were ever to become
fully English, including comments and messages in the 13 hash-bound
files, the following would be required:

1. a dedicated branch;
2. a linguistic-only translation, preserving identifiers, keys, paths,
   and tokens;
3. full regeneration of the certificates;
4. numerical payload comparison;
5. a new tagged target and delta audit;
6. a new release (e.g. `v0.1.2`) and an update of all paper references.

The former risk analysis is superseded by the documentation-only
decision, but remains valid if the option is revived.

## Dependencies

- M1 is independent of M2–M4.
- M2 depends on M1 only for external documentation, not for the paper.
- M3 depends on M2.
- M4 is independent of M1–M3.

## Non-goals

- Do not rewrite `v0.1.0` or `v0.1.1`.
- Do not modify archived audit reports.
- Do not translate file names, paths, JSON keys, or log tokens.
- Do not touch the 13 hash-bound files in this plan.
- Do not infer or claim any implication for RH.

## Open questions

- Translate checkpoints, reviews, and provenance too, or keep them in
  Italian with a historical note? Recommendation: keep them.
- Translate the concrete audit prompt
  `docs/AUDIT_PROMPT_2026-12-04.md`, or keep it as historical evidence?
- Is a documentation-only release needed, or are commits sufficient?
- Is the GitHub + Zenodo route sufficient, or is arXiv/journal
  submission wanted later for credit and peer review?
