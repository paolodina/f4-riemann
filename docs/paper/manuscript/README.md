# Manuscript — positivity of the fourth Laguerre iterate

**Status (2026-12-05):** complete and final. The manuscript is 40 pages,
in English, and corresponds to the paper release `paper-v1.0`, archived
on Zenodo under DOI
[10.5281/zenodo.24867333](https://doi.org/10.5281/zenodo.24867333). The
compiled PDF is mirrored at
[`../f4_positivity.pdf`](../f4_positivity.pdf). The computational
artifacts are those of release `v0.1.1` (v2 certificates, audited target
`aaaf04c`); the v1 and delta audits are closed with residual conditions
stated in the paper and in [`../../STATUS.md`](../../STATUS.md).

This directory contains the paper sources, not the certification target:
it is not part of the audited commit. The audited certificates, checkers,
and logs are in `results/certificates/` and `results/logs/`.

## Build

```bash
cd docs/paper/manuscript
make            # latexmk -pdf main.tex
make watch      # continuous preview
make clean      # remove aux files
make distclean  # remove aux files and PDF
make arxiv      # latexpand main.tex > main-arxiv.tex
```

Requirements: `latexmk`, `pdflatex` (or `lualatex`), `bibtex`,
`latexpand`. The preamble uses only packages available on the author's
TeX installation.

## Structure

```text
main.tex        preamble, metadata, inputs, bibliography
sections/       sections 01–11 (including 11_provenance.tex)
appendices/     appendices A–H
refs.bib        natbib/bibtex bibliography (verified 2026-12-05)
Makefile
```

- `main.tex`: preamble, theorem environments, certificate box,
  `\input` of sections and appendices, bibliography.
- `sections/`: the complete body, including the four regional sections,
  assembly, outlook, and provenance.
- `appendices/`: theta, dominance, vector, compact, M4, certificates,
  trusted core, reproduction.
- `refs.bib`: verified bibliography; DOIs where available. See
  [`../BIBLIOGRAPHY.md`](../BIBLIOGRAPHY.md).

## Current state

- No TODO placeholders remain in sections or appendices.
- The draft label has been removed: the date is
  `Preprint --- 5 December 2026`.
- MSC codes and keywords are in the front matter.
- The bibliography includes all cited works; the Pólya reference was
  corrected to *On the zeros of certain trigonometric integrals*
  (J. London Math. Soc. 1 (1926), 98–99).
- The paper states the trusted core, the audit target, the residual
  conditions, and the absence of any RH implication.

## Editing notes

- Numerical statements refer to the v2 certificates; the canonical
  hashes are in the manifest and in the appendices. Do not introduce
  audit-dependent numbers without a certificate reference.
- The certificate box is
  `\begin{certificate}[title] ... \end{certificate}`.
- JSON/code listings use the `lstlisting` environment with the `json`
  style.
- The paper must state explicitly that no implication for the Riemann
  Hypothesis is claimed.
- After rebuilding, refresh the mirrored PDF at
  `docs/paper/f4_positivity.pdf` and attach it to the paper release.
