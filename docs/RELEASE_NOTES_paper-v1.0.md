# Paper release v1.0 — positivity of the fourth Laguerre iterate

**Tag:** annotated `paper-v1.0`
**Date:** 2026-12-05
**Author:** Paolo E Basta (pseudonym)
**DOI (version):** [10.5281/zenodo.24867333](https://doi.org/10.5281/zenodo.24867333)
**Concept DOI:** [10.5281/zenodo.24867332](https://doi.org/10.5281/zenodo.24867332)
**Zenodo record:** <https://zenodo.org/records/24867333>

## What is released

The paper

> *Positivity of the fourth Laguerre iterate of the Riemann theta
> kernel*

is a 40-page manuscript proving, computer-assisted, that
\(f_4(t)>0\) for every \(t\ge0\). The release contains:

- `docs/paper/f4_positivity.pdf` — the compiled paper;
- `docs/paper/manuscript/` — LaTeX sources, bibliography, and
  `Makefile`;
- the compiled PDF is the file to cite; the source builds with `make`
  from `docs/paper/manuscript/`.

## Result and status

The proof is the four-region chain:

| Region | Method | Certificate |
|---|---|---|
| `[0,0.01]` | Taylor at 0 + Cauchy + adaptive leaves | `f4_near_zero_cover.json` |
| `[0.01,0.2]` | interval Taylor–Cauchy cells | `f4_compact_001_02.json` |
| `[0.2,1]` | shifted vector propagation | `f4_vector_02_1.json` |
| `[1,∞)` | dominance + uniform tail | `dominance_constants.json`, `dominance_cover.json` |

The computational artifacts are those of release `v0.1.1`
(v2 certificates; manifest canonical hash `852649a3…`). The v1 and
delta independent audits are closed with the verdict “proof survives
with conditions”; the residual conditions are stated in the paper and
in `docs/STATUS.md`. The result is computer-assisted, not a formal
verification, and no implication for the Riemann Hypothesis is claimed.

## Licenses

- code: Apache-2.0 (`LICENSE`);
- paper and documentation: CC BY 4.0 (`LICENSE-docs`);
- certificates and data: CC BY 4.0 (`LICENSE-data`);
- attribution notice: `NOTICE`.

## Citation

Use `CITATION.cff`, which records the version DOI
[10.5281/zenodo.24867333](https://doi.org/10.5281/zenodo.24867333). The
concept DOI
[10.5281/zenodo.24867332](https://doi.org/10.5281/zenodo.24867332)
always points to the latest version.

## Audit references

- `docs/audit/2026-12-04_independent_audit_report.md`
- `docs/audit/2026-12-04_delta_audit_report.md`
- `docs/TRUSTED_CORE.md` — trusted computing base and checker taxonomy.
