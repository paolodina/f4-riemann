# Delta audit report — \(f_4(t)>0\) on \([0,\infty)\)

**Date:** 2026-12-04

**Auditor:** clean-context AI instance of model `deepseek-flash`
(model/provider as declared by the session environment; provider not
otherwise exposed). This instance did not write the code, certificates
or documentation of the project, and did not participate in the v1
audit. The v1 report was treated as material to be checked, not as
evidence.

**Target:** annotated tag `audit-target-2026-12-04-v2`, tag object
`4b130960e8ef4d98b22e342f80638dc27e294e1c`, peeled commit
`aaaf04c208c5763a3e9dd34107e317fc55318e39`. The audit was performed on
a clean checkout of the tag at `/tmp/audit-delta-v2`, not on the
author's worktree and not on `main`. `git status --porcelain` was empty
before and after the audit (apart from the ignored `.venv`).
`git cat-file -t audit-target-2026-12-04-v2` returns `tag`.

**Previous target:** `audit-target-2026-12-04`, peeled
`3cc32adca6c320734e6cdec03d9e530bf84954c1` (v1 audit, verdict 2).

**Scope.** Delta audit between the v1 target and the v2 target:
the F1 monotonicity correction, the F2 tail-generator consistency fix,
the F3 wording correction, the regeneration/provenance consequences,
the numerical invariance of the four regenerated certificates, the
manifest, and re-execution of the project checkers. The audit is
computer-assisted and is **not** a formal verification (no Lean/Coq/
proof assistant). No implication for the Riemann Hypothesis is claimed
or inferred.

**Materials, in the prescribed order:**

1. `docs/TRUSTED_CORE.md` (and the identical copy in the tag checkout).
2. `docs/AUDIT_DELTA_V2.md`.
3. `docs/AUDIT_TARGET.md` (v2 sections).
4. `docs/AUDIT_CHALLENGE_F4.md`.
5. `docs/M4_DERIVATION.md`.
6. v1 report `docs/audit/2026-12-04_independent_audit_report.md` and the
   archived v1 audit scripts `docs/audit/scripts/2026-12-04/`.
7. The certificates, checkers and logs at the tag, in particular
   `results/certificates/MANIFEST.json` v1.1 and the six current
   artifacts.

