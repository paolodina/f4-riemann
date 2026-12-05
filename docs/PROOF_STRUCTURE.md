# PROOF_STRUCTURE — planned and realized structure of the proof

## 1. Objective

This document records the planned editorial and mathematical structure
of the proof of global positivity of the fourth Laguerre iterate of the
Riemann theta kernel:

\[
f_4(t)>0 \qquad \forall t\ge0.
\]

**Status (2026-12-05).** The paper is complete (40 pages, English) in
`docs/paper/manuscript/` and released as `paper-v1.0`; the four-region
chain and the audits are closed at computational release `v0.1.1`.
This document is the historical plan; the realized structure is in the
paper. It is not a proof by itself.

## 2. Planned structure of the article

### 2.1 Introduction and main result

- Presentation of the Riemann theta kernel.
- Definition of the Laguerre operator.
- Definition of the iterates \(f_0,\ldots,f_4\).
- Precise statement of the result.
- Summary of the analytic and computational strategy.
- Relation to known sign-regularity results.

**Realized** in `sections/01_introduction.tex` and
`sections/02_definitions.tex`.

### 2.2 Analytic preliminaries

- Definition of \(\Phi\) and \(s\).
- Regularity and symmetry.
- Recurrence for the polynomials \(Q_k\).
- Relation between derivatives of \(\Phi\) and the theta series.
- Definition and properties of the Laguerre operator.

**Realized** in `sections/02_definitions.tex`,
`sections/04_common_tools.tex`, and `appendices/A_theta.tex`.

### 2.3 Series representation

- Taylor expansion of \(s(t)\).
- Coefficients from the derivatives of \(\Phi\).
- Formula for the coefficients of the Laguerre operator.
- Leibniz formula for the derivatives of the iterates.
- Justification of the series operations.

**Realized** in `sections/04_common_tools.tex` and
`appendices/A_theta.tex`.

### 2.4 Analytic majorants

This section must rigorously prove all estimates used by the program:

1. bound of the theta-series tail;
2. bound of \(\Phi\) on complex disks;
3. Cauchy estimates for the coefficients;
4. derivative majorants;
5. propagation of majorants through the Laguerre iterates;
6. rigorous control of the Taylor remainder.

Every estimate must state its hypotheses, domain of validity, and
constants. **Realized** in `sections/04_common_tools.tex`,
`appendices/A_theta.tex`, `appendices/B_dominance.tex`,
`appendices/C_vector.tex`, `appendices/D_compact.tex`, and
`appendices/E_m4.tex`.

### 2.5 Numerical certification of intervals

Description of the interval-arithmetic method based on Arb through
`python-flint`. The proof documents:

- precision;
- directed rounding;
- certified intervals;
- adaptive subdivision;
- certified lower bound for \(f_4\);
- verification that the union of the intervals covers the stated
  domain.

The numerical results must be reproducible. **Realized** in
`sections/05_near_zero.tex`–`sections/08_dominance.tex`, the
appendices, and `appendices/H_reproduction.tex`.

### 2.6 Global matching

The proof divides the domain into regions and gives a positivity proof
for each. The realized cover is:

| Region | Method | Status |
|---|---|---|
| Near \(t=0\), \([0,0.01]\) | Taylor–Cauchy + adaptive leaves | certified, audited |
| Compact, \([0.01,0.2]\) | interval Taylor–Cauchy cells | certified, audited |
| Intermediate, \([0.2,1]\) | shifted vector propagation | certified, audited |
| Asymptotic, \([1,\infty)\) | dominance + uniform tail | certified, audited |

The endpoints and methods are fixed by the certificates; the
interfaces \(0.01\), \(0.2\), and \(1\) are exact. **Realized** in
`sections/09_assembly.tex`.

### 2.7 Proof of the main theorem

Combination of the previous results:

- complete cover of \(t\ge0\);
- certified positivity in every region;
- validity of all estimates used;
- conclusion \(f_4(t)>0\) for every \(t\ge0\).

