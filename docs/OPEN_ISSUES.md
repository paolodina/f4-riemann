# OPEN ISSUES — historical roadmap and current status

> **Update 2026-12-05.** This document is the historical roadmap of the
> project. The chain on \([0,\infty)\) is now covered by the four-region
> proof, and the v1 and delta audits are closed at release `v0.1.1`.
> Items marked “historical” describe the state before the audit; the
> current consolidated state is in [`STATUS.md`](STATUS.md), and the
> paper is in `paper/manuscript/`.

## 1. General objective

The research aims to prove

\[
\boxed{f_4(t)>0\qquad\forall t\ge0}
\]

where

\[
s(t)=\Phi(\sqrt t)
\]

and

\[
f_0=s,\qquad f_{k+1}=(f_k')^2-f_kf_k''.
\]

The property is now proved computer-assisted: the near-zero,
compact, vector, and dominance regions cover \([0,\infty)\). This
document records the issues that were open during the project and how
they were closed.

---

# PART I — AUDIT OF THE COMPUTATIONAL CERTIFICATION

## 2. Verification of the source code

**Priority: maximum (historical).**

The source verification covered the following scripts:

```text
certify_f4_full_interval.py
certify_f4_near_zero.py
certify_m0_complex_bound.py
scripts/archive/scan_f4_positive.py
```

The verification concerned:

- correctness of the mathematical formulas;
- correctness of Arb operations;
- interval handling;
- numerical precision;
- series truncation;
- tail control;
- propagation of majorants;
- logic of the adaptive subdivision.

The v1 independent audit reimplemented the critical components; the
delta audit checked the post-audit fixes. Residual conditions are in
`STATUS.md`, `docs/audit/`, and the paper.

## 3. Audit of the theta-polynomial recurrence

The recurrence is

\[
Q_0(y)=2y-3,
\]

\[
Q_{k+1}(y)=4yQ_k'(y)+(5-4y)Q_k(y).
\]

The implementation is

```python
new[j] += (4*j+5)*v
new[j+1] -= 4*v
```

The formula is consistent with the analytic derivation. The checks
covered coefficient-array sizing, loss of high-degree terms, Arb
precision, and generation up to the maximum required order.

Minimum test:

\[
Q_1(y)=-8y^2+30y-15.
\]

The closed form and the recurrence were verified symbolically by
`verify_operator_coefficients.py`.

## 4. Audit of the theta-series tail

**Priority: maximum (historical).**

The series used for the derivatives is

\[
\Phi^{(k)}(0)=
\sum_{n=1}^{\infty}
\pi n^2e^{-\pi n^2}Q_k(\pi n^2).
\]

The code truncates at

```python
N_THETA = 50
```

and controls the tail through

\[
C_k=\sum_j|q_{k,j}|
\]

and

\[
|Q_k(y)|\le C_ky^{k+1},
\qquad y\ge1.
\]

The term majorant is

\[
B_n=C_k\pi^{k+2}n^{2k+4}e^{-\pi n^2}.
\]

The consecutive ratio is

\[
r_n=
\left(\frac{n+1}{n}\right)^{2k+4}
e^{-\pi(2n+1)}.
\]

The tail control uses

\[
R_k\le\frac{B_{N_{\mathrm{THETA}}+1}}{1-r_{N_{\mathrm{THETA}}+1}}.
\]

The required checks were: the polynomial majorant, the ratio below one,
its monotonicity, the correct addition of the tail to the Arb interval,
and validity for all orders. They are implemented in
`certify_f4_local.py`/`certify_tail_e0.py` and were audited.

The change from `N_THETA = 20` to `N_THETA = 50` fixed the observed
diagnostics; it does not replace the mathematical verification, which is
now part of the audited formulas.

## 5. Audit of the complex majorant

**Priority: maximum (historical).**

The formula is

\[
A(\rho)=e^{-4\rho}\cos(4\rho).
\]

The majorant is

\[
M_\Phi(\rho)=
\sum_{n=1}^{\infty}
\pi n^2
\left(2\pi n^2e^{4\rho}+3\right)
e^{5\rho-\pi n^2A(\rho)}.
\]

The configuration uses

\[
\rho=0.30,
\]

with reported value

\[
M_\Phi(0.30)\approx2929.156422.
\]

The audit checked the exponential-modulus inequality, the polynomial
factor, positivity of \(A(\rho)\), the sum tail, the interval
arithmetic, and the absence of uncertified rounding. In particular, the
majorant must be an upper bound, not an approximation.

## 6. Audit of the majorant propagation

The formula is

\[
(L[g])^{(n)}
=
\sum_{i=0}^{n}
\binom ni
\left[
g^{(i+1)}g^{(n-i+1)}
-
g^{(i)}g^{(n-i+2)}
\right].
\]

The majorant is obtained by replacing each derivative with its upper
bound and applying the triangle inequality.

Checks covered derivative indices, array indices, binomial
coefficients, list lengths, the reduction in the number of available
derivatives, and propagation to the fourth iterate. The sequence is

```text
9 → 7 → 5 → 3 → 1
```

The reported value

\[
M_4\approx1.51717\cdot10^{112}
\]

was independently reimplemented in the v1 audit.

## 7. Audit of the Taylor–Cauchy remainder

**Priority: maximum (historical).**

The certification uses shifted Taylor expansions:

\[
f_4(c+h)=
\sum_{k=0}^{K}b_kh^k+R_K(h).
\]

The checks covered the coefficients, the convergence radius, the
derivative majorant, the remainder formula, its domain of validity, and
the inclusion of rounding errors. In particular, \(M_4\) must be valid
on the complex disk used for every local expansion; a majorant valid
only on the initial disk cannot be reused for shifted disks without
proving containment.

The v1 audit reimplemented the remainder and the leaves; the delta audit
confirmed the payloads.

---

# PART II — VERIFICATION OF THE INTERVAL COVER

## 8. Certification on [0, 0.01]

**Priority: maximum (historical).**

The run of `certify_f4_full_interval.py` produced

```text
Processed intervals: 15
Certified intervals: 8
Uncertified intervals: 0

POSITIVITY CERTIFIED ON [0, 0.01].
```

Minimum lower bound:

\[
9.890567342621373\cdot10^{27}.
\]

The actual cover was checked, not just the number of certified
intervals: the leaves start at zero, end at \(0.01\), are contained in
the analysis domain, have no gaps, have strictly positive lower bounds,
and no uncertified interval is silently discarded. The current
certificate is `f4_near_zero_cover.json`, verified by
`check_f4_near_zero_cover.py`.

## 9. Certification on [0, 0.0005]

`certify_f4_near_zero.py` reported a certification on

\[
[0,0.0005],
\]

with lower bound

\[
3.9019\cdot10^{30}.
\]

This is a historical run; the current near-zero certificate covers
\([0,0.01]\) with eight adaptive leaves.

## 10. Certification on [0.0005, 0.01]

The Taylor–Cauchy scan reported 9500 certified intervals. The files are

```text
f4_scan_verified_0005_001.csv
f4_taylor_cauchy_0005_001.csv
```

The checks covered positive lower bounds, contiguity, matching
endpoints, absence of duplicate or missing rows, and the identity of the
majorant actually certified. The scan remains conditional on its
historical `M4_BOUND` and is not part of the final chain.

## 11. Certification on [0.01, 0.2]

**Update 2026-12-03.** The original claim is unsupported: code,
parameters, and CSV are not recoverable. It was redone from scratch with
a method valid beyond \(t\approx0.154\).

**Update 2026-12-04.** The new certificate is
`f4_compact_001_02.json`: 190 Taylor–Cauchy cells, minimum lower bound
`5.0427829e-46`, verified by `check_f4_compact.py --full` and audited at
`v0.1.1`. The historical CSV is not rehabilitated.

## 12. Matching the intervals

Once the separate results were verified, the union

\[
[0,0.01]\cup[0.01,0.2]=[0,0.2]
\]

was checked, and the chain now extends to \([0,1]\) and \([1,\infty)\).
The interfaces are exact endpoints of the certificates.

---

# PART III — DOMAIN EXTENSION

## 13. Extension beyond 0.2

The extension was completed by the vector certificate on `[0.2,1]`
(800 cells) and the dominance certificate on `[1,\infty)` (109 intervals
and the tail). Parameters and provenance are recorded in the
certificates and in the manifest.

## 14. Asymptotic study for t → +∞

**Resolved 2026-12-04.** The tail is covered by dominance of the \(n=1\)
theta term: the product rule, the constants \(C_r,PR_r,B_{\max},K\), and
the uniform tail bound give `dominance_cover.json` (maximum product
`2.5239348418e-67`, tail `4.7273098688e-766`). The analytic proof is in
the dominance section of the paper and in `STATUS.md` §4.18.

---

# PART IV — THEORETICAL CONTEXT

## 15. Relation to sign regularity

The reference is S. Sra, *Sharp order-four sign regularity of a Jacobi
theta kernel*, v1, 10 October 2026, Hexagon:2610.00721v1,
<https://suvrit.github.io/papers/csordas/>.

- Theorem 1.1: `W1>0`, `W2<0`, `W3<0`, `W4>0`; the kernel
  `Φ(√(x+y))` is strictly reverse-regular up to order four, but not
  RR5 (`W5[s](10⁻²)<0`);
- Corollary 4.1: `f1,f2,f3>0`; `f4` is not treated;
- method: exact polynomial estimates for `t≥1` and interval arithmetic
  on `[0,1]`.

Do not attribute positivity of \(f_4\) to Sra's result: it supports the
first three iterates, not the fourth. The fourth iterate is the
contribution of this project.

## 16. Relation to RH

No theorem establishing

\[
f_4(t)>0\quad\forall t\ge0
\Longrightarrow RH
\]

has been found. The project must not be presented as a proof of the
Riemann Hypothesis. Any theoretical connection would require an
independent result.

---

# PART V — LEAN 4

## 17. Possible formalization

Lean 4 was considered as a possible formalization tool. Current
decision: **do not introduce Lean in the immediate phase.** The Arb
certification and the paper come first. A later formalization could
cover the kernel definition, series convergence, termwise
differentiation, the polynomial recurrence, the iterate identities, the
analytic majorants, and the numerical certificate. Full formalization
of interval arithmetic would be a separate project.

---

# ROADMAP — ORDER OF WORK (historical)

## Phase 1 — Recovery

- [x] Recover all original scripts.
- [x] Recover all CSV files.
- [x] Recover complete run outputs.
- [x] Keep immutable copies of the original files.
- [x] Record Python and python-flint versions.

## Phase 2 — Mathematical audit

- [x] Verify the \(Q_k\) recurrence.
- [x] Verify the theta tail majorant.
- [x] Verify the complex majorant of \(\Phi\).
- [x] Verify the propagation of majorants.
- [x] Verify the Taylor–Cauchy remainder.
- [x] Verify the correctness of Arb intervals.

## Phase 3 — Certification audit

- [x] Verify the cover of `[0, 0.0005]`.
- [x] Verify the cover of `[0.0005, 0.01]`.
- [x] Verify the cover of `[0, 0.01]`.
- [x] Verify the cover of `[0.01, 0.2]`.
- [x] Verify the matching without gaps.
- [x] Reproduce the results independently (v1 and delta audits).

## Phase 4 — Extension

- [x] Extend the certified interval progressively.
- [x] Monitor the lower bounds.
- [x] Optimize Taylor radii and subdivision.
- [x] Identify a region suitable for asymptotic analysis.

## Phase 5 — Global proof

- [x] Derive a rigorous asymptotic estimate.
- [x] Prove positivity for \(t\ge T\).
- [x] Match the asymptotic and compact proofs.
- [x] Formulate the global result.

## Phase 6 — Formalization and publication

- [ ] Evaluate Lean 4 (deferred).
- [x] Prepare a reproducible package.
- [x] Document all dependencies.
- [x] Prepare the mathematical paper.
- [x] Clearly distinguish theoretical and computational results.

---

# CRITERIA FOR COMPLETING THE RESEARCH

The global proof is complete when all the following conditions hold:

1. The definition of \(f_4\) is formally established.
2. The analytic identities used are proved.
3. The certification on every compact interval is verifiable.
4. The interval cover is complete.
5. The majorants and remainders are rigorous.
6. Positivity in the asymptotic region is proved.
7. The two regions are matched without gaps.

The desired final result is

\[
\boxed{
\forall t\ge0,\quad f_4(t)>0.
}
\]

All seven conditions are now met in the computer-assisted sense, with
the residual conditions stated in `STATUS.md`, `docs/audit/`, and the
paper. The result is not a formal verification and does not imply RH.
