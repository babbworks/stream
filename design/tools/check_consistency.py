#!/usr/bin/env python3
"""Authoritative-vs-generated index consistency check for babbworks/stream.
Usage: check_consistency.py <repo_root> [staged_overlay_root]
Authoritative: spec/versions/gen-spec-2.md + reference-pack FREEZE.md.
Generated/indexes checked against them. Exit 1 on any disagreement."""
import csv, hashlib, json, pathlib, re, sys
root = pathlib.Path(sys.argv[1]); overlay = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else None
def read(p):
    if overlay and (overlay / p).exists(): return (overlay / p).read_text()
    return (root / p).read_text()
fails = []
def check(name, ok, detail=""):
    print(("OK  " if ok else "FAIL") + f" {name} {detail}")
    if not ok: fails.append(name)
spec = read("spec/versions/gen-spec-2.md")
sha = hashlib.sha256(spec.encode()).hexdigest()
idx = json.loads(read("spec/versions/index.json"))
ids = [v["id"] for v in idx["versions"]]
check("index lists gen-spec-2", "gen-spec-2" in ids, str(ids))
check("index default is gen-spec-2", idx.get("default") == "gen-spec-2", str(idx.get("default")))
gs2 = next((v for v in idx["versions"] if v["id"] == "gen-spec-2"), {})
check("index gen-spec-2 adopted", gs2.get("status") == "adopted", str(gs2.get("status")))
listed = {v["source"] for v in idx["versions"]} | {r["path"] for v in idx["versions"] for r in v.get("related", [])}
on_disk = {f"spec/versions/{p.name}" for p in (root / "spec/versions").glob("*.md")} - {"spec/versions/README.md"}
check("every version file listed/related", on_disk <= listed, f"missing {sorted(on_disk - listed)}")
freeze = read("design/gen-spec-2-reference-pack/FREEZE.md")
check("FREEZE sha matches spec", sha in freeze, sha[:12])
check("FREEZE no staged/no-push wording", "not yet replaced" not in freeze and "No push was made" not in freeze)
inv = json.loads(read("design/inventory.json"))
ent = next((f for f in inv["files"] if f["path"] == "spec/versions/gen-spec-2.md"), {})
check("inventory gen-spec-2 sha current", ent.get("sha256") == sha, f"{str(ent.get('sha256'))[:12]} vs {sha[:12]}")
sj = json.loads(read("design/stream.json"))
check("design/stream.json current gen-spec-2", sj.get("current") == "gen-spec-2", str(sj.get("current")))
score = read("design/kernel-explorations/notes/adoption-gates-scorecard.md")
check("scorecard records adoption", "2026-12-18" in score and "owner adoption: done" in score.lower())
dec = list(csv.DictReader(read("spec/decisions/decisions.csv").splitlines()))
check("decisions record adoption", any("gen-spec-2" in str(r).lower() and "adopt" in str(r).lower() for r in dec), f"last {dec[-1]['id'] if dec else None}")
find = list(csv.DictReader(read("design/registers/findings.csv").splitlines()))
check("findings past FND-160 / index drift recorded", any(r.get("id")=="FND-161" for r in find), f"last {find[-1]['id'] if find else None}")
stmt = read("design/synthesis/statements.csv")
check("statements include post-428 rows", "STMT-429" in stmt)
readme = read("README.md")
check("root README mentions gen-spec-2", "gen-spec-2" in readme)
print(f"\n{len(fails)} failures: {fails}" if fails else "\nALL CONSISTENT")
sys.exit(1 if fails else 0)
