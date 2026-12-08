"""Record attempt A1's creation steps as a Stream log, in the v0.1c wire format.

    python3 -I kernel/v0.1c2/seed/a1/creation_log.py     # writes creation-log.bin, prints its chain

The preamble names the kernel by A1's seed hash. GENESIS carries the seed hash in its
seed field. Each creation step S1-S9 is one `is` entry: a thing born for the step, the
property `result`, and a text value holding the step's result and the hash of the tables
it produced. Uses the v0.1c reference codec (kernel/v0.1c/wire/stream_wire.py).
"""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[2] / "v0.1c" / "wire"))
import seed as s  # noqa: E402
import stream_wire as w  # noqa: E402


def tables_by_tag(canon):
    out, i = {}, 0
    while canon[i] != 0:
        tag, count, width = canon[i], int.from_bytes(canon[i + 1:i + 3], "big"), canon[i + 3]
        end = i + 4 + count * width
        out[tag] = canon[i:end]
        i = end
    return out


TABLES = tables_by_tag(s.CANON)
ROOT = {"reg": 8}                                   # GENESIS 1.0.rec
items = [{"control": "preamble", "kernel": s.SEED},
         {"control": "segment", "prev": "00" * 32},
         {"entry": [{"c": 0, "phase": "instant", "est": False, "roles": "",
                     "extras": {"rec": {"new": True}, "genesis": {
                         "clock": "none", "log": "creation-a1", "policy": hashlib.sha256(b"").hexdigest(),
                         "seed": s.SEED, "roots": ["seed"], "time-unit": "step", "tz": "none"}}}]},
         {"entry": [{"c": 2, "phase": "instant", "est": False, "roles": "so",
                     "carry": {"s": {"new": True}, "o": {"new": True}}, "extras": {"rec": ROOT, "reason": "property result"}}]},
         {"control": "batch", "context": {"c": 2, "phase": "instant", "est": False, "roles": "som",
                                          "o": {"reg": 10}, "rec": ROOT, "cadence": 1}}]
for rec in s.TRACE[1:]:
    tabs = rec.get("table") or []
    value = {"step": rec["step"], "name": rec["name"], "result": rec["result"],
             "tables": {str(t): hashlib.sha256(TABLES[t]).hexdigest()[:16] for t in tabs if t in TABLES}}
    if "law" in rec:
        value["law"] = rec["law"]
    items.append({"entry": [{"carry": {"s": {"new": True}, "m": {"str": json.dumps(value, sort_keys=True, separators=(",", ":"))}},
                             "extras": {"reason": rec["op"]}}]})
items += [{"control": "close"}, {"control": "seal"}]

DATA = w.encode(items)
ITEMS, ENTRIES, REGISTER = w.read_log(DATA)
CHAIN = ITEMS[-1]["chain"]

if __name__ == "__main__":
    (HERE / "creation-log.bin").write_bytes(DATA)
    print(json.dumps({"bytes": len(DATA), "entries": len(ENTRIES), "chain": CHAIN, "seed": s.SEED}, sort_keys=True))
