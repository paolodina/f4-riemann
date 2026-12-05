# ASYMPTOTIC — positivity of `f4` for large `t` (historical)

> **Status (2026-12-05).** This is a historical document. Sections 1–7
> below summarize the asymptotic derivation developed up to
> 2026-12-03; they are **not** the current proof. The main route became
> the direct `P4` route (§0), which avoids the technical problem of the
> derivatives of `log(1−ρ)`; the logarithmic induction of §§4–5 remains
> an alternative. The current chain is closed:
>
> - `[0,0.01]`: adaptive Taylor–Cauchy (`f4_near_zero_cover.json`);
> - `[0.01,0.2]`: compact certificate (`f4_compact_001_02.json`,
>   minimum lower `5.042783e-46`);
> - `[0.2,1]`: vector certificate (`f4_vector_02_1.json`, maximum
>   `E4=1.989201e-13`);
> - `[1,∞)`: dominance with the complete operator
>   (`dominance_cover.json`, maximum product `2.5239348418e-67`, tail
>   `4.7273098688e-766`).
>
> After REVIEW_05 the dominance proof uses the pointwise bound
> \(C_k e^{-3y}(y/Y_1)^k\), the \(S\)-weighted coefficient \(U_S\), the
> uniform bound \(B_{\max}(\log y)^8\), and the factor
> \((1+\varepsilon)^{15}\) in the tail. See `STATUS.md` §4.18–4.19 and
> the paper. Statements in the historical sections such as “the tail
> remains” or “the compact region remains” are superseded.

## 0. The direct `P4` route (2026-12-03)

The symbolic computation of the \(n=1\) term alone,

\[
s_1(t)=\pi(2y-3)e^{5x-y},
\]

gives a polynomial numerator \(P_4\) for \(f_4(s_1)\). The shift
\(x=X+u\), \(y=Y+z\) with \(X=\sqrt{0.2}\), \(Y=\pi e^{4X}\), produces
736 coefficients; the certificate `f_shift_all_030.json` and its local
predecessor show that all shifted coefficients are positive at
\(X_0=3/10\) (and, historically, at \(0.27\)). Hence
\(f_4(s_1)>0\) on the relevant region, and the tail \(s-s_1\) is
controlled by the compact/vector/dominance certificates.

## 1. Statement of the historical asymptotic lemma

The goal was to prove

\[
f_4(t)>0\qquad t\ge T
\]

for a suitable \(T\). The historical derivation studied the dominant
theta term \(s_1\) and the difference \(\rho=s-s_1\), with the
logarithmic recurrence for \(\delta_k=f_k(s)/f_k(s_1)-1\). The
asymptotic induction was one possible route; it was superseded by the
dominance certificate on \([1,\infty)\).

## 2. Notation

The derivation used:

- \(x=\sqrt t\), \(y=\pi e^{4x}\), \(q_n=n^2y\);
- \(s_1\) for the \(n=1\) theta term, \(\rho=s-s_1\);
- \(\delta_k=f_k(s)/f_k(s_1)-1\);
- \(\mu_k=-(\log f_k(s_1))''\);
- the logarithmic recurrence
  \[
  \delta_{k+1}=2\delta_k+\delta_k^2+
  \frac{(\delta_k')^2-(1+\delta_k)\delta_k''}{\mu_k}.
  \]

## 3. Theta tail (historical outline)

The tail \(n>N\) was bounded by the polynomial majorant
\(|Q_k(y)|\le C_k y^{k+1}\) and the geometric ratio

\[
r_n=\left(\frac{n+1}{n}\right)^{2k+4}e^{-\pi(2n+1)},
\]

giving a bound of the form
\(R_k\le B_{n_0}/(1-r_{n_0})\). The exact-derivative and
monotonicity checks were later certified in `certify_tail_e0.py` and
`certify_f4_local.py`; the current compact and vector certificates use
the refined tail bounds described in the paper.

## 4–5. Logarithmic induction (alternative, historical)

The induction on the logarithms of \(f_k\) used the identity
\(L[g]=-g^2(\log g)''\). For large \(t\), one has
\(\log s\approx5\sqrt t-\pi e^{4\sqrt t}\); if
\(\log f_k\approx-c_k e^{4\sqrt t}\) with \(c_k>0\), then
\(f_{k+1}>0\) and \(c_{k+1}=2c_k\). The derivation required uniform
bounds on the derivatives of \(\log(1-\rho)\), which became the
technical bottleneck. The direct `P4` route and the dominance
certificate avoided it.

## 6. Consequence

The asymptotic route would have given positivity for \(t\ge T\) once
the base case and the induction constants were certified. This is now
achieved by the dominance certificate: for \(t\ge1\),
\(|f_4(s)-f_4(s_1)|<f_4(s_1)\), with the 109-interval finite cover and
the uniform tail \(4.7273098688e-766\).

## 7. Remaining work (historical)

At the time, the remaining work was:

1. certify the compact region `[0.01,0.2]` beyond \(t\approx0.154\);
2. close the tail \(s-s_1\) in the intermediate region `[0.2,1]`;
3. prove the large-\(t\) dominance with explicit constants.

All three are now closed by `f4_compact_001_02.json`,
`f4_vector_02_1.json`, and `dominance_cover.json`. The current
documentation is `STATUS.md` and the paper; this file is kept as a
record of the alternative route.
