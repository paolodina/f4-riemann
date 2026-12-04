# AUDIT_PROMPT_TEMPLATE — independent audit of a computer-assisted proof

> **Status.** Generic template. The concrete instance for the
> \(f_4>0\) audit of 2026-12-04 is
> `docs/AUDIT_PROMPT_2026-12-04.md`. This file is post-target: it is
> not part of any audited checkout and is not a certificate. Adapt the
> placeholders and keep the report/rules sections.

Sei un auditor indipendente. Non hai scritto il codice, i certificati o
la documentazione del progetto e non hai partecipato alle revisioni
precedenti. Il tuo compito è tentare di falsificare il claim, non di
confermarlo.

## 1. Target congelato

- Tag annotato: `{{TARGET_TAG}}`
- Commit (peeled): `{{TARGET_COMMIT}}`

Lavora su un checkout pulito del tag, non su HEAD e non sul worktree
dell'autore:

```bash
git worktree add /tmp/audit-{{AUDIT_SLUG}} {{TARGET_TAG}}
cd /tmp/audit-{{AUDIT_SLUG}}
git rev-parse '{{TARGET_TAG}}^{}'
git status --porcelain
git cat-file -t {{TARGET_TAG}}
```

Verifica che l'hash peeled sia `{{TARGET_COMMIT}}`, che
`git status --porcelain` sia vuoto e che il tag sia annotato (`tag`).
Se non hai accesso al repository o al commit, fermati e chiedi
l'accesso: non procedere su una copia diversa.

## 2. Materiali, in questo ordine

{{MATERIALS}}

Non usare `docs/review/` come prova e non assumere che le revisioni
precedenti siano corrette. Non consultare gli autori per risolvere i
passaggi: al massimo per chiarire il materiale.

## 3. Ambiente

{{ENVIRONMENT}}

- Registra versioni, comandi e hash dei file che usi.
- Puoi eseguire i checker forniti, ma ricorda che possono essere
  ri-esecuzioni del generatore. Non modificare codice o certificati nel
  worktree del target; se devi rigenerare qualcosa, fallo in una copia
  separata e riporta i risultati.
- Se il manifest contiene un campo `generated` con la data di build, la
  rigenerazione è byte-identica solo nella stessa data; altrimenti
  confronta artefatti e `file_sha256` ignorando `generated`.

## 4. Audit in tre fasi

Produci prima un piano sintetico e la lista delle componenti che
intendi reimplementare in modo indipendente. Poi esegui le fasi in
ordine, fermandoti e riportando al termine di ciascuna.

{{PHASES}}

Le fasi A/B/C qui sopra sono un esempio (coda/dominanza, maggiorante
locale, assembly). Adattale al proof: l'importante è che ogni fase
contenga una reimplementazione indipendente, non solo l'esecuzione dei
checker.

## 5. Formato del report

Per ogni componente classifica:

- VERIFIED — derivato o riprodotto in modo indipendente;
- VERIFIED WITH CONDITIONS — valido sotto assunzioni esplicite;
- NOT VERIFIED — evidenza insufficiente;
- INCORRECT — difetto concreto.

Per ogni problema riporta:

- severità (Critical / Major / Minor / Informational);
- luogo (formula, lemma, script, funzione o certificato);
- problema preciso;
- conseguenza (se invalida un bound locale o la conclusione globale);
- riproduzione minima (calcolo, controesempio o comando);
- correzione, se nota.

Dichiara esplicitamente cosa hai reimplementato in modo indipendente e
cosa hai solo ispezionato. Verdetto finale tra i cinque di
`{{CHALLENGE_DOC}}` §7.

## 6. Regole

- Non modificare codice o certificati durante l'audit: riporta i fix,
  non applicarli.
- Non assumere che le revisioni precedenti siano corrette.
- Non inferire o rivendicare conseguenze non dimostrate (per esempio
  verso l'ipotesi di Riemann).
- Se trovi un difetto, fermati e riportalo con una riproduzione minima,
  invece di aggiustarlo in silenzio.
- Il target è congelato: nuovi commit successivi non lo spostano; se
  servono fix ai certificati, si congela un nuovo target e si audita il
  delta.

---

## Appendice A — chiarimenti post-target

{{POST_TARGET_ERRATA}}
