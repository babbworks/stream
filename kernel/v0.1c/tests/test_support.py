"""Reader assessments after a corrected authority clock (d-092)."""
import hashlib
import contextlib
import io
import json
import tempfile
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE / "cli"))
sys.path.insert(0, str(HERE / "reader"))
import stream
import seed
import support


def fixture(later_anchor=False, limited=False, fallback=False, batch=None, compound=False, fail_batch=False, repeat=False, reverse_previous=False, valid_from=150):
    policy = {"policy": "stream/0.1c", "values": dict(stream.STARTER)}
    policy_hash = hashlib.sha256(stream.canonical(policy)).hexdigest()
    genesis = {"c": 0, "phase": "instant", "est": False, "roles": "s",
               "carry": {"s": {"new": True, "kind": 1}},
               "extras": {"rec": {"new": True, "kind": 0}, "genesis": {
                   "clock": "ntp", "log": "log:test", "policy": policy_hash,
                   "seed": seed.SEED, "roots": ["owner"], "time-unit": "1s", "tz": "UTC"}}}
    def anchor(t, recorder=14):
        return {"entry": [{"c": 34, "phase": "instant", "est": False, "roles": "skm",
                           "carry": {"s": {"reg": 13}, "k": {"reg": 8}, "m": {"int": t}},
                           "extras": {"rec": {"reg": recorder}}}]}
    grant = {"entry": [{"c": 12, "phase": "instant", "est": False, "roles": "sok",
                        "carry": {"s": {"new": True, "kind": 0}, "o": {"reg": 13}, "k": ["anchor"]},
                        "extras": {"rec": {"reg": 14}, "valid": {"from": valid_from}}}]}
    if limited:
        grant["entry"][0]["roles"] = "sokm"
        grant["entry"][0]["carry"]["m"] = {"steps": 20}
        grant["entry"][0]["extras"].pop("valid")
    items = [{"control": "preamble", "kernel": seed.SEED}, {"control": "segment", "prev": "00" * 32},
             {"entry": [genesis]}, anchor(100), anchor(200), grant]
    if fallback:
        items.append({"entry": [{"c": 12, "phase": "instant", "est": False, "roles": "sok",
                     "carry": {"s": {"reg": 15}, "o": {"reg": 13}, "k": ["anchor"]},
                     "extras": {"rec": {"reg": 14}}}]})
    if later_anchor:
        items.append(anchor(205))
    target = 5 + int(later_anchor) + int(fallback)
    candidate = anchor(210, 15)
    if compound:
        other = {"c": 34, "phase": "instant", "est": False, "roles": "skm",
                 "carry": {"s": {"reg": 13}, "k": {"reg": 9}, "m": {"hash": "11" * 32}},
                 "extras": {"rec": {"reg": 14}}}
        candidate["entry"].insert(0, other)
    if batch is not None:
        items.append({"control": "batch", "mode": batch})
    items.append(candidate)
    if fail_batch:
        items.append(anchor(50))
    if batch is not None:
        items.append({"control": "close"})
    items.append({"entry": [{"move": ["mu"], "cites": 3, "extras": {"rec": {"reg": 14}}}]})
    if repeat:
        items.append({"entry": [{"move": ["mu"], "cites": target + 2 - 3, "extras": {"rec": {"reg": 14}}}]})
    if reverse_previous:
        items.append({"entry": [{"move": ["mu"], "cites": target + 2 + int(repeat) - 2, "extras": {"rec": {"reg": 14}}}]})
    items.append({"control": "seal"})
    return stream.w.encode(items), policy, target


