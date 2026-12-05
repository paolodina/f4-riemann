# The \(M_4\) majorant: derivation and code audit

**Status (2026-12-05).** This note writes out the mathematical derivation
of the majorant \(M_4\) used by the adaptive certificate on
\([0,0.01]\). It was prepared for the independent audit and was audited:
the v1 audit independently reimplemented the majorant, the Taylor
remainder, and the leaves, and the delta audit confirmed the numerical
payloads at the v2 target (`aaaf04c`). The analytic facts (evenness of
\(\Phi\), analyticity strip, singularity location) remain classical
facts assumed but not formalized. No proof assistant is used. See
`STATUS.md`, `docs/audit/`, and the paper for the residual conditions.

## 1. What \(M_4\) is used for

The near-zero certifier expands \(f_4\) in Taylor series at \(t=0\), of
degree \(K=160\), and bounds the remainder by

\[
\left|f_4(t)-\sum_{k=0}^{K}a_k t^k\right|
\le M_4\frac{(T/R_{\mathrm{IN}})^{K+1}}{1-T/R_{\mathrm{IN}}},
\qquad 0\le t\le T=0.01,
\]

with \(R_{\mathrm{IN}}=0.04\). The certificate
`results/certificates/f4_near_zero_cover.json` exports \(M_s\),
\(M_4\), the four intermediate stages, the eight adaptive leaves, and
their provenance. Current values:

\[
M_s=2929.156422384\ldots,\qquad
M_4=1.5171716740070136\cdot10^{112}.
\]

The looser value \(M_4=4.45215307477032\cdot10^{117}\) from
`certify_m0_complex_bound.py` is not used by the final near-zero
certificate; it appears in the historical scan
`f4_scan_verified_0005_001.csv`.

## 2. Notation and radii

- \(x\) is the theta variable, \(y=\pi e^{4x}\), \(t=x^2\).
- `RHO_OUT = 0.30` and `RHO_IN = 0.20` are radii in **x**.
- \(R_{\mathrm{OUT}}=0.30^2=0.09\) and
  \(R_{\mathrm{IN}}=0.20^2=0.04\) are radii in **t**.
- \(T=0.01\), \(K=160\), \(N_{\mathrm{THETA}}=50\),
  \(N_{\mathrm{CAUCHY}}=100\).

## 3. Lemma 1: bound of \(\Phi\) on a complex \(x\)-disk

Let \(0<\rho<\pi/8\). For \(|x|\le\rho\),

\[
|\Phi(x)|\le
\sum_{n\ge1}\pi n^2
\left(2\pi n^2e^{4\rho}+3\right)
e^{5\rho-A n^2},
\qquad
A=\pi e^{-4\rho}\cos(4\rho).
\]

**Proof.** Write \(q_n=\pi n^2e^{4x}\). For \(|x|\le\rho\),

\[
|q_n|\le \pi n^2e^{4\rho},
\qquad
\Re q_n=\pi n^2e^{4\Re x}\cos(4\Im x)\ge A n^2,
\]

because \(\Re x\ge-\rho\) and \(|\Im x|\le\rho\), and
\(4\rho<\pi/2\) makes \(\cos(4\Im x)\ge\cos(4\rho)>0\). Hence

\[
\left|e^{5x-q_n}\right|
=e^{5\Re x-\Re q_n}
\le e^{5\rho-A n^2},
\]

and \(|2q_n-3|\le 2|q_n|+3\le 2\pi n^2e^{4\rho}+3\). Summing gives the
claim. \(\square\)

For the tail, the code uses, for \(n>N_{\mathrm{CAUCHY}}=100\),

\[
\pi n^2(2\pi n^2e^{4\rho}+3)\le C n^4,
\qquad
C=\pi(2\pi e^{4\rho}+3),
\]

and the geometric ratio

\[
r=\left(\frac{n_0+1}{n_0}\right)^4e^{-A(2n_0+1)},\qquad n_0=N+1.
\]

If \(r<1\), the tail is at most
\(C n_0^4e^{5\rho-A n_0^2}/(1-r)\). The code checks \(A>0\),
\(4\rho<\pi/2\), and \(r<1\).

**Code.** `cauchy_bound_s(rho)` in
`scripts/certify_f4_near_zero_cover.py` implements exactly this sum and
tail; it returns \(M_s\).

## 4. Lemma 2: from \(x\)-disk to \(t\)-disk and Cauchy estimates

\(\Phi\) is even, \(\Phi(-x)=\Phi(x)\), and analytic in the strip
\(|\Im x|<\pi/8\); consequently \(s(t)=\Phi(\sqrt t)\) is analytic in
\(|t|<\pi^2/64\approx0.1542\), with the nearest singularity at
\(t=-\pi^2/64\). These are the classical theta-kernel facts recorded in
`docs/MATHEMATICS.md` §2; they are **not** machine-checked here.

Since \(R_{\mathrm{OUT}}=0.09<\pi^2/64\), \(s\) is analytic on
\(|t|\le R_{\mathrm{OUT}}\), and \(|s(t)|\le M_s\) there: for any such
\(t\) choose \(x\) with \(x^2=t\) and \(|x|\le0.30\); evenness of
\(\Phi\) makes the bound independent of the branch. For
\(|t|\le R_{\mathrm{IN}}\), the circle of radius
\(R_{\mathrm{OUT}}-R_{\mathrm{IN}}=0.05\) centered at \(t\) lies in
\(|z|\le R_{\mathrm{OUT}}\); Cauchy's integral formula on that circle
gives, for \(|t|\le R_{\mathrm{IN}}\),

\[
|s^{(r)}(t)|\le
\frac{r!\,M_s}{(R_{\mathrm{OUT}}-R_{\mathrm{IN}})^r}
=\frac{r!\,M_s}{0.05^r},
\qquad r=0,\dots,8.
\]

