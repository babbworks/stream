#!/usr/bin/env python3
"""AUD-06 mechanical trace check (Q26). Lab/proposal only, nothing adopted.
Fails (exit 1) if: any vector has empty covers; any check in
check-discipline-results.json lacks statements+decisions; any check
lacks a named counterexample vector (named / vectors that fail when off).
Publishes denominators. Usage: trace_check.py [dir]  (default: script dir)
"""
import json, pathlib, sys
d = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).parent
fails = []
vec_total = vec_traced = 0
for fn in ("gen-vectors-ported.jsonl", "gen-vectors-new.jsonl"):
    p = d / fn
    if not p.exists():
        fails.append(f"missing {fn}"); continue
    for line in p.read_text().splitlines():
        if not line.strip(): continue
        r = json.loads(line); vec_total += 1
        if r.get("covers"): vec_traced += 1
        else: fails.append(f"vector {r.get('id')} ({r.get('source')}) empty covers")
chk_total = chk_traced = chk_counter = 0
p = d / "check-discipline-results.json"
if p.exists():
    for c in json.loads(p.read_text()).get("checks", []):
        chk_total += 1
        if c.get("statements") and c.get("decisions"): chk_traced += 1
        else: fails.append(f"check '{c.get('check')}' lacks statement+decision trace")
        if c.get("named") or c.get("vectors that fail when the check is off"): chk_counter += 1
        else: fails.append(f"check '{c.get('check')}' lacks named counterexample")
else:
    fails.append("missing check-discipline-results.json")
print(f"vectors traced {vec_traced}/{vec_total}")
print(f"checks statement+decision {chk_traced}/{chk_total}")
print(f"checks named counterexample {chk_counter}/{chk_total}")
for f in fails: print("FAIL", f)
sys.exit(1 if fails else 0)
