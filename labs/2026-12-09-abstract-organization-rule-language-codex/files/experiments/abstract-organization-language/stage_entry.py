"""Bridge one profile result into reported and enacted v0.1c property records."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "kernel/v0.1c/wire"))
sys.path.insert(0, str(ROOT / "kernel/v0.1c/bridge"))
sys.path.insert(0, str(ROOT / "kernel/v0.1c/kernel"))
sys.path.insert(0, str(ROOT / "kernel/v0.1c/reader"))

import stream_wire as wire
import v01b_bridge as bridge
from kernel01c import Kernel
from probe import SYSTEMS, assess
from view import View


VECTORS = ROOT / "kernel/v0.1c/vectors/kernel-v0.1b-in-v0.1c.jsonl"


def build_log():
    base = next(json.loads(line) for line in VECTORS.read_text(encoding="utf-8").splitlines()
                if json.loads(line)["id"] == "K-B01")
    base_bytes = bytes.fromhex(base["hex"])
    decoded, _, register = wire.read_log(base_bytes)
    assert len(register) == 20
    labels = dict(base["labels"])
    items = [{"control": "segment", "prev": decoded[-1]["chain"]}]

    # Position 3: root creates actor jo as a principal in the log.
    items.append({"entry": [{"c": 0, "phase": "instant", "est": False, "roles": "so",
                             "carry": {"s": {"new": True, "kind": 0}, "o": {"reg": 14}},
                             "extras": {"rec": {"reg": 16}}}]})

    # Position 4: record the proposed, profile-blocked assignment as a sourced report.
    # `o` is the property identity; `k` says the value is a principal; `m` is its ref.
    shared = {"s": {"new": True, "kind": 5}, "o": {"new": True, "kind": 5},
              "k": {"reg": 0}, "m": {"ref": {"reg": 20}}}
    items.append({"entry": [{"c": 66, "phase": "instant", "est": False, "roles": "sokm",
                             "carry": shared,
                             "extras": {"rec": {"reg": 16}, "src": {"reg": 16},
                                        "reason": "reported candidate; profile says missing fabrication and safety",
                                        "model": "organization-profile-probe-v1"}}]})

    # Position 5: same assignment written as authoritative state for a boundary test.
    # v0.1c checks record authority and typed property effects, not profile eligibility.
    items.append({"entry": [{"c": 2, "phase": "instant", "est": False, "roles": "sokm",
                             "carry": {"s": {"reg": 21}, "o": {"reg": 22},
                                       "k": {"reg": 0}, "m": {"ref": {"reg": 20}}},
                             "extras": {"rec": {"reg": 16},
                                        "reason": "explicit authoritative write used to test the boundary",
                                        "model": "organization-profile-probe-v1"}}]})
    suffix = wire.encode(items + [{"control": "seal"}])
    return base_bytes + suffix, labels


def main():
    data, labels = build_log()
    policy_by_hash, _ = bridge.v1._packs()
    kernel = Kernel(lambda digest: policy_by_hash.get("sha256:" + digest))
    verdicts = kernel.run(data)

    profile = assess("jo", "frame", SYSTEMS["microgrid"])
    assert not profile["eligible"]
    assert ("missing-capability", ("jo", "frame", "fabrication")) in profile["reasons"]
    assert ("missing-capability", ("jo", "frame", "safety")) in profile["reasons"]
    assert all(verdicts[pos].accepted for pos in (3, 4, 5))
    assert (21, 22) in kernel.reg["obs"]
    assert (21, 22) in kernel.reg["auth"]

    labels.update({"3.0.s": "actor:jo", "4.0.s": "task:frame",
                   "4.0.o": "property:assigned-to"})
    view = View(data, labels)
    print("profile result: blocked — jo lacks fabrication and safety for frame")
    print("kernel results:", {pos: verdicts[pos].accepted for pos in (3, 4, 5)})
    print("record states: position 4 is reported/observed; position 5 is authoritative")
    print("Reader rows:")
    for record in view.records(verdicts):
        if record.get("pos") in (3, 4, 5):
            print(json.dumps(record, ensure_ascii=False, sort_keys=True))
    print("PASS: profile and kernel outcomes differ and remain separately inspectable")


if __name__ == "__main__":
    main()
