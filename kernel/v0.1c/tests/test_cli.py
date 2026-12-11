"""stream init writes a sealed v0.1c log that the kernel accepts; every theme writes the same bytes.

    python3 -I kernel/v0.1c/tests/test_cli.py
"""
import contextlib
import hashlib
import io
import json
import sys
import tempfile
import unittest
import unittest.mock
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE / "cli"))
import stream  # noqa: E402


def run(*args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        code = stream.main(list(args))
    return code, buf.getvalue()


class Cli(unittest.TestCase):
    def test_cancel_and_bare_genesis(self):
        with tempfile.TemporaryDirectory() as t:
            d = Path(t) / "new"
            with unittest.mock.patch("builtins.input", return_value="n"):
                code, text = run("init", str(d), "--log", "log:test", "--root", "actor:owner", "--pace", "off")
            self.assertEqual(code, 1)
            self.assertFalse(d.exists())
            code, text = run("init", str(d), "--log", "log:test", "--root", "actor:owner", "--pace", "off", "--accept")
            self.assertEqual(code, 0, text)
            self.assertFalse((d / "labels.json").exists())
            _, entries, _ = stream.w.read_log((d / "log.stream").read_bytes())
            self.assertEqual(len(entries), 1)
            self.assertIn("required policy values", text)
            self.assertEqual(run("verify", str(d))[0], 0)

    def test_genesis_inspection_and_workspace(self):
        with tempfile.TemporaryDirectory() as t:
            d = Path(t) / "one"
            code, _ = run("init", str(d), "--log", "log:test", "--root", "actor:owner", "--pace", "off", "--accept")
            self.assertEqual(code, 0)
            code, text = run("genesis", str(d), "--json")
            self.assertEqual(code, 0)
            result = json.loads(text)
            self.assertTrue(result["verdict"]["accepted"])
            self.assertTrue(result["policy"]["matches"])
            self.assertEqual(result["log"]["identity"]["path"], "1.0.s")
            code, text = run("genesis", str(d), "seed", "--json")
            self.assertEqual(json.loads(text)["seed"]["genesis_hash"], json.loads(text)["seed"]["preamble_hash"])
            with unittest.mock.patch("sys.stdin", io.StringIO()):
                code, text = run("workspace", t)
            self.assertIn("1 local log(s)", text)
            self.assertIn("one", text)
            (d / "policy.json").unlink()
            code, text = run("genesis", str(d), "--json")
            self.assertIsNone(json.loads(text)["verdict"])
            self.assertEqual(json.loads(text)["replay"]["status"], "unavailable")
            self.assertFalse(json.loads(text)["policy"]["matches"])
            self.assertEqual(run("verify", str(d))[0], 1)

    def test_navigation_and_packs(self):
        with tempfile.TemporaryDirectory() as t:
            d = Path(t) / "log"
            run("init", str(d), "--log", "log:test", "--root", "actor:owner,actor:auditor", "--pace", "off", "--accept")
            code, text = run("entries", str(d), "--json")
            self.assertEqual(code, 0)
            self.assertEqual(json.loads(text)["entries"][0]["facts"], 2)
            code, text = run("entry", str(d), "1", "--fact", "1", "--json")
            self.assertEqual(json.loads(text)["facts"][0]["path"], "1.1")
            code, text = run("identity", str(d), "1.0.s", "--json")
            identity = json.loads(text)
            self.assertEqual(identity["path"], "1.0.s")
            self.assertTrue(any(o["birth"] for o in identity["occurrences"]))
            self.assertTrue(any(o["fact"] == 1 and not o["birth"] for o in identity["occurrences"]))
            code, text = run("identity", str(d), "r" + str(identity["register"]), "--json")
            self.assertEqual(json.loads(text)["path"], "1.0.s")
            code, text = run("packs", "si-units@1", "--json")
            self.assertEqual(json.loads(text)["packs"][0]["format"], "PACK/1")
            self.assertIn("CREATE", json.loads(text)["packs"][0]["lines"][1])

    def test_labels_from_existing_genesis(self):
        with tempfile.TemporaryDirectory() as t:
            d = Path(t) / "log"
            run("init", str(d), "--log", "log:ops", "--root", "actor:owner,actor:auditor", "--pace", "off", "--accept")
            original = (d / "log.stream").read_bytes()
            pack = Path(t) / "labels.json"
            self.assertEqual(run("labels-from-genesis", str(d), str(pack))[0], 0)
            code, info = run("labels", str(pack), "--json")
            self.assertEqual(json.loads(info)["labels"]["1.1.s"], "actor:auditor")
            self.assertIn("log:ops", run("view", str(d), "--labels", str(pack))[1])
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(run("labels-from-genesis", str(d), str(pack))[0], 1)
            self.assertEqual((d / "log.stream").read_bytes(), original)

    def test_label_preview_is_explicit_and_reversible(self):
        with tempfile.TemporaryDirectory() as t:
            d = Path(t) / "log"
            run("init", str(d), "--log", "log:ops", "--root", "actor:owner", "--pace", "off", "--accept", "--save-labels")
            original = (d / "log.stream").read_bytes()
            code, plain = run("view", str(d), "--json", "--verdicts")
            records = [json.loads(line) for line in plain.splitlines()]
            self.assertEqual(records[0]["mode"], "plain")
            self.assertNotIn("log:ops", [r.get("s") for r in records])
            code, preview = run("view", str(d), "--json", "--verdicts", "--labels", str(d / "labels.json"))
            records = [json.loads(line) for line in preview.splitlines()]
            self.assertEqual(records[0]["mode"], "local preview")
            self.assertEqual(records[0]["binding"], "not checked")
            self.assertIn("log:ops", [r.get("s") for r in records])
            code, info = run("labels", str(d / "labels.json"), "--json")
            self.assertEqual(json.loads(info)["sha256"], records[0]["sha256"])
            self.assertEqual((d / "log.stream").read_bytes(), original)
            self.assertEqual(run("view", str(d), "--json", "--verdicts")[1], plain)
            bad = Path(t) / "bad.json"
            bad.write_text('{"labels": {}}', encoding="utf-8")
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(run("view", str(d), "--labels", str(bad))[0], 1)

    def test_pack_status_accepted_bind(self):
        import seed
        with tempfile.TemporaryDirectory() as t:
            d = Path(t) / "log"
            d.mkdir()
            policy = {"policy": "stream/0.1c", "values": dict(stream.STARTER)}
            policy_raw = stream.canonical(policy)
            (d / "policy.json").write_bytes(policy_raw)
            pack = Path(t) / "labels.json"
            pack.write_bytes(stream.canonical({"pack": "stream/labels", "version": 1, "labels": {}, "steps": {}}))
            digest = hashlib.sha256(pack.read_bytes()).hexdigest()
            genesis = {"c": 0, "phase": "instant", "est": False, "roles": "s",
                       "carry": {"s": {"new": True, "kind": 1}},
                       "extras": {"rec": {"new": True, "kind": 0}, "genesis": {
                           "clock": "ntp", "log": "log:test", "policy": hashlib.sha256(policy_raw).hexdigest(),
                           "seed": seed.SEED, "roots": ["owner"], "time-unit": "1s", "tz": "UTC"}}}
            bind = {"c": 34, "phase": "instant", "est": False, "roles": "skm",
                    "carry": {"s": {"reg": 13}, "k": {"reg": 9}, "m": {"hash": digest}},
                    "extras": {"rec": {"reg": 14}}}
            data = stream.w.encode([{"control": "preamble", "kernel": seed.SEED},
                                    {"control": "segment", "prev": "00" * 32},
                                    {"entry": [genesis]}, {"entry": [bind]}, {"control": "seal"}])
            (d / "log.stream").write_bytes(data)
            code, text = run("pack-status", str(d), str(pack), "--json")
            status = json.loads(text)
            self.assertEqual(status["binding"], "accepted bind recorded")
            self.assertEqual(status["matching_entries"][0]["position"], 2)
            self.assertTrue(status["matching_entries"][0]["verdict"]["accepted"])

    def test_pack_status_and_missing_policy(self):
        with tempfile.TemporaryDirectory() as t:
            d = Path(t) / "log"
            run("init", str(d), "--log", "log:ops", "--root", "actor:owner", "--pace", "off", "--accept", "--save-labels")
            pack = d / "labels.json"
            code, text = run("pack-status", str(d), str(pack), "--json")
            status = json.loads(text)
            self.assertEqual(status["binding"], "no accepted bind found")
            self.assertEqual(status["format"], "stream/labels")
            (d / "policy.json").unlink()
            code, text = run("pack-status", str(d), str(pack), "--json")
            self.assertEqual(json.loads(text)["binding"], "unknown: GENESIS replay failed")

    def test_catalog_in_terminal(self):
        code, text = run("catalog", "--json")
        self.assertEqual(code, 0)
        catalog = json.loads(text)["catalog"]
        self.assertIn("PK03", [item["id"] for item in catalog])
        code, text = run("catalog", "PK03", "--json")
        self.assertEqual(len(json.loads(text)["content"]["pairs"]), 28)
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(run("catalog", "missing")[0], 1)

    def test_recover_interrupted_anchor_without_rewriting_prefix(self):
        import actions
        for fraction in (0, 2, 1):
            with self.subTest(fraction=fraction), tempfile.TemporaryDirectory() as t:
                d = Path(t) / "log"
                run("init", str(d), "--log", "log:test", "--root", "actor:owner", "--pace", "off", "--accept")
                data, _, policy = stream.load(d)
                proposal, suffix = actions.proposal(data, policy, 100)
                actions.write_pending(d, proposal, suffix, len(data))
                length = 0 if fraction == 0 else len(suffix) // 2 if fraction == 2 else len(suffix)
                with (d / "log.stream").open("ab") as file:
                    file.write(suffix[:length])
                code, text = run("anchor-recover", str(d), "--json")
                recovery = json.loads(text)
                self.assertEqual(recovery["written_bytes"], length)
                self.assertEqual(recovery["remaining_bytes"], len(suffix) - length)
                with contextlib.redirect_stderr(io.StringIO()):
                    self.assertEqual(run("view", str(d))[0], 1)
                    self.assertEqual(run("anchor-recover", str(d), "--confirm", "wrong")[0], 1)
                self.assertEqual((d / "log.stream").read_bytes(), data + suffix[:length])
                self.assertEqual(run("anchor-recover", str(d), "--confirm", recovery["review_id"])[0], 0)
                self.assertEqual((d / "log.stream").read_bytes(), data + suffix)
                self.assertFalse((d / actions.PENDING).exists())
                self.assertEqual(stream.state_details(d)["state"]["authority_clock"], "100")

    def test_recovery_refuses_unrelated_tail(self):
        import actions
        with tempfile.TemporaryDirectory() as t:
            d = Path(t) / "log"
            run("init", str(d), "--log", "log:test", "--root", "actor:owner", "--pace", "off", "--accept")
            data, _, policy = stream.load(d)
            proposal, suffix = actions.proposal(data, policy, 100)
            actions.write_pending(d, proposal, suffix, len(data))
            with (d / "log.stream").open("ab") as file:
                file.write(b"unrelated")
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(run("anchor-recover", str(d))[0], 1)
            self.assertEqual((d / "log.stream").read_bytes(), data + b"unrelated")
            self.assertTrue((d / actions.PENDING).exists())

    def test_anchor_review_append_and_stale_review(self):
        with tempfile.TemporaryDirectory() as t:
            d = Path(t) / "log"
            run("init", str(d), "--log", "log:test", "--root", "actor:owner", "--pace", "off", "--accept")
            initial = (d / "log.stream").read_bytes()
            code, out = run("anchor", str(d), "--time", "100", "--json")
            review = json.loads(out)
            self.assertTrue(review["verdict"]["accepted"])
            self.assertEqual((d / "log.stream").read_bytes(), initial)
            code, out = run("anchor", str(d), "--time", "100", "--confirm", review["review_id"], "--json")
            self.assertEqual(code, 0)
            after = (d / "log.stream").read_bytes()
            self.assertTrue(after.startswith(initial))
            self.assertEqual(stream.state_details(d)["state"]["authority_clock"], "100")
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(run("anchor", str(d), "--time", "100", "--confirm", review["review_id"])[0], 1)
            self.assertEqual((d / "log.stream").read_bytes(), after)
            code, out = run("anchor", str(d), "--time", "50", "--json")
            self.assertEqual(code, 1)
            self.assertEqual(json.loads(out)["verdict"]["code"], 203)
            self.assertEqual((d / "log.stream").read_bytes(), after)

    def test_init_view_verify(self):
        with tempfile.TemporaryDirectory() as t:
            logs = []
            for theme in ("nasa", "murray", "leibniz", "sumer"):
                d = f"{t}/{theme}"
                code, text = run("init", d, "--log", "log:ops", "--root", "actor:owner", "--theme", theme,
                                 "--pace", "off", "--time", "1796630400", "--accept", "--save-labels")
                self.assertEqual(code, 0, text)
                self.assertIn("0698d3dbb07386f4149b9fc7cf2198180d0a8caf4a756b9301e2f8924650e268", text)
                logs.append((Path(d) / "log.stream").read_bytes())
            self.assertEqual(len(set(logs)), 1)
            code, text = run("verify", f"{t}/nasa")
            self.assertEqual(code, 0)
            self.assertIn("all accepted", text)
            code, text = run("view", f"{t}/nasa", "--verdicts", "--labels", f"{t}/nasa/labels.json")
            self.assertIn("log:ops", text)
            code, text = run("init", f"{t}/two", "--log", "log:ops", "--root", "actor:owner,actor:auditor",
                             "--pace", "off", "--time", "1796630400", "--accept", "--save-labels")
            self.assertEqual(code, 0, text)
            self.assertIn("actor:auditor", text)
            with self.assertRaises(SystemExit):
                run("init", f"{t}/nasa", "--log", "log:ops", "--root", "actor:owner", "--pace", "off")


if __name__ == "__main__":
    unittest.main(verbosity=1)
