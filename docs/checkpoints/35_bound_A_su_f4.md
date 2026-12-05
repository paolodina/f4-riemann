# 35 — Bound di \(A/f_4(s_1)\): compatta + coda

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Strategia

1. **Tratto compatto** \(y\in[Y_1,Y_0]\), \(Y_1=\pi e^4\simeq171.525\),
   \(Y_0=1000\): certificare con Arb il rapporto
   \[
   \frac{A}{f_4(s_1)}
   =\frac{B(x,y)2^{25}x^{52}}{N(x,y)}
   \]
   su sottointervalli di \(y\), usando la box simmetrica per \(A\) e il
   certificato \(P_4\) per \(N\). Il prodotto
   \(\big((1+\varepsilon)^{16}-1\big)A/f_4(s_1)\) va verificato \(<1\)
   su ogni sottointervallo.

2. **Coda** \(y\ge Y_0\): bound crude esplicito. Ogni \(s_1^{(r)}\) ha
   la forma \(x^{-r}P_r(y)e^{5x-y}\) con \(\deg P_r=r+1\); un monomiale
   di \(f_4\) (grado 16 nei jet) ha grado in \(y\) al più
   \(\sum_{i=1}^{16}(r_i+1)\le16\cdot9=144\). Quindi
   \[
   B(x,y)\le K\,x^{52}y^{144},
   \]
   con \(K\) somma dei coefficienti assoluti di \(f_4\) nella base dei
   monomiali nei jet (costante intera, da maggiorare). Poiché
   \(x=\frac14\log(y/\pi)\),
   \[
   x^{52}\le(\log y)^{52}\qquad(y\ge\pi).
   \]
   Con \(N\ge c_{00}>0\) (shift a \(0.27\), minimo \(1492\)):
   \[
   \frac{A}{f_4(s_1)}
   \le\frac{K\,2^{25}}{c_{00}}\,y^{144}(\log y)^{52}.
   \]
   A \(y=1000\): \(y^{144}\simeq10^{432}\),
   \((\log y)^{52}\simeq10^{41}\), quindi il bound è
   \(\sim K\cdot10^{480}\). Moltiplicato per
   \(C e^{-3y}\simeq1.62\cdot10^{6}e^{-3000}\sim10^{-1297}\), dà
   \(\sim K\cdot10^{-817}\): anche con \(K=10^{300}\) resta
   \(<10^{-500}\).

## Punti da formalizzare

- \(b_r>0\) con arrotondamento diretto verso il basso in Arb (i valori
  decimali del checkpoint 34 sono indicativi).
- Il bound \(K\) della somma dei coefficienti assoluti di \(f_4\) nei
  jet; può essere molto crude, tanto la coda è schiacciata.
- La verifica intervallare del tratto compatto, con suddivisione
  adattiva.

## Stato

\(t\ge1\) resta aperto; la strada compatta+coda è quantitativa e non
richiede il bound simbolico fine di \(B\). Il punto delicato è solo il
tratto \([171.5,1000]\), dove il rapporto va chiuso in Arb.