class Support(unittest.TestCase):
    def test_rewound_clock_invalidates_grant_authority(self):
        data, policy, target = fixture()
        replay, verdicts = stream.replay_log(data, policy)
        self.assertTrue(verdicts[target].accepted)
        self.assertTrue(verdicts[target + 1].accepted)
        results = support.assess(data, policy)
        self.assertEqual(results[target][0]["anchor"], 3)
        self.assertEqual(results[target][0]["reversal"], target + 1)
        self.assertEqual(results[target][0]["clock"], 100)
        self.assertEqual(results[target][0]["code"], 705)

    def test_repeated_and_multiple_reversals(self):
        data, policy, target = fixture(repeat=True, reverse_previous=True)
        verdicts = stream.replay_log(data, policy)[1]
        self.assertTrue(verdicts[target].accepted)
        self.assertTrue(verdicts[target + 1].accepted)
        self.assertFalse(verdicts[target + 2].accepted)
        self.assertTrue(verdicts[target + 3].accepted)
        assessments = support.assess(data, policy)[target]
        self.assertEqual([entry["reversal"] for entry in assessments], [target + 1, target + 3])
        self.assertEqual([entry["anchor"] for entry in assessments], [3, 2])

    def test_multiple_reversals_can_jointly_remove_authority_clock(self):
        data, policy, target = fixture(reverse_previous=True, valid_from=50)
        verdicts = stream.replay_log(data, policy)[1]
        self.assertTrue(verdicts[target].accepted)
        self.assertTrue(verdicts[target + 1].accepted)
        self.assertTrue(verdicts[target + 2].accepted)
        result = support.assess(data, policy)[target]
        self.assertEqual(result[-1]["reversal"], target + 2)
        self.assertEqual(result[-1]["anchor"], 2)
        self.assertIsNone(result[-1]["clock"])
        self.assertEqual(result[-1]["code"], 705)

    def test_batches_and_compound_entry(self):
        for mode in (0, 1):
            with self.subTest(batch=mode):
                data, policy, target = fixture(batch=mode)
                self.assertTrue(stream.replay_log(data, policy)[1][target].accepted)
                self.assertIn(target, support.assess(data, policy))
        data, policy, target = fixture(batch=0, fail_batch=True)
        self.assertFalse(stream.replay_log(data, policy)[1][target].accepted)
        self.assertNotIn(target, support.assess(data, policy))
        data, policy, target = fixture(compound=True)
        self.assertTrue(stream.replay_log(data, policy)[1][target].accepted)
        self.assertIn(target, support.assess(data, policy))

    def test_anchor_limit_and_alternative_grant(self):
        data, policy, target = fixture(limited=True)
        self.assertTrue(stream.replay_log(data, policy)[1][target].accepted)
        self.assertEqual(support.assess(data, policy)[target][0]["code"], 715)
        data, policy, target = fixture(fallback=True)
        self.assertTrue(stream.replay_log(data, policy)[1][target].accepted)
        self.assertNotIn(target, support.assess(data, policy))

    def test_cli_reports_support_without_changing_verdict(self):
        data, policy, target = fixture()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "log.stream").write_bytes(data)
            (root / "policy.json").write_bytes(stream.canonical(policy))
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = stream.main(["view", directory, "--json", "--verdicts"])
            self.assertEqual(code, 0)
            records = [json.loads(line) for line in out.getvalue().splitlines()]
            row = next(r for r in records if r.get("pos") == target and "control" not in r)
            self.assertEqual(row["verdict"], "accepted")
            self.assertEqual(row["support"], "unsupported")
            self.assertEqual(row["support_details"][0]["anchor"], 3)
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                stream.main(["view", directory, "--json"])
            plain = [json.loads(line) for line in out.getvalue().splitlines()]
            row = next(r for r in plain if r.get("pos") == target and "control" not in r)
            self.assertEqual(row["support"], "unsupported")
            self.assertNotIn("verdict", row)
            self.assertEqual((root / "log.stream").read_bytes(), data)

    def test_state_preserves_large_whole_step_balances(self):
        policy = {"policy": "stream/0.1c", "values": dict(stream.STARTER)}
        policy_hash = hashlib.sha256(stream.canonical(policy)).hexdigest()
        genesis = {"c": 0, "phase": "instant", "est": False, "roles": "s",
                   "carry": {"s": {"new": True, "kind": 1}},
                   "extras": {"rec": {"new": True, "kind": 0}, "genesis": {
                       "clock": "ntp", "log": "log:test", "policy": policy_hash,
                       "seed": seed.SEED, "roots": ["owner"], "time-unit": "1s", "tz": "UTC"}}}
        amount = 10**18 + 1
        transfer = {"c": 6, "phase": "instant", "est": False, "roles": "sokm",
                    "carry": {"s": {"new": True, "kind": 11}, "o": {"new": True, "kind": 4},
                              "k": {"new": True, "kind": 6}, "m": {"steps": amount}},
                    "extras": {"rec": {"reg": 14}, "step": 2}}
        data = stream.w.encode([{"control": "preamble", "kernel": seed.SEED},
                                {"control": "segment", "prev": "00" * 32},
                                {"entry": [genesis]}, {"entry": [transfer]}, {"control": "seal"}])
        verdicts = stream.replay_log(data, policy)[1]
        self.assertTrue(verdicts[2].accepted, verdicts[2].reason)
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "log.stream").write_bytes(data)
            (root / "policy.json").write_bytes(stream.canonical(policy))
            balances = stream.state_details(directory)["state"]["balances"]
            self.assertEqual(sorted(x["steps"] for x in balances), sorted([str(amount), str(-amount)]))
            self.assertTrue(all(x["decimal_places"] == 2 for x in balances))

    def test_state_keeps_original_effects_and_flags_unsupported(self):
        data, policy, target = fixture()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "log.stream").write_bytes(data)
            (root / "policy.json").write_bytes(stream.canonical(policy))
            state = stream.state_details(directory)
            self.assertEqual(state["state"]["authority_clock"], "210")
            self.assertIn(target, state["unsupported_positions"])
            self.assertIn("retain", state["basis"])
            self.assertEqual(len(state["state"]["grants"]), 1)
            (root / "policy.json").unlink()
            unavailable = stream.state_details(directory)
            self.assertIsNone(unavailable["state"])
            self.assertEqual(unavailable["replay"]["status"], "unavailable")

    def test_later_live_anchor_is_used_at_entry_position(self):
        data, policy, target = fixture(later_anchor=True)
        self.assertTrue(stream.replay_log(data, policy)[1][target].accepted)
        self.assertNotIn(target, support.assess(data, policy))


if __name__ == "__main__":
    unittest.main()
