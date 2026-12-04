#!/usr/bin/env python3
"""Provenienza dei certificati: hash del codice e stato git.

`code_sha256` lega un certificato ai file sorgente esatti che lo hanno
prodotto; `code_sha256_at_commit` permette al checker di verificare che
il commit dichiarato contenga davvero quel codice.
"""

import hashlib
import subprocess
from pathlib import Path


def code_sha256(paths):
    h = hashlib.sha256()
    for path in sorted(paths):
        h.update(path.encode("utf-8"))
        h.update(b"\0")
        h.update(Path(path).read_bytes())
        h.update(b"\0")
    return h.hexdigest()


def code_sha256_at_commit(commit, paths):
    h = hashlib.sha256()
    for path in sorted(paths):
        try:
            data = subprocess.check_output(
                ["git", "show", f"{commit}:{path}"],
                stderr=subprocess.PIPE,
            )
        except subprocess.CalledProcessError as exc:
            raise SystemExit(
                f"provenienza: git show {commit}:{path} fallito "
                "(commit o path mancante)"
            ) from exc
        h.update(path.encode("utf-8"))
        h.update(b"\0")
        h.update(data)
        h.update(b"\0")
    return h.hexdigest()


def git_head():
    return subprocess.check_output(
        ["git", "rev-parse", "HEAD"], text=True
    ).strip()


def code_dirty(paths):
    out = subprocess.check_output(
        ["git", "status", "--porcelain", "--", *sorted(paths)], text=True
    )
    return bool(out.strip())


class Logger:
    """Scrive ogni riga su stdout e sul file di log dello stesso run."""

    def __init__(self, path):
        self.path = path
        self.file = open(path, "w", encoding="utf-8")

    def __call__(self, message=""):
        print(message, flush=True)
        self.file.write(message + "\n")
        self.file.flush()

    def close(self):
        self.file.close()
