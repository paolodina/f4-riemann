# docs/checkpoints — aggiornamenti numerati

Questa cartella conserva gli aggiornamenti numerati preparati durante il
lavoro e passati all'LLM esterno (GPT) per la revisione. Sono uno
**snapshot storico**, non parte della catena di certificazione.

- `00`–`08`: contesto, paper di Sra, valutazione diretta, certificato
  asintotico, questioni aperte, riproducibilità P4, contesto RH, bound
  della coda, stima AD.
- `09`–`19`: propagazione logaritmica, correzione dell'operatore,
  bound uniforme di `E_0`, verifica simbolica, certificato Arb,
  coda con derivate esatte, audit di monotonia, passo `E_0→E_1`,
  massimo sui gradi.
- `20`: catena completa sulla cella facile `[0.5,1]`.
- `22`: copertura completa di `[0.2,1]`.
- `23`: assemblatore della copertura e scoperta `f4(s1)<0` nel compatto.
- `24`: shift locale `P4` a `x=0.27` e fattorizzazione di `N`.
- `25`: export JSON dello shift e scan `0.22`–`0.26`.

La numerazione `21` è assente: il risultato della cella `[0.2,0.21]` è
confluito direttamente nel `22`. I nuovi aggiornamenti vanno scritti qui
con il numero successivo (`49_...`, `50_...`, ...).

I checkpoint `26`–`43` coprono la certificazione di `[0.2,1]`
(vettoriale), il compatto `[0.01,0.2]`, la dominanza `[1,∞)` e le
review 01–04. Il `44` chiude REVIEW_05: bound puntuale
\(C_k e^{-3y}(y/Y_1)^k\), coda uniforme \(B_{\max}(\log y)^8\),
prova esplicita del rapporto \(n\ge21\), costanti outward,
certificati rigenerati, checker `check_dominance.py` portato a M1–M3,
`MANIFEST.json` v1.1 e documentazione aggiornata.

Il `45` è l'aggiornamento strategico per GPT verso l'audit e il paper:
stato dei certificati, punti aperti (M4, foglie adattive, `rlo/rhi`,
griglia PR float) e domande su struttura del paper e rapporto con RH.
Il `46` chiude i debiti pre-audit: trusted core, `rlo/rhi` corretto e
rieseguito, foglie esportate, nota di derivazione M4. Il `47` chiude R1/R2
di REVIEW_06 e congela il target pre-audit. Il `48` registra gli audit
chiusi, la release `v0.1.1` e lo stato del paper.

Alcuni checkpoint correggono esplicitamente i precedenti: il `10`
corregge l'operatore del `09`, il `15` sostituisce il bound di Cauchy del
`14` con le derivate esatte. In caso di dubbio vale il checkpoint più
recente e, per la matematica, i documenti in `docs/` e i certificati in
`results/`.
