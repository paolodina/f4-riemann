# STATUS — consolidated state of the project

**Date:** 2026-12-05
**Nature:** snapshot of the current state. It does not replace
`MATHEMATICS.md`, `COMPUTATIONAL_METHOD.md`, or `OPEN_ISSUES.md`; it
links them and records what has been verified, what is assumed, and
what is missing. It was built by consolidating the existing documents,
a reading check of scripts and CSV files, and — since 2026-12-03 — the
reproduction of the main runs, the verification of Sra's paper, and a
direct evaluation of `f4`.

Legend:

- **[R]** reported in documents or scripts, not reproduced in this session.
- **[V]** verified by reading, against data, or by reproduction.
- **[A]** assumed, or dependent on an unverified majorant.
- **[M]** missing.

> **Update 2026-12-04/05 (after REVIEW_05 and the audits).** The
> operational state is in the certificates: \([0,0.01]\) in
> `f4_near_zero_cover.json` (8 adaptive leaves,
> \(M_4=1.5171716740070136\cdot10^{112}\), derivation in
> `docs/M4_DERIVATION.md`); \([0.01,0.2]\) in
> `f4_compact_001_02.json` (190 cells, minimum lower bound
> \(5.042783\cdot10^{-46}\), \(K=160\), \(r=0.002\)); \([0.2,1]\) in
> `f4_vector_02_1.json` (800 cells, maximum
> \(E_4=1.989201\cdot10^{-13}\)); \([1,\infty)\) in
> `dominance_cover.json` (109 intervals, maximum product
> \(2.5239348418\cdot10^{-67}\), tail \(4.7273098688\cdot10^{-766}\)),
> with the product rule for \(C_r\) in the form
> \(C_k e^{-3y}(y/Y_1)^k\), the uniform bound
> \(B_{\max}(\log y)^8\), the \(S\)-weighted coefficient \(U_S\), and
> the factor \((1+\varepsilon)^{15}\). The v1 and delta audits are
> closed with the verdict “proof survives with conditions”; the audited
> target is `audit-target-2026-12-04-v2` (peeled `aaaf04c`) and the
> release is `v0.1.1`. `MANIFEST.json` v1.1 records six current
> artifacts, artifact commits, and scope. The paper is complete
> (40 pages, English) and released as `paper-v1.0`, archived on Zenodo
> under DOI
> [10.5281/zenodo.24867333](https://doi.org/10.5281/zenodo.24867333).
> Sections §4.15–§4.17 describe intermediate states and are partly
> superseded; details are in
> `checkpoints/44_review_04_risolta.md` and in the audit reports under
> `docs/audit/`.

---

## 1. Objective

Prove

\[
f_4(t)>0\qquad\forall t\ge0,
\]

with

\[
s(t)=\Phi(\sqrt t),\qquad f_0=s,\qquad f_{k+1}=L[f_k],\qquad L[g]=(g')^2-gg''.
\]

Definitions and formulas: `MATHEMATICS.md`.

**RH.** The project contains no theorem `f4>0 ⟹ RH`; `MATHEMATICS.md §9`,
`HANDOFF.md §5`, and `OPEN_ISSUES.md §16` state this explicitly. The
research concerns a sign-regularity property of the kernel; it is not a
proof of the Riemann Hypothesis.

**External context (2026-12-04).** A proof of RH was announced and
formalized in Lean 4 (L. Alpöge with Claude, 20 November 2026) and
declared verified by Lean FRO/Mathlib; the community is still
discussing its scope and readability, and no complete prose exposition
exists. This **does not** change the local work: `f4>0` remains an
independent problem, and no bridge `f4>0 ⟹ RH` is known. External
sources, not verified in this repository:
[Wikipedia](https://en.wikipedia.org/wiki/Alp%C3%B6ge%27s_proof_of_the_Riemann_hypothesis),
[Lean community blog](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/).

**Strategic objective (clarification 2026-12-04).** The final goal
remains a proof of RH (true or false) that is as readable, compact, and
non-hermetic as possible. `f4>0` is an independent subgoal, not a
proved bridge. If no bridge emerges after `f4`, we will change the
route, not the objective.

---

## 2. Inventory

### 2.1 Documents

| File | Role | Notes |
|---|---|---|
| `HANDOFF.md` | handoff from the ChatGPT session | declares itself partial; historical |
| `MATHEMATICS.md` | definitions, recurrences, formulas | analytic reference |
| `COMPUTATIONAL_METHOD.md` | method, parameters, majorants | computational reference |
| `OPEN_ISSUES.md` | roadmap and completion criteria | historical; audit now closed |
| `PROOF_STRUCTURE.md` | editorial structure of the proof | preliminary planning; historical |
| `STATUS.md` | this document | consolidated state |
| `ASYMPTOTIC.md` | historical asymptotic lemma for `t≥0.2` | base constants verified; fixed point closed by later certificates |
| `provenance/2026-12-03_chatgpt_qa.md` | ChatGPT session answers, first round | provenance |
| `provenance/2026-12-03_chatgpt_qa_2.md` | ChatGPT session answers, second round | formulas, errata, bibliography |

### 2.2 Scripts

| File | Role | Main parameters | State |
|---|---|---|---|
| `scripts/certify_f4_full_interval.py` | certification on `[0,0.01]`: global Taylor at 0, Cauchy remainder, adaptive bisection | `dps=800`, `K=160`, `N_THETA=50`, `N_CAUCHY=100`, `RHO_IN=0.20`, `RHO_OUT=0.30` | **[V]** run 2026-12-03; log in `results/logs/` |
| `scripts/certify_f4_near_zero_cover.py` | instrumented copy: exports leaves, `M_s`, `M_4`, stages, provenance | same parameters | **[V]** 2026-12-04; 8 leaves, \(M_4=1.5172e112\) |
| `scripts/check_f4_near_zero_cover.py` | checks schema/hash/provenance, contiguous leaves, `M_s/M_4` | `--tamper` | **[V]** 2026-12-04; coverage `[0,0.01]`, tamper ok |
| `scripts/certify_f4_near_zero.py` | certification on `[0,0.0005]` | `dps=300`, `K=50`, `DELTA=5e-4`, `N_THETA=20` | **[V]** run 2026-12-03; log in `results/logs/` |
| `scripts/certify_m0_complex_bound.py` | `M0` on `|t|≤0.08` and propagation `0.08→0.04` with `d=0.01` | `dps=120`, 50 terms | **[V]** run 2026-12-03; `M4=4.45215307477032e117` |
| `scripts/audit_direct_eval.py` | direct evaluation of `f1..f4` and `W1..W5` at a point `t` from the theta series | `dps=300`, `N_THETA=30`, `MAX_DERIV=8` | **[V]** new 2026-12-03; numerical check, not certified |
| `scripts/archive/check_asymptotic_constants.py` | base constants of the asymptotic lemma at `T=0.2` (historical alternative) | `dps=120` | **[V]** new 2026-12-03; archived |
| `scripts/export_p4_shift.py` | generates the shifted coefficients of `P4` (SymPy) | — | **[V]** 2026-12-04; hash `be8f64d4…` |
| `scripts/verify_p4_shift.py` | verifies the certificate from the JSON coefficients (Arb only) | `dps=220` | **[V]** 2026-12-04; 736 coefficients, minimum `4.135e19` |
| `scripts/asymptotic_p4.py` | symbolic computation of `f4(s1)` and diagnostic table | SymPy | **[V]** reproduces the 2026-12-03 log |
| `scripts/check_tail_ratios.py` | ratios `|ρ^(r)|/|s1^(r)|` from the theta series | `dps=300`, `N_THETA=40` | **[V]** 2026-12-04; max `2.556e-18` at `t=0.2` |
| `scripts/verify_tail_ratios.py` | interval bound of the ratios on `[0.2,1]` | target `1e-15` | **[V]** 553 intervals, max `3.489e-18` |
| `scripts/perturbation_bound.py` | gradient/Hessian AD of `f4` on a box; perturbative estimate | `EPS=1e-15` | **[V]** first order `≤9.51e-6` |
| `scripts/tail_propagation.py` | diagnostic of `δ_k=f_k(s)/f_k(s1)−1` and norms `E_k` | `dps=300`, `N_THETA=40`, `PREC=16` | **[V]** 2026-12-04; `E_0=1.81e-9`, `E_4=7.93e-16` at `t=0.2` |
| `scripts/verify_tail_recurrence.py` | coefficient-by-coefficient check of the recurrence for `δ_k`, with `M_k` as a series | `dps=300`, `N_THETA=40`, `PREC=20` | **[V]** 2026-12-04; relative discrepancy `<1e-295` at `t=0.2` |
| `scripts/tail_e0_bound.py` | uniform bound of `E_0` on `[0.2,1]` with exact operator and theta tail | SymPy + mpmath, `dps=80` | **[V]** 2026-12-04; `E_0≤1.53e-6`; operator/series check `1.3e-18` |
| `scripts/verify_operator_coefficients.py` | exact symbolic verification of the closed form of `c_{r,j}` | SymPy, `r≤8` | **[V]** 2026-12-04; closed form and recurrence verified |
| `scripts/certify_tail_e0.py` | Arb certificate of the uniform bound `E_0` on `[0.2,1]`, with degree and `b>0` assertions | `dps=250`, `N_MAX=7`, exact tail | **[V]** 2026-12-04; `E_0≤1.532e-6`, tail `n>7 <1e-485` |
| `scripts/check_m0_s6.py` | diagnostic of `M_0` and the constants `S_r^(0)` | `dps=300`, `PREC=14` | **[V]** 2026-12-04; `S_6` from `8.70` (`t=0.2`) to `0.27` (`t=1`) |
| `scripts/certify_m0_s6.py` | uniform certificate of `S_r^(0)` on `[0.2,1]` via complex `acb` Cauchy | `dps=100`, 14 disks, `r_eff=0.12` | **[V]** 2026-12-04; `S_6≤4963`, `E_1≤7.61e-3<1` |
| `scripts/certify_local.py` | local chain `E_0→…→E_4` on one cell, with complex series and `acb` disks | `dps=120`, order 8, 11 disks on `[0.5,1]` | **[V]** 2026-12-04; `E_4≤1.74e-45` on `[0.5,1]` |
| `scripts/check_tail_cover.py` | integrity assembler of the `[0.2,1]` cover | JSON with 31 cells | **[V]** 2026-12-04; gap-free cover, maximum `E_4=2.986903e-2` |
| `scripts/check_p4_shift_local.py` | local shift of `N` and positivity check | `X0=27/100`, Arb `dps=200` | **[V]** 2026-12-04; 736 positive coefficients, minimum `1492` |
| `scripts/export_p4_shift_local.py` | exports the local shift to JSON (`p4-shift-local` v1.0) | `--x0 27/100` | **[V]** 2026-12-04; SHA-256 `5a2bb709…` |
| `scripts/certify_f4_compact.py` | direct local certificate `f4(s)>0`: Taylor + Cauchy | `h=5e-4`, `r=2e-3`, `K=160`, `N=40` | **[V]** 2026-12-04; 190 cells on `[0.01,0.2]`, minimum `5.0427829e-46`; audited v0.1.1 |
| `scripts/certify_f4_local.py` | series/Taylor--Cauchy helpers imported by the compact and vector generators; historical direct local chain | `dps=220` | **[V]** imported by the current generators; audited through the compact and vector certificates |
| `scripts/check_f4_compact.py` | assembler of the `[0.01,0.2]` cover | JSON with 190 cells | **[V]** 2026-12-04; gap-free cover |
| `scripts/certify_dominance_constants.py` | certified constants `C_r`, `PR_r`, `B_max`, `U_S`, `K` for `t≥1` | SymPy + Arb, `dps=200` | **[V]** 2026-12-04; audited v0.1.1 |
| `scripts/certify_dominance_t.py` | dominance `|f4(s)-f4(s1)|<f4(s1)` for `t≥1` | 109 intervals, `y≥1000` | **[V]** 2026-12-04; max product `2.5239348418e-67`, tail `4.7273098688e-766`; audited |
| `scripts/check_dominance.py` | M1–M3 verification of the dominance certificate | JSON, `dps=200`, `--tamper` | **[V]** 2026-12-04; 109 intervals, monotonicity, directional margins, tamper |
| `scripts/build_manifest.py` | artifact manifest with artifact commits and scope | `MANIFEST.json` v1.1 | **[V]** 2026-12-04; 6 current artifacts + 3 historical |
| `scripts/verify_p4_shift_local.py` | verifies the local shift from JSON with Arb only | `dps=200` | **[V]** 2026-12-04; 0 non-positive in 0.08 s |
| `scripts/archive/scan_f4_positive.py` | scan `[0.0005,0.01]`, step `1e-6`, 9500 intervals; writes CSV | `dps=150`, `N_TAYLOR=50`, `M_TERMS=12`, `R_TAYLOR=0.02`, `M4_BOUND=4.453e117` | **[A]** archived; depends on `M4_BOUND`; `rlo` bug (corrected copy below) |
| `scripts/scan_f4_positive_fixed.py` | corrected copy of the scan (`rhi`/`rlo`), parametric output | same parameters, `--limit` for tests | **[V]** 2026-12-04; 9500/9500 certified; CSV identical at printed precision |
| `scripts/archive/fa.py` | prototype: single interval, Taylor and fifth-derivative bound via `T_interval` | `N=4` | **[R]** archived, outside the chain |
| `scripts/archive/f4_foo.py` | predecessor of `certify_f4_full_interval.py` | `dps=800`, `K=160`, `N_THETA=20` | **[R]** archived |
| `scripts/archive/f4_0.py` | pointwise certification of `f4(0)` and diagnostics | `J_MAX=12`, 12 terms | **[R]** archived |

### 2.3 Results

| File | Rows | Content | State |
|---|---:|---|---|
| `results/f4_scan_verified_0005_001.csv` | 9500 | scan `[0.0005,0.01]`, all `CONDITIONALLY_CERTIFIED`, min lower `1.250493e28`; run with `M4 ≈ 4.45215e117` | **[V]** structure; **[A]** `M4` |
| `results/f4_scan_verified_fixed_0005_001.csv` | 9500 | rerun with corrected `rhi`/`rlo`; same statuses and printed fields | **[V]** 2026-12-04; **[A]** `M4` |
| `results/f4_taylor_cauchy_0005_001.csv` | 9500 | same columns and statistics, except `lower/upper/remainder`; run with implicit `M4 ≈ 1.51771e112` | **[V]** structure; **[A]** `M4` |
| `results/f4_scan.csv` | 1 | `[1e-6,1.0001e-6]`, `NOT_CERTIFIED`, lower ≈ `-3.0e120`, remainder ≈ `3.0e120` | **[V]** failed attempt |
| `results/f4_scan_0005_001.csv` | 1 | `[5e-4,5.01e-4]`, `NOT_CERTIFIED`, lower ≈ `-4.8e68`, remainder ≈ `4.8e68` | **[V]** failed attempt |

The direct-evaluation logs are in
`results/logs/2026-12-03_audit_direct_eval_{grid,fine,magnitudes}.log`.
The asymptotic-lemma constants are in
`results/logs/2026-12-03_asymptotic_constants_T0.2.log`.
The `P4` certificate is in `results/logs/2026-12-04_verify_p4_shift.log`.
The 736 exact shifted coefficients are in
`results/certificates/p4_shift_coefficients.json` (schema
`p4-shift-coefficients` v1.0, SHA-256
`be8f64d4a5b5a2e9bd354257fd7e20b2e2561f5d032cc6726f58ebc2181f95d2`);
the file-based verification (0.41 s) is in
`results/logs/2026-12-04_verify_p4_shift_from_file.log`.

### 2.4 Missing

- **[M]** source, method, and CSV of the `[0.01,0.2]` scan: not
  recoverable; the claim is downgraded to unsupported. It was later
  replaced by the compact certificate `f4_compact_001_02.json`.
- **[M]** complete export of the ChatGPT conversation; the answers to
  the provenance questions are in
  `docs/provenance/2026-12-03_chatgpt_qa.md`.
- **[M]** stdout of runs before 2026-12-03; the 2026-12-03 logs are in
  `results/logs/`.
- **[resolved 2026-12-04]** certificate of `f4>0` beyond `[0,0.01]`:
  covered by `f4_compact_001_02.json`, `f4_vector_02_1.json`, and
  `dominance_cover.json`; the independent audit is now closed (v0.1.1).
- **[M]** the top-level `fa.py` and `src/fa/` cited by `HANDOFF` are not
  present; `scripts/archive/fa.py` is a different prototype and remains
  archived. The original sources of the old package exist in `/tmp/fa`.

---

## 3. Computational results: reported and reproduced

| Region | Method | Parameters | Result | State |
|---|---|---|---|---|
| `[0, 0.0005]` | Taylor + Cauchy | `K=50`, `N_THETA=20`, `dps=300` | lower `≈ 3.901919e30` | **[V]** reproduced 2026-12-03 (historical) |
| `[0.0005, 0.01]` | Taylor–Cauchy scan, 9500 intervals | `N_TAYLOR=50`, `M_TERMS=12`, `R_TAYLOR=0.02` | all conditionally certified; min lower `≈ 1.250493e28` | **[A]** `M4_BOUND`; CSV not rerun (historical) |
| `[0, 0.01]` | global Taylor + Cauchy + bisection, exported leaves | `K=160`, `N_THETA=50`, `dps=800` | 15 processed, 8 leaves, 0 failures; remainder `≈ 2.3676e15`; min lower `≈ 9.890567e27` | **[V]** certificate exported; `M_4` audited (v0.1.1) |
| `[0.01, 0.2]` | 190 cells, Taylor + Cauchy, rectangle majorant, `K=160` | `h=5e-4`, `r=2e-3`, `N=40` | min lower `5.0427829e-46` | **[V]** certificate; audited v0.1.1 |
| `[0.2, 1]` | shifted vector propagation | 800 cells | max `E4=1.989201e-13` | **[V]** certificate; audited v0.1.1 |
| `[1, +∞)` | dominance of the `n=1` term | 109 intervals + tail | max product `2.5239348418e-67`, tail `4.7273098688e-766` | **[V]** certificate; audited v0.1.1 |
| `[0, +∞)` | union of the four regions | — | `f4(s)>0` | **computer-assisted; audited v0.1.1 with residual conditions** |

Reference values from the main script: `M_s ≈ 2929.156422`,
`M4 ≈ 1.5171716740070136e112`, `T/R_IN = 0.25`.

Direct evaluation (not certified, §4.13): `f4>0` at all sampled points
between `0.0005` and `10`.

---

## 4. Verification record (2026-12-03 onwards)

### 4.1 Large CSV files [V]

The interval centres exported by Arb were parsed and, for both
9500-row files:

- 9500 rows, indices present;
- first `A = 5e-4`, last `B = 0.01`;
- no gaps: `A_i = B_{i-1}` within `1e-60`;
- all rows have status `CONDITIONALLY_CERTIFIED`;
- min lower `1.250493e28`, consistent with `f4(0.01) ≈ 1.2504935822e28`.

The two files differ **only** in `lower`, `upper`, and `remainder`;
`index`, `A`, `B`, `center_value`, `variation`, and `status` are
identical. The ratio of remainders is constant (`2.933465085639e5`),
consistent with the ratio of the two `M4` values
(`4.452153e117 / 1.517711e112 ≈ 2.9335e5`). They are not two
independent certificates: they are two runs of the same scan with
different majorants. `f4_scan_verified_0005_001.csv` uses the coarser
`M4` (`≈ 4.45215e117`); `f4_taylor_cauchy_0005_001.csv` uses the
tighter one (implicit `M4 ≈ 1.51771e112`).

### 4.2 Small CSV files [V]

Both contain one row, `NOT_CERTIFIED`, with negative lower bound and
remainder of order `1e68–1e120`: failed attempts kept as provenance,
not as evidence.

### 4.3 Adaptive certification coverage [V: code inspection]

`adaptive_certification` performs a DFS of `[0,T]`: if no interval
fails, the certified leaves partition `[0,T]`. Coverage is therefore
correct by construction. The issue was auditability: the leaves were
not exported. The current instrumented copy exports them.

### 4.4 `M_s` and `M4` [V: run 2026-12-03; audited 2026-12-04]

- `M_s = 2929.156422384…` reproduced by
  `certify_f4_full_interval.py` and `certify_f4_near_zero.py` with
  `ρ=0.3`. **[V]**
- `certify_m0_complex_bound.py`: `M0 = 1431.312467…`,
  `M1 = 6.145966137782152e10`, `M2 = 1.1331869930e26`,
  `M3 = 3.8523382833e56`, `M4 = 4.45215307477032e117` on `|z|≤0.04`.
  The reported `4.453e117` is rounded. **[V]**
- `certify_f4_full_interval.py` (and `certify_f4_near_zero.py`)
  produce `M4 = 1.5171716740070136e112` on the same disk `|t|≤0.04`,
  with a tighter chain (initial majorants with `gap=0.05`,
  propagation `9→7→5→3→1`). **[V]**
- Both values are plausible and have different origins; the difference
  between the two CSV files matches this factor (§4.1). **[V]**
- The *mathematical validity* of the derivation is no longer only
  numerical: the v1 audit independently reimplemented the majorant,
  the Taylor remainder, and the leaves, and the delta audit confirmed
  the payloads. The analytic inputs (evenness, analyticity strip) remain
  classical facts assumed but not formalized. **[V with conditions]**

### 4.5 `rlo` rigor bug [V]

In `scripts/archive/scan_f4_positive.py:160` (and in
`scripts/archive/fa.py:125`), `compute_tail` used

```python
rlo ** (ell - 2 * k)
```

for every exponent. For `ell - 2k > 0` one needs `rhi`; for
`ell - 2k < 0`, `rlo`. It is numerically negligible (`T` is an interval
of width about `1e-150`), but the estimate is not a rigorous upper
bound.

**Fix 2026-12-04.** `scripts/scan_f4_positive_fixed.py` uses `rhi` for
positive exponents and `rlo` for negative ones. The full rerun (9500
intervals) certifies all intervals; the CSV
`results/f4_scan_verified_fixed_0005_001.csv` matches
`results/f4_scan_verified_0005_001.csv` field by field at printed
precision (min lower `1.250493e28`). It remains conditional on
`M4_BOUND` and is not part of the final `[0,0.01]` chain, which is
covered by `certify_f4_near_zero_cover.py`.

### 4.6 Limit of the complex majorant [V]

The majorant \(M_\Phi(\rho)\) requires \(4\rho<\pi/2\), i.e.
\(\rho<\pi/8\approx0.3927\) and \(|t|<\pi^2/64\approx0.1542\). Note:
\(A(\rho)=e^{-4\rho}\cos(4\rho)>0\) alone is **not** equivalent to
\(\rho<\pi/8\): \(A\) is also positive for \(3\pi/8<\rho<5\pi/8\), where
the inequality \(\Re(e^{4z})\ge e^{-4\rho}\cos(4\rho)\) fails. The code
now checks \(4\rho<\pi/2\) explicitly; the current runs use
\(\rho\le0.3\), inside the valid range.

Therefore a global bound centered at 0 cannot be used on `[0.01,0.2]`
beyond \(t\approx0.1542\): a local argument per centre, or a direct
interval evaluation of `Φ^(k)` on intervals in `x`, is required. The
compact certificate uses the local Taylor–Cauchy method.

### 4.7 `N_THETA = 20` in `certify_f4_near_zero.py` [V, run]

The main script moved to `N_THETA=50` because with 20 the tail was too
wide at high orders. `certify_f4_near_zero.py` still uses 20 and stops
at `k=116` instead of 336. Run on 2026-12-03: `POSITIVITY CERTIFIED`
on `[0,0.0005]` with lower `3.901919248920385e30`, remainder
`1.3455761626e15`, `M4=1.5171716740070136e112`. With these parameters
the tail bound is sufficient; the detailed diagnostics remain to be
formalized.

### 4.8 Packaging [V, resolved 2026-12-03]

`pyproject.toml` declared `build-system = uv_build` and
`[project.scripts] fa = "fa:main"`, but `src/fa` does not exist in the
repository; the `.venv` contained an editable install pointing to
`/tmp/fa`. Decision: **virtual project**. `[build-system]` and
`[project.scripts]` were removed; `uv.lock` was regenerated
(`source = { virtual = "." }`) and `.venv` realigned with `uv sync`,
removing the residual `fa` package. Scripts run with
`.venv/bin/python`; the main scripts depend on `python-flint`, while
`export_p4_shift.py`, `asymptotic_p4.py`, and `perturbation_bound.py`
also require SymPy (development dependency); `verify_p4_shift.py` uses
only `python-flint`.

Note: in the current shell `VIRTUAL_ENV` may point to `/tmp/fa/.venv`;
uv ignores it. Use the explicit path `.venv/bin/python`.

### 4.9 Sra reference [V, verified against the source]

The preprint exists and has been read:

- S. Sra, *Sharp order-four sign regularity of a Jacobi theta kernel*,
  v1, 10 October 2026, 11 pp., identifier `hexagon:2610.00721v1`,
  <https://suvrit.github.io/papers/csordas/>. No arXiv/DOI on the page.

Verified content:

- the paper's `Φ` is exactly equation (1.1) of the project;
- `H(z)=∫_0^∞ Φ(t)cos(zt)dt = Ξ(z/2)/8`, with `Ξ(z)=ξ(1/2+iz)`;
- `s(t)=Φ(√t)`, `f=s'²−ss''`, Hankel kernel `K(x,y)=Φ(√(x+y))`;
- **Theorem 1.1**: `W1>0`, `W2<0`, `W3<0`, `W4>0` for `t≥0` (under
  Assumption 1.5, an interval-arithmetic trust model); the kernel is
  strictly reverse-regular up to order four, but **not RR5**:
  `W5[s](10⁻²)<0`;
- **Corollary 4.1**: `L(s)`, `L²(s)`, `L³(s)>0`, i.e. `f1,f2,f3>0`.
  **The paper does not treat `f4`**;
- method: exact polynomial estimates for `t≥1` and interval arithmetic
  on `[0,1]`; order four is sharp.

### 4.10 Reproduction of the main runs (2026-12-03) [V]

| Script | Result | Time | Log |
|---|---|---|---|
| `certify_m0_complex_bound.py` | `M0=1431.312467…`, `M4=4.45215307477032e117` | 0.03 s | `results/logs/2026-12-03_certify_m0_complex_bound.log` |
| `certify_f4_near_zero.py` | `POSITIVITY CERTIFIED` on `[0,0.0005]`, lower `3.9019192489e30` | 0.14 s | `results/logs/2026-12-03_certify_f4_near_zero.log` |
| `certify_f4_full_interval.py` | `POSITIVITY CERTIFIED ON [0,0.01]`, 15 processed / 8 certified / 0 failed, min lower `9.8905673426e27` | 6.7 s | `results/logs/2026-12-03_certify_f4_full_interval.log` |

The reproduction confirms that the unmodified scripts produce the
reported values. It did not replace the mathematical audit; that audit
was later performed on the frozen targets (v1 and delta).

### 4.11 ChatGPT session (2026-12-03)

The raw answers are in `docs/provenance/2026-12-03_chatgpt_qa.md`.
Highlights:

- **[CONVO] NO BRIDGE** between `f4>0` and RH. The final objective
  remains global `f4>0`; the Laguerre–Pólya relation is context only.
- **[M] `[0.01,0.2]` unsupported.** The session did not recall the
  script, method, parameters, `M4`, lower bound, or how `t>0.154` was
  handled. The claim was downgraded and later replaced by the compact
  certificate.
- **`M4=4.453e117`**: the session did not identify its origin; it was
  locally traced to `certify_m0_complex_bound.py` (§4.4).
- **Sra 2026**: the session provided no DOI, arXiv, or literal
  statement; the preprint was later found and verified externally
  (§4.9).
- **Failed attempts**: the only documented one is the `N_THETA=20`
  problem; no point with `f4<0` was found.
- **Tail `t→∞`**: no proof, no partial lemma at the time.
- **Scripts/output**: no further canonical version; repository files
  were byte-identical to `/tmp/fa` (§4.12).

Second round (2026-12-03): no new formulas beyond the documents; the
sign-regularity → `f1,f2,f3` step was not documented in the
conversation but is verified in Sra's paper (§4.9). Raw answers in
`docs/provenance/2026-12-03_chatgpt_qa_2.md`.

### 4.12 File provenance [V]

All scripts and CSV files of the repository were byte-identical to the
original copies in `/tmp/fa` (sha256) at the time of the check. No
versions were lost in the transfer; however, the `[0.01,0.2]` script
never existed, which is why that claim was downgraded.

### 4.13 Direct evaluation of `f4` (2026-12-03) [V: numerical evidence]

`scripts/audit_direct_eval.py` evaluates `Φ^(l)(√t)` from the theta
series, applies the chain rule, and computes `L^k(s)` and the
Wronskians, without using the Taylor series at 0. Parameters:
`dps=300`, `N_THETA=30`, `MAX_DERIV=8`.

Selected points (`results/logs/2026-12-03_audit_direct_eval_magnitudes.log`):

| t | f4 (mid) | sign |
|---:|---:|---|
| 0.01 | `1.2504935822e28` | POS |
| 0.10 | `1.2066161703e-1` | POS |
| 0.11 | `1.7498962735e-5` | POS |
| 0.20 | `1.3082863667e-45` | POS |
| 0.50 | `2.9190320317e-265` | POS |
| 1 | `2.1715486955e-1065` | POS |
| 2 | `1.7983944191e-6089` | POS |
| 5 | `1.0023572349e-167075` | POS |
| 10 | `2.7683502741e-6799448` | POS |

All sampled points (`0.0005`–`10`) are positive. The value at `t=0.01`
matches `f4(0.01)=1.2504935822e28` from the project certificate. The
function then decays super-exponentially; the infimum on `[0,∞)` appears
to be `0`, not attained.

Consistency checks with the paper: at `t=0.01`, `W5[s]<0` and
`(log W4)''>0`; the identity `(log W4)'' = W3·W5/W4²` was verified
numerically in an unsaved session and should be added to a script/log.
The failure at order five **does not** contradict `f4>0`:
sign regularity stops at `f3`, while `f4` remains positive. Positivity
of `f4` is not a consequence of the kernel's sign-regularity hierarchy;
it requires a different argument.

The direct evaluation is a numerical check, not a formal certificate: it
does not include a rigorous bound of the theta tail.

### 4.14 `P4` certificate (2026-12-04) [V: computer-assisted]

The numerator `N` of `P4`, shifted in `x=X+u`, `y=Y+z` with `X=√0.2`,
`Y=πe^{4X}`, has 736 coefficients in `u,z`. `scripts/export_p4_shift.py`
generates the file; `scripts/verify_p4_shift.py` (`dps=220`) verifies
that all Arb lower bounds are strictly positive; the minimum is
`4.135e19`. Hence `N>0` for `x≥X`, `y≥Y`; since
`y(x)=πe^{4x}≥Y`, `P4(x,y(x))>0` for every `x≥X`. It follows that
`f4(s_1)(t)>0` for every `t≥0.2`.

Reproducibility: the 736 shifted coefficients are exported to
`results/certificates/p4_shift_coefficients.json` (6.5 MB, schema
`p4-shift-coefficients` v1.0, SHA-256 `be8f64d4…`).
`scripts/verify_p4_shift.py --coefficients` checks schema and hash
before Arb and reproduces the certificate in 0.41 s (log
`results/logs/2026-12-04_verify_p4_shift_from_file.log`).

The tail `s−s_1` remained: derivatives of `ε` up to order 8 had to be
bounded. **[closed 2026-12-04]** The tail is now covered by the
dominance certificate `dominance_cover.json` (109 intervals, tail
`4.7273e-766`); this paragraph describes the 2026-12-03 plan and is
historical.

### 4.15 Tail bounds (2026-12-04) [V: partial, historical]

- `scripts/verify_tail_ratios.py` certifies on `[0.2,1]` (553
  intervals, step `1e-3`) that `|ρ^(r)|/|s1^(r)| ≤ 1e-15` for `r=0..8`;
  maximum `3.489e-18`.
- Amplification measured on `f4`:
  `|f4(s)−f4(s1)|/|f4(s1)| ≤ 7.93e-16` at `t=0.2`, `1.1e-35` at
  `0.36`, `1.4e-211` at `1`.
- `scripts/perturbation_bound.py` (AD, ε=1e-15, interval box covering
  the segment `s1→s`): first-order relative bound `≤9.51e-6` (maximum
  at `t=1`), second order `≤1.00e-13` on the grid `t=0.2..1`.
- `scripts/tail_propagation.py` (diagnostic, 2026-12-04): with
  `δ_k=f_k(s)/f_k(s1)−1` and `E_k=max_{r≤8−2k}|δ_k^(r)|/r!`, at
  `t=0.2` `E_0=1.81e-9`, `E_1=5.35e-10`, `E_2=4.20e-11`,
  `E_3=6.44e-13`, `E_4=7.93e-16`; for `t≥0.2` the norms decrease
  rapidly.
- `scripts/verify_tail_recurrence.py` compares `δ_{k+1}` with the
  right-hand side of the recurrence, with `M_k` as a series: at `t=0.2`
  the maximum relative discrepancy is `<1e-295` (worst case `k=0`,
  `r=0`).
- `scripts/tail_e0_bound.py` (2026-12-04): uniform bound
  `E_0≤1.53e-6` on `[0.2,1]`, tail `n≥3` included (`2.3e-43` at
  `r=8`). It uses the exact operator `D_t^8=Σ c_{8,j}L^j`; for every
  `n,j`, `T_n^jR_n=P/Q` with `deg P−deg Q=j`, and `j/(n²−1)<Y` gives
  monotonicity in `y`. Operator vs direct series check: relative
  difference `1.3e-18`.
- `scripts/certify_tail_e0.py` (Arb, `dps=250`): certifies
  `E_0≤1.532129398e-6` on `[0.2,1]`, interval width `2.9e-256`, tail
  `n>7 <1e-485` (explicit derivatives of `R_n`, expansion of `L_0^j`,
  and monotonicity assertions for every `(j,m,n)`). It checks the
  relative degree `j`, `b_{n,j}>0`, and the algebraic construction of
  the majorant.
- `scripts/check_m0_s6.py` (diagnostic): with the explicit formula of
  `M_0`, `S_6^(0)` decreases from `8.70` (`t=0.2`) to `0.27` (`t=1`);
  `S_4^(0)` from `0.74` to `0.13`. First step `E_0→E_1`: linear
  `≤1.64e-5`, quadratic `≈2.3e-9` (including the `δ_0 h δ_0''` term).
- `scripts/certify_m0_s6.py` (2026-12-04): complex `acb` Cauchy.
  14 disks of radius `0.155` on `[0.2,1]`, `M_0≠0`, inner radius
  `0.12`; `S_6^(0)≤4963`, `S_4^(0)≤71.4`, `S_2^(0)≤1.02`. Hence
  `E_1(r)` computed for every `r≤6`, maximum at `r=6`:
  `E_1≤(2+S_6)E_0+1.35e-8≈7.61e-3<1`: **first step certified**.
- `scripts/certify_local.py` (2026-12-04): complete local chain on
  `[0.5,1]` with a complex series of order 8 and 11 `acb` disks:
  `E_1≤7.93e-48`, `E_2≤3.89e-46`, `E_3≤8.70e-46`, `E_4≤1.74e-45`.
  Hence `f_4(s)>0` on `[0.5,1]` (the easy cell).
- Decisive cell `[0.2,0.21]` (2026-12-04): one disk centered at `0.205`,
  `r_big=0.2`, `r_eff=0.19`; `E_1≤6.47e-4`, `E_2≤6.21e-3`,
  `E_3≤1.45e-2`, `E_4≤2.99e-2<1`. Hence `f_4(s)>0` there too, with
  margin `≈33`.
- **Complete cover of `[0.2,1]` (2026-12-04):** cells `[0.2,0.21]`,
  `[0.21,0.22]`, `[0.22,0.23],…,[0.49,0.5]`, `[0.5,1]`, all with
  `E_4<1`. Global maximum `E_4≤2.99e-2` in the first cell; for cells
  beyond `0.3` the bound drops below `1e-15`. Hence `f_4(s)>0` on
  `[0.2,1]`.
- `scripts/check_tail_cover.py` verifies the JSON
  `results/certificates/tail_cover_02_1.json`: 31 ordered cells,
  coverage `[0.2,1]` without gaps, maximum `E_4=2.986903e-2`.

These are historical steps; the current certificate is
`f4_vector_02_1.json` (800 cells), and the older `tail_cover_02_1.json`,
`certify_local.py`, and `certify_m0_s6.py` are superseded.

### 4.16 Base `f4(s1)` in the compact region (2026-12-04) [V: numerical]

Evaluating `N(x,πe^{4x})` with the shifted coefficients and,
independently, with SymPy:

- `N>0` for `x<0.117012` (`t<0.01369`);
- `N<0` for `0.117012<x<0.208297` (`0.01369<t<0.04339`);
- `N>0` for `x>0.208297`.

A local shift at `X_0=0.27` has all 736 coefficients positive (minimum
lower bound `≈1492`): hence `N>0`, and `f4(s1)>0`, for `x≥0.27`
(`t≥0.0729`). The scan `0.22`–`0.26` gives
`170,96,61,14,7` non-positive coefficients: `0.27` is the smallest
simple threshold. The certificate is exported to
`results/certificates/p4_shift_local_027.json` (schema
`p4-shift-local` v1.0, SHA-256
`5a2bb709a615470d9b75863d2c7522a482e1db4c15d5b446e58213438d6beda2`);
the Arb verifier reproduces it in 0.08 s. Therefore `f4(s1)` is
**negative** on `t∈(0.01369,0.04339)`. The logarithmic propagation
cannot start from `f4(s1)>0` on all of `[0.01,0.2]`; the compact region
needs a direct certificate of `f4(s)` there. The direct evaluation still
gives `f4(s)>0` at `t=0.0144`, `0.02`, `0.03`, `0.04`, `0.05`: the tail
compensates for the negative base. The AD route is not a certificate.

### 4.17 Compact `[0.01,0.2]` certified (2026-12-04)

`scripts/certify_f4_compact.py` directly certifies `f4(s)>0` on 190
cells of width `0.001` covering `[0.01,0.2]`, with `h=0.0005`,
`r=0.002`, `K=160`, `N_THETA=40`:

- Taylor expansion of `f4(s)` at `t0` from the theta series;
- interval Horner evaluation on `[t0-h,t0+h]`;
- Cauchy remainder with `M` on the rectangle `[t0-r,t0+r]×[-r,r]`;
- theta tail `n>40` bounded separately, with the gradient of the fourth
  Laguerre iterate and `|A[r][l]|`.

Minimum lower bound: `5.0427829e-46` (cell `[0.199,0.2]`). The JSON
`results/certificates/f4_compact_001_02.json` and the strengthened
checker `check_f4_compact.py` verify coverage, geometry, parameters,
provenance (`code_sha256`, commit, log), and positivity in Arb.

Together with `[0,0.01]` and `[0.2,1]`, this gives
\[
f_4(s)(t)>0\qquad\forall t\in[0,1].
\]

**Uniformly propagated tail.** The compact generator bounds derivatives
`0..8` of the tail by `T_r<10^{-1000}` (uniform on `[0.01,0.2]`). For
each cell it computes an enclosure `S_r(I)` of the truncated derivatives
on the whole cell (interval Horner of the Taylor series of `s`, plus a
Cauchy remainder), evaluates the gradient of `f_4` on the box
`S_r(I)±T_r` with interval AD, and uses
\(\sum_r\sup|\partial f_4/\partial s^{(r)}|T_r\) directly, without
empirical factors. Contribution: `<10^{-3335}` (maximum about
`5.36e-3336`). The 190 cells still pass (`fail=0`, minimum lower bound
`5.0427829e-46`). The `[0,1]` claim is therefore closed in the adopted
interval-arithmetic model; the tail `t≥1` is certified separately in
§4.18.

### 4.18 Tail `t≥1` certified (2026-12-04, corrected after REVIEW_05)

`scripts/certify_dominance_constants.py` and
`scripts/certify_dominance_t.py` certify
\[
|f_4(s)-f_4(s_1)|<f_4(s_1)\qquad(t\ge1).
\]
For \(y=\pi e^{4x}\in[Y_1,1000]\), \(Y_1=\pi e^4\), with
\(\rho=s-s_1\), \(\delta_0=\rho/s_1\):

- \(C_k\) bounds
  \(|\delta_0^{(k)}(t)|/k!\le C_k e^{-3y}(y/Y_1)^k\), with the complete
  operator \(D_t^r\);
- **product rule**:
  \[
  \frac{\rho^{(r)}}{s_1^{(r)}}=
  \sum_{k=0}^r\binom rk\frac{s_1^{(r-k)}}{s_1^{(r)}}\delta_0^{(k)},
  \]
  hence \(|\rho^{(r)}/s_1^{(r)}|\le e^{-3y}PR_r\), where \(PR_r\) is
  evaluated with interval \(Q_m\) on 300 log intervals of
  \([Y_1,1000]\) and with a uniform bound
  \(B_r e^{-3y}(\log y)^r\) on \([1000,+\infty)\), with
  \(B_{\max}=\max_r B_r=1.1494\cdot10^{23}\); for \(r\le8\),
  \(B_{\max}e^{-3y}(\log y)^8\) is used. The finite maximum is
  \(PR_{\mathrm{finite,max}}=1.3448\cdot10^7\); the global maximum is
  \(PR_{\max}=1.7537\cdot10^7\le C_{\max}=6.2481\cdot10^{20}\).
  In particular \(\varepsilon=|\rho^{(8)}/s_1^{(8)}|\le
  C_{\max}e^{-3y}\) on \([Y_1,1000]\);
- \(M_r=e^{5x-y}\sum_{j=1}^r|c_{r,j}(x)|\,|T^jP_1(y)|\) encloses
  \(|s_1^{(r)}|\) on the interval, with
  \(T[P]=2yP'+(5/2-2y)P\);
- \(A\) is the sum of absolute monomials, with the majorant recurrence
  of \(L\);
- \(f_4(s_1)\ge e^{80x-16y}N_{4,00}/(2^{25}x^{52})\), where
  \(N_{4,00}=N_4(X_0,Y_0)>0\) from the shifted certificate;
- the \(S\)-weighted coefficient is
  \(U_S=2.73179368174387\cdot10^{15}\) (initial radii
  \(S_r=\sum_j|c_{r,j}(1)|\)), and
  \(K=U_S A_{\max}^{16}\le3.9779993711\cdot10^{68}\);
- \(16\varepsilon(1+\varepsilon)^{15}A/f_4(s_1)<1\).

Results: 109 intervals, maximum product
\(2.5239348418\cdot10^{-67}<1\); tail \(y\ge1000\):
\(4.7273098688\cdot10^{-766}\), with the factor \((1+\varepsilon)^{15}\)
included. Hence \(f_4(s)>0\) for \(t\ge1\). Together with \([0,1]\),
\[
f_4(s)(t)>0\qquad\forall t\ge0.
\]
`scripts/check_dominance.py` reconstructs the constants from the code
(including \(PR_r\), \(B_{\max}\), \(U_S\), \(K\), \(N_{4,00}\)),
verifies directional coverage on `D.partition()`, products and tail
with outward margins, tail monotonicity, and provenance; with
`--tamper` it checks that altered certificates (micro-gaps, midpoint,
path, directional margin, \(X_0\times10\)) are rejected. Checker logs
are in `results/logs/2026-12-04_check_dominance.log`,
`2026-12-04_check_f4_vector_full.log`,
`2026-12-04_check_f4_compact_full.log`, and
`2026-12-04_verify_shift_all.log`.

### 4.19 Vector certificate `[0.2,1]` (2026-12-04)

`scripts/certify_vector_cover.py` covers `[0.2,1]` with 800 cells of
width `0.001`. For each cell:

- the shifted numerators \(N_1,\dots,N_4\) (certificate
  `f_shift_all_030.json`, \(X_0=3/10\), positive coefficients) give
  lower bounds for \(|G_k|\);
- a Taylor model of \(N_k\) and the harmonic polar bound for the
  denominator give \(M_k=\sup|1/\mu_k|\) on the disk \(\rho=0.002\),
  with no zeros;
- \(H_j=(1/\mu_k)^{(j)}/j!\), \(j\le80\), are made uniform on the cell
  with a binomial correction and a Cauchy tail;
- \(e_0\) is vectorial, from the interval theta series;
- the recurrence for \(\delta_k\) is propagated derivative by
  derivative.

Maximum \(E_4=1.9892\cdot10^{-13}\) (cell `[0.2,0.201]`); last cell
`1.36e-207`. Certificate
`results/certificates/f4_vector_02_1.json` (canonical SHA-256
`020d145e…`), checker `check_f4_vector.py`. The older
`tail_cover_02_1.json`, `certify_local.py`, and `certify_m0_s6.py` are
superseded.

---

## 5. Priorities

1. **[done 2026-12-03]** Run the three main scripts unmodified and save
   full stdout/stderr; logs in `results/logs/`. Versions: Python 3.14.4,
   `python-flint` 0.9.0.
2. **[done 2026-12-04]** Verify `M0`/`M4` formally: complex
   inequalities, `sqrt` branch, propagation. The values are reproduced
   and reconciled; the v1 audit independently reimplemented the
   majorant, and the delta audit confirmed the payloads. The analytic
   inputs remain assumed.
3. **[done 2026-12-04]** Verify the theta tail bound: polynomial
   majorant, ratio monotonicity, `N_THETA`; the corrected chain is in
   the certificates and in the audit.
4. **[done 2026-12-04]** Fix `rlo/rhi` in a copy and reproduce the
   scan; the CSV agrees at printed precision.
5. **[done 2026-12-04]** Export the adaptive leaves and verify coverage
   at the artifact level.
6. **[done 2026-12-04]** Redo `[0.01,0.2]` from scratch with a method
   valid beyond `t≈0.154`: 190 cells, minimum lower
   `5.0427829e-46`.
7. **[done 2026-12-04]** Tail `t→+∞` closed by dominance on
   `[1,∞)` (`certify_dominance_t.py`, complete operator). The
   alternative idea `L[g]=-g^2(\log g)''` remains a possible route.
8. Verify that `uv sync` recreates the environment from scratch
   (virtual project).
9. Consider Lean 4 only after stabilization.
10. **[done 2026-12-04]** Direct evaluation turned into certificates on
    `[0.01,1]`; the tail `t≥1` is covered by dominance.
11. Use Sra's paper as a methodological reference (exact polynomial
    estimates for `t≥1` + interval arithmetic on `[0,1]`).
12. **[done 2026-12-04]** `docs/ASYMPTOTIC.md` updated with the closure.
13. Add scripts/logs for the identity `(log W4)''=W3·W5/W4²` and for
    the bounds `ε'`, `ε''`.

---

## 6. Criteria for a consolidated project

- [x] `README.md` written and translated to English.
- [x] `STATUS.md` written (this English version).
- [x] older documents aligned with STATUS.
- [x] baseline git committed.
- [x] packaging decision: virtual project (2026-12-03).
- [x] provenance of the two 9500-row CSV files documented.
- [x] scripts run and outputs preserved (`results/logs/`).
- [x] `M4` reproduced and reconciled; v1 audit reimplemented it.
- [x] `M4` derivation audited (v1 audit, with the analytic facts
      remaining assumed).
- [x] `rlo/rhi` bug fixed in a copy and scan reproduced.
- [x] adaptive leaves exported with a checker.
- [x] `[0.01,0.2]` redone: 190 cells, minimum lower `5.0427829e-46`.
- [x] tail `t→+∞` covered by dominance on `[1,∞)`.
- [x] ChatGPT answers acquired (`docs/provenance/`).
- [x] Sra's paper found and verified.
- [x] direct evaluation of `f4` on `[0.0005,10]` (numerical evidence).
- [x] formal certificate of `f4>0` for `[0.01,1]` (compact + vector).
- [x] draft asymptotic lemma at `T=0.2`; base constants verified.
- [x] `P4>0` certificate for `x≥√0.2` (736 coefficients, Arb).
- [x] shifted coefficients exported with schema and hash.
- [x] interval bound of the tail ratios on `[0.2,1]` (`≤3.49e-18`).
- [x] AD perturbative estimate on `f4`, box covering the segment
      (`≤9.51e-6`).
- [x] diagnostic of the logarithmic propagation `δ_k` and norms `E_k`.
- [x] uniform bound `E_0≤1.53e-6` on `[0.2,1]`, Arb certificate.
- [x] Arb interval version of the `E_0` bound.
- [x] uniform constants `S_r^(0)` for the `E_0→E_1` step (acb Cauchy).
- [x] local chain `E_0→…→E_4` on `[0.5,1]` (`E_4≤1.74e-45`).
- [x] local chain on the decisive cell `[0.2,0.21]` (`E_4≤2.99e-2`).
- [x] extension to `[0.21,0.5]`.
- [x] complete cover of `[0.2,1]` without gaps.
- [x] compact `[0.01,0.2]`: 190 direct cells, minimum lower `5.04e-46`.
- [x] `f4(s)>0` on `[0,1]` (union of the three subregions); theta tail
      propagated to the 8 derivatives and to `f4` with a uniform
      gradient (contribution `<1e-3335`, no empirical factor).
- [x] rigorous tail bound `n>40` for `E_0` (`n>7 <1e-485`).
- [x] tail `t≥1` certified by dominance (109 intervals, maximum
      `2.5239348418e-67`, tail `4.7273098688e-766`, after REVIEW_05).
- [x] complete asymptotic proof: `f4(s)>0` on `[0,∞)`.
- [x] independent audit of code and bounds: v1 and delta audits closed
      with “proof survives with conditions”; residual conditions are
      listed in the paper and in `docs/audit/`.
- [x] no claim about RH without an explicit theorem.

---

## 7. Changelog

- **2026-12-03** — created this document by consolidating `HANDOFF.md`,
  `OPEN_ISSUES.md`, `COMPUTATIONAL_METHOD.md`, and a reading check of
  scripts and CSV files. No script was run and no code was modified.
- **2026-12-03** — virtual project: removed `[build-system]` and
  `[project.scripts]`; regenerated `uv.lock`; realigned `.venv` with
  `uv sync` (`fa` removed). README and STATUS updated.
- **2026-12-03** — ran and reproduced the three main runs; logs in
  `results/logs/`; resolved the origin of `M4` and the difference
  between the two CSV files; acquired the ChatGPT answers in
  `docs/provenance/`; downgraded `[0.01,0.2]` to unsupported.
- **2026-12-03** — aligned `MATHEMATICS.md`, `COMPUTATIONAL_METHOD.md`,
  and `OPEN_ISSUES.md`: `[0.01,0.2]` marked unsupported; references to
  STATUS added.
- **2026-12-03** — found and verified Sra's paper; added
  `scripts/audit_direct_eval.py` and the direct grids; `f4>0` on
  `[0.0005,10]` (numerical evidence); archived the second round of
  ChatGPT answers.
- **2026-12-03** — draft asymptotic lemma in `docs/ASYMPTOTIC.md` and
  `scripts/archive/check_asymptotic_constants.py`; at `T=0.2` the
  estimated critical ratio is `≈0.51<1`.
- **2026-12-04** — `P4>0` certificate for `x≥√0.2`: 736 shifted
  coefficients, all positive (minimum `4.135e19`),
  `scripts/verify_p4_shift.py`. The tail `s−s_1` remained.
- **2026-12-04** — made the `P4` certificate reproducible: exported the
  736 shifted coefficients (schema `p4-shift-coefficients` v1.0,
  SHA-256 `be8f64d4…`) and verified file loading in 0.6 s.
- **2026-12-04** — interval bound of the tail ratios on `[0.2,1]`
  (553 intervals, maximum `3.489e-18`); amplification measured on
  `f4` (`≤7.93e-16` at `t=0.2`).
- **2026-12-04** — AD perturbative estimate with `ε=1e-15` on an
  interval box (segment `s1→s`): first order `≤9.51e-6`, second order
  `≤1.00e-13` on the grid `t=0.2..1`.
- **2026-12-04** — corrections from review 00: `Φ`/`s` are not entire,
  strip `|Im x|<π/8` and radius `π²/64`; guard `4ρ<π/2` in
  `cauchy_bound_s`; table exponents and magnitude of the failed CSV;
  SymPy dependencies, inventories, RH sources; overlap in the tail
  bound cover.
- **2026-12-04** — first version of the `t≥1` tail by dominance, later
  superseded by REVIEW_04 (product rule, `U_S`, factor
  \((1+\varepsilon)^{15}\)).
- **2026-12-04** — `t≥1` tail reverified after REVIEW_04: 109
  intervals, maximum `2.5239e-67`, tail `4.9566e-775`; hence
  `f4(s)>0` for every `t≥0`. (Superseded after REVIEW_05: maximum
  `2.5239348418e-67`, tail `4.7273098688e-766`.)
- **2026-12-04** — compact `[0.01,0.2]` certified with 190 direct
  cells (Taylor + Cauchy), minimum lower `5.04e-46`; hence `f4(s)>0`
  on `[0,1]`.
- **2026-12-04** — local shift `X0=0.27` exported to JSON
  (`p4-shift-local` v1.0, SHA-256 `5a2bb709…`) and verified in Arb;
  scan `0.22`–`0.26`: `170,96,61,14,7` non-positive coefficients.
- **2026-12-04** — assembler `check_tail_cover.py`: 31 cells, coverage
  `[0.2,1]` without gaps, maximum `E_4=2.986903e-2`.
- **2026-12-04** — `f4(s1)` is negative on `t∈(0.01369,0.04339)`
  (roots `x≈0.117012`, `0.208297`); the compact region needs a direct
  certificate of `f4(s)` there.
- **2026-12-04** — asymptotic tail certified: complete cover of
  `[0.2,1]` with 31 cells, maximum `E_4≤2.99e-2` in the first; for
  `t≥0.3` the bound drops below `1e-15`. Hence `f_4(s)>0` on
  `[0.2,1]`.
- **2026-12-04** — decisive cell `[0.2,0.21]` certified:
  `E_4≤2.99e-2<1` (margin `≈33`), with disk `r_eff=0.19`.
- **2026-12-04** — complete local chain on `[0.5,1]`: `E_1≤7.93e-48`,
  `E_2≤3.89e-46`, `E_3≤8.70e-46`, `E_4≤1.74e-45`.
- **2026-12-04** — `E_0→E_1` certified for every `r≤6` (maximum at
  `r=6`): `S_6^(0)≤4963` via complex Cauchy on 14 disks,
  `E_1≤7.61e-3<1`.
- **2026-12-04** — Arb certificate of the uniform `E_0` bound:
  `E_0≤1.532129398e-6` on `[0.2,1]`, tail `n>7 <1e-485`; degree,
  `b>0`, and algebraic construction checks in `certify_tail_e0.py`.
- **2026-12-04** — closed form of the operator coefficients
  \(c_{r,j}=(-1)^{r-j}\frac{(2r-j-1)!}{(r-j)!(j-1)!}4^{-(r-j)}
  x^{-(2r-j)}\), verified symbolically for `r≤8`; algebraic proof of
  `deg P−deg Q=j` for the majorants `T_n^j R_n`.
- **2026-12-04** — correction of the operator
  \(D_t^r=\sum_j c_{r,j}L^j\): the `E_0` bound changes from
  \(1.4\cdot10^{-6}\) to \(1.53\cdot10^{-6}\), with corrections `<1%`.
- **2026-12-04** — logarithmic propagation
  `δ_{k+1}=2δ_k+δ_k²+[(δ_k')²−(1+δ_k)δ_k'']/μ_k`; at `t=0.2` the
  norms `E_k` decrease from `1.81e-9` (`E_0`) to `7.93e-16` (`E_4`).
- **2026-12-04** — REVIEW_05: pointwise bound
  \(C_k e^{-3y}(y/Y_1)^k\), \(PR_r\) with \((y/Y_1)^k\), uniform tail
  \(B_{\max}(\log y)^8\), explicit ratio proof for \(n\ge21\), outward
  constants; regenerated `dominance_constants.json` and
  `dominance_cover.json`.
- **2026-12-04** — v1 independent audit closed (“proof survives with
  conditions”): F1 Minor, F2–F5 informational; F1–F3 fixed in
  `a447ac4`; certificates regenerated with identical payloads
  (`9993035`); delta audit closed on target `aaaf04c`.
- **2026-12-04** — release `v0.1.1` tagged; v2 certificates, audit
  reports, and documentation included.
- **2026-12-05** — paper finalized: draft label removed, bibliography
  verified (including a corrected Pólya reference), metadata, MSC,
  keywords, data availability. English documentation translation
  started with `README.md`.
- **2026-12-05** — paper released as `paper-v1.0` (Zenodo DOI
  [10.5281/zenodo.24867333](https://doi.org/10.5281/zenodo.24867333));
  public documentation swept after the release, with stale planning and
  audit statements updated or marked historical. Historical checkpoints,
  reviews, and provenance records received a historical-status banner,
  and index READMEs were added to `docs/review/` and
  `docs/provenance/`.
