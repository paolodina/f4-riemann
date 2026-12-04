# Independent audit report — \(f_4(t)>0\) on \([0,\infty)\)

**Date:** 2026-12-04

**Auditor:** model `deepseek-flash[1m]` (model/provider as declared by the
session environment; provider not otherwise exposed). Session path
identifier: `ec2a41a5-2094-4ea9-b03e-c77306eb1096`.

**Target:** annotated tag `audit-target-2026-12-04`, peeled commit
`3cc32adca6c320734e6cdec03d9e530bf84954c1`. The audit was performed on a
clean checkout of the tag, not on `main` and not on the author's worktree.

**Scope and materials.** The audit covers the claim
\[
f_4(t)>0\qquad\forall t\ge 0,
\]
with \(s(t)=\Phi(\sqrt t)\), \(f_0=s\), \(f_{k+1}=L[f_k]\),
\(L[g]=(g')^2-gg''\). Materials used, in the prescribed order:

1. `docs/TRUSTED_CORE.md`
2. `docs/AUDIT_TARGET.md`
3. `docs/AUDIT_CHALLENGE_F4.md`
4. `docs/M4_DERIVATION.md`
5. the certificates, scripts and logs listed in
   `results/certificates/MANIFEST.json` v1.1
6. Appendix A of the audit prompt / `docs/AUDIT_TARGET_ERRATA.md`
   (post-target clarifications; not part of the tag)

`docs/review/` was not used as proof. The audit is computer-assisted and
is **not** a formal verification (no Lean/Coq/proof assistant). No
implication for the Riemann Hypothesis is claimed or inferred.

**Environment:** Python 3.14.4, python-flint 0.9.0, SymPy 1.14.0. The
target `uv.lock` pins python-flint 0.9.0; the versions used match the
target. The target worktree remained clean (`git status --porcelain`
empty) throughout the audit.

---

## 1. Synthetic verdict

**Verdict: 2. Proof survives with conditions** (one of the five verdicts
of `AUDIT_CHALLENGE_F4.md` §7).

The chain of certificates covers \([0,\infty)\) without gaps, and the
critical dominance constants, the \(M_4\) majorant, the Taylor remainder
and the eight adaptive leaves were independently reimplemented and
reproduced. One Minor defect was found in a monotonicity check for the
`m=0` term of the tail majorant; the bound itself is valid and was
independently verified with the correct inequality. The compact
\([0.01,0.2]\) and vectorial \([0.2,1]\) cell bounds were re-executed and
sampled but not independently reimplemented cell-by-cell. The conditions
are listed in §9.

---

## 2. Methodology

### 2.1 What was executed

- The target was checked out at the annotated tag; the peeled hash,
  tag type and cleanliness were verified.
- The project's checkers were run in a separate worktree
  (`/tmp/audit-run`), not in the target: near-zero cover with
  `--tamper`, shift verifier, dominance checker with `--tamper`,
  compact checker with `--full` (190/190 cells), vector checker with the
  default sample (first/central/worst/last of 800 cells).
- `build_manifest.py` was run in another separate worktree
  (`/tmp/audit-manifest`); the rebuilt manifest is byte-identical to
  the target manifest.
- Independent scripts (written for this audit, not importing the
  project's generators) were run in `/tmp/audit-work`.

### 2.2 What was independently reimplemented

- The `Q_k` recurrence and the closed form of the `c_{r,j}` coefficients;
  the exact identity \(D_t^r=\sum_j c_{r,j}T^j\) on test polynomials.
- The symbolic identity
  \(f_4(s_1)=e^{80x-16y}N/(2^{25}x^{52})\); the four shifted polynomials
  \(N_1,\dots,N_4\) and **all 960 shifted coefficients** (8+40+176+736),
  matched exactly against `f_shift_all_030.json`.
- The constants \(C_r,PR_r,B_r,K\), the uniform bound
  \(B_{\max}(\log y)^8\), the 109 products, the tail at \(y=1000\), the
  monotonicity inequality and \(N_{4,00}\).
- The majorant \(M_s\), the Cauchy derivative bounds, the Laguerre
  propagation and \(M_4\); the Taylor remainder.
- The Taylor coefficients of \(s\), the Taylor series of \(f_4\), and the
  independent lower bounds on the eight exported leaves.
- Direct evaluations of \(f_4(s(t))\) at five points of \([0,0.01]\), of
  \(f_4(s(t))\) at four compact cells, and of
  \(\delta_4=f_4(s)/f_4(s_1)-1\) at five vectorial cells.
- Canonical/file hashes, coverage and provenance of all six current
  certificates, and the manifest reconstruction.

### 2.3 What was only inspected or re-executed

- The compact cell bound `cell_lower` and the vectorial `E4` machinery
  (Taylor models, polar bound, propagation) were inspected; the
  provided checkers re-execute them. The compact checker `--full`
  re-executed all 190 cells; the vector checker re-executed four cells.
- The `Series` class used by the compact certificate was inspected; its
  Taylor arithmetic is standard and matched the formulas used.
- Arb/acb correctness and the classical analytic facts about \(\Phi\)
  were not machine-verified.

### 2.4 What could not be verified

- A cell-by-cell independent reimplementation of the 190 compact lower
  bounds and the 800 vectorial \(E_4\) bounds was not performed. The
  checks are re-executions plus independent sample evaluations.
- No formal proof assistant was used; this is not formal verification.
- Arb/acb correctness is assumed as declared in `TRUSTED_CORE.md`.
- The parity of \(\Phi\) and its analyticity in the strip are classical
  facts, numerically confirmed but not formalized.

---

## 3. Phase A — Tail and dominance \([1,\infty)\)

**Region:** \(t\ge 1\), \(x=\sqrt t\ge1\), \(y=\pi e^{4x}\ge Y_1=\pi e^4\).
The proof writes \(s=s_1+\rho\), \(\delta_0=\rho/s_1\), and uses the full
derivative operator \(D_t^r\), the product rule and the perturbation
bound \(16\varepsilon(1+\varepsilon)^{15}A/f_4(s_1)<1\).

| Component | Independent result | Certificate | Status |
|---|---|---|---|
| `Q_k`, `c_{r,j}`, \(D_t^r=\sum c_{r,j}T^j\) | exact symbolic checks, \(r\le8\) | same formulas | VERIFIED |
| \(f_4(s_1)=e^{80x-16y}N/(2^{25}x^{52})\) | independent symbolic recurrence; 960/960 shifted coefficients match | `f_shift_all_030.json` | VERIFIED |
| \(N_{4,00}>0\) | \(1.5566019901048976306\ldots\cdot10^{45}\) | `1.5566019901048976306\ldots\cdot10^{45}` (lower bound) | VERIFIED |
| \(C_r\), \(r=0,\dots,8\) | independent values \(\le\) certificate for all \(r\) | \(C_8=C_{\max}=6.248122828618948\ldots\cdot10^{20}\) | VERIFIED |
| \(PR_r\) on \([Y_1,1000]\) | independent 1000-cell linear scan: \(PR_{\max}=1.294342708366\ldots\cdot10^{7}\); certificate-grid recomputation also \(\le\) stored | \(PR_{\max}=1.753669401579\ldots\cdot10^{7}\), finite max \(1.344835311376\ldots\cdot10^{7}\) | VERIFIED |
| \(B_r\), \(B_{\max}\) | independent \(B_{\max}=1.085845763301\ldots\cdot10^{23}\le\) certificate | \(B_{\max}=1.149439645121\ldots\cdot10^{23}\) | VERIFIED |
| \(A_{\max},U_S,K\) | independent \(A_{\max}=2102.330789953149\ldots\), \(U_S=2.731793367256615\ldots\cdot10^{15}\) (computed), \(K=3.977999371089341\ldots\cdot10^{68}\) | \(A_{\max}=2102.330789953149\ldots\), \(U_S=2.73179368174387\cdot10^{15}\), \(K=3.977999371089341\ldots\cdot10^{68}\) | VERIFIED |
| 109 products and cover | independent max \(2.523934841834311535826870\ldots\cdot10^{-67}\) in \([200,210]\); all stored `product_upper` are directional; coverage exact | \(2.5239348418\cdot10^{-67}\) | VERIFIED |
| Tail \(y\ge1000\) | recomputed \(4.727309868755451141766953\ldots\cdot10^{-766}\le\) stored | \(4.7273098688\cdot10^{-766}\) | VERIFIED |
| Monotonicity at \(y=1000\) | \(144/y+60/(y\log y)-3=-2.847314110\ldots<0\) | same | VERIFIED |
| Provenance | hashes, commits and manifest entries match | — | VERIFIED |

**Finding A (Minor).** In `scripts/certify_tail_e0.py`,
`verify_monotonicity()` uses `d = 0` for `m = 0`, while
\(a_{j,0}(y)=(-2\lambda y)^j\) has \(y\)-degree \(j\). The check
`0/Y-\lambda<0` passes, but the condition actually needed for the
monotonicity of
\(|a_{j,0}(y)|\,|R_n(y)|e^{-\lambda y}\) is `j/Y-\lambda<0`. That
condition holds: for \(n\ge8\), \(\lambda\ge63\), \(j\le8\), and
\(Y=\pi e^{1.2}\approx10.43045\) (the `e0_bound` setting) or
\(Y=Y_1\approx171.525\) (the dominance setting),
`8/Y-63<0` in both cases. The numerical bound is therefore valid; the
project's check is weaker than needed. The dominance path
`C_values()` uses `n_tail_bound` with \(Y=Y_1\) but does not call
`verify_monotonicity` explicitly; the same inequality was checked
independently. The independent \(C_r\) values are \(\le\) the
certificate values. This is a proof-script gap, not an invalidation of
a local or global bound. See finding F1.

---

## 4. Phase B — \(M_4\) and the leaves \([0,0.01]\)

### 4.1 `M4_DERIVATION.md` against the code

| Lemma / step | Independent check | Status |
|---|---|---|
| Lemma 1: \(|\Phi(x)|\le M_s\) on \(|x|\le0.30\) | independent theta sum plus geometric tail; \(M_s=2929.15642238407965718\ldots\) | VERIFIED |
| Lemma 2: Cauchy derivative bounds on \(|t|\le R_{\rm IN}\) | independent \(G_r=r!M_s/(R_{\rm OUT}-R_{\rm IN})^r\) | VERIFIED |
| Lemma 3: propagation through \(L\) | independent binomial majorant, \(9\to7\to5\to3\to1\); stages and \(M_4\) match | VERIFIED |
| Lemma 4: Taylor remainder | independent \(M_4(0.25)^{161}/0.75=2.367635584069138565\ldots\cdot10^{15}\) | VERIFIED |

Certificate values:

\[
M_s=2929.15642238407965718113351659135307624621669150555989675752,
\]
\[
M_4=1.517171674007013599871526409290556859833398887783388109079276\cdot10^{112}.
\]

Independent values agree to the displayed accuracy (differences at the
level of the `up`/`down` margins, around the 50th significant digit).
The four stages also match:
\(1.02959488161526810475\ldots\cdot10^{10}\),
\(1.52649449315763543873\ldots\cdot10^{24}\),
\(1.95735576761809249812\ldots\cdot10^{26}\), and \(M_4\).

### 4.2 Taylor coefficients and leaves

The coefficients \(a_j=\Phi^{(2j)}(0)/(2j)!\) were recomputed
independently with the exact \(Q_k\), the theta tail at
`N_THETA=50`, and Arb intervals at `dps=800`. The series of \(f_4\) was
rebuilt with `ctx.cap=169`; the coefficient \(b_0\) equals \(f_4\)
evaluated on the jet at \(0\) (difference \(\approx1.1\cdot10^{-759}\)).
Direct evaluations of \(f_4(s(t))\) from the theta series agree with the
degree-160 Taylor polynomial to about \(10^{-71}\)--\(10^{-67}\), far
below the global remainder \(2.37\cdot10^{15}\):

| \(t\) | \(f_4(s(t))\) (direct) | \(|f_4-P_{160}|\) |
|---:|---:|---:|
| 0.0005 | \(4.6650835586614086\ldots\cdot10^{30}\) | \(\approx9.1\cdot10^{-71}\) |
| 0.0025 | \(1.2591005326730644\ldots\cdot10^{30}\) | \(\approx3.6\cdot10^{-69}\) |
| 0.005 | \(2.6034126833517901\ldots\cdot10^{29}\) | \(\approx2.1\cdot10^{-68}\) |
| 0.0075 | \(5.6460528567866864\ldots\cdot10^{28}\) | \(\approx1.2\cdot10^{-67}\) |
| 0.0099 | \(1.3280720061134148\ldots\cdot10^{28}\) | \(\approx6.7\cdot10^{-68}\) |

All eight exported leaves have positive independent lower bounds and
cover \([0,0.01]\) without gaps. The independent minimum is
\(9.89056734262137312057\ldots\cdot10^{27}\). The maximum absolute
difference between the stored lower and the independent recomputation
is \(2.0652684073\cdot10^{-20}\); the generator log reports a maximum
deficit of \(3.8679788442\cdot10^{-20}\) (leaf 1). Both are at the
relative level \(\sim10^{-50}\) with respect to the lower bounds
(\(\sim10^{27}\)--\(10^{30}\)), so the conclusion is unchanged. This is the
corrected value relative to the earlier checkpoint/review statements
(see the errata note in finding F5).

### 4.3 Declared assumptions

- **Parity of \(\Phi\):** numerically confirmed to high precision at
  \(x=\pm0.1,\pm0.3\) (relative difference \(\sim10^{-798}\)); at
  \(x=\pm1\) the check is limited by the slow convergence for negative
  \(x\), but remains \(\sim10^{-90}\) relative. The parity is a classical
  theta-transformation fact, not formalized in the repository.
- **Analyticity in the strip \(|\Im x|<\pi/8\):** the terms decay for
  \(\Im x=0.30,0.35,0.39\) and grow for \(0.40>\pi/8\approx0.3927\),
  consistent with the natural boundary and the nearest singularity at
  \(t=-\pi^2/64\).
- **Arb/acb:** assumed correct as the declared trusted computing base.

---

## 5. Phase C — Assembly \([0,\infty)\)

### 5.1 Interfaces and global coverage

| Region | Certificate | Verified coverage | Status |
|---|---|---|---|
| \([0,0.01]\) | 8 adaptive leaves | \([0,0.010000\ldots]\), no gaps | VERIFIED |
| \([0.01,0.2]\) | 190 cells | \([0.0100,0.2000]\), width \(0.001\), no gaps | VERIFIED |
| \([0.2,1]\) | 800 cells | \([0.2000,1.0000]\), width \(0.001\), no gaps | VERIFIED |
| \([1,+\infty)\) | 109 intervals + tail | \([Y_1,1000]\), \(Y_1=\pi e^4\), no gaps; tail \([1000,\infty)\) | VERIFIED |

The interfaces \(0.01\), \(0.2\), \(1.0\) match; \(Y_1=\pi e^4\)
corresponds to \(x=1\), \(t=1\). The target tag is annotated and peels
to `3cc32adca6c320734e6cdec03d9e530bf84954c1`; the target worktree is
clean.

### 5.2 Checkers and manifest

| Command | Result |
|---|---|
| `check_f4_near_zero_cover.py --tamper` | pass; 8 leaves, `min_lower=9.890567e27` |
| `verify_shift_all.py` | pass; 8+40+176+736 positive coefficients; \(N_k\) identity verified |
| `check_dominance.py --tamper` | pass; 109 intervals, max product \(2.5239348418\cdot10^{-67}\), tail \(4.7273098688\cdot10^{-766}\) |
| `check_f4_compact.py --full` | pass; **190/190 cells**, minimum guaranteed lower \(5.042783\cdot10^{-46}\) |
| `check_f4_vector.py` (default) | pass; first/central/worst/last of 800 cells, max \(E_4=1.989\cdot10^{-13}\) |
| `build_manifest.py` in `/tmp/audit-manifest` | **byte-identical** to the target manifest |

Manifest v1.1: canonical hash
`de60ba437012ac87b0969f8291be5ef9fd8abe3ba1ba5ab4698140adb50925b2`,
`generated=2026-12-04`, file SHA-256
`1fe20c1ac95a6b2ad65a830cd9fc88fa46efb892c795e5c827ac3b0cd46bc23d`.
All six current certificates have correct canonical and file hashes;
their `code_commit` and `artifact_commit` are ancestors of the target;
the bytes at `artifact_commit` equal the current files; the logs contain
the expected `code_sha256`, `commit` and `hash` tokens.
`code_sha256_at_commit` was recomputed independently for every
certificate and matches.

### 5.3 Independent sample checks

- **Compact \([0.01,0.2]\):** direct evaluations of \(f_4(s(t))\) in four
  cells (first, central, last/worst, minimum-lower cell) satisfy
  \(f_4(s(t))\ge\ lower-rad\) and \(f_4>0\). Example: cell
  \([0.1990,0.2000]\), \(f_4(t_0)=2.3359366079\cdot10^{-45}\) against
  \(lower-rad=5.0427829038\cdot10^{-46}\).
- **Vectorial \([0.2,1]\):** direct evaluations of
  \(\delta_4=f_4(s)/f_4(s_1)-1\) in five cells
  (\(t=0.2005,0.4,0.6005,0.8,0.9995\)) satisfy
  \(|\delta_4|\le E_{4,\rm upper}+e_{4,\rm rad}\) and \(f_4(s)>0\).
  Examples: \([0.2,0.201]\), \(|\delta_4|=7.03\cdot10^{-16}\) against
  \(E_4=1.989\cdot10^{-13}\); \([0.999,1.0]\),
  \(|\delta_4|=2.36\cdot10^{-211}\) against \(E_4=1.36\cdot10^{-207}\).

These checks confirm the direction and conservativeness of the bounds;
they do not replace a cell-by-cell independent reimplementation of the
190 compact lowers and the 800 vectorial bounds. The compact full
checker re-executed all 190 cells; the vectorial default checker
re-executed four cells.

---

## 6. Findings

| ID | Severity | Location | Problem | Consequence | Minimal reproduction | Correction / status |
|---|---|---|---|---|---|---|
| F1 | **Minor** | `scripts/certify_tail_e0.py`, `verify_monotonicity()` (used by `e0_bound`); `certify_dominance_constants.py`, `C_values()` via `n_tail_bound` | For `m=0` the check uses `d=0`, but \(a_{j,0}(y)=(-2\lambda y)^j\) has \(y\)-degree \(j\); the needed condition is `j/Y-\lambda<0`. | The project's check does not prove the monotonicity it asserts for the `m=0` term. The numerical bound is valid: the correct inequality holds and was verified independently; independent \(C_r\) values are \(\le\) the certificate values. No local or global bound is invalidated. | `n=8, j=8, m=0`, `\lambda=63`: code checks `0/Y-63<0` (passes); needed `8/Y-63<0`. At `Y=\pi e^{1.2}\approx10.43045`: `8/Y-63\approx-62.233<0`; at `Y=Y_1\approx171.525`: `8/Y_1-63\approx-62.953<0`. | Use `deg_y(a_{j,0})=j` for `m=0`, and run the check with the appropriate `Y` in the dominance path. Not applied (target frozen). |
| F2 | **Informational** | `scripts/certify_dominance_t.py`, tail calculation; `check_dominance.py`, `tail_for` | Generator uses `(1+eps0)^15` with `eps0=B_max e^{-3y0}`; the correct factor uses `eps_max=eps0(log y0)^8`. | None in practice: the checker recomputes with `eps_max`; the stored `tail_upper` dominates; relative difference \(\sim10^{-1272}\). | — | Use `eps_max` in the generator for consistency. Not applied. |
| F3 | **Informational** | `docs/M4_DERIVATION.md` §4, Lemma 2 | The Cauchy estimate is described as “on the annulus”; it is the standard estimate on the circle of radius \(R_{\rm OUT}-R_{\rm IN}\) centered at \(t\) (or on the disk \(|z|\le R_{\rm OUT}\)). | None; the formula is correct. | — | Reword. Not applied. |
| F4 | **Informational** | `scripts/certify_dominance_constants.py`, `product_rule_finite` | The `PR` grid endpoints are built with `math.exp` in binary floating point; generator and checker share the same libm. | Portability limitation, not soundness-critical: the cover uses \(C_{\max}\) (dominated by \(C_8\)), not \(PR_{\max}\). Independent recomputation on a linear Arb grid and on the certificate's grid gives \(PR_r\le\) stored values. | — | Build the grid with Arb endpoints (already suggested in `TRUSTED_CORE.md`). Not applied. |
| F5 | **Informational** | Errata; `MANIFEST.json` historical entries | The earlier checkpoint/review reported a maximum leaf-lower deficit of \(\sim1.5\cdot10^{-20}\) / \(\sim10^{-21}\); the generator log gives \(3.8679788442\cdot10^{-20}\) (leaf 1). For the two historical `p4_shift_*` files, `canonical_sha256` is the generator's coefficient-payload hash, not the canonical JSON hash. | None: the deficit is \(\sim10^{-50}\) relative; the historical files are not part of the final chain. | — | Use the corrected value \(3.9\cdot10^{-20}\) and do not compare the historical `canonical_sha256` with a canonical-JSON recomputation. Already documented in the errata. |

No Critical or Major finding was identified.

---

## 7. Component status

| Component | Status |
|---|---|
| \(Q_k\) recurrence, closed form \(c_{r,j}\), operator identity \(D_t^r\) | VERIFIED |
| \(f_4(s_1)=e^{80x-16y}N/(2^{25}x^{52})\) and shift certificate (960 coefficients) | VERIFIED |
| Constants \(C_r\) | VERIFIED (with the F1 check correction) |
| \(PR_r\), \(B_r\), \(B_{\max}\) | VERIFIED |
| \(N_{4,00}\), \(A_{\max}\), \(U_S\), \(K\) | VERIFIED |
| 109 products, cover \([Y_1,1000]\), tail \(y\ge1000\), monotonicity | VERIFIED |
| Dominance certificate provenance/hashes | VERIFIED |
| \(M_s\) (Lemma 1) | VERIFIED |
| \(M_4\) and propagation stages | VERIFIED |
| Global Taylor remainder | VERIFIED |
| Taylor coefficients of \(s\) and series of \(f_4\) | VERIFIED |
| Eight leaves of \([0,0.01]\), coverage and lower bounds | VERIFIED |
| Parity/analyticity of \(\Phi\), singularity \(t=-\pi^2/64\) | VERIFIED WITH CONDITIONS |
| Arb/acb correctness | VERIFIED WITH CONDITIONS (assumed TCB) |
| Interfaces and global coverage | VERIFIED |
| Compact lower bounds, 190 cells | VERIFIED WITH CONDITIONS (190/190 re-executed; 4 independent direct samples) |
| Vectorial \(E_4\) bounds, 800 cells | VERIFIED WITH CONDITIONS (4 cells re-executed; 5 independent direct samples) |
| Manifest, commits, hashes, reproducibility | VERIFIED |
| Frozen target (annotated tag, peeled commit, clean worktree) | VERIFIED |

---

## 8. Conditions and residual assumptions

1. **F1 correction:** use the effective \(y\)-degree for the `m=0` term in
   `verify_monotonicity` (or add the explicit inequality
   `j/Y-\lambda<0`), and run the check with the appropriate `Y` in the
   dominance path. The bound is already independently verified.
2. **Classical analytic facts:** parity of \(\Phi\), analyticity in
   \(|\Im x|<\pi/8\), and the localisation of the nearest singularity at
   \(t=-\pi^2/64\) are assumed as classical theta facts. They were
   numerically confirmed but not formalized.
3. **Trusted computing base:** correctness of Arb/acb (and
   `arb_series`), including outward rounding and complex disks, is assumed
   as declared in `TRUSTED_CORE.md`.
4. **Compact/vectorial scope:** the cell-by-cell bounds of
   \([0.01,0.2]\) and \([0.2,1]\) are accepted on the basis of the
   provided checkers (compact: 190/190 re-executed; vectorial: four
   cells re-executed) and independent direct sample evaluations; they
   were not independently reimplemented for all cells.
5. **PR grid portability:** the `math.exp` grid remains a libm-dependent
   construction. It is not soundness-critical because the cover uses
   \(C_{\max}\), not \(PR_{\max}\).

---

## 9. Limits of the audit

- No formal verification (Lean/Coq/proof assistant) was performed.
- Arb/acb and the classical analytic facts were not machine-verified.
- The compact and vectorial cell bounds were not independently
  reimplemented for all 190/800 cells; the audit relied on the provided
  checkers (re-executions), the compact `--full` run, and independent
  sample direct evaluations.
- The audit is limited to the stated target and materials; post-target
  commits and the author's uncommitted worktree changes were not used as
  proof.
- The errata were used only to avoid misreading the documentation; they
  do not change the frozen target.
- No consequence for the Riemann Hypothesis is claimed or inferred.

---

## 10. Commands and useful hashes

**Target verification (clean checkout):**

```bash
git worktree add /tmp/audit-f4 audit-target-2026-12-04
git rev-parse 'audit-target-2026-12-04^{}'
# 3cc32adca6c320734e6cdec03d9e530bf84954c1
git cat-file -t audit-target-2026-12-04
# tag
git status --porcelain
# empty
```

**Project checkers (in `/tmp/audit-run`):**

```bash
python scripts/check_f4_near_zero_cover.py --tamper
python scripts/verify_shift_all.py
python scripts/check_dominance.py --tamper
python scripts/check_f4_compact.py --full
python scripts/check_f4_vector.py
```

**Manifest reproducibility (in `/tmp/audit-manifest`):**

```bash
python scripts/build_manifest.py
# rebuilt MANIFEST.json is byte-identical to the target
```

**Independent audit scripts (in `/tmp/audit-work`, not part of the
target):**

```text
A1_symbolic.py          symbolic identities and 960 shift coefficients
A2_dominance.py         C_r, PR_r, B_r, 109 products, tail
A3_cert_structure.py    hashes, cover structure, directional products
B1_M4.py                M_s, M4, remainder, evenness
B2_leaves.py            s/f4 coefficients and eight leaves
B3_direct_eval.py       direct f4(s(t)) at five near-zero points
C1_assembly.py          interfaces, coverage, provenance, manifest
C2_sample_checks.py     compact/vector direct sample checks
```

**Versions:** Python 3.14.4; python-flint 0.9.0; SymPy 1.14.0.

**Target tag:** `audit-target-2026-12-04` (annotated), peeled
`3cc32adca6c320734e6cdec03d9e530bf84954c1`.

**Manifest:** canonical SHA-256
`de60ba437012ac87b0969f8291be5ef9fd8abe3ba1ba5ab4698140adb50925b2`;
file SHA-256
`1fe20c1ac95a6b2ad65a830cd9fc88fa46efb892c795e5c827ac3b0cd46bc23d`.

**Current certificate file SHA-256 (from `MANIFEST.json`):**

| File | File SHA-256 |
|---|---|
| `f_shift_all_030.json` | `1bca1e1cabec750d5cc05c718275fc8bb405c63d60b50078b7a83fd33c6c7ca1` |
| `f4_near_zero_cover.json` | `b43cc951445fe1d00169ee702971ecdd1b452ef3c342c7ae9a98fa1f0dc5b62f` |
| `f4_compact_001_02.json` | `5b9b6f661f81080dcbc57dd6457f49c5d7781e469051e29c9fd038f5e13cef64` |
| `f4_vector_02_1.json` | `11405a25576dd2c08ac05db8679e78cb08a99e78d3b0bb0a4927647fc1cc2bcc` |
| `dominance_constants.json` | `300901517534081a453a73f69c9f3e82e300ee18f249a9274d110553e72d1a28` |
| `dominance_cover.json` | `9ee3b4339f4ef2c7356fc62721ae5359950cf18953d3144549b1f3700604e6b5` |

**Certificate canonical SHA-256 (current artifacts):**

| File | Canonical SHA-256 |
|---|---|
| `f_shift_all_030.json` | `104197550be2165375a768e146640ac0f5d6d4f8e2018d6327431a3e2702e40b` |
| `f4_near_zero_cover.json` | `50d59ddd9963235d674937f1e7773a94b2631dc387fa1a08ca1d08ae3372c5c7` |
| `f4_compact_001_02.json` | `bc8280f6684a2f2fede1632a20a3001723122a4f14122df8707311f06e8200aa` |
| `f4_vector_02_1.json` | `88df53c6891232c86760b24feca2d7417be7fa2cd28519f1119fb095565c8ca4` |
| `dominance_constants.json` | `bd8cbcec63dd141e725cb4b0f1227b2aa765d7101ee684093ca43d10d7766360` |
| `dominance_cover.json` | `8ec8e74d8ae96d46041f4e60d3bcbe5e62d1fd924f9d881ecb5151325be54fee` |

**Code/artifact commits (from `MANIFEST.json`):**

| Artifact | Code commit | Artifact commit |
|---|---|---|
| `f_shift_all_030.json` | `40c5dcd3a3975277fab77a976088bc0064c463bc` | `971680bd6a3170bbc1ee9fa83c9e94b0e697712b` |
| `f4_near_zero_cover.json` | `0c11ff56d0cdaf82f575ecf48bdf10d484e66133` | `6a1b3dc69c9fe5badc92f6d1558c34888b196853` |
| `f4_compact_001_02.json` | `40c5dcd3a3975277fab77a976088bc0064c463bc` | `971680bd6a3170bbc1ee9fa83c9e94b0e697712b` |
| `f4_vector_02_1.json` | `881823b28a79f652f8c08c0178b142f8c6d2338b` | `a0c32ffec1146bdd4adc08f064b9f109e791261a` |
| `dominance_constants.json` | `a30282e7f7c92bef244c0b22fb5d61af5cc85e27` | `64a7d5d1b3dfe97001b89eeb0b83dbc7e7796f22` |
| `dominance_cover.json` | `064011ba7e7fe8f8dcd9d6aef691575d2a844cd8` | `3c0e48b90a966326d8cec1c2ca89c3437e50f18f` |

---

## 11. Conclusion

The audit is consistent with the synthetic verdict **“Proof survives
with conditions”**. The dominance \([1,\infty)\) and the \(M_4\)/leaves
\([0,0.01]\) components were independently reimplemented and reproduced;
the assembly, coverage and provenance are verified. The only concrete
defect is the Minor `m=0` monotonicity check (F1), whose bound is valid
and independently verified. The compact/vectorial cell bounds remain
conditioned on the provided checkers and sample evaluations, not on a
full independent reimplementation. The report is **not** a formal
verification and does **not** claim any consequence for the Riemann
Hypothesis.

Suggested next steps, without applying fixes to the frozen target:

1. Correct F1 in a future commit (effective \(y\)-degree for `m=0`; add
   the check in the dominance path with \(Y=Y_1\)).
2. Use Arb endpoints for the `PR` grid (F4) and align the generator tail
   with the checker's `eps_max` (F2).
3. Consider an independent cell-by-cell reimplementation of the compact
   and vectorial bounds, or a formal/interval re-derivation of the
   `Series`, `polar_min` and propagation steps.
4. Formalize or explicitly assume the classical parity/analyticity facts
   and the Arb/acb TCB in the final publication.
