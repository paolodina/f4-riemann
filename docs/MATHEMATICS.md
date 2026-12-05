# MATHEMATICS — positivity of the fourth Laguerre iterate of the Riemann theta kernel

> **Update 2026-12-05.** This document is the analytic reference. The
> current certified status is \(f_4(t)>0\) for every \(t\ge0\): the
> proof is the four-region chain of the paper, with certificates and
> audit at release `v0.1.1`. Consolidated state, verification record,
> and historical notes are in [`STATUS.md`](STATUS.md); the paper is in
> [`paper/manuscript/`](paper/manuscript/).

## 1. Mathematical objective

The project studies the positivity property

\[
\boxed{f_4(t)>0\qquad \forall t\ge0}
\]

where \(f_4\) is the fourth iterate of the Laguerre operator applied to

\[
s(t)=\Phi(\sqrt t).
\]

The problem concerns the positivity of a particular differential
transformation of the Riemann theta kernel. The property is now proved
computer-assisted: four regions cover \([0,\infty)\), each with an
explicit certificate, and the v1 and delta audits are closed (see
`STATUS.md` and `docs/audit/`).

---

## 2. The Riemann theta kernel

The starting function is

\[
\Phi(x)=
\sum_{n=1}^{\infty}
\pi n^2
\left(2\pi n^2e^{4x}-3\right)
e^{5x-\pi n^2e^{4x}}.
\]

This is a representation of the Riemann theta kernel. It satisfies

\[
\Phi(-x)=\Phi(x).
\]

