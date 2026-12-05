# 04 — Questioni aperte e prossimi passi

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## 1. Coda s-s1 (asintotica)

Obiettivo: passare da \(f_4(s_1)>0\) a \(f_4(s)>0\) per \(t\ge0.2\).
Servono:
- stime di \(\varepsilon\), \(\varepsilon'\), ..., \(\varepsilon^{(8)}\);
- controllo del contributo della coda a \(f_4\) (polinomio nelle derivate di \(s\));
- margine rispetto al certificato \(P_4\).

La coda è \(O(e^{-3y})\); a \(x=\sqrt{0.2}\), \(e^{-3y}\approx4\cdot10^{-25}\). È un lemma tecnico.

## 2. Compatto [0.01,0.2]

- Il vecchio claim su \([0.01,0.2]\) è **non supportato**: script e dati non recuperabili.
- La valutazione diretta intervallare di \(f_4\) soffre di cancellazione catastrofica: su \([0.2,0.2001]\) l'intervallo ha ampiezza \(10^{-29}\) contro un valore \(10^{-45}\).
- Servono metodi diversi: Taylor models, il metodo del paper (stime polinomiali + intervalli), o una decomposizione che eviti la cancellazione.
- Questo è l'ultimo pezzo per la positività globale, una volta chiusa la coda asintotica.

## 3. Audit del certificato [0,0.01]

- Formalizzare \(M_0/M_4\), la coda theta, il resto di Cauchy, il ramo di \(\sqrt t\).
- Correggere il bug `rlo/rhi` in `scan_f4_positive.py`.
- Esportare le foglie adattive in CSV.
- Il main script è stato riprodotto: \(M_s=2929.156422\), \(M_4=1.517171674\cdot10^{112}\), resto \(2.367635584\cdot10^{15}\), 8 foglie, min lower \(9.890567\cdot10^{27}\).

## 4. Ponte RH

- Confermato: **nessun ponte**. Il paper di Sra non lo fornisce; la sign-regularity riguarda il kernel, non gli zeri di \(\xi\).
- Non presentare il progetto come dimostrazione di RH.

## Domande per la sessione originale

1. Nel lavoro originale su \([0.01,0.2]\), quale metodo si intendeva usare per \(t>0.154\) (dove \(A(\rho)=e^{-4\rho}\cos4\rho\) diventa negativo)?
2. Esistono idee o tentativi non documentati per il compatto \([0.01,0.2]\) o per la coda asintotica?
3. Ci sono correzioni/errata non registrate nei documenti?

**Nota:** il dossier locale è aggiornato; questo file serve solo a riallineare la sessione originale.
