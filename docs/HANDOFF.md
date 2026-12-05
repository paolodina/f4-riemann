# HANDOFF — research on the positivity of the fourth Laguerre iterate (historical)

> **Status (2026-12-05).** This document is historical. The current
> consolidated state, inventory, and verification record are in
> [`STATUS.md`](STATUS.md); the paper is in
> [`paper/manuscript/`](paper/manuscript/). The global result is now
> proved computer-assisted and audited at release `v0.1.1`. This file
> records the state of the work at the time of the handoff from the
> ChatGPT session.

## 1. Context and objective

The project investigates the positivity of the fourth Laguerre iterate
of the Riemann theta kernel:

\[
\boxed{f_4(t)>0\qquad\forall t\ge0}
\]

with

\[
s(t)=\Phi(\sqrt t),\qquad
f_0=s,\qquad f_{k+1}=(f_k')^2-f_kf_k''.
\]

The work used symbolic computation, high-precision interval arithmetic
(Arb), analytic majorants, and Taylor–Cauchy numerical certification.
At the time of the handoff the global proof was not yet considered
established.

## 2. Fundamental definitions

The kernel is

\[
\Phi(x)=\sum_{n=1}^{\infty}
\pi n^2(2\pi n^2e^{4x}-3)
e^{5x-\pi n^2e^{4x}}.
\]

The theta polynomials satisfy

\[
Q_0(y)=2y-3,
\qquad
Q_{k+1}(y)=4yQ_k'(y)+(5-4y)Q_k(y),
\]

and the Taylor coefficients of \(s\) are

\[
a_j=\frac{\Phi^{(2j)}(0)}{(2j)!}.
\]

The Laguerre operator is \(L[g]=(g')^2-gg''\).

## 3. State of the work at handoff

- Near-zero certification on `[0,0.0005]` was reported
  (lower bound about `3.9019e30`) with `N_THETA=20`.
- The global Taylor–Cauchy certificate on `[0,0.01]` was reported
  (8 leaves, minimum lower bound about `9.890567e27`), with
  \(M_4\approx1.51717e112\).
- The scan on `[0.0005,0.01]` reported 9500 conditionally certified
  intervals, depending on `M4_BOUND`.
- The claim on `[0.01,0.2]` was unsupported: source, parameters, and
  CSV were not recoverable.
- The asymptotic tail was not yet proved.
- Direct numerical evaluation at sampled points in `[0.0005,10]` gave
  `f4>0`.

All these items were later revisited: the compact region was redone
(190 cells), the vector region was certified (800 cells), the dominance
tail was proved, and the chain was audited.

## 4. Project structure at handoff

The repository contained:

```text
docs/       mathematical and project documents
scripts/    certification scripts and prototypes
results/    CSV scans and logs
```

The current structure is described in `README.md` and `STATUS.md`.

## 5. Theoretical context

Sra's paper, *Sharp order-four sign regularity of a Jacobi theta
kernel*, proves `W1>0`, `W2<0`, `W3<0`, `W4>0` and, as Corollary 4.1,
`f1,f2,f3>0`. It does **not** prove `f4>0`. No implication from
`f4>0` to the Riemann Hypothesis is known or claimed.

## 6. Computational strategy

The strategy combined:

- Taylor expansions of \(s\) and its Laguerre iterates;
- Cauchy majorants on complex disks;
- propagation of derivative majorants through \(L\);
- adaptive interval subdivision;
- interval arithmetic in Arb/acb.

The current chain uses four regional methods: near-zero Taylor–Cauchy,
compact cells, vector propagation, and dominance.

## 7. Immediate priorities at handoff

At the time, the priorities were:

1. recover and verify the original scripts and outputs;
2. verify `M0`/`M4` and the theta-tail majorants;
3. fix the `rlo/rhi` rigor bug and reproduce the scan;
4. export the adaptive leaves and verify coverage;
5. redo `[0.01,0.2]` with a method valid beyond \(t\approx0.154\);
6. close the asymptotic tail.

All six were completed. The V1 and delta audits then checked the chain.

## 8. Lean 4

Lean 4 was considered as a possible formalization tool. The decision was
to postpone it until the Arb certification was stable. It remains a
separate project.

## 9. Instructions for a new session

The historical handoff asked a new session to:

- read `STATUS.md`, `MATHEMATICS.md`, `COMPUTATIONAL_METHOD.md`, and
  `OPEN_ISSUES.md`;
- verify the scripts and the provenance of the CSV files;
- not modify the frozen targets;
- reproduce the runs before drawing conclusions.

These instructions are now superseded by the audited `v0.1.1` state and
the paper.

## 10. Provenance warning

The historical documents in `provenance/` record the ChatGPT session and
must not be treated as proof. The current provenance is the certificate
chain, the manifest, and the audit reports in `docs/audit/`.
