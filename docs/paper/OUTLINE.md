# Paper outline — positivity of the fourth Laguerre iterate

**Status:** pre-audit working outline. Numbers, hashes and final claims
are frozen only after the independent audit of
`audit-target-2026-12-04` (commit `3cc32ad`). This file is post-target
and is not part of the audited proof.

## Working title

*Positivity of the fourth Laguerre iterate of the Riemann theta
kernel.*

Alternative: *A computer-assisted proof that \(f_4>0\) on
\([0,\infty)\).*

## Abstract sketch

Let \(\Phi\) be the Riemann theta kernel,
\(s(t)=\Phi(\sqrt t)\), and \(f_{k+1}=(f_k')^2-f_kf_k''\) with
\(f_0=s\). We prove \(f_4(t)>0\) for every \(t\ge0\). The proof is
computer-assisted: four local arguments cover \([0,0.01]\),
\([0.01,0.2]\), \([0.2,1]\) and \([1,\infty)\), each with explicit
majorants and interval certificates in Arb/acb. The result is
standalone; no implication for the Riemann Hypothesis is claimed.

## Body plan (target 45–60 pages)

| § | Section | Pages | Content |
|---|---|---:|---|
| 1 | Introduction and context | 7–9 | theta kernel, sign regularity, Sra's \(f_1,f_2,f_3\), why order four is open, statement of the result, related work, RH disclaimer |
| 2 | Definitions and main theorem | 3–4 | \(\Phi,s,L,f_k\), homogeneity degree 16, exact theorem, notation |
| 3 | Proof architecture | 4–5 | four regions, common lemma schema, role of certificates, trusted core in one page |
| 4 | Common analytic tools | 8–10 | theta bounds, Cauchy estimates, propagation of \(L\), logarithmic recurrence \(\delta_{k+1}\), product rule, absolute-monomial majorants |
| 5 | The near-zero region \([0,0.01]\) | 6–8 | \(M_4\) lemma chain, Taylor at 0, remainder, adaptive leaves |
| 6 | The compact region \([0.01,0.2]\) | 5–7 | local Taylor–Cauchy, interval automatic differentiation, theta-tail propagation, 190 cells |
| 7 | The vector region \([0.2,1]\) | 8–10 | shifted numerator \(N_k>0\), Taylor model, polar bound, harmonic minimum principle, vector propagation, 800 cells |
| 8 | The dominance region \([1,\infty)\) | 8–10 | full derivative operator, \(C_r/PR_r\), product rule, \(U_S/K\), uniform \(B_{\max}(\log y)^8\) tail, 109 intervals |
| 9 | Assembly and proof of the theorem | 3–4 | interfaces, coverage of \([0,\infty)\), no gaps, conclusion |
| 10 | Limitations and outlook | 3–4 | computer-assisted nature, trusted core, open mathematical questions, RH as separate programme |
| 11 | Author contributions, provenance, and use of AI | 1–2 | human/AI roles, responsibility, audit target and conditions, no formal verification or RH implication (back matter) |

The page counts are indicative. The target is a paper that is shorter
and more readable than the dossier, not a fixed length.

## Common lemma schema

Every region is presented with the same five-step pattern:

1. **Local lemma:** a mathematical statement with explicit constants.
2. **Explicit bound:** the inequality that reduces positivity to a
   finite computation.
3. **Certificate:** the Arb/acb data that encloses the computation.
4. **Checker:** what is verified, and what is merely re-executed
   (see `TRUSTED_CORE.md`).
5. **Assembly role:** which part of \([0,\infty)\) the region covers.

| Region | Local lemma | Certificate | Assembly role |
|---|---|---|---|
| \([0,0.01]\) | \(M_4\) + Taylor remainder | `f4_near_zero_cover.json` | 8 adaptive leaves |
| \([0.01,0.2]\) | compact Taylor–Cauchy + theta tail | `f4_compact_001_02.json` | 190 cells |
| \([0.2,1]\) | shifted numerator + vector propagation | `f4_vector_02_1.json` | 800 cells |
| \([1,\infty)\) | dominance + product rule + uniform tail | `dominance_constants.json`, `dominance_cover.json` | 109 intervals + tail |

## Appendix plan

| Appendix | Content |
|---|---|
| A | Theta series: \(Q_k\) recurrence, `CPOLY` tail, coefficient construction |
| B | Dominance details: \(C_r,PR_r,B_r,K,U_S\), 109-interval table, uniform tail proof |
| C | Vector method: shifted numerators, Taylor model, polar bound, harmonic minimum principle, Cauchy tails |
| D | Compact method: rectangle \(M\), interval AD, theta-tail propagation, parameters |
| E | \(M_4\): full derivation, code map, assumptions |
| F | Certificates: JSON schemas, manifest, code/artifact commits, hashes, logs |
| G | Trusted core and checker taxonomy: what is verified, re-executed or assumed |
| H | Reproduction: commands, environment, expected outputs |

## Body / appendix boundary

- **Body:** theorem, definitions, architecture, statements and proof
  ideas of the numerical lemmas, constants that explain *why* the
  certificate implies positivity.
- **Appendix:** exhaustive computations, tables of cells/intervals,
  full constant derivations, JSON schemas, checker internals, hashes,
  logs, reproduction commands.
- **Rule:** if a numerical lemma is needed to see why the local bound
  implies \(f_4>0\), its statement and idea stay in the body; only the
  exhaustive verification goes to the appendix.

## Editorial principles

1. One logical architecture, four techniques; do not present four
   unrelated proofs.
2. Common lemmas once, with cross-references.
3. Certificates are data, not black boxes: state what the checker
   verifies and what is assumed.
4. No RH implication; the RH discussion is motivation and outlook.
5. Do not compress essential inequalities to hit a page target.

## Audit-dependent items

Do not freeze in the paper before the audit/delta audit is closed:

- final numerical values and hashes (v2 target, after the delta audit);
- the closure of the v2 delta audit of the F1/F2/F3 fixes; the numerical
  payloads are unchanged, but the provenance and manifest hashes are new;
- the exact wording of the theorem and abstract;
- the status of the \(M_4\) analytic facts (evenness, singularity);
- any claim about the trusted core beyond what `TRUSTED_CORE.md`
  supports;
- the decision whether to merge \([0,0.01]\) and \([0.01,0.2]\) into a
  single adaptive certifier, or to replace the dominance cover by a
  coarser analytic bound.

## Writing order

1. Introduction and proof architecture (stable).
2. Common analytic lemmas.
3. Region sections in the order \([1,\infty)\), \([0.2,1]\),
   \([0.01,0.2]\), \([0,0.01]\) (from the most to the least settled).
4. Assembly and limitations.
5. Abstract and conclusion last, after the audit.

## RH paragraph (guidance)

State explicitly that \(f_4>0\) is a standalone positivity result for a
Laguerre iterate of the Riemann theta kernel, motivated by sign
regularity, and that no implication for RH is known or claimed. The
outlook may mention the theoretical programme (characterize kernel
properties equivalent to RH, generalize to \(f_k\), look for a
structural principle), but not as a consequence of the theorem.

## Open decisions

- Final length: 45–60 pages is an order of magnitude, not a constraint.
- Whether to attempt the \([0,0.01]\) + \([0.01,0.2]\) merge after the
  audit (new certificates and new audit required).
- Whether to fix the PR float grid with Arb endpoints before or after
  the paper (documented as a portability limitation).
- Target venue and language (English assumed).
