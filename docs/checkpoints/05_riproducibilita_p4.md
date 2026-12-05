# 05 — Riproducibilità del certificato P4

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

Domanda: conservate i coefficienti esatti di \(N\), o lo script ricostruisce
\(N\) simbolicamente a ogni esecuzione?

## Risposta

Ora conserviamo i coefficienti **shiftati** esatti, con schema e hash.
Il file è autosufficiente: il verificatore non ricostruisce \(N\).

- File: `results/certificates/p4_shift_coefficients.json` (6,5 MB).
- Contenuto: 736 coefficienti \(c_{i,j}\) di
  \[
  N(X+u,Y+z)=\sum_{i,j}c_{i,j}(X,Y,\pi)\,u^i z^j.
  \]
- Schema: `p4-shift-coefficients` v1.0; variabili, shift e ordinamento
  espliciti nel file; generatore `scripts/export_p4_shift.py --export-shift`;
  SymPy 1.14.0 registrato.
- SHA-256:
  `be8f64d4a5b5a2e9bd354257fd7e20b2e2561f5d032cc6726f58ebc2181f95d2`.
- Il verificatore controlla schema e hash **prima** di passare i coefficienti
  ad Arb.

## Verifica da file

```
sorgente: file results/certificates/p4_shift_coefficients.json
          (sha256 be8f64d4...)
coefficienti controllati: 736
coefficienti non positivi: 0
minimo lower bound: 4.135379375686346e19
ESITO: CERTIFICATO
```

Tempo: 0,41 s. Log: `results/logs/2026-12-04_verify_p4_shift_from_file.log`.

L'esportazione simbolica richiede circa 3m17s; la verifica da file è veloce e
non dipende dalla versione di SymPy, perché i coefficienti sono già fissati.
