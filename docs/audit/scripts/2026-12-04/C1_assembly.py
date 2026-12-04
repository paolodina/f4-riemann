#!/usr/bin/env python3
"""Audit phase C: assembly, coverage, provenance, manifest."""
import hashlib
import json
import os
import subprocess
from fractions import Fraction

from flint import arb, ctx

ctx.dps = 200

BASE = "/tmp/audit-f4"
TARGET = "audit-target-2026-12-04"

def run(*args):
    return subprocess.check_output(args, text=True).strip()

def canon(payload):
    body = {k: v for k, v in payload.items() if k != "sha256"}
    enc = json.dumps(body, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(enc.encode()).hexdigest()

def file_sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()

def code_sha_at_commit(commit, paths):
    h = hashlib.sha256()
    for path in sorted(paths):
        data = subprocess.check_output(["git", "show", f"{commit}:{path}"],
                                       cwd=BASE)
        h.update(path.encode())
        h.update(b"\0")
        h.update(data)
        h.update(b"\0")
    return h.hexdigest()

CERT_FILES = {
    "f_shift_all_030.json": [
        "scripts/export_shift_all.py", "scripts/provenance.py"],
    "f4_near_zero_cover.json": [
        "scripts/certify_f4_near_zero_cover.py", "scripts/provenance.py"],
    "f4_compact_001_02.json": [
        "scripts/certify_f4_compact.py", "scripts/certify_f4_local.py",
        "scripts/certify_local.py", "scripts/certify_tail_e0.py",
        "scripts/check_tail_ratios.py", "scripts/perturbation_bound.py",
        "scripts/provenance.py"],
    "f4_vector_02_1.json": [
        "scripts/certify_vector_cover.py", "scripts/certify_f4_local.py",
        "scripts/certify_local.py", "scripts/certify_tail_e0.py",
        "scripts/check_tail_ratios.py", "scripts/perturbation_bound.py",
        "scripts/export_shift_all.py", "scripts/verify_shift_all.py",
        "scripts/provenance.py"],
    "dominance_constants.json": [
        "scripts/certify_dominance_constants.py", "scripts/certify_tail_e0.py",
        "scripts/provenance.py"],
    "dominance_cover.json": [
        "scripts/certify_dominance_t.py", "scripts/provenance.py"],
}

print("# tag and target")
tag_hash = run("git", "-C", BASE, "rev-parse", f"{TARGET}^{{}}")
print("tag peeled:", tag_hash)
assert tag_hash == "3cc32adca6c320734e6cdec03d9e530bf84954c1"
assert run("git", "-C", BASE, "cat-file", "-t", TARGET) == "tag"

print("# certificates: hashes, commits, ancestry, code hashes")
for name, files in CERT_FILES.items():
    path = os.path.join(BASE, "results/certificates", name)
    d = json.load(open(path, encoding="utf-8"))
    assert canon(d) == d["sha256"], name
    commit = d["commit"]
    assert run("git", "-C", BASE, "cat-file", "-t", commit) == "commit"
    subprocess.check_call(
        ["git", "-C", BASE, "merge-base", "--is-ancestor", commit, TARGET])
    ch = code_sha_at_commit(commit, files)
    assert ch == d["code_sha256"], (name, ch, d["code_sha256"])
    log = open(os.path.join(BASE, d["source"]), encoding="utf-8").read()
    for tok in (f"code_sha256={d['code_sha256']}",
                f"commit={d['commit']}", f"hash={d['sha256']}"):
        assert tok in log, (name, tok)
    print(f"{name}: commit {commit[:12]} ancestor, code hash ok, "
          f"file {file_sha(path)[:12]} log ok")

print("# manifest artifacts and ancestry")
man = json.load(open(os.path.join(
    BASE, "results/certificates/MANIFEST.json"), encoding="utf-8"))
assert canon(man) == man["sha256"]
assert man["sha256"] == ("de60ba437012ac87b0969f8291be5ef9"
                         "fd8abe3ba1ba5ab4698140adb50925b2")
for e in man["artifacts"]:
    path = os.path.join(BASE, e["path"])
    d = json.load(open(path, encoding="utf-8"))
    assert e["canonical_sha256"] == d["sha256"]
    assert e["file_sha256"] == file_sha(path)
    ac = e["artifact_commit"]
    assert run("git", "-C", BASE, "cat-file", "-t", ac) == "commit"
    subprocess.check_call(
        ["git", "-C", BASE, "merge-base", "--is-ancestor", ac, TARGET])
    committed = subprocess.check_output(
        ["git", "-C", BASE, "show", f"{ac}:{e['path']}"])
    assert committed == open(path, "rb").read(), e["path"]
    print(f"{e['path']}: artifact {ac[:12]} ancestor and identical")

print("# region coverage and interfaces")
nz = json.load(open(os.path.join(
    BASE, "results/certificates/f4_near_zero_cover.json"), encoding="utf-8"))
leaves = nz["leaves"]
assert len(leaves) == 8
assert Fraction(leaves[0]["a"]) <= 0
for i in range(1, len(leaves)):
    assert Fraction(leaves[i]["a"]) <= Fraction(leaves[i - 1]["b"])
assert Fraction(leaves[-1]["b"]) >= Fraction("0.01")
assert all(Fraction(l["lower"]) > 0 for l in leaves)
print("near-zero: 8 leaves, [0, %.17g], no gaps" %
      float(Fraction(leaves[-1]["b"])))

comp = json.load(open(os.path.join(
    BASE, "results/certificates/f4_compact_001_02.json"), encoding="utf-8"))
cells = sorted(comp["cells"], key=lambda c: Fraction(c["a"]))
assert comp["region"] == ["0.0100", "0.2000"]
assert len(cells) == 190
assert Fraction(cells[0]["a"]) == Fraction("0.01")
assert Fraction(cells[-1]["b"]) == Fraction("0.2")
from flint import arb as _arb
for i, c in enumerate(cells):
    assert Fraction(c["b"]) - Fraction(c["a"]) == Fraction("0.001")
    if i:
        assert Fraction(cells[i - 1]["b"]) == Fraction(c["a"])
    assert _arb(c["lower"]) - _arb(c["rad"]) > 0
print("compact: 190 cells, [0.01,0.2], no gaps, all lower-rad > 0")

vec = json.load(open(os.path.join(
    BASE, "results/certificates/f4_vector_02_1.json"), encoding="utf-8"))
cells = sorted(vec["cells"], key=lambda c: Fraction(c["a"]))
assert vec["region"] == ["0.2000", "1.0000"]
assert len(cells) == 800
assert Fraction(cells[0]["a"]) == Fraction("0.2")
assert Fraction(cells[-1]["b"]) == Fraction("1")
for i, c in enumerate(cells):
    assert Fraction(c["b"]) - Fraction(c["a"]) == Fraction("0.001")
    if i:
        assert Fraction(cells[i - 1]["b"]) == Fraction(c["a"])
    from flint import arb
    assert arb(c["e4_upper"]) + arb(c["e4_rad"]) < 1
print("vector: 800 cells, [0.2,1], no gaps, E4+rad < 1")

dom = json.load(open(os.path.join(
    BASE, "results/certificates/dominance_cover.json"), encoding="utf-8"))
dcells = dom["intervals"]
assert len(dcells) == 109
_y1 = arb.pi()*arb(4).exp()
assert (arb(dcells[0]["a"]) - _y1).abs_upper() <= _y1*arb("1e-50")
assert arb(dcells[-1]["b"]) >= arb(1000)
for i in range(1, len(dcells)):
    assert (arb(dcells[i - 1]["b"]) >= arb(dcells[i]["a"])
            or (arb(dcells[i - 1]["b"]) - arb(dcells[i]["a"])).abs_upper()
            <= arb(dcells[i]["a"])*arb("1e-50"))
print("dominance: 109 intervals [Y1,1000], no gaps; tail y>=1000 separate")

# Interfaces: t=0.01, 0.2, 1; Y1 = pi e^4 corresponds to x=1, t=1.
from flint import arb
y1 = arb.pi()*arb(4).exp()
assert (y1 - arb("171.5251470437192676991841106578792173473461738629")).abs_upper() < arb("1e-30")
print(f"interfaces: [0,0.01] | [0.01,0.2] | [0.2,1] | [1,inf); Y1={y1}")

print("# manifest reproducibility was checked separately: byte-identical")
print("# ALL ASSEMBLY CHECKS PASSED")
