"""Bonjour identity binding into the Writer envelope.

Run: python3 -m unittest discover -s kernel/v0.1c/tests -p 'test_bonjour_identity.py'
"""
import copy
import pathlib
import sys
import tempfile
import unittest

APP = pathlib.Path(__file__).resolve().parent.parent / "app"
sys.path.insert(0, str(APP))

import bonjour_identity as bi  # noqa: E402
import frame_bridge  # noqa: E402
import writer_boundary as wb  # noqa: E402

SEED = bytes.fromhex(
    "9d61b19deffebc3a642a89f1b37b51f9f58e1a5e1a2c3d4e5f60718293a4b5c6")
NOW = 1_800_000_000


def envelope():
    return {
        "request_key": "bonjour-1", "board": "babb-work",
        "principal": "root", "recorder": "muse",
        "operator_stance": "operator",
        "scope_pin": {"board": "babb-work", "service": "questions"},
        "bridge": {"id": "bridge/questions-capture/1"},
        "facets": {"topic": "stream", "service": "questions",
                   "sensitivity": "private"},
        "act": {"c": 66, "phase": "instant", "stratum": "reported",
                "s": "babb-work", "o": "babb-work", "src": "note",
                "data": {"kernel": {}, "bridge": {}, "provenance": {}}},
    }


def signed(env=None, seed=SEED, issued=NOW - 60, expires=NOW + 600):
    env = copy.deepcopy(env or envelope())
    env["identity"] = bi.make_claim(
        env, operator="morgen", agent="muse",
        operator_stance=env["operator_stance"],
        scope_pin=env["scope_pin"], session_id="session-1",
        issued_at=issued, expires_at=expires, os_uid=1000,
        secret_seed=seed)
    return env


def judge(act, log):
    return wb.Verdict(True)


class BonjourIdentity(unittest.TestCase):
    def writer(self, trusted=True):
        tmp = tempfile.mkdtemp()
        keys = {"morgen": bi.public_key_hex(SEED)} if trusted else {}
        return wb.Writer(pathlib.Path(tmp), judge,
                         trusted_identity_keys=keys, now=lambda: NOW)

    def test_rfc8032_vector(self):
        # RFC 8032 TEST 1: empty message.
        public = bytes.fromhex(
            "d75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f707511a")
        signature = bytes.fromhex(
            "e5564300c360ac729086e2cc806e828a84877f1eb8e5d974d873e06522490155"
            "5fb8821590a33bacc61e39701cf9b46bd25bf5f0595bbe24655141438e7a100b")
        self.assertTrue(bi.verify(public, b"", signature))
        self.assertFalse(bi.verify(public, b"x", signature))

    def test_verified_claim_accepted_and_receipt_says_so(self):
        writer = self.writer()
        receipt = writer.submit(signed())
        self.assertEqual(receipt["status"], "accepted")
        auth = receipt["authentication"]
        self.assertEqual(auth["status"], "verified")
        self.assertEqual(auth["operator"], "morgen")
        self.assertEqual(auth["agent"], "muse")
        # Receipt recovery from the log keeps the verification record.
        again = writer.receipt("babb-work", "bonjour-1")
        self.assertEqual(again["authentication"]["status"], "verified")

    def test_label_only_stated_plainly(self):
        writer = self.writer()
        receipt = writer.submit(envelope())
        self.assertEqual(receipt["authentication"]["status"], "label-only")

    def test_tampered_envelope_refuses_at_census(self):
        writer = self.writer()
        for mutate in (
                lambda e: e.update(request_key="bonjour-2"),
                lambda e: e.update(principal="ada"),
                lambda e: e["scope_pin"].update(service="logger"),
                lambda e: e["act"].update(c=74),
                lambda e: e["identity"].update(agent="codex")):
            env = signed()
            mutate(env)
            with self.assertRaises(wb.EnvelopeError):
                writer.preview(env)

    def test_untrusted_key_and_expiry_refuse(self):
        env = signed(seed=bytes(range(32)))
        with self.assertRaises(wb.EnvelopeError):
            self.writer().preview(env)
        with self.assertRaises(wb.EnvelopeError):
            self.writer(trusted=False).preview(signed())
        expired = signed(issued=NOW - 7200, expires=NOW - 3600)
        with self.assertRaises(wb.EnvelopeError):
            self.writer().preview(expired)

    def test_exact_retry_after_expiry_recovers_receipt(self):
        writer = self.writer()
        env = signed()
        first = writer.submit(env)
        writer._now = lambda: NOW + 7200  # session long expired
        again = writer.confirm(env, "stale-review-id")
        self.assertEqual(again["position"], first["position"])
        self.assertEqual(again["authentication"]["status"], "verified")

    def test_identity_travels_in_assemble_frame(self):
        env = signed()
        record = {"position": 1, "prev": frame_bridge.ZERO_TAGGED,
                  "canonical": '{"c":66}', "envelope": env}
        import hashlib
        record["act_digest"] = "sha256:" + hashlib.sha256(
            record["canonical"].encode()).hexdigest()
        journal = frame_bridge.reader_log_to_assemble_journal([record])
        records = frame_bridge.assemble_journal_to_reader_records(journal)
        self.assertEqual(records[0]["envelope"]["identity"], env["identity"])


if __name__ == "__main__":
    unittest.main()
