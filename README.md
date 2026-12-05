# Riemann theta kernel — positivity of the fourth Laguerre iterate

Research repository for the computer-assisted proof of

$$
f_4(t) > 0 \qquad \forall t\ge0,
$$

where

$$
s(t)=\Phi(\sqrt t),\qquad
\Phi(x)=\sum_{n\ge1}\pi n^2\left(2\pi n^2e^{4x}-3\right)e^{5x-\pi n^2e^{4x}},
$$

and

$$
f_0=s,\qquad f_{k+1}=L[f_k],\qquad L[g]=(g')^2-gg''.
$$

- **Paper (PDF):** [`f4_positivity.pdf`](docs/paper/f4_positivity.pdf) —
  40 pages, English.
- **Sources:** [`docs/paper/manuscript/`](docs/paper/manuscript/).
- **Release notes:** [`paper-v1.0`](docs/RELEASE_NOTES_paper-v1.0.md).
- **DOI:** [10.5281/zenodo.24867333](https://doi.org/10.5281/zenodo.24867333)
  (concept DOI: [10.5281/zenodo.24867332](https://doi.org/10.5281/zenodo.24867332)).

> **Status (2026-12-05).** Computer-assisted result in Arb/acb:
> $f_4(s)(t)>0$ for every $t\ge0$, proved in four regions —
> $[0,0.01]$ by a Taylor expansion at $0$ with an adaptive
> Taylor--Cauchy remainder, $[0.01,0.2]$ by compact Taylor--Cauchy
> cells, $[0.2,1]$ by shifted numerators and vector propagation, and
> $[1,\infty)$ by dominance of the $n=1$ theta term. The v1 and
> delta audits are closed with the verdict “proof survives with
> conditions”; the audited target is
> `audit-target-2026-12-04-v2` (peeled commit `aaaf04c`) and the
> computational release is `v0.1.1` (see
> `docs/RELEASE_NOTES_v0.1.1.md`). The paper is complete (40 pages,
> English): see the [PDF](docs/paper/f4_positivity.pdf) or the
> [sources](docs/paper/manuscript/); the paper release is
> `paper-v1.0`, archived on Zenodo under DOI
> [10.5281/zenodo.24867333](https://doi.org/10.5281/zenodo.24867333).
> **No implication for the Riemann Hypothesis is known or claimed.**
>
> **Note (2026-12-04).** A proof of RH was announced and formalized in
> Lean (Alpöge/Claude, 20 November 2026); the community is still
> discussing its scope and readability. This project is independent: no
> bridge from $f_4>0$ to RH is known. External sources, not verified
> in this repository:
> [Wikipedia](https://en.wikipedia.org/wiki/Alp%C3%B6ge%27s_proof_of_the_Riemann_hypothesis),
> [Lean community blog](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/).

> **Language note.** Source comments and historical development records
> are in Italian; the paper, certificates, and audit reports are in
> English. Public documentation is in English; checkpoints, reviews,
> and provenance records remain in Italian as historical material.

**Author:** Paolo E Basta.

**License:** code is Apache-2.0; paper and documentation are CC BY 4.0;
certificates and data are CC BY 4.0. See `LICENSE`, `LICENSE-docs`,
`LICENSE-data`, and `CITATION.cff`.

## Status at a glance

| Region | Method | Certified result | Status |
|---|---|---|---|
| $[0,0.01]$ | Taylor at $0$, Cauchy remainder, adaptive bisection | 8 leaves; minimum lower bound $\approx9.890567\cdot10^{27}$ | certificate `f4_near_zero_cover.json` |
| $[0.01,0.2]$ | 190 cells, Taylor--Cauchy, rectangle majorant, interval AD | minimum guaranteed lower bound $\approx5.042783\cdot10^{-46}$ | certificate `f4_compact_001_02.json` |
| $[0.2,1]$ | shifted numerators, Taylor model, polar bound, vector propagation | maximum $E_4\le1.989201\cdot10^{-13}$ | certificate `f4_vector_02_1.json` |
| $[1,\infty)$ | dominance of the $n=1$ term, product rule, uniform tail | maximum product $\approx2.523935\cdot10^{-67}$; tail $\approx4.727310\cdot10^{-766}$ | certificates `dominance_constants.json`, `dominance_cover.json` |
| $[0,\infty)$ | union of the four regions | $f_4(s)(t)>0$ | computer-assisted; audited at `v0.1.1` |

The six current artifacts and their hashes are recorded in
`results/certificates/MANIFEST.json` v1.1 (canonical hash
`852649a3…`). The shifted numerators are certified in
`f_shift_all_030.json`.

## Theoretical context

S. Sra, *Sharp order-four sign regularity of a Jacobi theta kernel*
(v1, 10 October 2026, Hexagon:2610.00721v1,
<https://suvrit.github.io/papers/csordas/>) proves $f_1,f_2,f_3>0$
through the sign regularity of the kernel $\Phi(\sqrt{x+y})$; order
four is sharp ($W_5[s](10^{-2})<0$). **Sra does not prove
$f_4>0$**: the fourth iterate is the open case addressed here.

A direct (uncertified) evaluation on 2026-12-03 gave $f_4>0$ at all
sampled points between $0.0005$ and $10$, with super-exponential
decay; see `docs/STATUS.md` §4.13. The shift of the $n=1$ polynomial
$P_4$ is certified positive for $x\ge X_0=3/10$ in
`f_shift_all_030.json`; the tail $s-s_1$ is controlled on $[0.2,1]$
by the vector propagation and on $[1,\infty)$ by dominance. Details
are in the certificates, in the paper, and in the checkpoints.

## Repository structure

```text
docs/       mathematical, project, and paper documentation
scripts/    certification scripts (current chain and historical)
results/    certificates, logs, and scan outputs
```

- `docs/`: `STATUS.md`, `MATHEMATICS.md`, `COMPUTATIONAL_METHOD.md`,
  `PROOF_STRUCTURE.md`, `OPEN_ISSUES.md`, `M4_DERIVATION.md`,
  `TRUSTED_CORE.md`, `AUDIT_TARGET.md`, `AUDIT_CHALLENGE_F4.md`,
  `ASYMPTOTIC.md`, `HANDOFF.md`, `paper/`, `checkpoints/`, `audit/`.
- `scripts/`: the current chain is
  `export_shift_all.py`, `verify_shift_all.py`,
  `certify_f4_near_zero_cover.py`, `certify_f4_compact.py`,
  `certify_vector_cover.py`, `certify_dominance_constants.py`,
  `certify_dominance_t.py`, `build_manifest.py`, with checkers
  `check_f4_near_zero_cover.py`, `check_f4_compact.py`,
  `check_f4_vector.py`, `check_dominance.py`,
  `verify_operator_coefficients.py`.
  `certify_local.py`, `certify_m0_s6.py`, and `check_tail_cover.py` are
  historical; the current vector certificate is
  `certify_vector_cover.py`.
- `scripts/archive/`: historical prototypes with a provenance README;
  they are not part of the current chain.
- `results/`: the six current certificates, historical JSONs, logs, and
  scan outputs.

## Running

The project is virtual: `uv sync` installs the dependencies
(`python-flint`; `sympy` is in the `dev` group) rather than a local
package. The `.venv` is already prepared (Python 3.14,
`python-flint` 0.9.0, `sympy` 1.14.0).

Generation, in order:

```bash
uv sync  # optional: align .venv with uv.lock
.venv/bin/python scripts/export_shift_all.py --x0 3/10
.venv/bin/python scripts/verify_shift_all.py
.venv/bin/python scripts/certify_f4_near_zero_cover.py
.venv/bin/python scripts/certify_f4_compact.py
.venv/bin/python scripts/certify_vector_cover.py
.venv/bin/python scripts/certify_dominance_constants.py
.venv/bin/python scripts/certify_dominance_t.py
.venv/bin/python scripts/build_manifest.py
```

Checks:

```bash
.venv/bin/python scripts/check_f4_near_zero_cover.py --tamper
.venv/bin/python scripts/check_f4_compact.py --full
.venv/bin/python scripts/check_f4_vector.py --full
.venv/bin/python scripts/check_dominance.py --tamper
.venv/bin/python scripts/verify_operator_coefficients.py
```

Warnings:

- `scripts/archive/scan_f4_positive.py` opens
  `f4_scan_verified_0005_001.csv` in **write** mode in the current
  directory: do not run it from `results/` without a backup.
- `certify_f4_full_interval.py` does not save the certified leaves; the
  instrumented copy `certify_f4_near_zero_cover.py` exports them to
  `results/certificates/f4_near_zero_cover.json`.

The generators refuse to run on uncommitted or modified code, and each
certificate records the code commit and code hash. The audited values
are those of `v0.1.1`; regenerating at a different commit keeps the
numerical payloads (with a compatible environment) but changes the
provenance fields and the canonical hashes.

## Documents

| File | Content |
|---|---|
| `docs/STATUS.md` | consolidated status, inventory, verification record |
| `docs/MATHEMATICS.md` | definitions, the $Q_k$ recurrence, the operator $L$, formulas |
| `docs/COMPUTATIONAL_METHOD.md` | certification method, parameters, majorants |
| `docs/M4_DERIVATION.md` | derivation of the near-zero majorant $\mathcal M_4$ and code map |
| `docs/TRUSTED_CORE.md` | trusted computing base and checker taxonomy |
| `docs/AUDIT_TARGET.md` | frozen target, artifact table, commands, known limits |
| `docs/AUDIT_CHALLENGE_F4.md` | independent-audit challenge: areas, report format, verdicts |
| `docs/audit/` | v1 and delta audit reports, with the archived scripts |
| `docs/paper/` | paper sources, historical outline, notation, bibliography |
| `docs/paper/f4_positivity.pdf` | compiled paper (40 pages, English) |
| `docs/ASYMPTOTIC.md` | historical asymptotic derivation for $t\ge0.2$ |
| `docs/checkpoints/` | numbered updates for the external LLM, with an index |
| `docs/HANDOFF.md` | historical handoff from the ChatGPT session |
| `docs/OPEN_ISSUES.md` | roadmap and completion criteria |
| `docs/PROOF_STRUCTURE.md` | editorial structure of the proof |

## Epistemic rules

1. Always distinguish numerical evidence, interval certificates, and
   analytic proof.
2. A certificate is “conditional” while it depends on an unverified
   majorant; the v0.1.1 chain is audited with the residual conditions
   stated in the paper and in `docs/audit/`.
3. The certificate chain covers $[0,+\infty)$, but it remains a
   computer-assisted result: Arb/acb, the generator formulas, and the
   classical theta facts are assumptions, not formal proofs.
4. No claim about RH without an explicit, verified theorem.

## Audit and release

- v1 target: `audit-target-2026-12-04` (commit `3cc32ad`).
- v2 target: `audit-target-2026-12-04-v2` (peeled commit `aaaf04c`).
- Release: `v0.1.1` (v2 certificates, audit reports, documentation).
- Audit reports: `docs/audit/2026-12-04_independent_audit_report.md`
  and `docs/audit/2026-12-04_delta_audit_report.md`.
