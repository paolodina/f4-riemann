# 46 — Debiti pre-audit: trusted core, `rlo/rhi`, foglie, nota M4

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Stato

I debiti tecnici elencati nel checkpoint 45 sono stati chiusi o
portati a uno stato auditabile. HEAD era `bd1bd39` al momento della
stesura (il checkpoint è pubblicato in `ff0fdf1`); l'audit indipendente
complessivo non è ancora stato fatto e `v0.1.1` non è taggato.

## Cosa è stato chiuso

1. **Trusted core.** `docs/TRUSTED_CORE.md` distingue:
   - generatori (formule e maggioranti da auditare);
   - checker di ri-esecuzione (`check_dominance`, `check_f4_vector`,
     `check_f4_compact`), che ricalcolano con lo stesso codice del
     generatore;
   - verifiche aritmetiche/simboliche (`verify_shift_all`,
     `verify_p4_shift_local`, `verify_operator_coefficients`);
   - controlli di sola struttura/provenienza (`build_manifest`).
   Il documento elenca il TCB e ciò che l'auditor deve rifare in modo
   indipendente. `AUDIT_CHALLENGE_F4.md` rimanda a questa nota.

2. **`rlo/rhi`.** `scripts/scan_f4_positive_fixed.py` corregge
   l'esponente (`rhi` se positivo, `rlo` se negativo). Il rerun
   completo certifica 9500/9500 intervalli; il CSV
   `results/f4_scan_verified_fixed_0005_001.csv` coincide campo per
   campo con l'originale alla precisione stampata (min lower
   `1.250493e28`). Resta condizionato a `M4_BOUND` e non fa parte
   della catena finale.

3. **Foglie adattive.** `scripts/certify_f4_near_zero_cover.py`
   esporta `results/certificates/f4_near_zero_cover.json`:
   - 8 foglie con `a`, `b`, `lower`, `depth`;
   - \(M_s\), \(M_4=1.5171716740070136\cdot10^{112}\) e i quattro
     stadi;
   - provenance (commit, `code_sha256`, log).
   `scripts/check_f4_near_zero_cover.py --tamper` verifica schema,
   hash, provenienza, ordinamento/contiguità, copertura di
   \([0,0.01]\), lower positivi e i campi \(M_s/M_4\). Non ricalcola
   \(M_4\): è un checker di struttura/dati, come dichiarato nel
   trusted core.

4. **M4.** `docs/M4_DERIVATION.md` scrive la catena di lemmi:
   bound theta sul disco \(x\), passaggio al disco \(t\) e stime di
   Cauchy, propagazione di \(L\), resto di Taylor. Include la mappa
   codice–lemma e ciò che resta assunto (evenezza/analyticità di
   \(\Phi\), località della singolarità, correttezza di Arb). Il box
   “derivazione di M4 verificata formalmente” resta **non spuntato**:
   la nota è pronta per l'audit, non è una verifica indipendente.

## Certificati e manifest

| artefatto | sha256 canonico | code commit | artifact commit |
|---|---|---|---|
| `f4_near_zero_cover.json` | `49f18e1f…` | `412a89f` | `a2d75b1` |
| `dominance_constants.json` | `bd8cbcec…` | `a30282e` | `64a7d5d` |
| `dominance_cover.json` | `8ec8e74d…` | `064011b` | `3c0e48b` |
| `MANIFEST.json` | `4a9c3f99…` | — | — |

Il manifest v1.1 registra ora sei artefatti correnti (shift, foglie,
compatto, vettoriale, costanti e cover di dominanza) e tre storici.
La griglia PR con `math.exp` float resta documentata come limite di
portabilità in `docs/TRUSTED_CORE.md`: non è un falso positivo.

## Verifiche eseguite

- `check_f4_near_zero_cover.py --tamper`: 8 foglie, copertura
  \([0,0.01]\), tamper ok;
- `check_dominance.py --tamper`: 109 intervalli, coda
  `4.7273098688e-766`, tamper ok;
- `check_f4_vector.py` e `check_f4_compact.py`: provenienza e celle
  ok;
- `verify_shift_all.py`: identità \(N_k\) ok;
- `build_manifest.py`: manifest riproducibile.

## Cosa resta

1. **Audit mirato alla coda** sul commit corrente: la dominanza non è
   cambiata dopo `8ec8e74d`/`3c0e48b`, ma il target va congelato.
2. **Audit M4/foglie**: verificare `docs/M4_DERIVATION.md` contro il
   codice, rifare indipendentemente il bound theta e la propagazione,
   controllare la copertura delle foglie.
3. **Audit complessivo** sul commit esatto destinato al tag.
4. **Tag `v0.1.1`** solo dopo l'audit; `v0.1.0` resta storico.
5. **Paper** e decisione separata su RH.

## Domande per GPT

1. La tassonomia del trusted core è al livello giusto per un paper
   computer-assisted, o serve distinguere ancora meglio “checker che
   ricalcola” e “checker che verifica dati”?
2. La nota M4 è sufficiente come base per l'audit, o l'evenezza e la
   localizzazione della singolarità vanno dimostrate esplicitamente
   nel paper?
3. Meglio fissare subito la griglia PR con endpoint Arb (e
   rigenerare i certificati) o documentare il vincolo di piattaforma
   e rimandare?
4. Dopo l'audit: paper su \(f_4\) come risultato autonomo, poi
   programma teorico verso RH. Confermi questo ordine?

## Nota del revisore (REVIEW_06)

- **R1.** Il lower esportato per le foglie è calcolato su `[A,B]` ma
  memorizzato su `[down(A), up(B)]`; il ricalcolo sugli estremi
  esportati è sotto di \(7\cdot10^{-51}\)…\(1.5\cdot10^{-49}\)
  relativi. Impatto nullo sulla conclusione (lower \(\sim10^{27}\)
  contro un deficit assoluto \(\sim10^{-21}\)), ma va corretto o
  dichiarato prima dell'audit M4/foglie.
- **R2.** `M4_DERIVATION.md` dovrebbe mappare anche
  `theta_derivative`/`build_s_coefficients` (coefficienti di Taylor di
  \(s\)), con rimando a `COMPUTATIONAL_METHOD.md` §3–4.
- **Griglia PR.** Consiglio di documentare ora e non rigenerare prima
  dell'audit mirato: la cover usa `C_max` (dominato da \(C_8\)), non
  `PR_max`; la conversione ad Arb cambierebbe code/artifact commit e
  sposterebbe il target. Eventualmente dopo l'audit.
