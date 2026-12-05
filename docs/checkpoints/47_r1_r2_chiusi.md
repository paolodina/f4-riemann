# 47 — R1/R2 chiusi: target pre-audit congelato

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Stato

REVIEW_06 ha lasciato due fix minori (R1 sulle foglie, R2 sulla nota
M4) e alcune correzioni di documentazione (R3). R1 e R2 sono chiusi;
R3 è stato committato. La dominanza non è stata toccata: restano
`dominance_cover.json` canonico `8ec8e74d…`, artifact commit `3c0e48b`.

HEAD dopo i fix: `ed11280`. `v0.1.1` non è taggato.

## R1 — lower delle foglie

Il lower esportato era calcolato su `[A,B]` ma memorizzato su
`[down(A), up(B)]`. Ora `certify_f4_near_zero_cover.py` ricalcola
`certify_local_interval` sugli stessi estremi decimali esportati, usa
quel lower e stampa nel log il deficit rispetto all'intervallo
originale (massimo \(\approx3.9\cdot10^{-20}\) assoluto, foglia 1,
come dal log). Il certificato è stato rigenerato:

- `f4_near_zero_cover.json`: sha256 canonico `50d59ddd…`,
  code commit `0c11ff5`, artifact commit `6a1b3dc`;
- 8 foglie, copertura \([0,0.01]\), lower positivi;
- \(M_s/M_4\) invariati (\(M_4=1.5171716740070136\cdot10^{112}\)).
- `check_f4_near_zero_cover.py --tamper`: ok.

## R2 — mappa dei coefficienti

`docs/M4_DERIVATION.md` §7 ora include la riga per
`theta_derivative`/`build_s_coefficients` (ricorrenza \(Q_k\), coda
`CPOLY`, \(a_j=\Phi^{(2j)}(0)/(2j)!\)) e rimanda a
`COMPUTATIONAL_METHOD.md` §3–4, dichiarando che l'audit dei
coefficienti è separato dall'audit di \(M_4\).

## R3 — documentazione

Committati `REVIEW_06.md`, `TRUSTED_CORE.md` (foglie esportate),
`STATUS.md` (6 artefatti correnti), `README.md`,
`AUDIT_CHALLENGE_F4.md` e la nota del revisore nel checkpoint 46.

## Manifest e target

`MANIFEST.json` v1.1: 6 artefatti correnti + 3 storici, sha256
canonico `de60ba43…`, riproducibile. Il target pre-audit è il commit
che contiene questo checkpoint (HEAD `ed11280` più il commit del
checkpoint). La griglia PR float resta documentata come limite di
portabilità e non viene rigenerata prima dell'audit mirato.

## Ordine

1. Audit mirato alla coda sul target congelato (dominanza invariata:
   `8ec8e74d` / `3c0e48b`).
2. Audit M4/foglie su `M4_DERIVATION.md` + `f4_near_zero_cover.json`.
3. Audit complessivo.
4. Tag `v0.1.1` solo dopo l'audit; `v0.1.0` storico.
5. Paper su \(f_4\); RH resta un programma separato.
