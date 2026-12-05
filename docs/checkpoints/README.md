# docs/checkpoints — numbered updates

> **Historical note (2026-12-05).** These checkpoints are snapshots from
> the development period and describe the state of the work at the date
> indicated. The current state is in [`../STATUS.md`](../STATUS.md); the
> final paper is [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pages),
> and the v1 and delta audits are closed with computational release
> `v0.1.1`. A historical note was added at the top of each checkpoint on
> 2026-12-05; the original content is unchanged.

This directory preserves the numbered updates prepared during the work
and passed to the external LLM (GPT) for review. They are a
**historical snapshot**, not part of the certification chain.

- `00`–`08`: context, Sra's paper, direct evaluation, asymptotic
  certificate, open questions, P4 reproducibility, RH context, tail
  bound, AD estimate.
- `09`–`19`: logarithmic propagation, operator correction, uniform
  `E_0` bound, symbolic check, Arb certificate, exact-derivative tail,
  monotonicity audit, `E_0→E_1` step, maximum over degrees.
- `20`: complete chain on the easy cell `[0.5,1]`.
- `22`: complete cover of `[0.2,1]`.
- `23`: cover assembler and discovery of `f4(s1)<0` in the compact
  region.
- `24`: local `P4` shift at `x=0.27` and factorization of `N`.
- `25`: JSON export of the shift and scan `0.22`–`0.26`.

Number `21` is absent: the result for the cell `[0.2,0.21]` went
directly into `22`. New updates should be written here with the next
number (`49_...`, `50_...`, ...).

Checkpoints `26`–`43` cover the certification of `[0.2,1]` (vector
method), the compact region `[0.01,0.2]`, dominance on `[1,∞)`, and
reviews 01–04. `44` closes REVIEW_05: pointwise bound
\(C_k e^{-3y}(y/Y_1)^k\), uniform tail \(B_{\max}(\log y)^8\), explicit
ratio proof for \(n\ge21\), outward constants, regenerated
certificates, `check_dominance.py` brought to M1–M3, `MANIFEST.json`
v1.1, and updated documentation.

`45` is the strategic update for GPT towards the audit and the paper:
certificate status, open points (M4, adaptive leaves, `rlo/rhi`, float
PR grid), and questions on the paper structure and the RH relation.
`46` closes the pre-audit debts: trusted core, corrected and rerun
`rlo/rhi`, exported leaves, M4 derivation note. `47` closes R1/R2 of
REVIEW_06 and freezes the pre-audit target. `48` records the closed
audits, release `v0.1.1`, and the paper state.

Some checkpoints explicitly correct earlier ones: `10` corrects the
operator of `09`, `15` replaces the Cauchy bound of `14` with exact
derivatives. In case of doubt, the most recent checkpoint prevails; for
the mathematics, the documents in `docs/` and the certificates in
`results/` prevail.

**Language note.** Historical development records in this directory
are kept in Italian; the paper, certificates, and audit reports are in
English.
