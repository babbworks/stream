"""Tests for the binary workload generator. Standard library only.
Run: python3 -I experiments/laws-first-generator/test_workload.py   (about 10 seconds)
"""
import json
import os
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import workload as wl  # noqa: E402

_M = {}


def man(name):
    if name not in _M:
        _M[name] = wl.manifest(wl.PRESETS[name])
    return _M[name]


class Workload(unittest.TestCase):
    def test_every_preset_replays_clean_through_the_native_kernel(self):
        for name in wl.PRESETS:
            m, _ = man(name)
            self.assertTrue(m["all_accepted"], (name, m["refused"][:3]))

    def test_deterministic(self):
        a, da = wl.manifest(wl.PRESETS["mixed"])
        b, db = wl.manifest(wl.PRESETS["mixed"])
        self.assertEqual(da, db)
        self.assertEqual(a["conformance_digest"], b["conformance_digest"])

    def test_saved_artifacts_match_a_fresh_run(self):
        out = HERE / "workloads"
        for name in wl.PRESETS:
            m, data = man(name)
            self.assertEqual((out / f"{name}.stream").read_bytes(), data, name)
            self.assertEqual(json.loads((out / f"{name}.json").read_text())["log_sha256"], m["log_sha256"], name)

    def test_kernel_valid_settlement_costs_two_bytes_more_than_the_bare_wire_form(self):
        # the native kernel refuses an entry with no recorder (403): the extras mask and the recorder ref are needed
        for name in wl.PRESETS:
            m, _ = man(name)
            kv = {int(k): v for k, v in m["move_record_bytes"]["histogram"].items()}
            bare = {int(k): v for k, v in m["move_record_bytes_bare_wire_form"]["histogram"].items()}
            self.assertEqual(sorted(k - 2 for k in kv), sorted(bare), name)

    def test_the_bare_form_is_refused_403_by_the_native_kernel(self):
        data, policy, ph, sizes, forms, _ = wl.generate(**wl.PRESETS["mixed"], bare_moves=True)
        k = wl.replay(data, policy, ph)
        refused = [(p, v.code) for p, v in k.verdicts.items() if not v.accepted]
        self.assertEqual(len(refused), forms.count("move"))
        self.assertTrue(all(code == 403 for _, code in refused))

    def test_time_delta_is_one_byte(self):
        a, _ = man("mixed")
        b, _ = man("no-time")
        self.assertEqual(max(int(k) for k in a["move_record_bytes"]["histogram"]) - 1,
                         max(int(k) for k in b["move_record_bytes"]["histogram"]))

    def test_distance_over_127_costs_one_more_byte(self):
        m, _ = man("long-lag")
        self.assertGreater(m["move_distance"]["over_127"], 0)
        self.assertEqual(sorted(int(k) for k in m["move_record_bytes"]["histogram"]), [6, 7])
        self.assertEqual(m["move_record_bytes"]["histogram"]["7"], m["move_distance"]["over_127"])

    def test_form_sizes(self):
        m, _ = man("mixed")
        self.assertEqual((m["by_form"]["explicit"]["min"], m["by_form"]["explicit"]["max"]), (11, 12))
        self.assertEqual((m["by_form"]["inherited"]["min"], m["by_form"]["inherited"]["max"]), (4, 5))
        self.assertEqual(m["by_form"]["context"]["max"], 12)

    def test_bare_form_equals_the_wire_cost_contract_and_kernel_valid_adds_two(self):
        # Codex's accounting contract (labs/2026-12-12-wire-cost-shared-fold-codex, price.py): same_board(d, t) = 2 + U(d) + U(t)
        import importlib.util
        spec = importlib.util.spec_from_file_location("price", ROOT / "labs/2026-12-12-wire-cost-shared-fold-codex/files/experiments/wire-cost/price.py")
        price = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(price)
        checked = 0
        for name in wl.PRESETS:
            m, _ = man(name)
            for mv in m["moves"]:
                self.assertEqual(mv["bare_wire_bytes"], price.same_board(mv["distance"], mv["t"]), (name, mv))
                self.assertEqual(mv["kernel_valid_bytes"], mv["bare_wire_bytes"] + 2, (name, mv))
                checked += 1
        self.assertGreater(checked, 400)

    def test_board_selector_is_left_null_for_the_transport_contract(self):
        self.assertIsNone(man("mixed")[0]["board_selector"])


if __name__ == "__main__":
    unittest.main()
