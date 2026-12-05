# Audit Challenge — Independent Verification of Global Positivity of \(f_4\)

**Project:** Riemann / Jacobi theta kernel  
**Target claim:** \(f_4(t)>0\) for every \(t\geq 0\)  
**Status:** Computer-assisted proof, Arb/acb; independently audited
(v1 and delta audits, verdict “proof survives with conditions”,
release `v0.1.1`). This document remains available as a challenge
brief for further independent audits.

**Reference checkpoint:** 44 — `docs/checkpoints/44_review_04_risolta.md`

**Audit target:** the `main` commit that contains this file and
`results/certificates/MANIFEST.json` v1.1
(`git log -1 -- docs/AUDIT_CHALLENGE_F4.md`), frozen by the annotated
tag `audit-target-2026-12-04-v2` (not a release; see
`docs/AUDIT_DELTA_V2.md` and `docs/AUDIT_TARGET.md`). The old tag
`audit-target-2026-12-04` remains frozen and historical. Certificates
are bound to their code commit and artifact commit as recorded in the
manifest. The tag `v0.1.0` is historical and does not contain these
certificates; the audited release is `v0.1.1` (see
`docs/RELEASE_NOTES_v0.1.1.md`).

**Trusted core:** `docs/TRUSTED_CORE.md` states what the checkers
verify, what they merely re-execute, and what is assumed; the audit
should use it to separate re-execution from independent verification.

**M4 derivation:** `docs/M4_DERIVATION.md` writes out the bound used on
\([0,0.01]\). The v1 audit independently reimplemented its numerical
part; the analytic facts (evenness, singularity) remain assumptions,
and a fresh independent reimplementation is a valid audit item for a
new audit.

**Purpose:** Independent mathematical and computational falsification attempt

---

## 1. Mission

Your task is to critically audit the claimed proof of

\[
\boxed{f_4(t)>0\qquad \forall t\geq0.}
\]

Do not assume that the implementation, mathematical derivations, numerical certificates, or previous reviews are correct.

Your primary objective is to find a counterexample, an unjustified inference, an incorrect bound, an implementation error, or any other gap that prevents the conclusion from following rigorously.

**Do not optimize, simplify, or extend the proof before attempting to break it.**

A conclusion of "looks correct" is insufficient. Every critical step must be independently justified.

## 2. Mathematical definitions

The kernel is

\[
\Phi(x)=
\sum_{n=1}^{\infty}
\pi n^2
\left(2\pi n^2e^{4x}-3\right)
e^{5x-\pi n^2e^{4x}}.
\]

Define

\[
s(t)=\Phi(\sqrt t).
\]

The Laguerre operator is