**Realized** in `sections/09_assembly.tex` (Theorem 1.1 and its proof).

## 3. Planned appendices

**Appendix A — Analytic details.** Complete proofs of the theta-tail
estimates, complex majorants, and Cauchy inequalities. Realized as
`appendices/A_theta.tex`, `appendices/E_m4.tex`, and parts of the
regional appendices.

**Appendix B — Computational details.** Implemented recurrences,
parameters, precisions, subdivision algorithms, and stopping criteria.
Realized as `appendices/B_dominance.tex`, `appendices/C_vector.tex`,
and `appendices/D_compact.tex`.

**Appendix C — Certificate tables.** Verified intervals, lower bounds,
local parameters, and numerical results. Realized in
`appendices/F_certificates.tex` and in the certificate files.

**Appendix D — Reproducibility.** Instructions to install dependencies,
run the scripts, and regenerate the certificates. Realized as
`appendices/H_reproduction.tex`.

## 4. Computational repository

The code is kept separate from the article text. The current structure
is:

```text
project/
├── README.md
├── pyproject.toml
├── docs/
│   ├── STATUS.md
│   ├── MATHEMATICS.md
│   ├── COMPUTATIONAL_METHOD.md
│   ├── OPEN_ISSUES.md
│   └── paper/
├── scripts/
│   ├── certify_f4_near_zero_cover.py
│   ├── certify_f4_compact.py
│   ├── certify_vector_cover.py
│   ├── certify_dominance_constants.py
│   ├── certify_dominance_t.py
│   └── checks/
├── results/
│   ├── certificates/
│   └── logs/
└── docs/paper/manuscript/
    ├── main.tex
    ├── sections/
    └── appendices/
```

The structure is indicative and follows the files actually present.

## 5. Planned editorial size

Indicative, non-binding estimate:

| Component | Planned length |
|---|---:|
| Main text | 15–25 pages |
| Mathematical appendices | 10–20 pages |
| Computational appendices | 5–10 pages |
| Code and certificates | separate repository |

The realized paper is 40 pages including all appendices. The goal is a
readable main text focused on the mathematical ideas, with technical
details in the appendices.

## 6. Principles of rigor

The final version must satisfy:

1. No numerical estimate is presented as rigorous without a
   mathematical justification.
2. Every majorant is proved, not merely checked experimentally.
3. Arbitrary precision alone is not a guarantee of correctness.
4. Interval coverage is proved without gaps.
5. All computational results are reproducible.
6. Hypotheses and logical dependencies of every lemma are explicit.
7. Any statement about RH is separated from the positivity theorem
   unless a mathematical implication is proved.

## 7. Possible Lean 4 formalization

Lean 4 may be considered as a complementary activity. Possible goals:

- formalize definitions and recurrences;
- verify algebraic identities;
- formalize selected analytic lemmas;
- verify rational or interval certificates imported in a suitable form.

It is not necessary to translate the entire Python program into Lean to
obtain a rigorous proof, provided the certification path is
mathematically justified and verifiable. Lean is deferred.

## 8. Completion criteria

The proof is ready for final writing when:

- [x] The analytic identities are verified.
- [x] The theta-tail estimates are proved.
- [x] The complex majorant is justified.
- [x] The majorant propagation is verified.
- [x] The Taylor–Cauchy remainder is rigorously controlled.
- [x] All intervals are covered without gaps.
- [x] The asymptotic region is treated.
- [x] The certificates are reproducible.
- [x] The final theorem follows formally from the previous lemmas.
- [x] The v1 and delta audits are closed with the stated conditions.

---

**Note on the research status:** this document defines the desired form
of the proof. The paper realizes it; the v0.1.1 artifacts were audited,
and the residual conditions are stated in `STATUS.md`, `docs/audit/`,
and the paper. The result is computer-assisted and is not a formal
verification.
