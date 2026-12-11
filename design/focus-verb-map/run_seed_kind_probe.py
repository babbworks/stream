"""Replay one proposed is-assertion per focus family without writing a log."""
import csv
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
VERBS = json.loads((ROOT / "kernel/v0.1c2/seed/a1/label_sources.json").read_text())["verbs"]
sys.path.insert(0, str(ROOT / "kernel/v0.1c/cli"))
sys.path.insert(0, str(ROOT / "kernel/v0.1c/examples"))
import stream  # noqa: E402
import make_reader_study as reader_study  # noqa: E402

CASES = [
    ("F01", "People / agents", 0, "record", 2),
    ("F02", "Groups / organizations", 0, "record", 2),
    ("F03", "Machines / systems", 7, "resource", 34),
    ("F04", "Things / resources / accounts", 7, "resource", 34),
    ("F05", "Places / scopes / boundaries", 1, "record", 2),
    ("F06", "Information / documents / evidence", 5, "record", 2),
    ("F07", "Claims / ideas / concerns", 5, "record", 2),
    ("F08", "Events / activities / undertakings", 5, "record", 2),
    # A generic thing is used as the seed kind: v0.1c has no dedicated time-span kind.
    ("F09", "Time spans / horizons", 5, "record", 2),
]


def run():
    data, policy = reader_study.fixture()
    items, _, _ = stream.w.read_log(data)
    previous_chain = items[-1]["chain"]
    fixture_hash = hashlib.sha256(data).hexdigest()
    policy_hash = hashlib.sha256(stream.canonical(policy)).hexdigest()
    rows = []
    for index, (family_id, label, kind, kind_class, cell) in enumerate(CASES, 1):
        fact = {"c": cell, "phase": "instant", "est": False, "roles": "sokm",
                "carry": {"s": {"new": True, "kind": kind}, "o": {"new": True, "kind": 5},
                          "k": {"reg": 2}, "m": {"str": label + " sample focus assertion"}},
                "extras": {"rec": {"reg": 14}}}
        suffix = stream.w.encode([{"control": "segment", "prev": previous_chain},
                                  {"entry": [fact]}, {"control": "seal"}])
        status, verdicts = stream.replay_log(data + suffix, policy)
        position = stream.w.read_log(data + suffix)[1][-1]["pos"]
        verdict = verdicts[position]
        rows.append({"probe_id": f"FVK-{index:02}", "family_id": family_id,
                     "focus_family": label, "candidate_seed_kind": kind,
                     "candidate_class": kind_class, "position": cell, "verb_label": VERBS[str(cell)],
                     "relation": "is", "phase": "instant", "fact_shape": "s=new focus; o=new property; k=seed kind; m=text; rec=root",
                     "replay_status": status["status"], "accepted": str(verdict.accepted).lower(),
                     "refusal_code": verdict.code, "reason": verdict.reason,
                     "result_scope": "one generic owned assertion only; not a family semantic/type rule",
                     "fixture_sha256": fixture_hash, "policy_sha256": policy_hash})
    with (OUT / "seed_kind_probes.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    return rows


if __name__ == "__main__":
    for row in run():
        print(f"{row['probe_id']} {row['focus_family']}: accepted={row['accepted']} c={row['position']} kind={row['candidate_seed_kind']}")