\[
L[g]=(g')^2-gg''.
\]

Define recursively

\[
f_0=s,\qquad f_{k+1}=L[f_k].
\]

The target function is \(f_4\).

The fourth iterate is a homogeneous polynomial of degree 16 in

\[
s,s',s'',\ldots,s^{(8)}.
\]

The claimed result concerns strict positivity on the entire nonnegative real axis.

## 3. Current proof architecture

The proof is divided into two domains.

### Part A — Compact interval \([0,1]\)

Reference: checkpoint 32.

The interval is covered by several certified regions:

- \([0,0.01]\): adaptive interval/Taylor certification; leaves exported
  in `f4_near_zero_cover.json`, \(M_4\) derivation in
  `docs/M4_DERIVATION.md`.
- \([0.01,0.2]\): 190 cells, Taylor expansion and interval automatic differentiation.
- \([0.2,1]\): shifted-numerator positivity, Taylor model of \(N_k\), polar bound on \(\operatorname{Re}N_k\), vector propagation of the logarithmic recurrence.

For the local theta truncation, the omitted tail is bounded uniformly through derivatives of order 0 through 8:

\[
T_r\geq \sup_I |\rho^{(r)}(t)|.
\]

The perturbation of \(f_4\) is bounded by the interval gradient:

\[
|f_4(s+\rho)-f_4(s)|
\leq
\sum_{r=0}^{8}
\sup_{B_I}
\left|\frac{\partial f_4}{\partial s^{(r)}}\right|T_r.
\]

The gradient is evaluated on the full interval box containing the truncated jet and its theta-tail perturbation.

The reported computation uses Arb/acb and reports successful certification of all cells.

### Part B — Asymptotic interval \([1,\infty)\)

Reference: checkpoints 33–44.

Let \(s_1\) denote the \(n=1\) theta term and write

\[
s=s_1+\rho.
\]

The strategy is to establish

\[
|f_4(s)-f_4(s_1)|<f_4(s_1),
\]

which, together with \(f_4(s_1)>0\), implies \(f_4(s)>0\).

The reported ingredients are:

1. Lower bounds for the absolute values of \(s_1^{(r)}\), for \(0\leq r\leq8\).
2. A relative tail estimate. With the pointwise bound

\[
\frac{|\delta_0^{(k)}(y)|}{k!}
\leq C_k\,e^{-3y}\left(\frac{y}{Y_1}\right)^k,
\qquad
Y_1=\pi e^4,\quad \delta_0=\rho/s_1,
\]

the product rule gives

\[
\varepsilon_r(y)
=
\left|\frac{\rho^{(r)}(y)}{s_1^{(r)}(y)}\right|
\leq e^{-3y}PR_r(y),
\qquad
PR_r(y)=
\sum_{k=0}^{r}\binom rk k!\,C_k
\left(\frac{y}{Y_1}\right)^k
\left|\frac{s_1^{(r-k)}(y)}{s_1^{(r)}(y)}\right|.
\]

On \([Y_1,1000]\) the certificate proves

\[
PR_{\max}=1.7536694\cdot10^{7}
\leq C_{\max}=6.2481228\cdot10^{20},
\]

so the cover uses \(\varepsilon\leq C_{\max}e^{-3y}\). On
\([1000,\infty)\) the uniform bound is
\(|\delta_r(y)|\leq B_{\max}e^{-3y}(\log y)^8\) with
\(B_{\max}=1.1494396\cdot10^{23}\).

3. A homogeneous-polynomial perturbation bound:

\[
|f_4(s)-f_4(s_1)|
\leq
\left((1+\varepsilon)^{16}-1\right)A,
\]

where \(A\) is the sum of absolute monomials of \(f_4\), evaluated on the jet of \(s_1\).

4. A compact interval computation over 109 subintervals in

\[
y\in[\pi e^4,1000].
\]

The reported maximum of the more conservative bound is

\[
16\varepsilon(1+\varepsilon)^{15}
\frac{A}{f_4(s_1)}
\leq 2.5239348418\cdot10^{-67}<1.
\]

5. An asymptotic estimate for \(y\geq1000\), using

\[
\frac{A}{f_4(s_1)}
\leq
\frac{K2^{25}}{N_{4,00}}
y^{144}(\log y)^{60},
\]

with reported constants

\[
K=U_S A_{\max}^{16}\leq3.9779993711\cdot10^{68},
\qquad
N_{4,00}\geq1.5566019901\cdot10^{45}.
\]

Here \(N_{4,00}=N_4(X_0,Y_0)\) is the certified positive lower bound
for the shifted polynomial numerator at \(X_0=3/10\), and the
\((\log y)^{60}\) factor combines the base \((\log y)^{52}\) with the
uniform relative-tail bound \(B_{\max}(\log y)^8\). The reported
asymptotic product at \(y=1000\) is bounded by

\[
4.7273098688\cdot10^{-766},
\]

and \(144/y+60/(y\log y)-3<0\) at \(y=1000\), so the bound is
monotone on \([1000,\infty)\).

## 4. Required audit areas

Investigate each of the following independently.

### A. Mathematical derivation

- Verify the definition and normalization of \(\Phi\).
- Verify the relation between derivatives in \(x\) and derivatives in \(t\).
- Reconstruct the recurrence for \(f_0,\ldots,f_4\).
- Verify that \(f_4\) is homogeneous of degree 16 in the jet variables.
- Check every polynomial identity and every shift used in the proof.
- Check that all sign conventions are consistent.

### B. Theta-series derivatives and tails

- Independently derive the polynomial recurrence for derivatives of each theta summand.
- Verify all derivative orders through 8.
- Check convergence and uniformity of termwise differentiation.
- Verify the geometric tail bounds, including their starting indices.
- Check that all changes of variables preserve the stated bounds.
- Check that the conversion between \(x\)-derivatives and \(t\)-derivatives is correct.

### C. Compact interval certification

- Verify that the interval partition covers the complete interval without gaps.
- Check endpoints and overlapping boundaries.
- Verify the Taylor polynomial construction and the Cauchy remainder.
- Check that all interval boxes contain the true derivative ranges.
- Verify that the interval gradient encloses the full gradient on the enlarged jet box.
- Check that the propagated theta-tail error is subtracted in the correct direction.
- Verify that strict positivity follows from the reported lower bounds.

### D. Asymptotic dominance

This is a particularly important part of the audit.

- Verify that every \(s_1^{(r)}\) is nonzero on the claimed domain.
- Independently derive the constants \(b_r\) and \(C_r\).
- Verify the product-rule step: \(\rho^{(r)}/s_1^{(r)}
  =\sum_k\binom rk\bigl(s_1^{(r-k)}/s_1^{(r)}\bigr)\delta_0^{(k)}\),
  and that the reported \(PR_r\) bounds the true ratios on the whole
  domain (not only on the sampled grid).
- Check the relative tail estimate for every derivative order.
- Verify the use of the maximum relative error \(\varepsilon\).
- Independently prove the homogeneous-polynomial perturbation inequality.
- Check that \(A\) is genuinely an absolute-monomial majorant, not a signed evaluation of \(f_4\).
- Verify the lower bound for \(f_4(s_1)\).
- Check that the shifted-polynomial positivity certificate applies on the entire claimed domain.
- Verify the compact \(y\)-partition and all 109 interval calculations.
- Re-derive the \(S\)-weighted coefficient \(U_S\), and \(K=U_S A_{\max}^{16}\) with the full operator.
- Check the logarithmic inequality, the \((1+\varepsilon)^{15}\) factor, and the monotonicity argument for \(y\geq1000\).
- Verify that the compact and asymptotic regions meet without a gap.

### E. Numerical rigor and software

- Identify every use of floating-point arithmetic.
- Determine whether each rounding operation is outward.
- Verify that Arb/acb precision is sufficient.
- Check whether any conversion from interval values to ordinary floats loses rigor.
- Verify the JSON certificates against their schemas and hashes.
- Check that the certificates correspond to the exact source-code commit, and that `results/certificates/MANIFEST.json` records the artifact commits correctly.
- Identify any dependency on unrecorded environment settings.
- Check that no certificate relies on a non-rigorous intermediate computation.

## 5. Independent implementation

Where feasible, independently reconstruct the most critical components rather than merely reading the original scripts.

Priority order:

1. Recurrence for \(f_4\).
2. Derivative polynomials for the theta summands.
3. Tail bounds.
4. Asymptotic relative-error constants.
5. The perturbation inequality.
6. The compact interval dominance calculation.
7. At least one independent reproduction of the compact-interval certificate.

Do not reuse the original implementation's intermediate numerical results as unquestioned inputs.

If an independent implementation is impractical, state precisely which parts were independently derived and which were only inspected.

## 6. Required reporting format

For every issue found, report:

- **Severity:** Critical / Major / Minor / Informational.
- **Location:** formula, lemma, script, function, or certificate.
- **Problem:** precise description of the suspected defect.
- **Consequence:** whether it invalidates a local bound or the global conclusion.
- **Reproduction:** minimal calculation, counterexample, or code needed to demonstrate it.
- **Correction:** if known, a mathematically justified repair.

Classify every audited component as one of:

- VERIFIED — independently derived or reproduced.
- VERIFIED WITH CONDITIONS — valid under explicitly stated assumptions.
- NOT VERIFIED — insufficient evidence.
- INCORRECT — a concrete defect has been identified.

## 7. Final verdict

Choose exactly one:

1. **Proof survives the audit:** no unresolved mathematical or computational defect was found within the stated audit scope.
2. **Proof survives with conditions:** the conclusion follows after explicitly listed assumptions or repairs.
3. **Proof has a gap:** at least one essential step remains unjustified.
4. **Proof is incorrect:** a concrete mathematical or computational error invalidates the conclusion.
5. **Audit inconclusive:** insufficient access, time, or independent verification.

A surviving audit does not automatically constitute formal verification in a proof assistant.

## 8. Important restrictions

- Do not infer or claim any consequence for the Riemann Hypothesis.
- Do not confuse numerical evidence with rigorous interval certification.
- Do not accept a reported certificate merely because it was generated by Arb.
- Do not treat agreement between two implementations as sufficient if they share the same derivation or assumptions.
- Do not silently repair errors: document them.
- Do not weaken the target claim to numerical positivity at sampled points.

## 9. Materials to request

The audit requires access to the exact repository commit and, at minimum:

- `HANDOFF.md`
- `MATHEMATICS.md`
- `COMPUTATIONAL_METHOD.md`
- `OPEN_ISSUES.md`
- `TRUSTED_CORE.md`
- `M4_DERIVATION.md`
- checkpoints 32–44
- all certification scripts
- all JSON certificates
- dependency/version information
- commit hashes and reproducibility instructions

If any required material is missing, identify it before issuing a verdict.

---

**The burden of proof is on the claimed argument. The goal is not to help it pass, but to discover whether it actually deserves to pass.**