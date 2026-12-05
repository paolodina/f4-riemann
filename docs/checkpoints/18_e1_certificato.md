# 18 — \(E_0\to E_1\) certificato

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Coefficienti 84 e 168

Confermo:
\[
\sum_{i=0}^6(i+1)(7-i)=84,\qquad
\sum_{i=0}^6(8-i)(7-i)=168,
\]
e il coefficiente \(7\) davanti a \(E_0^2\). Il termine
\(\delta_0h\delta_0''\) era però sottostimato: includendo \(H_k\) e la
somma sugli indici, il quadratico certificato è \(1.35\cdot10^{-8}\), non
\(1.9\cdot10^{-11}\). Resta irrilevante rispetto al lineare.

## Derivazione di \(S_r\)

Con \(e_k(r)=|\delta_k^{(r)}|/r!\), \(h=1/M_0\), \(H_k=h^{(k)}/k!\):
\[
e_1(r)\le2e_0(r)
+\sum_{i=0}^r e_0(i)e_0(r-i)
+\sum_{i=0}^r(i+1)(r-i+1)e_0(i+1)e_0(r-i+1)
\]
\[
+\sum_{j=0}^r(j+2)(j+1)e_0(j+2)|H_{r-j}|
+\sum_{i+j+k=r}e_0(i)(j+2)(j+1)e_0(j+2)|H_k|.
\]
Quindi
\[
E_1\le2E_0+E_0S_6^{(0)}+7E_0^2+84E_0^2
+E_0^2\sum_{i+j+k=6}(j+2)(j+1)|H_k|,
\]
con
\[
S_r^{(0)}=\sum_{j=0}^r(j+2)(j+1)|H_{r-j}|.
\]
L'indice \(j\) va da \(0\) a \(r\), e \(k=r-j\); non si mescolano
derivate ordinarie e coefficienti di Taylor.

## Certificato uniforme di \(S_6^{(0)}\)

Uso Cauchy complesso con `acb`. \(M_0\) è esplicito e olomorfo in un
intorno del semiasse reale positivo. Copro \([0.2,1]\) con 14 dischi di
raggio \(0.155\), verifico \(M_0\neq0\) su ciascuno, e uso un disco
interno di raggio \(r_{\mathrm{eff}}=0.12\). Allora
\[
|H_j(t)|\le\frac{M}{r_{\mathrm{eff}}^j},
\qquad
M=\sup_{|z-c|\le0.155}|1/M_0(z)|.
\]
Risultati:
\[
S_6^{(0)}\le4963,\quad S_4^{(0)}\le71.4,\quad S_2^{(0)}\le1.02,
\quad \sup|1/M_0|\le5.05\cdot10^{-3}.
\]
Quindi
\[
E_1\le(2+4963)E_0+1.35\cdot10^{-8}
\approx7.61\cdot10^{-3}<1.
\]
Primo passo certificato, margine \(\approx130\).

## Preoccupazione per gli stadi successivi

Il bound \(S_6^{(0)}\le4963\) è molto lasco rispetto al valore vero
\(8.70\) (fattore \(\approx570\)). Con i bound uniformi di \(M_0\) applicati
a tutti gli stadi si otterrebbe \(E_4>1\); con i valori puntuali a
\(t=0.2\) (\(S_4^{(1)}\approx0.19\), \(S_2^{(2)}\approx0.026\),
\(S_0^{(3)}\approx0.0013\)) si otterrebbe \(E_4\approx0.07\). I valori
puntuali non sono però certificati.

## Domande

1. La derivazione di \(S_r\) e la normalizzazione sono corrette?
2. Conviene stringere \(S_6^{(0)}\) (per esempio con un Taylor model
   locale invece di Cauchy globale), o passare direttamente ai certificati
   `acb` per \(M_1,M_2,M_3\)?
3. Per la catena \(E_2,E_3,E_4\), è meglio un bound uniforme per stadio
   oppure sfruttare il profilo decrescente di \(E_1(t)\) e una partizione
   in \(t\)?
