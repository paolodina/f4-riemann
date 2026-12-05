# Paper notation — final

**Status:** final paper notation. The manuscript uses these symbols
consistently; the notation table is `tab:notation` in Section 2, and
the code-name correspondences are identified where they matter, with
the certificate schemas in Appendix F (`app:certificates`). This file
is paper-level documentation, not part of the audited target; the
current audited target is `audit-target-2026-12-04-v2` (commit
`aaaf04c`). Existing code and docs keep their names; the mapping tables
below connect the two.

## 1. Global objects and operators

| Symbol | Meaning |
|---|---|
| \(\Phi(x)\) | Riemann theta kernel, \(\Phi(x)=\sum_{n\ge1}\pi n^2(2\pi n^2e^{4x}-3)e^{5x-\pi n^2e^{4x}}\) |
| \(s(t)\) | \(s(t)=\Phi(\sqrt t)\) |
| \(f_k\) | \(f_0=s\), \(f_{k+1}=L[f_k]\) |
| \(L\) | Laguerre operator on functions: \(L[g]=(g')^2-gg''\) |
| \(T\) | first-order operator on polynomials: \(T[P]=2yP'+(5/2-2y)P\) |
| \(D_t^r\) | exact derivative operator: \(D_t^r=\sum_{j=1}^r c_{r,j}(x)T^j\) |
| \(c_{r,j}(x)\) | \((-1)^{r-j}\dfrac{(2r-j-1)!}{(r-j)!(j-1)!4^{r-j}}x^{-(2r-j)}\) |

Never call \(T\) "\(L\)" in the paper: \(L\) is the nonlinear Laguerre
operator, \(T\) is the first-order operator on the polynomial model.

## 2. Theta series and coefficients

| Symbol | Meaning |
|---|---|
| \(x\) | theta variable, \(t=x^2\) |
| \(y\) | \(y=\pi e^{4x}\) |
| \(q_n\) | \(q_n=\pi n^2e^{4x}=n^2y\) |
| \(s_1\) | \(n=1\) theta term: \(s_1=\pi(2y-3)e^{5x-y}=e^{5x-y}P_1(y)\) |
| \(P_1\) | \(P_1(y)=\pi(2y-3)\) |
| \(P_j\) | \(P_j=T^jP_1\) (polynomial model; code builds these by the recurrence for \(T\)) |
| \(\mathcal{Q}_k(q)\) | theta derivative polynomials: \(\Phi^{(k)}(x)=\sum_n\pi n^2\mathcal{Q}_k(q_n)e^{5x-q_n}\) |
| \(\widehat Q_m(y)\) | dominance quotient: \(s_1^{(m)}(x)=e^{5x-y}\widehat Q_m(y)\) |

The hat distinguishes the dominance quotient \(\widehat Q_m\) from the
theta polynomials \(\mathcal{Q}_k\).

## 3. Regions

| Symbol | Interval | Method |
|---|---|---|
| \(I_0\) | \([0,0.01]\) | \(M_4\) + Taylor at 0 + adaptive bisection |
| \(I_1\) | \([0.01,0.2]\) | compact Taylor–Cauchy + interval AD |
| \(I_2\) | \([0.2,1]\) | shifted numerator + vector propagation |
| \(I_3\) | \([1,\infty)\) | dominance + product rule + uniform tail |

## 4. Perturbation and recurrence

| Symbol | Meaning |
|---|---|
| \(\rho\) | \(\rho=s-s_1\) |
| \(\delta_k\) | \(\delta_k=f_k(s)/f_k(s_1)-1\) |
| \(G_k\) | \(G_k=f_k(s_1)\) |
| \(\mu_k\) | \(\mu_k=-(\log G_k)''>0\) (recurrence denominator) |
| \(\mathsf{M}_k\) | \(\mathsf{M}_k=\sup|1/\mu_k|\) on the chosen disk (vector method) |
| \(E_k\) | propagated error norm for \(\delta_k\) |

The recurrence used throughout is
\[
\delta_{k+1}=2\delta_k+\delta_k^2+
\frac{(\delta_k')^2-(1+\delta_k)\delta_k''}{\mu_k}.
\]

## 5. Near-zero region \(I_0\)

| Symbol | Meaning |
|---|---|
| \(\rho_x\) | \(x\)-disk radius, \(\rho_x=0.30\) (code `RHO_OUT`) |
| \(\rho_{x,\mathrm{in}}\) | inner \(x\)-radius, \(\rho_{x,\mathrm{in}}=0.20\) (code `RHO_IN`) |
| \(R_{\mathrm{out}}\) | \(R_{\mathrm{out}}=\rho_x^2=0.09\) |
| \(R_{\mathrm{in}}\) | \(R_{\mathrm{in}}=\rho_{x,\mathrm{in}}^2=0.04\) |
| \(\mathcal{M}_\Phi\) | bound of \(\Phi\) on \(|x|\le\rho_x\) (code `M_s`) |
| \(\mathcal{M}_4\) | bound of \(f_4\) on \(|t|\le R_{\mathrm{in}}\) (code `M4`) |
| \(N_{\mathrm{Tay}}\) | Taylor degree, \(N_{\mathrm{Tay}}=160\) (code `K`) |
| \(N_\theta\) | theta terms, \(N_\theta=50\) (code `N_THETA`) |
| \(N_{\mathrm{Cauchy}}\) | Cauchy/theta truncation, \(N_{\mathrm{Cauchy}}=100\) (code `N_CAUCHY`) |
| \(T_{\mathrm{nz}}\) | near-zero interval endpoint, \(T_{\mathrm{nz}}=0.01\) (code `T`) |

## 6. Compact region \(I_1\)

| Symbol | Meaning |
|---|---|
| \(h\) | cell half-width, \(h=5\cdot10^{-4}\) |
| \(r_c\) | Cauchy disk radius in \(t\), \(r_c=2\cdot10^{-3}\) (code `r`) |
| \(M_{\mathrm{rect}}\) | bound of \(f_4\) on the complex rectangle (code `M`) |
| \(N_{\mathrm{Tay}}\) | Taylor degree, \(N_{\mathrm{Tay}}=160\) (code `K`) |
| \(N_\theta\) | theta terms, \(N_\theta=40\) (code `n_theta`) |

## 7. Vector region \(I_2\)

| Symbol | Meaning |
|---|---|
| \(N_k\) | shifted numerator, \(f_k(s_1)=e^{a_kx-b_ky}N_k/(d_kx^{m_k})\) |
| \(d_k,m_k\) | denominator constants from the shift |
| \(X_0,Y_0\) | shift point, \(X_0=3/10\), \(Y_0=\pi e^{4X_0}\) |
| \(\varrho\) | vector disk radius, \(\varrho=0.002\) (code `rho`) |
| \(\varrho_2\) | Taylor-model radius, \(\varrho_2=0.004\) (code `rho2`) |
| \(J\) | Cauchy/Taylor order, \(J=80\) |
| \(H_j\) | Taylor coefficients of \(1/\mu_k\), uniformized on the cell |
| \(E_k\) | propagated vector error |
| \(e_0\) | initial vector error |

## 8. Dominance region \(I_3\)

| Symbol | Meaning |
|---|---|
| \(Y_1\) | \(Y_1=\pi e^4\) |
| \(T_{\mathrm{tail}}\) | tail start, \(T_{\mathrm{tail}}=1000\) |
| \(x_0\) | \(x_0=\frac14\log(T_{\mathrm{tail}}/\pi)\) |
| \(C_r\) | pointwise bound for \(|\delta_0^{(r)}|/r!\): \(\le C_re^{-3y}(y/Y_1)^r\) |
| \(PR_r(y)\) | product-rule prefactor: \(\sum_k\binom rk k!C_k(y/Y_1)^k|s_1^{(r-k)}/s_1^{(r)}|\) |
| \(A_j,B_j\) | polynomial bounds for \(T^jP_1\): \(|T^jP_1|\le A_jy^{j+1}\), lower remainder \(\le B_jy^j\) |
| \(U_m,L_r\) | \(Q\)-ratio bounds: \(|Q_m|\le x^{-m}U_my^{m+1}\), \(|Q_r|\ge x^{-r}L_ry^{r+1}\) |
| \(B_{\max}\) | uniform tail prefactor, \(|\delta_r(y)|\le B_{\max}e^{-3y}(\log y)^8\) |
| \(U_S\) | \(S\)-weighted coefficient of \(f_4\) |
| \(\mathcal{K}\) | dominance constant, \(\mathcal{K}=U_SA_{\max}^{16}\) (code `K`) |
| \(U\) | box bound of the \(f_4\) coefficients (code `U`) |
| \(\mathcal{A}\) | absolute-monomial majorant of \(f_4\) (code `A`) |
| \(B_{\mathrm{base}}\) | lower bound for \(f_4(s_1)\) (code `base`) |
| \(N_{4,00}\) | \(N_4(X_0,Y_0)\) |
| \(\varepsilon,\varepsilon_0\) | relative perturbation bounds |

## 9. Certificates and provenance

| Symbol | Meaning |
|---|---|
| \(\mathcal{C}_0\) | `f4_near_zero_cover.json` |
| \(\mathcal{C}_1\) | `f4_compact_001_02.json` |
| \(\mathcal{C}_2\) | `f4_vector_02_1.json` |
| \(\mathcal{C}_3\) | `dominance_constants.json` + `dominance_cover.json` |
| \(\mathrm{sha}(X)\) | canonical SHA-256 of certificate \(X\) |
| \(c_{\mathrm{code}},c_{\mathrm{art}}\) | code commit and artifact commit |

## 10. Code-name mapping and clashes resolved

| Paper | Code / docs | Note |
|---|---|---|
| \(T\) | `T(P)`, `T^jP_1` | first-order operator, **not** the Laguerre \(L\) |
| \(\mathcal{Q}_k\) | `Q[k]` (theta) | theta derivative polynomials |
| \(\widehat Q_m\) | `Q_value`, `Q[r]` (dominance) | dominance quotient |
| \(\mathcal{M}_\Phi\) | `M_S`, `M_s` | theta bound |
| \(\mathcal{M}_4\) | `M4` | near-zero majorant |
| \(\mu_k\) | `M_k` (recurrence) | denominator \(-( \log G_k)''\) |
| \(\mathsf{M}_k\) | `M` (vector) | \(\sup|1/\mu_k|\) |
| \(N_{\mathrm{Tay}}\) | `K` in near-zero/compact | Taylor degree |
| \(\mathcal{K}\) | `K` in dominance constants | \(\mathcal{K}=U_SA_{\max}^{16}\) |
| \(\rho_x,\rho_{x,\mathrm{in}}\) | `RHO_OUT`, `RHO_IN` | \(x\)-radii |
| \(R_{\mathrm{out}},R_{\mathrm{in}}\) | `R_OUT`, `R_IN` | \(t\)-radii |
| \(\varrho,\varrho_2\) | `rho`, `rho2` | vector disks |
| \(r_c\) | `r` (compact) | Cauchy radius |
| \(\mathcal{A}\) | `A` (dominance) | monomial majorant |
| \(A_j\) | `A_j` (polynomial bounds) | not the monomial majorant |
| \(B_{\max}\) | `PR_tail_uniform` | uniform tail prefactor |
| \(B_{\mathrm{base}}\) | `base` | \(f_4(s_1)\) lower bound |

## 11. Rules

1. In the paper, reserve \(L\) for the Laguerre operator and \(T\) for
   the first-order polynomial operator.
2. Do not overload \(K\): use \(N_{\mathrm{Tay}}\) for the Taylor degree
   and \(\mathcal{K}\) for the dominance constant.
3. Distinguish \(\mathcal{M}_\Phi,\mathcal{M}_4,\mu_k,\mathsf{M}_k\);
   the existing code uses `M` for several different objects.
4. Distinguish \(\mathcal{Q}_k\) (theta) from \(\widehat Q_m\)
   (dominance quotient).
5. State the code-name mapping in the appendix; readers should be able
   to move between paper and certificates without guessing.
