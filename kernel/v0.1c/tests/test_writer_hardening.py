"""Writer hardening cards 1-4 (2026-12-19) on the Writer boundary.

1 refusal journal durable forever, operator-only
2 request-key hybrid: client proposes, Writer namespaces
3 private text always CAS; internal/public inline <=1024 bytes
4 atomicity declared in the bridge record, never by the submitter,
  and the declaration is not a log act

Run: python3 -m unittest discover -s kernel/v0.1c/tests \
        -p 'test_writer_hardening.py'
"""
import json
import pathlib
import stat
import sys
import tempfile
import unittest

APP = pathlib.Path(__file__).resolve().parent.parent / "app"
sys.path.insert(0, str(APP))

import gen2_adapter  # noqa: E402
import logger_service as ls  # noqa: E402
import questions_service as qs  # noqa: E402
import writer_boundary as wb  # noqa: E402
import writer_service  # noqa: E402


def judge(act, log_acts):
    kernel = (act.get("data") or {}).get("kernel") or {}
    if kernel.get("bad"):
        return wb.Verdict(False, 603, "clause 7 — bad act for test")
    return wb.Verdict(True)


def env(key, principal="alice", bad=False, bridge="bridge/test/1",
        board="babb-work"):
    return {"request_key": key, "board": board, "principal": principal,
            "recorder": principal, "operator_stance": "operator",
            "scope_pin": {"board": board},
            "bridge": {"id": bridge},
            "act": {"kind": "act", "c": 74, "phase": "instant",
                    "stratum": "reported", "s": principal, "o": board,
                    "data": {"kernel": {"bad": bad}, "bridge": {},
                             "provenance": {}}}}


class Hardening(unittest.TestCase):
    def setUp(self):
        self.root = pathlib.Path(tempfile.mkdtemp())
        self.writer = wb.Writer(self.root, judge)

    # Card 1 ---------------------------------------------------------
    def test_refusal_journal_durable_operator_only(self):
        receipt = self.writer.submit(env("r-1", bad=True))
        self.assertEqual(receipt["status"], "refused")
        self.assertEqual(receipt["request_key"], "alice:r-1")
        self.assertEqual(receipt["code"], 603)
        self.assertIn("clause 7", receipt["reason"])
        board = self.writer.board("babb-work")
        self.assertEqual(board.acts(), [])  # never board-visible
        mode = stat.S_IMODE(board.refusal_path.stat().st_mode)
        self.assertEqual(mode, 0o600)
        # Durable across restart; no expiry/reduction.
        again = wb.Writer(self.root, judge)
        recovered = again.receipt("babb-work", "alice:r-1")
        self.assertEqual(recovered["status"], "refused")
        self.assertEqual(recovered["proposed_request_key"], "r-1")
        self.assertEqual(recovered["caller"], "alice")
        self.assertEqual(recovered["code"], 603)
        self.assertEqual(recovered["clause"], "clause 7")
        # Status surfaces expose a count only, never journal contents.
        status = writer_service.dispatch(
            again, "/api/writer/status", {"board": "babb-work"})
        self.assertEqual(status["refusals"], 1)
        self.assertNotIn("clause 7", json.dumps(status))

    # Card 2 ---------------------------------------------------------
    def test_namespaced_keys_collision_and_impersonation(self):
        a = self.writer.submit(env("k-1", principal="alice"))
        b = self.writer.submit(env("k-1", principal="bob"))
        self.assertEqual(a["request_key"], "alice:k-1")
        self.assertEqual(b["request_key"], "bob:k-1")
        self.assertEqual(a["status"], b["status"], "accepted")
        # Proposing another caller's canonical form namespaces under
        # the proposer; it cannot impersonate alice:k-1.
        m = self.writer.submit(env("alice:k-1", principal="mallory"))
        self.assertEqual(m["request_key"], "mallory:alice:k-1")
        self.assertEqual(
            self.writer.receipt("babb-work", "alice:k-1")["caller"],
            "alice")
        # Bare proposed key used by two callers is ambiguous.
        with self.assertRaises(wb.EnvelopeError):
            self.writer.receipt("babb-work", "k-1")

    def test_idempotent_retry_and_fingerprint_conflict(self):
        first = self.writer.submit(env("k-2"))
        retry = self.writer.submit(env("k-2"))
        self.assertEqual(first["position"], retry["position"])
        self.assertEqual(len(self.writer.board("babb-work").acts()), 1)
        with self.assertRaises(wb.EnvelopeError):
            self.writer.submit(env("k-2", bad=True))
        # Unique proposed key still resolves for receipt recovery.
        self.assertEqual(
            self.writer.receipt("babb-work", "k-2")["request_key"],
            "alice:k-2")

    def test_request_key_format_census(self):
        for bad_key in ("", "has space", "-leading", "x" * 129,
                        "semi;colon"):
            with self.assertRaises(wb.EnvelopeError, msg=bad_key):
                self.writer.submit(env(bad_key))

    # Card 4 ---------------------------------------------------------
    def test_atomic_only_via_bridge_record(self):
        writer = wb.Writer(
            pathlib.Path(tempfile.mkdtemp()), judge,
            bridge_records={"bridge/atomic/1": {"indivisible": True}})
        receipts = writer.submit_batch([
            env("a-1", bridge="bridge/atomic/1"),
            env("a-2", bad=True, bridge="bridge/atomic/1")])
        self.assertEqual([r["status"] for r in receipts],
                         ["refused", "refused"])
        board = writer.board("babb-work")
        self.assertEqual(board.acts(), [])  # none append, no decl. act
        journal = board.refusals()
        self.assertEqual(len(journal), 2)
        self.assertTrue(all(r["atomic_bridge"] == "bridge/atomic/1"
                            for r in journal))
        ok = writer.submit_batch([
            env("a-3", bridge="bridge/atomic/1"),
            env("a-4", bridge="bridge/atomic/1")])
        self.assertEqual([r["status"] for r in ok],
                         ["accepted", "accepted"])
        self.assertEqual(len(board.acts()), 2)  # acts only, no decl.

    def test_partial_default_and_submitter_flag_refused(self):
        receipts = self.writer.submit_batch(
            [env("p-1"), env("p-2", bad=True)])
        self.assertEqual([r["status"] for r in receipts],
                         ["accepted", "refused"])  # honest partial
        with self.assertRaises(wb.EnvelopeError):
            self.writer.submit_batch([env("p-3")], atomic=True)
        flagged = env("p-4")
        flagged["bridge"] = {"id": "bridge/test/1", "atomic": True}
        with self.assertRaises(wb.EnvelopeError):
            self.writer.submit(flagged)
        with self.assertRaises(wb.EnvelopeError):
            writer_service.dispatch(
                self.writer, "/api/writer/submit-batch",
                {"envelopes": [env("p-5")], "atomic": True})


