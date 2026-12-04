#!/usr/bin/env python3
"""Costruisce results/certificates/MANIFEST.json.

Per ogni certificato registra:
- schema, versione e sha256 canonico interno;
- sha256 dei byte del file;
- il commit di codice dichiarato dal certificato;
- l'artifact_commit, cioe' l'ultimo commit che contiene il file.

Il manifest non sostituisce i controlli dei checker: serve a rendere
esplicito in quale commit vive ogni artefatto (i campi `commit` dei
certificati sono commit di codice, non commit degli artefatti).

Fallisce se un certificato non e' committato o differisce dalla
versione presente nel suo artifact_commit.
"""

import hashlib
import json
import subprocess
from datetime import date

PATHS = [
    "results/certificates/f_shift_all_030.json",
    "results/certificates/f4_compact_001_02.json",
    "results/certificates/f4_vector_02_1.json",
    "results/certificates/dominance_constants.json",
    "results/certificates/dominance_cover.json",
]
OUT = "results/certificates/MANIFEST.json"
SCHEMA = "f4-artifact-manifest"
VERSION = "1.0"


def run(*args):
    return subprocess.check_output(args, text=True).strip()


def file_sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def artifact_commit(path):
    commit = run("git", "log", "-1", "--format=%H", "--", path)
    if not commit:
        raise SystemExit(f"{path}: nessun commit")
    committed = subprocess.check_output(
        ["git", "show", f"{commit}:{path}"]
    )
    with open(path, "rb") as f:
        if f.read() != committed:
            raise SystemExit(f"{path}: file diverso da {commit}")
    dirty = run("git", "status", "--porcelain", "--", path)
    if dirty:
        raise SystemExit(f"{path}: file non committato")
    return commit


def canonical_hash(payload):
    body = {k: v for k, v in payload.items() if k != "sha256"}
    encoded = json.dumps(body, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode()).hexdigest()


def main():
    artifacts = []
    for path in PATHS:
        with open(path, encoding="utf-8") as f:
            cert = json.load(f)
        if cert.get("sha256") is None:
            raise SystemExit(f"{path}: sha256 canonico mancante")
        artifacts.append(
            {
                "path": path,
                "schema": cert["schema"],
                "version": cert["version"],
                "canonical_sha256": cert["sha256"],
                "file_sha256": file_sha256(path),
                "code_commit": cert["commit"],
                "artifact_commit": artifact_commit(path),
            }
        )
    payload = {
        "schema": SCHEMA,
        "version": VERSION,
        "generated": date.today().isoformat(),
        "note": (
            "artifact_commit e' il commit che contiene il file; "
            "code_commit e' il commit del codice che lo ha generato."
        ),
        "artifacts": artifacts,
    }
    payload["sha256"] = canonical_hash(payload)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=1, sort_keys=True)
        f.write("\n")
    print(json.dumps(payload, indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