`docs/review/` was not used as proof. Post-target commits (including the
new paper drafts and the uncommitted paper corrections visible in
`git diff` of the author's worktree) were not used as proof; they do not
move the frozen target.

**Environment:** Python 3.14.4; python-flint 0.9.0; SymPy 1.14.0;
mpmath 1.3.0; `uv` 0.13.12. A fresh environment was created in the tag
checkout with `uv sync --frozen`. The target worktree was not modified
in code or certificates; independent scripts and caches were kept in
`/tmp/audit-work-delta`, and the manifest was rebuilt in a separate
worktree `/tmp/audit-manifest-v2`.

---

## 1. Synthetic verdict

**Verdict: 2. Proof survives with conditions** (one of the five
verdicts of `AUDIT_CHALLENGE_F4.md` §7).

The delta is clean: the F1 check now uses the effective \(y\)-degree
\(d=j\) for \(m=0\) and is invoked in the dominance path with
\(Y=Y_1\); the F2 generator now uses
\(\varepsilon_{\max}=\varepsilon_0(\log y_0)^8\) exactly as the
checker; the F3 wording now states Cauchy's estimate on the circle of
radius \(R_{\mathrm{OUT}}-R_{\mathrm{IN}}\). All four regenerated
certificates are numerically identical to v1 outside the provenance
fields, field by field and value by value. All six manifest entries,
canonical hashes, file hashes, `code_sha256`,
`code_sha256_at_commit`, artifact commits and log tokens verify; the
manifest rebuilds byte-identically (on the target date). All five
checkers pass, including `--full` over 190 compact and 800 vector cells.
Every stored compact lower was also checked directly at its cell centre
against an independent theta-series evaluation, and every stored
vector \(E_4\) was checked directly at its cell centre; all pass.

The residual conditions of the v1 audit remain: classical
parity/analyticity of \(\Phi\) and singularity location, the Arb/acb
trusted computing base, the lack of a full independent cell-by-cell
reimplementation of the compact/vector interval bounds, and the
binary-floating-point PR grid. The delta audit does not remove them.
Two informational findings are recorded: an inexact closed form in the
new F1 docstring, and the date-dependence of the manifest `generated`
field. Neither affects any mathematical or computational bound.

---

## 2. What was independently reimplemented vs only re-executed

### 2.1 Independently reimplemented (no import of the project generators)

- The exact expansion \(L_0^j=\sum_m a_{j,m}(y,\lambda)\,d^m/dy^m\)
  for \(j\le8\), its verification on monomials, and the actual
  \(y\)-degree of every \(a_{j,m}\), including \(m=0\).
- The F1 inequalities for all \(n=8,\dots,20\), \(j=1,\dots,8\),
  \(m=0,\dots,j\) (572 triples), at \(Y=\pi e^{1.2}\),
  \(Y=Y_1=\pi e^4\), and the actual `e0_bound` settings
  \(Y=\pi e^{4\sqrt{t_{\min}}}\) for \(t_{\min}=0.2,0.5\) (and
  \(0.01\), although the latter is not a valid `e0_bound` setting
  because its theta tail is not negligible).
- The constants \(C_r\) (\(r=0,\dots,8\)), \(A_{\max}\), \(U_S\),
  \(K=U_S A_{\max}^{16}\), \(N_{4,00}\), \(PR_r\) on an independent
  1000-cell linear Arb grid, and the uniform tail constant
  \(B_{\max}\).
- The 109 majorant products \(16\varepsilon(1+\varepsilon)^{15}
  A/f_4(s_1)\) on the true partition: the vector majorant
  \(M_r(y)\) was maximized by high-precision optimization rather than
  interval overestimation, then propagated through the four Laguerre
  iterations. The stored `product_upper` values were compared against
  this tight independent majorant.
- The tail at \(y=1000\) with the correct
  \(\varepsilon_{\max}=\varepsilon_0(\log y_0)^8\), the old
  \(\varepsilon_0\) variant, and the high-precision numerical
  difference between them.
- The recursive field-by-field comparison of the v1 and v2
  certificates, with the prescribed provenance exclusions.
- The canonical and file hashes, the `code_sha256` construction
  (path, NUL, bytes, NUL, sorted), `code_sha256_at_commit`, artifact
  commits, log tokens, the manifest canonical hash, and the
  `AUDIT_DELTA_V2.md` artifact table.
- Direct evaluations of \(f_4(s(t))\) from the theta series and the
  Laguerre recurrence at the centres of all 190 compact cells, and of
  \(\delta_4=f_4(s)/f_4(s_1)-1\) at the centres of all 800 vector
  cells, compared with the stored compact `lower - rad` and the stored
  vector `e4_upper + e4_rad`.

The dominance reimplementation was written from the mathematical
definitions and its intermediate identities were rechecked
symbolically; the archived v1 `A2_dominance.py` script (itself free of
project-generator imports) was used only as a cross-check of the
derivation, not as an authority. The v1 audit's numerical conclusions
were not assumed; the v2 stored values were compared to the new
independent computation.

### 2.2 Only re-executed

- `check_f4_near_zero_cover.py --tamper`
- `check_dominance.py --tamper`
- `check_f4_compact.py --full` (all 190 cells, generator re-execution)
- `check_f4_vector.py --full` (all 800 cells, generator re-execution)
- `verify_shift_all.py`
- `build_manifest.py` (separate worktree, byte-identical result)

These checkers import the project's generator functions; they verify
the stored data against a re-execution of the same code, not against an
independent derivation.

### 2.3 Only inspected

- The compact `cell_lower` internals (`f4_series`, `complex_bound`,
  `tail_f4_bound`, the interval AD in `perturbation_bound.py`) and the
  vector \(E_4\) machinery (Taylor model, polar bound, propagation).
- The `Series` class and the `arb_series` arithmetic.
- The logs and the provenance plumbing (independently reimplemented at
  the hash level).

### 2.4 Not independently reimplemented

- A cell-by-cell independent interval reimplementation of the 190
  compact lower bounds and the 800 vector \(E_4\) bounds over the whole
  cells. The delta audit verifies exact v1/v2 value invariance, runs
  the project's `--full` re-executions, and performs independent direct
  evaluations at every cell centre, but it does not replace the
  provided cell machinery. This remains a residual condition (G.3).
- Arb/acb correctness and the classical analytic facts (G.1, G.2).
- Any formal verification.

---

## 3. Phase A — F1 monotonicity correction

**Code diff inspected:** `3cc32ad..aaaf04c` for
`scripts/certify_tail_e0.py`, `scripts/certify_dominance_constants.py`
and `scripts/certify_dominance_t.py`. The F1 diff is exactly:

- `verify_monotonicity()` drops the `m == 0` special case and computes
  \(d=\deg_y L_0^j[m]\) for every \(m\);
- `C_values()` sets `E.X = arb(1)`, `E.Y = Y1`, and calls
  `E.verify_monotonicity()`;
- `certify_dominance_t.py` adds
  `eps_max = eps0 * logy**8` and uses `(1 + eps_max)**15` (F2).

| Check | Independent result | Status |
|---|---|---|
| For \(m=0\), the effective \(y\)-degree is \(j\), not 0 | Exact symbolic recurrence gives \(\deg_y a_{j,0}=j\) for \(j=1,\dots,8\); the leading term is \((-2\lambda y)^j\), with lower-degree terms for \(j\ge2\) | VERIFIED |
| `verify_monotonicity()` uses the actual degree for every \(m\), including \(m=0\) | Source has no `m == 0` branch; it computes `sp.Poly(sp.expand(L0_COEFF[j][m]), y).degree()`; execution passes | VERIFIED |
| `C_values()` invokes the corrected check in the dominance path with \(Y=Y_1\) | Source sets `E.Y = Y1` before `E.verify_monotonicity()`; runtime inspection after `C_values()` shows `E.Y = 171.525147043719...`; execution passes | VERIFIED |
| \(j/Y-\lambda<0\) for \(n=8\), \(j=8\), \(m=0\), \(\lambda=63\) at \(Y=\pi e^{1.2}\) | \(8/Y-63=-62.233015237\ldots<0\) | VERIFIED |
| Same at \(Y=Y_1=\pi e^4\) | \(8/Y_1-63=-62.953359609\ldots<0\) | VERIFIED |
| All 572 triples \(n=8..20\), \(j=1..8\), \(m=0..j\) at the requested \(Y\) values | Both `d/Y - 2q/(2Y-3) - lambda < 0` and `d/Y - lambda < 0` hold; tightest margin is 62.233 at \(Y=\pi e^{1.2}\), \(n=8,j=8,m=0,d=8,q=1\); all larger at \(Y_1\) and at the valid `e0_bound` settings \(t_{\min}=0.2,0.5\) | VERIFIED |
| `e0_bound` path with the corrected check | `e0_bound("0.2")` and `e0_bound("0.5")` pass; \(Y=18.79487578\ldots\) and \(53.15206788\ldots\) | VERIFIED |
| Numerical payload of the corrected path | v1 and v2 `C`, `PR`, `C_max`, `PR_max`, `PR_tail_uniform`, `K`, `N4_00` are identical strings | VERIFIED |
| New docstring statement \(a_{j,0}(y)=(-2\lambda y)^j\) | False for \(j\ge2\): \(L_0^2\) applied to 1 gives \(4\lambda^2y^2-4\lambda y\), not \(4\lambda^2y^2\). The degree claim \(d=j\) is correct; the code uses the actual polynomial and all its coefficients | INCORRECT (Informational; no effect on the check) |

**Remark on the inequality.** The mathematically sufficient condition
is \(d/Y-\lambda<0\): for \(y\ge Y\),
\(\log\)-derivative of the majorant is at most
\(d/y-2q/(2y-3)-\lambda<d/Y-\lambda<0\), because the negative
\(-2q/(2y-3)\) term only helps and \(d/y\le d/Y\). The code checks both
this stronger form and \(d/Y-\lambda<0\). Thus the F1 correction is a
genuine strengthening (the old \(d=0\) check was vacuous for \(m=0\)),
and the numerical bound is unchanged and valid. The literal
\(Y=\pi e^{1.2}=10.43045\ldots\) requested in the delta brief is not
the actual `e0_bound` setting; the latter is
\(Y=\pi e^{4\sqrt{t_{\min}}}\), i.e. \(18.79487\ldots\) for
\(t_{\min}=0.2\) and \(53.15206\ldots\) for \(t_{\min}=0.5\). Both the
literal value and the actual settings were checked and pass with large
margins.

---

## 4. Phase B — F2 tail-generator consistency

| Check | Independent result | Status |
|---|---|---|
| Generator uses \(\varepsilon_{\max}=\varepsilon_0(\log y_0)^8\) in \((1+\varepsilon_{\max})^{15}\) | `certify_dominance_t.py`: `eps_max = eps0 * logy**8`, then `(1 + eps_max)**15`, with `y0=1000`, `logy=y0.log()` | VERIFIED |
| Checker uses the same formula | `check_dominance.py`, `tail_for`: identical `eps_max = eps0 * logy**8` and `(1 + eps_max)**15` | VERIFIED |
| Mathematical size of the correction | \(\varepsilon_0=1.503282018\ldots\cdot10^{-1280}\), \((\log 1000)^8=5184364.729595\ldots\), \(\varepsilon_{\max}=7.793562272\ldots\cdot10^{-1274}\); \((1+\varepsilon_{\max})^{15}/(1+\varepsilon_0)^{15}-1=1.169034115\ldots\cdot10^{-1272}\) | VERIFIED |
| Effect on the stored 30-digit tail | Relative change \(1.169\ldots\cdot10^{-1272}\), i.e. \(10^{1242}\) below the 30-digit relative resolution \(10^{-30}\); the absolute change (\(\approx10^{-2037}\)) is far below the absolute resolution (\(\approx10^{-796}\)) of a tail of size \(4.7273\cdot10^{-766}\) | VERIFIED |
| Stored `tail_upper` remains a valid upper bound for the correct formula | High-precision recomputation with the correct \(\varepsilon_{\max}\) gives \(4.7273098687554511418\ldots\cdot10^{-766}\); stored `tail_upper` is \(4.72730986875545114176695407642\cdot10^{-766}\), larger by the explicit \(1.000004954\cdot10^{-25}\) conversion margin (absolute margin \(\approx10^{-790.33}\), five orders above the 30-digit resolution) | VERIFIED |
| Generated tail string unchanged v1→v2 | At `dps=200` both \((1+\varepsilon_0)^{15}\) and \((1+\varepsilon_{\max})^{15}\) are enclosed as a ball around 1 with rounding radius of order \(10^{-200}\), so the true \(10^{-1272}\) correction is absorbed by outward rounding; the stored 30-digit `tail_upper` is byte-identical between v1 and v2 | VERIFIED |
| Checker re-execution | `check_dominance.py --tamper` recomputes the tail with `eps_max`; stored `tail_upper >= recomputed`; passes | VERIFIED |

The F2 fix is therefore a consistency correction with no numerical
consequence at the stored precision. It is not a soundness repair: the
old stored tail already dominated the true bound because of the
\(10^{-25}\) conversion margin, and the new formula matches the checker.

---

## 5. Phase C — F3 wording

| Check | Result | Status |
|---|---|---|
| §4 states Cauchy's estimate on the circle of radius \(R_{\mathrm{OUT}}-R_{\mathrm{IN}}\) centred at \(t\) | Current text: “For \(|t|\le R_{\mathrm{IN}}\), the circle of radius \(R_{\mathrm{OUT}}-R_{\mathrm{IN}}=0.05\) centered at \(t\) lies in \(|z|\le R_{\mathrm{OUT}}\); Cauchy's integral formula on that circle gives …” | VERIFIED |
| The stated geometry is correct | \(|z|\le|t|+|z-t|\le R_{\mathrm{IN}}+(R_{\mathrm{OUT}}-R_{\mathrm{IN}})=R_{\mathrm{OUT}}\) | VERIFIED |
| No “annulus” wording remains in `M4_DERIVATION.md` | §4 now uses the circle wording. The only occurrences of “annulus” in the repository are the delta note and the v1 report, both describing the old wording; none in `M4_DERIVATION.md` | VERIFIED |
| Formula unchanged | \(|s^{(r)}(t)|\le r!M_s/0.05^r\), \(r=0,\dots,8\), matches `initial_derivative_bounds` | VERIFIED |

---

## 6. Phase D — Numerical invariance

The four regenerated certificates (and, as a control, the two unchanged
ones) were compared recursively between `3cc32ad` and `aaaf04c`,
excluding exactly `commit`, `code_sha256`, `sha256`,
`constants_sha256`, `dirty_code` and `source`.

| Artifact | Payload leaves compared | Differences outside provenance | Status |
|---|---:|---:|---|
| `dominance_constants.json` | 43 | 0 | VERIFIED |
| `dominance_cover.json` | 451 | 0 | VERIFIED |
| `f4_compact_001_02.json` | 960 | 0 | VERIFIED |
| `f4_vector_02_1.json` | 9613 | 0 | VERIFIED |
| `f4_near_zero_cover.json` (control) | 58 | 0 | VERIFIED |
| `f_shift_all_030.json` (control) | 55750 | 0 | VERIFIED |

Value-level checks:

| Quantity | Result | Status |
|---|---|---|
| \(C_r\), \(r=0,\dots,8\) | Identical v1/v2; stored values are upper bounds of the independent recomputation for every \(r\) | VERIFIED |
| \(PR_r\), \(r=0,\dots,8\) | Identical v1/v2; independent 1000-cell linear Arb scan gives \(PR_8=1.294342708366\ldots\cdot10^{7}\le\) stored \(1.753669401579\ldots\cdot10^{7}\) | VERIFIED |
| 109 `product_upper` values | Identical v1/v2 (109 distinct strings). Independent tight majorant recomputation: every stored `product_upper` exceeds the tight value; minimum ratio stored/tight \(=1.171422422\ldots\) at interval 28, maximum ratio \(25.704036564\ldots\) at interval 29; maximum tight product \(2.523934841834311535826870\ldots\cdot10^{-67}\) | VERIFIED |
| `tail_upper` string | Identical v1/v2: `4.72730986875545114176695407642e-766`; stored ≥ correct-formula recomputation (Phase B) | VERIFIED |
| 190 compact `lower` and `rad` | Identical v1/v2, all 190 (value invariance VERIFIED); every stored guarantee `lower - rad` is positive; coverage `[0.0100,0.2000]` with no gaps; `check_f4_compact.py --full` re-executes all 190; full-cell interval derivation not independently reimplemented | VERIFIED WITH CONDITIONS (G.3) |
| 800 vector `e4_upper`, `e4_rad`, `M_upper`, `M_rad` | Identical v1/v2, all 800 (value invariance VERIFIED); every `e4_upper + e4_rad < 1`; coverage `[0.2000,1.0000]` with no gaps; `check_f4_vector.py --full` re-executes all 800; full-cell interval derivation not independently reimplemented | VERIFIED WITH CONDITIONS (G.3) |
| \(K\), \(A_{\max}\), \(U_S\), \(U_{S,\mathrm{computed}}\), \(N_{4,00}\) | Identical v1/v2; stored upper/lower directions hold against the independent recomputation; `N4_00` stored is below the independent lower \(1.5566019901048976306\ldots\cdot10^{45}\) | VERIFIED |
| Direct compact cell-centre evaluations | All 190: independent \(f_4(s(t_0))\) ≥ stored `lower - rad`; minimum relative margin \(0.541331\ldots\) (first cell, \(t_0=0.01050\)) | VERIFIED |
| Direct vector cell-centre evaluations | All 800: independent \(|\delta_4|\le\) stored `e4_upper + e4_rad`; worst ratio \(3.534633\ldots\cdot10^{-3}\) in \([0.2000,0.2010]\); \(f_4(s)>0\) in every cell | VERIFIED |

**Note on interval dependency.** A naive recomputation at higher
precision can produce a *looser* upper bound than the generator's
`dps=200` bound, because the cell polynomial \(P_j(y)\) is evaluated
over a unit-width interval with significant dependency
overestimation. This is not a violation: both enclosures are upper
bounds; the tight independent majorant is comfortably below every
stored value (minimum ratio 1.17). The two cells that first appeared
“below” a higher-precision interval recomputation were rechecked in
this way and are valid.

---

## 7. Phase E — Provenance and manifest

| Check | Result | Status |
|---|---|---|
| Manifest schema/version | `f4-artifact-manifest` version `1.1` | VERIFIED |
| Manifest canonical hash | Stored `852649a31b6e230c369d56f090ee69a6d4e3bfe11647d280b888ab09dac8d513`; independently recomputed and equal | VERIFIED |
| Manifest file hash | `f9841157c2d3cf8f617cc0ded02f54b74aacfd7dd533d64a06eb1fef3f13386d` | VERIFIED |
| Six current artifact canonical hashes | `f_shift_all_030` `104197550be2…`, `f4_near_zero_cover` `50d59ddd…`, `f4_compact_001_02` `8ebe9c68…`, `f4_vector_02_1` `020d145e…`, `dominance_constants` `a15750d0…`, `dominance_cover` `ad37654a…`; all recomputed and equal | VERIFIED |
| File hashes | All six match the manifest `file_sha256` | VERIFIED |
| `code_sha256` for current files | All six match the bytes of the declared `CODE_FILES` in the tag checkout | VERIFIED |
| `code_sha256_at_commit` | All six match the same code files at the declared `code_commit` | VERIFIED |
| `code_commit` equals the certificate's `commit` | All six | VERIFIED |
| Artifact commits | All six `artifact_commit`s contain exactly the current file bytes (`git show commit:path` equals the file); all are ancestors of `aaaf04c` | VERIFIED |
| Logs | Each certificate's log contains `code_sha256=…`, `commit=…`, `hash=…` (and the shift hash for the vector certificate) | VERIFIED |
| Historical manifest entries | Three historical JSONs: file hashes and artifact-commit bytes verify; `code_commit` null/older as declared; all ancestors of the target | VERIFIED |
| `AUDIT_DELTA_V2.md` artifact table | All six canonical/code/artifact commit prefixes match the manifest: `a15750d0/a447ac4/9993035`, `ad37654a/a447ac4/9993035`, `8ebe9c68/a447ac4/9993035`, `020d145e/a447ac4/9993035`, `10419755/40c5dcd/971680b`, `50d59ddd/0c11ff5/6a1b3dc` | VERIFIED |
| `build_manifest.py` reproducibility | Run in a separate worktree `/tmp/audit-manifest-v2` at the tag; rebuilt `MANIFEST.json` is byte-identical to the target (same SHA-256 `f9841157…`) | VERIFIED (on 2026-12-04; see Finding D2) |
| Only the expected files changed | `git diff --name-only 3cc32ad aaaf04c -- results/certificates/` lists exactly the four regenerated certificates plus `MANIFEST.json`; `f_shift_all_030.json` and `f4_near_zero_cover.json` are byte-identical v1/v2 | VERIFIED |

---

## 8. Phase F — Checker execution (fresh environment)

All commands were run in `/tmp/audit-delta-v2` with the fresh `.venv`
created by `uv sync --frozen`.

| Command | Result | Status |
|---|---|---|
| `check_f4_near_zero_cover.py --tamper` | pass; 8 leaves; coverage `[0,0.010000…]`; `min_lower = 9.89056734262137312057112565…·10^27`; tamper test ok | VERIFIED |
| `check_dominance.py --tamper` | pass; 109 intervals; max product `2.523934841834311535826870028106…·10^{-67}`; tail `4.727309868755451141766953603686…·10^{-766}`; provenance hashes `a15750d0…`, `ad37654a…`; tamper test ok | VERIFIED |
| `check_f4_compact.py --full` | pass; 190/190 cells; coverage `[0.0100,0.2000]` no gaps; minimum guaranteed lower `5.042783·10^{-46}`; provenance commit `a447ac4fd3fc`, code `53888ae221b6` | VERIFIED |
| `check_f4_vector.py --full` | pass; 800/800 cells; coverage `[0.2000,1.0000]` no gaps; maximum \(E_4\) upper `1.989·10^{-13}` in `[0.2000,0.2010]`; provenance commit `a447ac4fd3fc`, code `4c2cf13bf194`; shift hash `104197550be2` | VERIFIED |
| `verify_shift_all.py` | pass; \(N_k(X_0,Y_0)>0\) and identity \(N_k=d_kx^mP_k\) verified for \(k=1,\dots,4\); 8+40+176+736 positive coefficients, 0 nonpositive | VERIFIED |
| `build_manifest.py` in `/tmp/audit-manifest-v2` | byte-identical manifest | VERIFIED |

---

## 9. Phase G — Residual conditions

The v1 residual conditions are unchanged by this delta. The delta audit
does not remove any of them.

| Residual condition | Delta status |
|---|---|
| G.1 Classical parity/analyticity of \(\Phi\), analyticity in \(|\Im x|<\pi/8\), nearest singularity at \(t=-\pi^2/64\) | Unchanged; still assumed as classical theta facts, not machine-checked. The delta touches no M4 analytic step except the F3 wording. |
| G.2 Arb/acb TCB correctness, including outward rounding and complex disks | Unchanged; assumed as declared in `TRUSTED_CORE.md`. |
| G.3 Compact/vector cell coverage: 190/800 cells not independently reimplemented cell-by-cell | Unchanged. The delta verifies exact v1/v2 value invariance, runs the project's full re-executions, and adds independent direct evaluations at all 190/800 cell centres; it does not replace the provided cell machinery over the whole cells. |
| G.4 PR grid portability (`math.exp` binary floating point, shared libm) | Unchanged. The cover uses \(C_{\max}=C_8\), not \(PR_{\max}\), so this is not soundness-critical; the checker shares the grid. |
| G.5 Manifest reproducibility is date-dependent | New informational caveat D2; `generated=2026-12-04`, and the rebuild on 2026-12-04 is byte-identical. |
| G.6 Not a formal verification | Unchanged. |

---

## 10. Findings

### D1 — Informational: inexact closed form in the new F1 docstring

- **Severity:** Informational.
- **Location:** `scripts/certify_tail_e0.py`, `verify_monotonicity()`,
  docstring (and the same formula repeated in the v1 report §3).
- **Problem:** the docstring says that for \(m=0\) the term is
  \(a_{j,0}(y)=(-2\lambda y)^j\). This is exact only for \(j=1\). For
  \(j\ge2\), \(a_{j,0}\) has lower-degree terms: for example
  \(L_0^2\) applied to \(1\) gives \(4\lambda^2y^2-4\lambda y\), not
  \(4\lambda^2y^2=(-2\lambda y)^2\). The \(y\)-degree is nevertheless
  \(j\), because the leading coefficient is \((-2\lambda)^j\).
- **Consequence:** none for the check. The code computes the actual
  `sp.Poly(...).degree()` of the full polynomial and the majorant
  `poly_abs_sum` uses all coefficients. The degree \(d=j\) is correct,
  and all inequalities hold. The false closed form is only
  documentation.
- **Minimal reproduction:**
  ```python
  import sympy as sp
  y, lam = sp.symbols('y lam', positive=True)
  print(sp.expand((-2*lam*y)**2))            # 4*lam**2*y**2
  # L0^2 applied to f=1: L0(f)=2y f' - 2 lam y f = -2 lam y
  # L0(-2 lam y) = -4 lam y + 4 lam**2*y**2
  ```
- **Correction:** reword to “\(a_{j,0}\) has degree \(j\) and leading
  term \((-2\lambda y)^j\)”; the same correction should be applied to
  the v1 report's phrase. Not applied to the frozen target.

### D2 — Informational: manifest reproducibility depends on the run date

- **Severity:** Informational.
- **Location:** `scripts/build_manifest.py`, `generated =
  date.today().isoformat()`.
- **Problem:** the manifest canonical hash covers the `generated`
  field. The target manifest has `generated=2026-12-04`; a rebuild on a
  different date would produce a different `generated` value and
  canonical hash. The byte-identical rebuild verified here was run on
  2026-12-04, the same date.
- **Consequence:** none for the certificates or the mathematical
  chain. The delta note's statement that `MANIFEST.json` v1.1 is
  “reproducible” should be read as reproducible on the generation
  date, or with the date fixed.
- **Reproduction:** run `python3 scripts/build_manifest.py` on any
  other date; the `generated` field and `sha256` change.
- **Correction:** derive `generated` from the target commit/tag date,
  or accept a date argument, or document the date condition. Not
  applied to the frozen target.

No Critical, Major or Minor finding was identified in the delta. The
two findings above do not affect any inequality, certificate value,
coverage statement, or provenance binding.

---

## 11. Conditions and residual assumptions

1. The F1 correction is accepted: the effective degree for \(m=0\) is
   \(j\), the dominance path checks it with \(Y=Y_1\), and the
   inequality holds for all required triples. Finding D1 only corrects
   the explanatory closed form.
2. Classical parity/analyticity of \(\Phi\), analyticity in the strip
   \(|\Im x|<\pi/8\), and the nearest singularity at \(t=-\pi^2/64\)
   remain assumed classical facts, not formalized here.
3. Arb/acb correctness remains assumed as the trusted computing base.
4. The compact \([0.01,0.2]\) and vector \([0.2,1]\) cell bounds remain
   accepted on the basis of the provided `--full` re-executions,
   exact v1/v2 value invariance, and independent direct evaluations at
   every cell centre; they were not independently reimplemented as
   full-cell interval bounds.
5. The PR grid remains a libm-dependent construction; it is not
   soundness-critical because the cover uses \(C_{\max}\), not
   \(PR_{\max}\).
6. Manifest byte-identical reproduction is date-conditional (D2).
7. No formal verification was performed.

---

## 12. Limits of the delta audit

- This is a delta audit, not a fresh full audit of every component. The
  unchanged parts of the chain were checked at the level of exact
  v1/v2 equality, re-execution of the provided checkers, and the v1
  audit's materials; they were not re-derived from scratch.
- The compact `cell_lower` and vector \(E_4\) machinery were inspected
  and re-executed but not independently reimplemented over entire
  cells. The direct evaluations at all 190/800 cell centres are not a
  substitute for a full interval proof.
- Arb/acb and the classical analytic facts were not machine-verified.
- `docs/review/` and post-target commits (including the paper
  corrections in the author's worktree) were not used as proof.
- No implication for the Riemann Hypothesis is claimed or inferred.

---

## 13. Commands and hashes used

**Target verification (clean checkout):**

```bash
git worktree add /tmp/audit-delta-v2 audit-target-2026-12-04-v2
cd /tmp/audit-delta-v2
git rev-parse 'audit-target-2026-12-04-v2^{}'
# aaaf04c208c5763a3e9dd34107e317fc55318e39
git cat-file -t audit-target-2026-12-04-v2
# tag
git status --porcelain
# empty
```

Tag object `4b130960e8ef4d98b22e342f80638dc27e294e1c`; peeled
`aaaf04c208c5763a3e9dd34107e317fc55318e39`; v1 peeled
`3cc32adca6c320734e6cdec03d9e530bf84954c1`.

**Environment:**

```bash
uv sync --frozen
# Python 3.14.4, python-flint 0.9.0, SymPy 1.14.0, mpmath 1.3.0
```

**Checkers (in `/tmp/audit-delta-v2`):**

```bash
.venv/bin/python scripts/check_f4_near_zero_cover.py --tamper
.venv/bin/python scripts/check_dominance.py --tamper
.venv/bin/python scripts/check_f4_compact.py --full
.venv/bin/python scripts/check_f4_vector.py --full
.venv/bin/python scripts/verify_shift_all.py
```

**Manifest rebuild (in `/tmp/audit-manifest-v2`, a separate worktree):**

```bash
python3 scripts/build_manifest.py
cmp -s /tmp/audit-manifest-v2/results/certificates/MANIFEST.json \
       /tmp/audit-delta-v2/results/certificates/MANIFEST.json
# byte-identical
```

**Independent audit scripts (in `/tmp/audit-work-delta/scripts/`, not
part of the target):**

```text
compare_artifacts.py        recursive v1/v2 certificate comparison
f1_monotonicity.py          L0^j degrees and F1 inequalities
f1_exec.py                  runtime checks of e0_bound/C_values
independent_dominance.py    C_r, PR_r, A_max, U_S, K, N4_00, products, tail
probe_products.py           generator intermediate probe
probe_compare.py            independent/generator M-vector comparison
probe_dps.py                precision sensitivity probe
probe_cancel.py             polynomial conditioning probe
probe_sup.py                true sup vs Arb enclosure
probe_coeffs.py             coefficient-convention probe
tight_products.py           tight true majorant for flagged cells
tight_all_products.py       tight majorant for all 109 products
direct_all_cells.py         direct evaluations of all 190/800 cells
provenance_check.py         hashes, commits, logs, manifest, delta table
```

**Commit and artifact hashes:**

| Object | SHA |
|---|---|
| Tag `audit-target-2026-12-04-v2` | `4b130960e8ef4d98b22e342f80638dc27e294e1c` |
| Target commit | `aaaf04c208c5763a3e9dd34107e317fc55318e39` |
| v1 target commit | `3cc32adca6c320734e6cdec03d9e530bf84954c1` |
| F1/F2/F3 fix commit | `a447ac4fd3fc21599868c74ec66341743bda369f` |
| Regeneration commit | `99930350bd80b8f038f55de0b4c71479891811f9` |
| Manifest update commit | `bbb772a60c44320ec3bde27d75bb1397b92b9fcc` |

**Manifest:**

- Canonical SHA-256: `852649a31b6e230c369d56f090ee69a6d4e3bfe11647d280b888ab09dac8d513`
- File SHA-256: `f9841157c2d3cf8f617cc0ded02f54b74aacfd7dd533d64a06eb1fef3f13386d`
- `generated`: `2026-12-04`

**Current certificate canonical / file SHA-256 (from the manifest):**

| Artifact | Canonical SHA-256 | File SHA-256 |
|---|---|---|
| `f_shift_all_030.json` | `104197550be2165375a768e146640ac0f5d6d4f8e2018d6327431a3e2702e40b` | `1bca1e1cabec750d5cc05c718275fc8bb405c63d60b50078b7a83fd33c6c7ca1` |
| `f4_near_zero_cover.json` | `50d59ddd9963235d674937f1e7773a94b2631dc387fa1a08ca1d08ae3372c5c7` | `b43cc951445fe1d00169ee702971ecdd1b452ef3c342c7ae9a98fa1f0dc5b62f` |
| `f4_compact_001_02.json` | `8ebe9c680695de24d9f93d8962c2572864304f8dbd62f2a18c0e43917aa900ab` | `a52f5abfc02704bf48d9292e3474ca43fd1ffac1277f7eac6d96058ac38a58a5` |
| `f4_vector_02_1.json` | `020d145eaab4aa7d730e4200f032c9d7e1d0453fad070c4008fdb5a9201f6a44` | `7f5fbb5dcba5fe022b8681b46223192e7328ec7bcb2b078845dc5cc6f649f6f2` |
| `dominance_constants.json` | `a15750d09b0e6092200cd47520a51b5060322042f391db6d18865f985981649a` | `cef726d888de421b29056828ec889056f3c8b013b85c1476bee22554208140cc` |
| `dominance_cover.json` | `ad37654a8d5909092a0453e3ea25bb6acfbc487da260fda11f4d248524553ece` | `88bdede3f122c8285300fe069482fdccb0d8056bb95f6ee47e0469b34b133013` |

**Changed code/document hashes at the target:**

| File | SHA-256 |
|---|---|
| `scripts/certify_tail_e0.py` | `6a686638c366f9c9d31392ff36be83b6c6c03302ff88ea226f01d6f80003b74c` |
| `scripts/certify_dominance_constants.py` | `27db33f7c4554739c536038e05ac0c255d8df99968e0baef2e8f5b60489904e1` |
| `scripts/certify_dominance_t.py` | `ab3683bfbcbf694ed6be32a58667e3fe39b1d26fba47ddf83608d0d0bc7faac0` |
| `docs/M4_DERIVATION.md` | `8abae5e9754566172e48710b55f07379db71887d51eef4b5af7b13a86c290470` |

**Key numerical values used in the checks:**

- \(Y_1=\pi e^4=171.525147043719267699184110657879\ldots\)
- \(\pi e^{1.2}=10.430454933528288759630867665097\ldots\)
- Actual `e0_bound("0.2")` \(Y=18.7948757811184302415404050583\ldots\)
- \(C_8=6.2481228286189482136245226825558\ldots\cdot10^{20}\)
- \(PR_8^{\text{ind}}=1.29434270836618802860127094078\ldots\cdot10^{7}\)
- \(\max\) independent product \(=2.523934841834311535826870028106\ldots\cdot10^{-67}\)
- correct tail \(=4.727309868755451141766953603686\ldots\cdot10^{-766}\)
- stored `tail_upper` \(=4.72730986875545114176695407642\cdot10^{-766}\)
- F2 relative factor change \(=1.169034115\ldots\cdot10^{-1272}\)
- \(N_{4,00}\) independent lower \(=1.5566019901048976306\ldots\cdot10^{45}\)

---

## 14. Conclusion

The delta audit is consistent with the synthetic verdict **“Proof
survives with conditions”**. The F1 correction is present, correctly
implemented and exercised in both the `e0_bound` and dominance paths;
the required \(j/Y-\lambda<0\) inequalities hold for all requested
parameters and with large margins. F2 now matches the checker and has a
numerical effect \(10^{1242}\) orders below the stored precision, with
the stored tail still a valid upper bound. F3 is correctly reworded.
The four regenerated certificates are exactly invariant v1→v2 outside
provenance, down to every one of the 109 products, all 190 compact
lower bounds and all 800 vector \(E_4\) values. Provenance, hashes,
commits, logs and the manifest reproduce correctly; all checkers pass,
including the full 190/800-cell runs, and independent direct
evaluations at every cell centre pass.

The conditions of the v1 audit are unchanged and are not removed by
this delta: the classical parity/analyticity/singularity facts, the
Arb/acb TCB, the absence of a full independent cell-by-cell interval
reimplementation of the compact/vector bounds, and the PR grid
portability. Two informational findings (an inexact closed form in the
F1 docstring and the date-dependence of the manifest `generated` field)
do not affect any bound or certificate. This report is **not** a formal
verification and **does not** claim or infer any consequence for the
Riemann Hypothesis.
