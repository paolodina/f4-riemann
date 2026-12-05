# COMPUTATIONAL_METHOD — computational certification of the positivity of f4

> **Update 2026-12-05.** The current chain is the four-region proof with
> six artifacts, audited at release `v0.1.1` (v1 and delta audits
> closed). This document describes the method, including its historical
> development; the consolidated state and the verification record are
> in [`STATUS.md`](STATUS.md). Some sections record the 2026-12-03
> state and are marked as historical.

## 1. Objective

This document describes the numerical method used to investigate and
certify

\[
f_4(t)>0.
\]

The method combines:

- Python;
- python-flint / Arb;
- arbitrary-precision interval arithmetic;
- Taylor expansion;
- analytic majorants;
- Cauchy estimates;
- adaptive interval subdivision.

The objective is not merely to evaluate \(f_4\) at many points, but to
obtain a rigorous, strictly positive lower bound on entire intervals.

---

## 2. Computational environment

The main numerical library is Arb, used through Python.

Configuration of the near-zero run:

```python
ctx.dps = 800
```

The precision is therefore 800 decimal digits. The other regions use
`dps=220` (compact and vector), `dps=200` (dominance), and `dps=220`
(shift); the trusted-core note records the exact settings.

Interval arithmetic represents real numbers by intervals with
controlled rounding. A positive interval certifies positivity only if
its lower endpoint is strictly positive.

High precision is needed because high-order derivatives and Laguerre
iterates involve substantial numerical cancellation.

---

## 3. Computing the derivatives of the theta kernel

Start from the recurrence

\[
Q_0(y)=2y-3,
\]

\[
Q_{k+1}(y)=4yQ_k'(y)+(5-4y)Q_k(y).
\]

The implementation represents each polynomial as a list of
coefficients. The recurrence is implemented as

```python
new[j] += (4*j+5)*v
new[j+1] -= 4*v
```

For a coefficient \(v\) of \(y^j\), this gives

\[
(4j+5)v\,y^j-4v\,y^{j+1}.
\]

The recurrence is consistent with the analytic one. An elementary check
is

\[
Q_1(y)=-8y^2+30y-15.
\]

Derivatives at zero are computed by

\[
\Phi^{(k)}(0)=
\sum_{n=1}^{\infty}
\pi n^2e^{-\pi n^2}Q_k(\pi n^2).
\]

For the series of \(s(t)\),

\[
a_j=\frac{\Phi^{(2j)}(0)}{(2j)!}.
\]

---

## 4. Truncation of the theta series

The infinite series is truncated to a finite number of terms. The
number used in the main near-zero configuration is

```python
N_THETA = 50
```

The uncomputed part is controlled by an analytic majorant.

Define

\[
C_k=\sum_j |q_{k,j}|,
\]

where \(q_{k,j}\) are the coefficients of \(Q_k\). For \(y\ge1\),

\[
|Q_k(y)|\le C_k y^{k+1}.
\]

Consequently, the absolute value of a series term is bounded by a
quantity proportional to

\[
\pi^{k+2}n^{2k+4}e^{-\pi n^2}.
\]

With

\[
p=2k+4
\]

and

\[
n_0=N_{\mathrm{THETA}}+1,
\]

the first term of the majorant is

\[
B_{n_0}
=
C_k\pi^{k+2}n_0^p e^{-\pi n_0^2}.
\]

The ratio of two consecutive majorant terms is

\[
r_n=
\left(\frac{n+1}{n}\right)^p
e^{-\pi(2n+1)}.
\]

If the ratio is decreasing and below one starting from \(n_0\), then

\[
\boxed{
R_k\le
\frac{B_{n_0}}{1-r_{n_0}}
}
\]

This is the principle used to bound the tail of the theta series.

### The `N_THETA = 20` issue

The initial configuration with 20 terms produced tail majorants that
were too wide at the highest derivative orders. In particular, the
diagnostic checks of the Taylor coefficients showed that the tail
contribution could exceed the Cauchy majorant. This did not prove that
the series diverged or that the coefficients were wrong; it indicated
that the tail control was insufficient.

With

```python
N_THETA = 50
```

the diagnostic ratios became extremely small. Reported examples:

