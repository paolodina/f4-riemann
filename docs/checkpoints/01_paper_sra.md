# 01 — Il paper di Sra: riferimento e contenuto verificato

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Riferimento

S. Sra, *Sharp order-four sign regularity of a Jacobi theta kernel*, v1,
10 ottobre 2026, 11 pp., Hexagon:2610.00721v1,
<https://suvrit.github.io/papers/csordas/>. Nessun arXiv/DOI nella pagina.

## Contenuto

- \(\Phi\) è esattamente la (1.1) del nostro dossier.
- \(H(z)=\int_0^\infty \Phi(t)\cos(zt)\,dt=\Xi(z/2)/8\), con \(\Xi(z)=\xi(1/2+iz)\).
- \(s(t)=\Phi(\sqrt t)\), \(f=s'^2-ss''\), kernel di Hankel \(K(x,y)=\Phi(\sqrt{x+y})\).

**Theorem 1.1.** Sotto Assumption 1.5 (trust model per l'aritmetica intervallare),
\[
W_1>0,\quad W_2<0,\quad W_3<0,\quad W_4>0,
\]
dove \(W_m\) è il Wronskiano \(m\times m\) di \(s\). Il kernel è strict reverse-regular fino all'ordine quattro, ma **non RR5**:
\[
W_5[s](10^{-2})<0.
\]

**Corollary 4.1.** \(L(s), L^2(s), L^3(s)>0\), cioè \(f_1,f_2,f_3>0\). **\(f_4\) non è trattato.**

Metodo: stime polinomiali esatte per \(t\ge1\), aritmetica intervallare su \([0,1]\). Il paper dichiara l'uso di un assistente AI.

## Cosa significa per noi

- La letteratura si ferma esattamente un passo prima di \(f_4\).
- Il fallimento del quinto ordine **non** contraddice \(f_4>0\): a \(t=0.01\) abbiamo \(W_5<0\) e \(f_4>0\).
- La positività di \(f_4\) non può essere dedotta dalla gerarchia di sign-regularity del kernel; serve un argomento diverso.
- Il paper è la base teorica per \(f_1,f_2,f_3\), non per \(f_4\).
