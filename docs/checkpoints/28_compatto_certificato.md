# 28 — Compatto \([0.01,0.2]\) certificato: \(f_4(s)>0\) su \([0,1]\)

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Risultato

`scripts/certify_f4_local.py` certifica direttamente \(f_4(s)>0\) su 190
celle di ampiezza \(0.001\) che coprono \([0.01,0.2]\):
\[
t_0=0.0105,0.0115,\dots,0.1995,\qquad h=0.0005,\ r=0.001,\ K=20.
\]
Minimo lower bound: \(5.042761\cdot10^{-46}\) (cella \([0.199,0.2]\)).
Nessuna cella fallisce.

Metodo per cella:
- serie di Taylor di \(f_4(s)\) in \(t_0\), ordine \(K=20\), dalla serie
  theta \(n\le40\);
- Horner intervallare del polinomio su \(\delta\in[-h,h]\);
- resto di Cauchy su un disco complesso di raggio \(r=0.001\);
- coda theta \(n>40\) maggiorata separatamente (\(<10^{-1900}\)).

Con \(h=0.001\) il metodo falliva per \(t_0\ge0.04\); con \(h=0.0005\)
tutte le celle chiudono.

## Copertura

- \([0,0.01]\): certificato principale (`certify_f4_full_interval.py`);
- \([0.01,0.2]\): 190 celle dirette;
- \([0.2,1]\): catena asintotica (`certify_local.py`).

Quindi
\[
f_4(s)(t)>0\qquad\forall t\in[0,1].
\]

## Artefatti

- `results/certificates/f4_compact_001_02.json` (190 celle, SHA-256
  `9cc4edcf…`);
- `scripts/check_f4_compact.py`: copertura contigua e lower positivi;
- log: `results/logs/2026-12-04_certify_f4_compact_001_02.log`.

## Correzione (vedi checkpoint 29)

Il termine di coda usato nel certificato locale è per ora un maggiorante
del **valore** di \(s\), non delle derivate fino all'ordine 8 né della
loro propagazione attraverso \(f_4\). Il claim \(f_4(s)>0\) su \([0,1]\)
è quindi **condizionato** alla formalizzazione di questo passaggio; il
conto preliminare dà \(T_r<10^{-3000}\), quindi il margine non cambierà.

## Cosa resta

La coda \(t\ge1\). La funzione decade come \(e^{-16\pi e^{4\sqrt t}}\);
serve un bound crude per \(x\ge1\), oppure una propagazione logaritmica
con \(E_0(1)\) (che è minuscolo) e costanti uniformi su \([1,\infty)\).

## Domande

1. Il certificato diretto è accettabile con la coda theta maggiorata in
   modo crude, o vuoi un majorant più fine?
2. Per \(t\ge1\), preferisci un bound analitico crude (dominanza di
   \(f_4(s_1)\)) o la propagazione logaritmica con \(E_0(1)\)?
