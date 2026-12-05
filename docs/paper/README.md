# docs/paper — preparation of the paper on \(f_4>0\)

This directory holds the paper preparation, not the certified proof.
Rules:

- **Status:** manuscript complete (40 pages, English), v1 and delta
  audits closed, computational release `v0.1.1`, paper release
  `paper-v1.0` (annotated tag on commit `1af5ebf`). The v1 audit of
  target `audit-target-2026-12-04` (commit `3cc32ad`) closed with
  “Proof survives with conditions”. F1/F2/F3 were fixed in `a447ac4`;
  the certificates were regenerated with unchanged numerical payloads
  (`9993035`); the v2 target is `audit-target-2026-12-04-v2` (peeled
  `aaaf04c`), and the delta audit closed with the same verdict (report
  in `docs/audit/2026-12-04_delta_audit_report.md`). The residual
  conditions remain; the definitive values are those of the v2 target.
  The manuscript is released as `paper-v1.0`: bibliography verified,
  metadata and “Draft” removal completed; the GitHub release is public
  and the Zenodo DOI is
  [10.5281/zenodo.24867333](https://doi.org/10.5281/zenodo.24867333).
- **No changes to the target:** files here are post-target and do not
  change certificates, checkers, or manifest.
- **No RH claim:** the paper presents \(f_4>0\) as a standalone result;
  any relation to RH must be stated as motivation or programme, not as a
  consequence.

## Files

| File | Content |
|---|---|
| `README.md` | this file: rules and status |
| `OUTLINE.md` | historical paper plan, body/appendix split, lemma schema, resolved decisions |
| `NOTATION.md` | shared notation, with a map to code names |
| `BIBLIOGRAPHY.md` | verified bibliography, with status and DOIs |
| `manuscript/` | LaTeX sources (sections, appendices, `refs.bib`, `Makefile`) |

The paper is built with `make` (or `make arxiv`) from
`docs/paper/manuscript/`. The compiled PDF is mirrored at
[`f4_positivity.pdf`](f4_positivity.pdf); it is regenerated at releases
and attached to the GitHub/Zenodo release.

## Editorial principles

1. **Two levels:** readable mathematical body + certified appendix
   (JSON, checker, log, hash, commands).
2. **One logical architecture:** local lemma → explicit bound →
   certificate → checker → cover assembler. Four techniques, not four
   unrelated proofs.
3. **Common lemmas first:** theta, Cauchy, propagation of \(L\), the
   logarithmic recurrence, the product rule.
4. **Essential numerical lemmas stay in the body** (statement and idea
   of the proof); the exhaustive apparatus goes to the appendices.
5. **Current target is `audit-target-2026-12-04-v2`** (`aaaf04c`); the
   v1 target `3cc32ad` is historical. The delta audit closed with the
   verdict “Proof survives with conditions”; the residual conditions
   remain.
6. **Provenance and AI use:** the paper states the human author's role
   and responsibility, the AI assistance, the audit target, and its
   conditions; AI systems are not authors. The section is
   `manuscript/sections/11_provenance.tex`.
