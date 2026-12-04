# Trusted core and checker taxonomy

**Scope.** This note states precisely what the computer-assisted proof of
\(f_4(t)>0\) assumes, what the checkers actually verify, and what an
independent audit must redo. It is not a formal verification (no Lean,
Coq, or proof assistant is used).

## 1. Proof architecture

The proof is a chain of four local arguments:

| Region | Local method | Certificate |
|---|---|---|
| \([0,0.01]\) | Taylor at \(0\) + Cauchy + adaptive bisection | `f4_near_zero_cover.json` (8 leaves; \(M_4\) derivation in `docs/M4_DERIVATION.md`) |
| \([0.01,0.2]\) | Taylor + Cauchy on 190 cells, interval automatic differentiation | `f4_compact_001_02.json` |
| \([0.2,1]\) | shifted numerator \(N_k>0\), Taylor model, polar bound, vector propagation | `f4_vector_02_1.json` |
| \([1,\infty)\) | dominance with the full derivative operator, product rule, uniform tail | `dominance_cover.json`, `dominance_constants.json` |

Each local argument has the same logical shape:

1. a mathematical lemma with explicit constants;
2. an Arb/acb computation that produces an enclosure (the certificate);
3. a checker that verifies the stored data against a recomputation and
   checks the assembly;
4. an assembler that proves the regions cover \([0,\infty)\).

## 2. Trusted computing base

The trusted computing base (TCB) is:

- **Python 3.14.4** and **python-flint 0.9.0** (Arb/acb), including
  correct outward rounding for \(+,-,\times,/,\exp,\log,\sqrt,\cos\),
  complex disks, and `arb_series`;
- **SymPy 1.14.0** for the symbolic identities that are checked
  symbolically (for example `verify_operator_coefficients.py`);
- the **generator formulas and bounds** in `scripts/`, as mathematical
  claims to be audited;
- the **checker logic** and the coverage assembly.

The JSON numbers are *data*: they are not trusted; they are compared
with recomputations and, where applicable, with outward margins.

The TCB does **not** include: the correctness of the mathematical
lemmas themselves; the independence of a reimplementation; the
portability of floating-point constructions outside Arb.

## 3. Checker taxonomy

The current checkers are of three kinds. The distinction matters: a
"checker" that re-executes the generator does not independently verify
the generator's mathematics.

| Checker | Kind | What it does | Independent? |
|---|---|---|---|
| `check_dominance.py` | re-execution + data | imports `C_values`, `product_rule_values`, `M_vector`; recomputes all 109 products on `D.partition()`, the tail, directional margins, monotonicity, provenance; `--tamper` tests | **no** (same generator code) |
| `check_f4_vector.py` | re-execution + data | imports `cell_certificate`; recomputes selected or all 800 cells; checks \(E_4\), geometry, provenance, shift hash | **no** |
| `check_f4_compact.py` | re-execution + data | imports `cell_lower` and the tail bounds; recomputes selected or all 190 cells; checks lowers, geometry, provenance | **no** |
| `verify_shift_all.py` | arithmetic verification | recomputes coefficients and the identity \(N_k=d_kx^mP_k\) from the JSON with Arb; checks positivity at \(X_0\) | partly (uses `point_series`) |
| `verify_p4_shift_local.py` | arithmetic verification | verifies the local shift JSON with Arb only | largely yes |
| `verify_operator_coefficients.py` | symbolic | checks the closed form of \(c_{r,j}\) and the recurrence with SymPy | yes for the identity |
| `build_manifest.py` | structure/provenance | artifact commits, file hashes, manifest scope | no mathematics |
| `check_tail_ratios.py`, `verify_tail_ratios.py` | diagnostics | ratio and tail bounds for the local chain | partial |

What the checkers **do** verify:

- schema, canonical hashes, `code_sha256`, commits, logs;
- coverage and partition endpoints (dominance uses `D.partition()`);
- stored upper bounds against recomputed upper bounds, with outward
  direction;
- `product_upper`, `max_product`, `tail_upper` in \((0,1)\);
- monotonicity of the tail at \(y=1000\);
- tamper detection for altered products, gaps, midpoints, paths,
  parameters, and the \(X_0\times10\) shift.

What they **do not** verify:

- that the generator's majorants are mathematically correct;
- that the recomputation is independent (it is not);
- that the Arb/acb library itself is correct;
- the written lemmas' proofs.

## 4. What the independent audit must redo

1. Independently derive or reimplement the critical bounds: \(M_4\)
   (theta disk bound, Cauchy estimates, propagation of
   \(T[P]=2yP'+(5/2-2y)P\), Taylor remainder), the dominance constants
   \(C_r,PR_r,B_r,K\), the vector cell bound \(E_4\), and the compact
   cell lower.
2. Check the assembly: partitions, interfaces, and the passage from
   local bounds to \(f_4>0\).
3. Check the TCB and the portability notes.
4. Attempt falsification: tampered data, altered constants, different
   parameter choices, independent arithmetic.

The detailed checklist is in `docs/AUDIT_CHALLENGE_F4.md`.

## 5. Portability and reproducibility notes

- Precision: dominance `dps=200`; vector `dps=220`; compact and
  near-zero `dps=800`; shift `dps=220`; historical scan `dps=150`.
- `product_rule_finite` in `certify_dominance_constants.py` builds its
  300 log-spaced endpoints with `math.exp` in binary floating point.
  The generator and `check_dominance.py` share this code, so the check
  is stable on one platform but may produce a false negative on a
  platform with a different `libm`. This is a portability limitation,
  not a numerical false positive. A future fix is to build the grid
  with Arb endpoints.
- Certificates are bound to a code commit and an artifact commit in
  `results/certificates/MANIFEST.json` v1.1. The tag `v0.1.0` is
  historical and does not contain the current certificates; no new tag
  exists before the audit.

## 6. Status of the claim

The chain is complete as a set of reported computational certificates,
with checkers that pass on the current artifacts. It is **not** yet a
globally audited, publication-ready proof. The adaptive leaves of
\([0,0.01]\) are now exported in `f4_near_zero_cover.json`; the
\(M_4\) derivation is written in `docs/M4_DERIVATION.md`, but its
analytic facts (evenness, singularity) and an independent
reimplementation remain audit items. No implication from \(f_4>0\) to
the Riemann Hypothesis is claimed.