class InlineThreshold(unittest.TestCase):
    """Card 3 through the real Questions/Logger capture paths."""

    def setUp(self):
        self.root = pathlib.Path(tempfile.mkdtemp())
        self.writer = wb.Writer(
            self.root, gen2_adapter.judge,
            canonicalize=gen2_adapter.canonical_act)
        for e in gen2_adapter.grant_demo_envelopes("babb-work"):
            assert self.writer.submit(e)["status"] == "accepted"

    def log_text(self):
        return (self.root / "babb-work" / "log.jsonl").read_text()

    def test_private_short_text_always_cas(self):
        result = qs.capture(self.writer, text="short private question?",
                            sensitivity="private", request_key="hq-1")
        self.assertEqual(result["status"], "accepted", result)
        self.assertEqual(result["question"]["material_state"],
                         "present-verified")
        self.assertEqual(result["question"]["text"],
                         "short private question?")
        self.assertNotIn("short private question?", self.log_text())
        note = ls.capture(self.writer, text="short private note.",
                          sensitivity="private", request_key="hl-1")
        self.assertEqual(note["note"]["material_state"],
                         "present-verified")
        self.assertNotIn("short private note.", self.log_text())

    def test_internal_boundary_counted_in_bytes(self):
        exact = "é" * 512  # 1024 UTF-8 bytes: inline
        result = qs.capture(self.writer, text=exact,
                            sensitivity="internal", request_key="hq-2")
        self.assertEqual(result["question"]["material_state"], "inline")
        over = "é" * 513  # 1026 bytes: CAS, though 513 characters
        result = qs.capture(self.writer, text=over,
                            sensitivity="internal", request_key="hq-3")
        self.assertEqual(result["question"]["material_state"],
                         "present-verified")
        self.assertEqual(result["question"]["text"], over)


if __name__ == "__main__":
    unittest.main()
