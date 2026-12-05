# 22 — Coda asintotica certificata su \([0.2,1]\)

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Risultato

La copertura
\[
[0.2,0.21]\cup[0.21,0.22]\cup[0.22,0.23]\cup\cdots\cup[0.49,0.5]\cup[0.5,1]
\]
è completa e senza lacune. Tutte le 31 celle chiudono con \(E_4<1\).
Massimo globale:
\[
E_4\le2.9869\cdot10^{-2}
\]
nella cella \([0.2,0.21]\).

| cella | \(E_4\) upper |
|---|---:|
| \([0.2,0.21]\) | \(2.9869\cdot10^{-2}\) |
| \([0.21,0.22]\) | \(1.6411\cdot10^{-4}\) |
| \([0.22,0.23]\) | \(7.4365\cdot10^{-6}\) |
| \([0.3,0.31]\) | \(6.1957\cdot10^{-16}\) |
| \([0.4,0.41]\) | \(2.0833\cdot10^{-30}\) |
| \([0.49,0.5]\) | \(5.5574\cdot10^{-46}\) |
| \([0.5,1]\) | \(1.7404\cdot10^{-45}\) |

Poiché su ogni cella \(f_4(s)=f_4(s_1)(1+\delta_4)\) con \(f_4(s_1)>0\)
(certificato \(P_4\)) e \(|\delta_4|\le E_4<1\), segue
\[
f_4(s)(t)>0\qquad\forall t\in[0.2,1].
\]

## Riproducibilità

- Comando: `scripts/certify_local.py a b 0.01 0.19 0.2` per le celle
  \([a,b]\); per \([0.5,1]\): `scripts/certify_local.py 0.5 1` con
  \(r_{\rm eff}=0.1\), \(r_{\rm big}=0.13\) e 11 dischi.
- Riepilogo: `results/logs/2026-12-04_tail_cover_02_1_summary.md`, con
  tabella delle 31 celle, \(E_4\) upper, raggi Arb, versioni
  (Python 3.14.4, python-flint 0.9.0, SymPy 1.14.0) e commit.
- Log completi: `2026-12-04_certify_local_02_021.log`,
  `..._021_022.log`, `..._022_05.log`, `..._05_1.log`.
- Ogni log riporta: centri e raggi dei dischi, intervallo coperto,
  enclosure di \(M_k\) e \(1/M_k\), copertura, contributi lineari e
  quadratici per ogni \(r\).

## Cosa resta

Il compatto \([0.01,0.2]\). Qui il certificato \(P_4\) non copre
\(f_4(s_1)\) (la sua positività è certificata solo per \(x\ge\sqrt{0.2}\)),
quindi la propagazione logaritmica non ha la base positiva. A
\(t=0.01\), \(y=4.78\) e \(e^{-3y}\simeq6\cdot10^{-7}\): la perturbazione
della coda è molto più grande, e le costanti \(S_r\) peggiorano. Servirà
un metodo diverso per la base (Taylor model locale, certificato diretto
con cancellazione controllata, o un bound polinomiale alla Sra).

## Domande

1. La copertura e il riepilogo sono sufficienti come certificato della
   coda, o vuoi un unico script che assembli le 31 celle e verifichi la
   copertura automaticamente?
2. Per \([0.01,0.2]\), preferisci attaccare prima la base \(f_4(s_1)\)
   con un Taylor model locale, o provare la propagazione logaritmica
   anche qui con un bound diverso?
