"""Randomised tests of the v0.1c wire codec: generated logs decode, and every
corruption or truncation is refused with a WireError, never a crash.

    python3 -I kernel/v0.1c/tests/test_wire_fuzz.py
Deterministic: fixed random seeds.
"""
import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "wire"))
import stream_wire as w  # noqa: E402

K, P = "11" * 32, "00" * 32
OWNER = {"reg": 13}
GEN = {"c": 0, "phase": "instant", "est": False, "roles": "s", "carry": {"s": {"new": True}},
       "extras": {"rec": {"new": True}, "genesis": {"clock": "utc", "log": "fuzz", "policy": "22" * 32,
                                                    "seed": "33" * 32, "roots": ["owner"], "time-unit": "s", "tz": "UTC"}}}


def random_log(rng):
    items = [{"control": "preamble", "kernel": K}, {"control": "segment", "prev": P}, {"entry": [GEN]}]
    pos, reg = 1, 14                       # next Register index after the seed items, the log and the root
    ctxs = 0                               # contexts written in the current segment
    pending, committed = [], []
    for _ in range(rng.randint(1, 40)):
        kind = rng.choice(["birth", "pay", "settle", "reverse", "batch", "compound", "anchor", "seal"])
        if kind == "birth":
            items.append({"entry": [{"c": rng.choice([0, 2, 8, 10]), "phase": "instant", "est": False, "roles": "so",
                                     "carry": {"s": {"new": True}, "o": {"new": True}}, "extras": {"rec": OWNER}}]})
            pos += 1; reg += 2
        elif kind == "pay":
            m = rng.randint(1, 10**6)
            c = rng.choice([46, 62])
            items.append({"entry": [{"c": c, "phase": "instant", "est": False, "roles": "sokm",
                                     "carry": {"s": {"new": True}, "o": {"new": True}, "k": {"new": True}, "m": {"steps": m}},
                                     "t": rng.randint(0, 10**5), "extras": {"rec": OWNER, "step": 2}}]})
            pos += 1; reg += 3
            (pending if c == 62 else committed).append(pos)
        elif kind == "settle" and pending:
            tgt = pending.pop(rng.randrange(len(pending)))
            items.append({"entry": [{"move": ["sigma"], "cites": pos + 1 - tgt, "t": rng.randint(0, 99)}]})
            pos += 1
        elif kind == "reverse" and committed:
            tgt = committed.pop(rng.randrange(len(committed)))
            items.append({"entry": [{"move": ["mu"], "cites": pos + 1 - tgt, "extras": {"reason": "fuzz"}}]})
            pos += 1
        elif kind == "batch" and reg > 15:
            items.append({"entry": [{"c": 98, "phase": "sample", "est": False, "roles": "sokm",
                                     "carry": {"s": {"reg": 14}, "o": {"reg": 15}, "k": {"reg": 14}},
                                     "extras": {"rec": OWNER, "context": {"mask": "m", "cadence": rng.randint(1, 900)}}}]})
            pos += 1
            n = ctxs
            ctxs += 1
            items.append({"control": "batch", "mode": rng.randint(0, 1)})
            for _ in range(rng.randint(1, 20)):
                items.append({"entry": [{"context": n, "carry": {"m": {"dec": rng.randint(-10**6, 10**6), "scale": rng.randint(0, 6)}}}]})
                pos += 1
            items.append({"control": "close"})
        elif kind == "compound":
            items.append({"entry": [{"c": 78, "phase": "instant", "est": False, "roles": "sokm",
                                     "carry": {"s": {"new": True}, "o": {"new": True}, "k": {"new": True}, "m": {"steps": rng.randint(1, 999)}},
                                     "extras": {"rec": OWNER, "src": OWNER}},
                                    {"c": 62, "phase": "instant", "est": False, "roles": "sokm", "carry": {}}]})
            pos += 1; reg += 3
        elif kind == "anchor":
            items.append({"entry": [{"c": 34, "phase": "instant", "est": False, "roles": "skm",
                                     "carry": {"s": {"reg": 12}, "k": {"reg": 8}, "m": {"int": 1796630400 + rng.randint(0, 10**6)}},
                                     "extras": {"rec": OWNER}}]})
            pos += 1
        elif kind == "seal":
            items.append({"control": "seal"})
            data = w.encode(items)
            items.append({"control": "segment", "prev": w.read_log(data)[0][-1]["chain"]})
            ctxs = 0
    items.append({"control": "seal"})
    return items


class Fuzz(unittest.TestCase):
    def test_random_logs_decode(self):
        for seed in range(300):
            rng = random.Random(seed)
            items = random_log(rng)
            data = w.encode(items)
            parsed, entries, _ = w.read_log(data)
            self.assertEqual(len(entries), sum(1 for i in items if "entry" in i), f"seed {seed}")
            self.assertEqual(w.encode(items), data)

    def test_corruption_refused_cleanly(self):
        rng = random.Random(7)
        logs = [w.encode(random_log(random.Random(s))) for s in range(30)]
        detected = 0
        for _ in range(3000):
            data = bytearray(rng.choice(logs))
            i = rng.randrange(len(data))
            data[i] ^= 1 << rng.randrange(8)
            try:
                w.read_log(bytes(data))
            except w.WireError:
                detected += 1
            # any other exception fails the test
        self.assertEqual(detected, 3000, "every single-bit flip inside a sealed log must be refused")

    def test_truncation_refused_or_clean(self):
        for s in range(30):
            data = w.encode(random_log(random.Random(s)))
            for cut in range(1, len(data), max(1, len(data) // 60)):
                try:
                    w.read_log(data[:cut])
                except w.WireError:
                    pass


if __name__ == "__main__":
    unittest.main(verbosity=1)
