#!/usr/bin/env python3
"""Consistency checker — run at every spec landing (FND-161/173).
Checks staged bundle internal consistency only; no network/push."""
import csv, hashlib, pathlib, sys
B = pathlib.Path(__file__).resolve().parents[3]  # bulk-holes-fix root
P = B / "design/gen-spec-2-reference-pack"
L = B / "labs/2026-12-18-kernel-holes-fix"
fails = []
def eq(a, b, label):
    if a.read_bytes() != b.read_bytes(): fails.append(f"mismatch {label}")
eq(B/"spec/versions/gen-spec-2.md", P/"spec/gen-spec-2.md", "spec pack copy")
eq(L/"stream_kernel/kernel.py", P/"kernel/kernel.py", "kernel pack copy")
eq(L/"stream_kernel/kernel.py", P/"conformance/stream_kernel/kernel.py", "kernel conformance copy")
eq(L/"second_kernel.py", P/"kernel/second_kernel.py", "second pack copy")
eq(L/"conformance/declared-breaks.csv", P/"conformance/declared-breaks.csv", "declared breaks")
for rel, key in [("spec/decisions/decisions.csv","id"),
                 ("design/registers/findings.csv","id"),
                 ("design/synthesis/statements.csv","statement_id")]:
    ids = [r[key] for r in csv.DictReader((B/rel).open())]
    # decisions.csv carries pre-existing supersession rows reusing ids
    # (d-001 etc. on main ddc0655); fail only on duplicates beyond those.
    known = {"d-001","d-003","d-004","d-005","d-006","d-007","d-008",
             "d-009","d-010","d-011","d-020","d-021","d-027","d-032",
             "d-036","d-038","d-043","d-045","d-059","d-093"}
    dup = {i for i in ids if ids.count(i) > 1} - known
    if dup: fails.append(f"new duplicate ids {rel}: {sorted(dup)}")
dec = {r["id"] for r in csv.DictReader((B/"spec/decisions/decisions.csv").open())}
for i in range(119, 131):
    if f"d-{i}" not in dec: fails.append(f"missing d-{i}")
brk = {r["id"] for r in csv.DictReader((P/"conformance/declared-breaks.csv").open())}
for b in ("SEC-01","HOLE-01","PIN-01","EMPTY-01","CANON-01","DIGEST-01"):
    if b not in brk: fails.append(f"missing declared break {b}")
spec = (B/"spec/versions/gen-spec-2.md").read_text()
for needle in ("DIGEST-01", "sha256:<64 lowercase hex>", "d-119..d-130"):
    if needle not in spec: fails.append(f"spec missing {needle}")
man = P/"MANIFEST.sha256"
for line in man.read_text().splitlines():
    if not line.strip(): continue
    h, rel = line.split("  ", 1)
    f = P/rel
    if not f.exists(): fails.append(f"manifest missing file {rel}")
    elif hashlib.sha256(f.read_bytes()).hexdigest() != h:
        fails.append(f"manifest hash mismatch {rel}")
print("FAIL\n" + "\n".join(fails) if fails else "CONSISTENCY OK")
sys.exit(1 if fails else 0)
