# Manuscript — \(f_4>0\)

**Status:** draft skeleton. This directory is **post-target**: it is not
part of the audited commit `3cc32ad`
(`audit-target-2026-12-04`). Numerical values and final claims are
frozen only after the independent audit.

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
main.tex
sections/      10 body sections + 11_provenance.tex
appendices/    8 appendices
refs.bib       natbib/bibtex bibliography
```

- `main.tex`: preamble, theorem environments, certificate box,
  `\input` of sections and appendices, bibliography.
- `sections/`: placeholders with the section titles and TODO comments
  from `docs/paper/OUTLINE.md`.
- `appendices/`: placeholders for theta, dominance, vector, compact,
  M4, certificates, trusted core, reproduction.
- `refs.bib`: starter bibliography; entries marked `[S]`/`[C]` still
  need source verification (see `docs/paper/BIBLIOGRAPHY.md`).

## Writing order

1. Introduction and architecture.
2. Common analytic tools.
3. Regions from \([1,\infty)\) to \([0,0.01]\).
4. Assembly and outlook.
5. Abstract and conclusion after the audit.

## Notes

- Do not put audit-dependent numbers or hashes in the manuscript before
  the audit is closed; use `\texttt{TODO}` or a reference to the
  certificate.
- The certificate box is `\begin{certificate}[title] ... \end{certificate}`.
- JSON/code listings use the `lstlisting` environment with the `json`
  style.
- The paper must state explicitly that no implication for the Riemann
  Hypothesis is claimed.