**Code.** `initial_derivative_bounds(M_s)` uses
`gap = R_OUT - R_IN` and returns \(r!M_s/\mathrm{gap}^r\) for
\(r=0,\dots,8\).

## 5. Lemma 3: propagation through \(L\)

Let \(g\) be analytic on a disk and suppose
\(|g^{(j)}|\le G_j\) there for \(j=0,\dots,m\). Then for
\(n=0,\dots,m-2\),

\[
\left|(Lg)^{(n)}\right|
\le
\sum_{i=0}^{n}\binom ni
\left(G_{i+1}G_{n-i+1}+G_iG_{n-i+2}\right),
\qquad
Lg=(g')^2-gg''.
\]

**Proof.** Leibniz gives

\[
(g'g')^{(n)}=\sum_i\binom ni g^{(i+1)}g^{(n-i+1)},
\qquad
(gg'')^{(n)}=\sum_i\binom ni g^{(i)}g^{(n-i+2)},
\]

and the triangle inequality plus \(|a-b|\le|a|+|b|\) gives the claim.
\(\square\)

The new jet has length \(m-1\); four iterations take
\(9\to7\to5\to3\to1\). The final \(G_0\) bounds \(|L^4g|=|f_4|\) on the
disk \(|t|\le R_{\mathrm{IN}}\).

**Code.** `laguerre_derivative_bounds(G)` implements the binomial sum;
`bound_f4_on_disk()` applies it four times and returns
\(M_4=G_0\).

## 6. Lemma 4: Taylor remainder

By Cauchy's estimates, the Taylor coefficients \(a_k=f_4^{(k)}(0)/k!\)
satisfy \(|a_k|\le M_4/R_{\mathrm{IN}}^k\). For \(0\le t\le T\),

\[
\left|f_4(t)-\sum_{k=0}^{K}a_k t^k\right|
\le
\sum_{k>K}M_4\left(\frac{T}{R_{\mathrm{IN}}}\right)^k
=
M_4\frac{(T/R_{\mathrm{IN}})^{K+1}}{1-T/R_{\mathrm{IN}}}.
\]

With \(T/R_{\mathrm{IN}}=0.25\) and \(K=160\), the code reports
`Resto globale = 2.3676e15`.

**Code.** The remainder is computed after the Cauchy coefficient
checks; `certify_local_interval` subtracts it from the lower bound of
the shifted Taylor polynomial on each cell, and
`adaptive_certification` bisects until all leaves are positive.

## 7. Code audit map

| Lemma | Function | Checks in the code |
|---|---|---|
| coefficients | `theta_derivative`, `build_s_coefficients` | recurrence \(Q_k\), `CPOLY` tail, \(a_j=\Phi^{(2j)}(0)/(2j)!\); see `COMPUTATIONAL_METHOD.md` §3–4 |
| 1 | `cauchy_bound_s` | \(A>0\), \(4\rho<\pi/2\), tail ratio \(<1\), sum + tail |
| 2 | `initial_derivative_bounds` | gap \(=R_{\mathrm{OUT}}-R_{\mathrm{IN}}\), \(r\le8\) |
| 3 | `laguerre_derivative_bounds` | binomial sum, jet length \(9\to7\to5\to3\to1\) |
| 4 | remainder block, `certify_local_interval`, `adaptive_certification` | \(T/R_{\mathrm{IN}}<1\), remainder, DFS leaves |

The Taylor coefficients of \(s(t)\) are built by `theta_derivative` and
`build_s_coefficients`: the former evaluates the \(x\)-derivatives of
the theta series and the `CPOLY` tail, the latter forms
\(a_j=\Phi^{(2j)}(0)/(2j)!\). Their derivation (the \(Q_k\) recurrence
and the theta tail) is documented in `COMPUTATIONAL_METHOD.md` §3–4 and
was audited separately from the \(M_4\) majorant; the independent audit
reproduced the theta coefficients and their tail bounds.

The generator also checks, at selected Taylor orders \(k\), that the
actual coefficient contribution \(|a_k|T^k\) is below
\(M_4(T/R_{\mathrm{IN}})^k\); these are diagnostics, not the proof of
Lemma 4.

## 8. What is assumed and what remains

**Assumed.**

- Arb/acb correctness (see `docs/TRUSTED_CORE.md`).
- Evenness of \(\Phi\), analyticity in the strip, and the location of
  the nearest singularity (classical theta facts; not formalized here).
- The code implements the formulas above; this note is the audit map,
  not a machine-checked proof.

**Checked numerically.**

- \(M_s>0\), \(M_4>0\), the four stages are positive, and the exported
  \(M_4\) equals the last stage.
- The adaptive leaves are positive and cover \([0,0.01]\).

**Residual conditions.**

- The v1 audit independently reimplemented Lemma 1, the propagation, the
  Taylor remainder, and the leaves; the delta audit confirmed the
  payloads. This part is no longer pending.
- A formal treatment of the evenness/analyticity step remains open; the
  classical theta facts are assumed.
- The `M4` value is still a computer-assisted bound: the note makes the
  derivation explicit but does not turn it into a hand-checkable proof.
- Arb/acb correctness is part of the trusted computing base.

## 9. Reproduction

```bash
uv run python scripts/certify_f4_near_zero_cover.py \
  > results/logs/2026-12-04_certify_f4_near_zero_cover.log 2>&1
uv run python scripts/check_f4_near_zero_cover.py --tamper
```

The checker verifies the certificate's schema, provenance, \(M_s/M_4\)
fields, leaf ordering/coverage, and tamper rejection. It does **not**
recompute \(M_4\); the generator log and the code audit above are the
link between the number and the lemmas.
