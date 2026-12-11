"""Reader-side clock support assessment for v0.1c anchor reversals.

Kernel verdicts and effects are retained. Each affected accepted entry is
rechecked from its original pre-entry state with the latest live anchor at its
own position, excluding the subsequently reversed anchor.
"""
import copy
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "wire"))
sys.path.insert(0, str(HERE.parent / "kernel"))
import stream_wire as w
from kernel01c import Kernel, Verdict


def assess(data, policy):
    items, entries, register = w.read_log(data)
    by_pos = {entry["pos"]: entry for entry in entries}
    if not any(f.get("move") == ["mu"] and isinstance(f.get("slots", {}).get("k"), dict)
               and f["slots"]["k"].get("reg") == 8 for e in entries for f in e["facts"]):
        return {}
    import hashlib
    import json
    raw = json.dumps(policy, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    policy_hash = hashlib.sha256(raw).hexdigest()
    kernel = Kernel(lambda h: policy.get("values") if h == policy_hash else None)
    kernel.register = register
    kernel.kernel_hash = items[0]["kernel"]
    snapshots, verdicts = {}, {}
    batch = None

    def submit_one(target, position):
        snapshots[position] = copy.deepcopy(target)
        result = target.submit(by_pos[position])
        verdicts[position] = result
        target.verdicts[position] = result
        return result

    for item in items:
        if item.get("control") == "batch":
            batch = (item["mode"], [])
        elif item.get("control") == "close":
            mode, positions = batch
            if mode == 1:
                for position in positions:
                    submit_one(kernel, position)
            else:
                trial = copy.deepcopy(kernel)
                results = [submit_one(trial, position) for position in positions]
                bad = next((v for v in results if not v.accepted), None)
                if bad is None:
                    kernel = trial
                else:
                    for position in positions:
                        verdicts[position] = Verdict(position, False, bad.code,
                            f"batch refused: entry {bad.pos} ({bad.reason})")
                        kernel.verdicts[position] = verdicts[position]
            batch = None
        elif "entry" in item:
            position = item["entry"]
            if batch is None:
                submit_one(kernel, position)
            else:
                batch[1].append(position)

    assessments = {}
    reversed_anchors = set()
    for reversal_pos, entry in by_pos.items():
        verdict = verdicts.get(reversal_pos)
        if not verdict or not verdict.accepted:
            continue
        for fact in entry["facts"]:
            if fact.get("move") != ["mu"]:
                continue
            try:
                target = int(fact["cites"].split(".")[0])
            except (KeyError, AttributeError, ValueError):
                continue
            before = snapshots.get(reversal_pos)
            anchor = before.items.get(target) if before else None
            if anchor is None or anchor.anchor is None:
                continue
            reversed_anchors.add(target)
            for pos in range(target + 1, reversal_pos):
                original = verdicts.get(pos)
                before_entry = snapshots.get(pos)
                if not original or not original.accepted or before_entry is None:
                    continue
                trial = copy.deepcopy(before_entry)
                live = [x for x in trial.items.values()
                        if x.pos not in reversed_anchors and x.anchor is not None and x.state == "live"]
                trial.time = max(live, key=lambda x: x.pos).anchor if live else None
                if trial.time == before_entry.time:
                    continue
                revised = trial.submit(by_pos[pos])
                if not revised.accepted and revised.code in (610, 705, 706, 707, 709, 715):
                    assessments.setdefault(pos, []).append({"anchor": target, "reversal": reversal_pos,
                        "clock": trial.time, "code": revised.code, "reason": revised.reason})
    return assessments