| Index j | tail/derivative ratio |
|---:|---:|
| 80 | about \(6.18\cdot10^{-2959}\) |
| 100 | about \(9.915317\cdot10^{-2818}\) |
| 110 | about \(8.202005\cdot10^{-2748}\) |
| 120 | about \(7.490165\cdot10^{-2678}\) |
| 140 | about \(1.01\cdot10^{-2537}\) |
| 160 | about \(4.75\cdot10^{-2399}\) |
| 168 | about \(1.94\cdot10^{-2343}\) |

These values are diagnostic and must be reproduced by running the
actual code.

---

## 5. Taylor coefficients

The coefficients are constructed as Arb intervals:

\[
a_j=
\frac{1}{(2j)!}
\left(
\sum_{n=1}^{N_{\mathrm{THETA}}}
\pi n^2e^{-\pi n^2}Q_{2j}(\pi n^2)
+
\varepsilon_j
\right),
\]

where \(\varepsilon_j\) is the interval containing the tail. The goal is
to obtain intervals that rigorously contain the exact coefficients.

Once the series

\[
s(t)=\sum_{j=0}^{J}a_jt^j+\text{remainder}
\]

is built, the operator

\[
L[g]=(g')^2-gg''
\]

is applied iteratively. The function used in the script is

```python
def L(g):
    gp = g.derivative()
    return gp**2 - g*gp.derivative()
```

The computation is performed by power-series operations with Arb
coefficients.

---

## 6. Complex majorant of the initial function

To control the Taylor remainder, one uses a majorant of \(\Phi\) on a
complex disk. For

\[
|z|\le\rho,
\]

one has

\[
\operatorname{Re}(e^{4z})
\ge e^{-4\rho}\cos(4\rho).
\]

Define

\[
A(\rho)=e^{-4\rho}\cos(4\rho).
\]

When \(4\rho<\pi/2\) (in particular \(A(\rho)>0\)), the exponential term
satisfies

\[
|e^{-\pi n^2e^{4z}}|
\le e^{-\pi n^2A(\rho)}.
\]

The code checks \(4\rho<\pi/2\) explicitly: \(A(\rho)>0\) alone is not
enough, because \(A\) is also positive for \(3\pi/8<\rho<5\pi/8\), where
the inequality fails.

Moreover,

\[
|e^{5z}|\le e^{5\rho}.
\]

Using

\[
|2\pi n^2e^{4z}-3|
\le 2\pi n^2e^{4\rho}+3,
\]

one obtains the majorant

\[
\boxed{
M_\Phi(\rho)
=
\sum_{n=1}^{\infty}
\pi n^2
\left(2\pi n^2e^{4\rho}+3\right)
e^{5\rho-\pi n^2A(\rho)}
}
\]

which controls

\[
|\Phi(z)|\le M_\Phi(\rho).
\]

In the code, the tail of the sum is further bounded by a geometric
estimate.

### Reported value

For

\[
\rho=0.30,
\]

one obtains

\[
M_\Phi(0.30)\approx2929.156422.
\]

This value is used as the majorant for the initial function.

---

## 7. Transforming the majorant for s(t)

Recall

\[
s(t)=\Phi(\sqrt t).
\]

The relation between the disk in \(t\) and the disk in \(x\) is

\[
|t|\le R
\quad\Longrightarrow\quad
|\sqrt t|\le\sqrt R.
\]

In the near-zero case,

\[
R_{\mathrm{OUT}}=\rho_{\mathrm{OUT}}^2,
\]

with

\[
\rho_{\mathrm{OUT}}=0.30.
\]

Hence

\[
R_{\mathrm{OUT}}=0.09.
\]

For the inner disk,

\[
\rho_{\mathrm{IN}}=0.20,
\]

\[
R_{\mathrm{IN}}=0.04.
\]

The parameters are

```python
RHO_IN = arb("0.20")
RHO_OUT = arb("0.30")

R_IN = RHO_IN**2
R_OUT = RHO_OUT**2
```

The Cauchy majorant for the coefficients of \(s\) is

\[
\boxed{
|a_j|\le\frac{M_s}{R_{\mathrm{OUT}}^j}
}
\]

where

\[
M_s=M_\Phi(\rho_{\mathrm{OUT}}).
\]

---

## 8. Derivative majorants

On the inner disk, the Cauchy majorant gives

\[
|s^{(r)}(t)|
\le
\frac{r!M_s}
{(R_{\mathrm{OUT}}-R_{\mathrm{IN}})^r}
\]

for

\[
|t|\le R_{\mathrm{IN}}.
\]

One initializes a list of majorants

\[
G[r]=
\frac{r!M_s}
{(R_{\mathrm{OUT}}-R_{\mathrm{IN}})^r}.
\]

In the implementation:

```python
G[r] = factorial(r) * M / (R_OUT - R_IN)**r
```

The list is propagated through the Laguerre operators.

---

## 9. Propagating majorants through Laguerre

Use the formula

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

By the triangle inequality,

\[
\boxed{
|(L[g])^{(n)}|
\le
\sum_{i=0}^{n}
\binom ni
\left(
|g^{(i+1)}||g^{(n-i+1)}|
+
|g^{(i)}||g^{(n-i+2)}|
\right)
}
\]

This formula propagates the derivative majorants.

The reported configuration uses

```python
K = 160
J_MAX = K + 8
MAX_K = 2 * J_MAX
```

The initial list has length 9, corresponding to derivatives 0 through
8. After each Laguerre application the length decreases by two:

```text
9 → 7 → 5 → 3 → 1
```

The final value is a majorant for the absolute value of \(f_4\) on the
inner disk. The reported value is

\[
\boxed{
M_4\approx1.5171716740070136\cdot10^{112}
}
\]

This is a very wide majorant, not an estimate of the actual value of
\(f_4\). Its purpose is to control the remainder and the derivatives.

---

## 10. Shifted Taylor expansion

To certify positivity on a real interval, evaluating the series only
around zero is not enough.

The code computes once the Taylor polynomial \(P_K\) of \(f_4\) at 0.
For each interval \([A,B]\), it rewrites this polynomial at the centre
\(c=(A+B)/2\) by algebraic translation:

\[
P_K(c+h)=\sum_{k=0}^{K}d_kh^k,
\]

and bounds the variation \(\sum_{k=1}^{K}|d_k|r^k\) on \(|h|\le r=(B-A)/2\).
The remainder is the global one,

\[
|f_4(t)-P_K(t)|\le
M_4\left(\frac{T}{R_{\mathrm{IN}}}\right)^{K+1}
\frac{1}{1-T/R_{\mathrm{IN}}},
\]

valid on \([0,T]\) and hence on every leaf. The coefficients \(d_k\)
are **not** \(f_4^{(k)}(c)/k!\): they are the coefficients of the global
polynomial \(P_K\) rewritten at the centre.

Positivity is certified if the lower bound of
\(P_K(c+h)+R_K(h)\) remains strictly positive on the whole interval.
Adaptive subdivision reduces the local radius when the lower bound is
not sufficiently sharp.

---

## 11. Main certification configuration

The reported configuration of `certify_f4_full_interval.py` is

```python
ctx.dps = 800

T = arb("0.01")

RHO_IN = arb("0.20")
RHO_OUT = arb("0.30")

R_IN = RHO_IN**2
R_OUT = RHO_OUT**2

K = 160
J_MAX = K + 8
MAX_K = 2 * J_MAX

N_THETA = 50
N_CAUCHY = 100

ctx.cap = J_MAX + 1
```

These parameters must be preserved in the reference version of the
script, unless changes are documented and validated.

---

## 12. Result of the certification on [0, 0.01]

The reported run gives:

| Quantity | Result |
|---|---:|
| \(M_s\) | about 2929.156422 |
| \(M_4\) | about \(1.51717\cdot10^{112}\) |
| \(T/R_{\mathrm{IN}}\) | 0.25 |
| Global remainder | about \(2.36764\cdot10^{15}\) |
| Processed intervals | 15 |
| Certified intervals | 8 |
| Uncertified intervals | 0 |
| Minimum lower bound | about \(9.89057\cdot10^{27}\) |

The program prints

```text
POSITIVITY CERTIFIED ON [0, 0.01].
```

The result is a computational certification reported by the script. It
was later audited: the v1 audit independently reimplemented the
majorant, the remainder, and the leaves; the delta audit confirmed the
payloads. The adaptive subdivision covers the whole interval
(`check_f4_near_zero_cover.py` verifies the ordered leaves).

---

## 13. Other computational results

### Near zero

`certify_f4_near_zero.py` reported a certification on

\[
[0,0.0005],
\]

with lower bound about

\[
3.9019\cdot10^{30}.
\]

This is a historical run with `N_THETA=20`; the current near-zero
certificate is `f4_near_zero_cover.json` with `N_THETA=50` and eight
leaves.

### Interval [0.0005, 0.01]

A Taylor–Cauchy scan reported 9500 certified intervals. The result
depends on the majorant computed by `certify_m0_complex_bound.py`
(historical, coarser `M4`), and is conditional on `M4_BOUND`.

### Interval [0.01, 0.2]

**Update 2026-12-03.** The original claim is unsupported: source,
method, parameters, and CSV are not recoverable. It was removed from the
evidence and redone with a method valid beyond \(t\approx0.154\), where
`A(ρ)` is no longer positive.

**Update 2026-12-04.** The old claim remains unsupported, but a new
independent certificate covers the interval: 190 Taylor–Cauchy cells in
`results/certificates/f4_compact_001_02.json`, minimum lower bound
`5.042783e-46`, verified by `check_f4_compact.py --full`. The
certificate has its own provenance and hash; it does not rehabilitate
the historical CSV. It is part of the audited `v0.1.1` chain.

---

## 14. Scripts involved

The main scripts are

```text
certify_f4_full_interval.py
certify_f4_near_zero.py
certify_m0_complex_bound.py
audit_direct_eval.py
export_p4_shift.py
verify_p4_shift.py
asymptotic_p4.py
check_tail_ratios.py
verify_tail_ratios.py
perturbation_bound.py
tail_propagation.py
verify_tail_recurrence.py
tail_e0_bound.py
certify_tail_e0.py
verify_operator_coefficients.py
check_m0_s6.py
certify_m0_s6.py
certify_local.py
check_tail_cover.py
check_p4_shift_local.py
export_p4_shift_local.py
verify_p4_shift_local.py
certify_f4_local.py
certify_f4_compact.py
check_f4_compact.py
export_shift_all.py
verify_shift_all.py
certify_vector_cover.py
check_f4_vector.py
certify_dominance_constants.py
certify_dominance_t.py
check_dominance.py
build_manifest.py
provenance.py
```

The historical scan and prototypes are in `scripts/archive/` (see the
README in that directory):

```text
scripts/archive/scan_f4_positive.py
scripts/archive/check_asymptotic_constants.py
scripts/archive/f4_0.py
scripts/archive/f4_foo.py
scripts/archive/fa.py
```

Result files:

```text
results/f4_scan_verified_0005_001.csv
results/f4_taylor_cauchy_0005_001.csv
results/f4_scan_0005_001.csv
results/f4_scan.csv
```

Do not delete result files before verifying their provenance.

---

## 15. Reproducibility

To reproduce the results correctly:

1. recover the exact sources of the scripts;
2. verify the Python and python-flint versions;
3. verify that the parameters are those reported;
4. run the scripts unmodified;
5. preserve complete stdout and stderr;
6. verify the certified intervals one by one;
7. check that every interval operation preserves mathematical
   inclusion;
8. compare with an independent implementation, at least for the
   critical steps.

Results must not be considered reproducible merely because a script
prints a success message.

---

## 16. Limits of the method

> **Update 2026-12-04.** This section described the limits at
> 2026-12-03. The tail \(t\to+\infty\) is now covered by the dominance
> certificate `dominance_cover.json` (maximum product
> `2.5239348418e-67`, tail `4.7273098688e-766`), verified by
> `check_dominance.py --tamper`. The v1 and delta audits are closed; the
> residual conditions are listed in `STATUS.md`, `docs/audit/`, and the
> paper.

The method works on compact intervals. It now also includes an analytic
tail argument for \(t\ge1\). The following components remain part of
the trusted computing base or of the residual conditions:

- the theta tail majorant;
- the complex majorant of \(\Phi\);
- the propagation of majorants through the Laguerre operators;
- the Taylor–Cauchy remainder control;
- the coverage of the adaptive subdivision;
- the correctness of Arb operations and precision handling;
- the analytic input (evenness, analyticity strip, singularity
  location).

These are assumptions or audited components, not formal proofs.

---

## 17. Current status

The priority is no longer to increase the number of intervals. The
existing chain is complete and audited.

The historical plan was:

1. reproduce the certification on `[0, 0.01]` (done 2026-12-03);
2. redo the scan on `[0.01, 0.2]` (done 2026-12-04 with the compact
   certificate, see §13);
3. match the results;
4. extend the compact domain;
5. develop an analytic proof for the tail \(t\ge T\) (done 2026-12-04
   with the dominance certificate, see §16).

All five steps are complete. The paper is released as `paper-v1.0`,
with a public GitHub release and Zenodo DOI
[10.5281/zenodo.24867333](https://doi.org/10.5281/zenodo.24867333). A
formal verification is a separate project.
