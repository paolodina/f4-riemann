# 06 — Contesto esterno: RH 2026 e nuovo obiettivo

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Cosa risulta dalle fonti

- Il 20 novembre 2026 Levent Alpöge (Anthropic) ha annunciato una
  formalizzazione Lean 4 di una dimostrazione di RH e GRH per le \(L\) di
  Dirichlet, circa 17 milioni di righe / 175.187 moduli.
- Il 21 novembre Lean FRO e Mathlib hanno dichiarato "full confidence";
  verifiche indipendenti (Sutherland, Romik, Rubinstein) hanno ricompilato il
  codice e usato kernel indipendenti, con i soli tre assiomi standard.
- Esistono una voce Wikipedia, un repo di cleanup
  (`leanprover-community/riemann-hypothesis`) e versioni ridotte (~300k e
  ~76k righe).

## Cautele

- Non esiste ancora un'esposizione in prosa completa né un articolo di
  giornale; la comunità non ha ancora "capito" la dimostrazione.
- Un preprint critico sostiene che, pur con tutti i controlli formali, la
  derivazione userebbe premesse più forti di RH (stile Löb) e quindi non
  dimostrerebbe RH nel senso ordinario. La questione è aperta.
- L'accettazione non è unanime; il Clay Institute non ha assegnato crediti.

## Impatto sul lavoro f4

- Matematicamente: **nessuno**. \(f_4>0\) resta un problema aperto e
  indipendente; il "nessun ponte" resta vero. La notizia non crea un teorema
  \(f_4>0\Longrightarrow RH\).
- Il nuovo obiettivo (una dimostrazione alternativa, più leggibile) è
  legittimo ma molto più ampio. Il lavoro su \(f_4\) non è oggi un percorso
  verso RH; non lo forzeremo.
- Continuiamo con il piano: coda \(s-s_1\), poi compatto \([0.01,0.2]\), poi
  audit definitivo di \([0,0.01]\).

## Decisione operativa

Nessun cambio di direzione immediato. Quando emergeranno risultati strutturali
sul kernel theta, sui Wronskiani o sugli iterati di Laguerre, li valuteremo
anche alla luce del nuovo obiettivo, ma senza retrofittare connessioni non
dimostrate.

**Criterio di successo del progetto f4:** completare e rendere verificabile
\(f_4(t)>0\) per ogni \(t>0\). Il resto è una fase successiva.

## Obiettivo finale (chiarimento 2026-12-04)

L'obiettivo finale resta dimostrare RH (vera o falsa) con una dimostrazione
leggibile, compatta e non ermetica. \(f_4>0\) è un subgoal indipendente, non un
ponte dimostrato. Se dopo \(f_4\) non emergerà un ponte, cambieremo percorso,
non obiettivo.