It is analytic in the strip \(|\Im x|<\pi/8\) (and in the strips
translated by \(\pi/4\)); the series is lacunary in
\(q=e^{-\pi e^{4x}}\), and the boundary of the strip is a natural
boundary (Fabry's theorem). It is **not** an entire function.

Consequently it has a Taylor expansion

\[
\Phi(x)=
\sum_{j=0}^{\infty}
\frac{\Phi^{(2j)}(0)}{(2j)!}x^{2j}.
\]

With

\[
s(t)=\Phi(\sqrt t),
\]

one obtains a function analytic in \(t\) in the disk
\(|t|<\pi^2/64\); the boundary value \(t=-\pi^2/64\) corresponds to
\(x=i\pi/8\), at the edge of the strip. The function \(s\) is **not**
entire. We write

\[
s(t)=\sum_{j=0}^{\infty}a_jt^j,
\]

with

\[
\boxed{
a_j=\frac{\Phi^{(2j)}(0)}{(2j)!}
}
\]

The certificates use maximal radii \(0.09\) (main), \(0.04\)
(near-zero region), and \(0.03\) (historical scan), all below
\(\pi^2/64\approx0.1542\); the analyticity statement is therefore
sufficient.

This representation is fundamental for the computational strategy.

---

## 3. Derivation of the theta functions

To compute the derivatives of \(\Phi\), introduce

\[
y=\pi n^2e^{4x}.
\]

The individual term of the series can be written as

\[
\pi n^2e^{5x}(2y-3)e^{-\pi n^2e^{4x}}.
\]

Define polynomials \(Q_k(y)\) by

\[
\Phi^{(k)}(x)=
\sum_{n=1}^{\infty}
\pi n^2 e^{5x-\pi n^2e^{4x}}Q_k(y).
\]

The initial condition is

\[
Q_0(y)=2y-3.
\]

Since

\[
\frac{dy}{dx}=4y,
\]

differentiating one term gives the recurrence

\[
\boxed{
Q_{k+1}(y)=4yQ_k'(y)+(5-4y)Q_k(y).
}
\]

The first polynomials are

\[
Q_0(y)=2y-3,
\]

\[
Q_1(y)=-8y^2+30y-15.
\]

This recurrence computes derivatives of arbitrary order without
differentiating the whole theta series symbolically at each step.

In particular,

\[
\Phi^{(2j)}(0)=
\sum_{n=1}^{\infty}
\pi n^2 e^{-\pi n^2}
Q_{2j}(\pi n^2).
\]

Therefore

\[
\boxed{
a_j=
\frac{1}{(2j)!}
\sum_{n=1}^{\infty}
\pi n^2e^{-\pi n^2}
Q_{2j}(\pi n^2)
}
\]

This formula generates the Taylor coefficients of \(s\).

---

## 4. The Laguerre operator

Define

\[
\boxed{
L[g]=(g')^2-gg''
}
\]

where derivatives are with respect to \(t\).

A useful identity, when \(g>0\), is

\[
L[g]=-g^2(\log g)''.
\]

Consequently

\[
L[g]\ge0
\]

is equivalent to concavity of \(\log g\), provided \(g>0\). This links
the Laguerre operator to log-concavity.

## 5. Iterates of the operator

Define recursively

\[
f_0(t)=s(t),
\]

\[
f_{k+1}(t)=L[f_k](t).
\]

Explicitly,

\[
f_1=(s')^2-ss'',
\]

\[
f_2=(f_1')^2-f_1f_1'',
\]

\[
f_3=(f_2')^2-f_2f_2'',
\]

\[
\boxed{
f_4=(f_3')^2-f_3f_3''
}
\]

The main problem is to verify

\[
f_4(t)>0
\]

for every \(t\ge0\).

It is important to observe that positivity of \(f_k\) does not follow
automatically from positivity of \(f_{k-1}\): each iteration requires a
further check of the differential structure.

---

## 6. Taylor series of the iterates

Suppose

\[
g(t)=\sum_{j=0}^{\infty}c_jt^j.
\]

The derivatives are

\[
g'(t)=\sum_{j=0}^{\infty}(j+1)c_{j+1}t^j,
\]

\[
g''(t)=\sum_{j=0}^{\infty}(j+2)(j+1)c_{j+2}t^j.
\]

The Laguerre operator gives

\[
L[g]=(g')^2-gg''.
\]

The coefficient of order \(n\) is

\[
\boxed{
[t^n]L[g]
=
\sum_{i=0}^{n}
(i+1)(n-i+1)c_{i+1}c_{n-i+1}
-
\sum_{i=0}^{n}
(n-i+2)(n-i+1)c_i c_{n-i+2}
}
\]

This formula computes iteratively the Taylor coefficients of

\[
f_1,\ f_2,\ f_3,\ f_4.
\]

It is useful both for numerical computations and for interval checks.

---

## 7. Formula for the derivatives of the iterates

To control functions on intervals, one needs bounds on derivatives.

For

\[
L[g]=(g')^2-gg'',
\]

the derivative of order \(n\) is

\[
\frac{d^n}{dt^n}L[g]
=
\frac{d^n}{dt^n}(g')^2
-
\frac{d^n}{dt^n}(gg'').
\]

Leibniz's formula gives

\[
\boxed{
(L[g])^{(n)}
=
\sum_{i=0}^{n}
\binom ni
\left[
g^{(i+1)}g^{(n-i+1)}
-
g^{(i)}g^{(n-i+2)}
\right]
}
\]

This identity is the basis of the propagation of derivative majorants
through the Laguerre iterates.

---

## 8. Theoretical context: sign regularity

**Verified 2026-12-03.** The reference is:

S. Sra, *Sharp order-four sign regularity of a Jacobi theta kernel*, v1,
10 October 2026, 11 pp., Hexagon:2610.00721v1,
<https://suvrit.github.io/papers/csordas/> (no arXiv/DOI on the page).

Theorem 1.1 of the paper: `W1>0`, `W2<0`, `W3<0`, `W4>0` for `t≥0`
(under Assumption 1.5, an interval-arithmetic trust model); the kernel
`Φ(√(x+y))` is strictly reverse-regular up to order four, but not RR5:
`W5[s](10⁻²)<0`. Corollary 4.1: `L(s), L²(s), L³(s)>0`, i.e.
`f1,f2,f3>0`. The paper **does not treat `f4`**. Method: exact
polynomial estimates for `t≥1` and interval arithmetic on `[0,1]`.

The result concerns sign regularity of the theta kernel up to order
four. In the present context it supports the positivity of the first
three Laguerre iterates,

\[
f_1(t)>0,\qquad
f_2(t)>0,\qquad
f_3(t)>0.
\]

It does not prove positivity of \(f_4(t)\). That is the next level,
addressed by this project's certificates.

The theoretical work is an important reference, but it must not be read
as an already available proof of the target result.

---

## 9. Relation to the Riemann Hypothesis

The Riemann theta kernel is closely connected to the Riemann xi
function and to the distribution of the zeros of the zeta function.

A classical formulation of the Riemann Hypothesis is connected to the
membership of the xi function in the Laguerre–Pólya class.

However, no theorem establishing an equivalence or implication

\[
f_4(t)>0\quad\forall t\ge0
\]

\[
\Longrightarrow RH
\]

has been found. Positivity of the fourth iterate may be an interesting
mathematical property of the kernel, but it must not be presented as a
proof of the Riemann Hypothesis. Establishing an effective connection
would require an additional theoretical result.

---

## 10. Proof strategy and current status

The problem splits into two parts.

### Part A — Compact domain

Prove

\[
f_4(t)>0
\qquad t\in[0,T]
\]

for a finite \(T\). This is now closed by two certificates:

- `[0,0.01]` by a global Taylor expansion at \(0\), a Cauchy remainder,
  and adaptive leaves (`f4_near_zero_cover.json`);
- `[0.01,0.2]` by 190 local Taylor–Cauchy cells with an interval
  gradient and a propagated theta tail (`f4_compact_001_02.json`).

The earlier `[0.01,0.2]` claim was unsupported; it was redone from
scratch with a method valid beyond \(t\approx0.154\), and the result is
certified.

### Part B — Asymptotic tail

Prove

\[
f_4(t)>0
\qquad t\ge T.
\]

This is closed on \([1,\infty)\) by dominance of the \(n=1\) theta term:
the product rule, the constants \(C_r\), \(PR_r\), \(B_{\max}\), \(K\),
and the uniform tail bound give
`dominance_cover.json` (109 intervals and the tail). The intermediate
region \([0.2,1]\) is covered by the vector certificate
`f4_vector_02_1.json` (800 cells).

A global proof therefore combines:

1. certification on compact intervals;
2. an analytic proof for sufficiently large \(t\);
3. a rigorous matching of the two domains at the endpoints.

The four regions and their interfaces are assembled in the paper; the
audit closed the chain at `v0.1.1` with the stated residual conditions.

---

## 11. Conventions and notation

In all scripts and project documents:

- \(\Phi\) denotes the theta kernel in the real variable \(x\);
- \(s(t)=\Phi(\sqrt t)\);
- \(L[g]=(g')^2-gg''\);
- \(f_0=s\);
- \(f_{k+1}=L[f_k]\);
- \(a_j\) denotes a Taylor coefficient of \(s\);
- \(Q_k\) denotes the polynomial associated with the \(k\)-th derivative
  of \(\Phi\).

All derivatives of the iterates \(f_k\) are with respect to \(t\), while
derivatives of \(\Phi\) are with respect to \(x\). This distinction is
important to avoid errors in derivations and implementations.

---

## 12. Epistemic status

The following categories must be kept distinct:

**Analytic identities:** definitions, recurrences, and derivative
formulas in this document.

**External theoretical results:** sign-regularity results attributed to
the literature. The paper's bibliography was checked against standard
bibliographic records on 2026-12-05 (see
`docs/paper/BIBLIOGRAPHY.md`); Sra's paper has been checked directly.

**Computational results:** values and certificates produced by the
Python/Arb scripts. The v0.1.1 artifacts were audited by the v1 and
delta audits; the residual conditions are in `STATUS.md`,
`docs/audit/`, and the paper.

**The investigated statement:**

\[
\boxed{f_4(t)>0\quad\forall t\ge0}
\]

This statement is the central result of the project and is now proved
computer-assisted on the audited target, with the assumptions stated in
the paper and in `docs/TRUSTED_CORE.md`.
