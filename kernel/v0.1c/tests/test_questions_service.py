"""Questions service on Writer + Writer/Questions Reader views.

Run: python3 -m unittest discover -s kernel/v0.1c/tests -p 'test_questions_service.py'
"""
import pathlib
import sys
import tempfile
import unittest

APP = pathlib.Path(__file__).resolve().parent.parent / "app"
sys.path.insert(0, str(APP))

import gen2_adapter  # noqa: E402
import questions_service as qs  # noqa: E402
import writer_boundary as wb  # noqa: E402


class QuestionsService(unittest.TestCase):
    def setUp(self):
        self.writer = wb.Writer(
            pathlib.Path(tempfile.mkdtemp()), gen2_adapter.judge,
            canonicalize=gen2_adapter.canonical_act)
        for env in gen2_adapter.grant_demo_envelopes("babb-work"):
            receipt = self.writer.submit(env)
            assert receipt["status"] == "accepted", receipt

    def test_capture_list_read_with_facets(self):
        result = qs.capture(
            self.writer, text="What settles clause identity?",
            topic="stream", sensitivity="private",
            request_key="q-1")
        self.assertEqual(result["status"], "accepted", result)
        self.assertEqual(
            [f["receipt"]["status"] for f in result["facets"]],
            ["accepted"] * 3)
        listed = qs.list_questions(self.writer)
        self.assertEqual(listed["count"], 1)
        q = listed["questions"][0]
        # Private text is always CAS (hardening Card 3): list does
        # not inline it, read returns the exact bytes.
        self.assertIsNone(q["text"])
        self.assertEqual(q["material_state"], "present-verified")
        self.assertEqual(q["facets"], {"topic": "stream",
                                       "service": "questions",
                                       "sensitivity": "private"})
        self.assertEqual(q["authentication"]["status"], "label-only")
        read = qs.read_question(self.writer, "babb-work", q["digest"])
        self.assertEqual(read["digest"], q["digest"])
        self.assertEqual(read["text"], "What settles clause identity?")
        status = qs.writer_status(self.writer)
        self.assertTrue(status["verify"]["ok"])
        self.assertEqual(status["questions"], 1)
        self.assertIn("facet-assertion", status["declared_kinds"])

    def test_capture_retry_idempotent_and_validation(self):
        first = qs.capture(self.writer, text="Retry me?",
                           request_key="q-retry")
        again = qs.capture(self.writer, text="Retry me?",
                           request_key="q-retry")
        self.assertEqual(first["capture"]["position"],
                         again["capture"]["position"])
        self.assertEqual(qs.list_questions(self.writer)["count"], 1)
        with self.assertRaises(qs.QuestionsError):
            qs.capture(self.writer, text="Bad topic?", topic="nope")
        with self.assertRaises(qs.QuestionsError):
            qs.capture(self.writer, text="  ")

    def test_long_question_cas_exact_original(self):
        text = "Why? " * 600  # 3000 bytes, over inline rule
        result = qs.capture(self.writer, text=text, request_key="q-long")
        self.assertEqual(result["status"], "accepted", result)
        q = result["question"]
        self.assertEqual(q["text"], text)
        self.assertEqual(q["material_state"], "present-verified")
        self.assertEqual(q["material"]["bytes"], len(text.encode()))
        listed = qs.list_questions(self.writer)["questions"][0]
        self.assertIsNone(listed["text"])  # list does not inline CAS text
        digest = q["material"]["digest"]
        path = self.writer.cas.root / digest[7:]
        original = path.read_bytes()
        path.write_bytes(b"corrupt")
        read = qs.read_question(self.writer, "babb-work", q["digest"])
        self.assertEqual(read["material_state"], "corrupt")
        self.assertIsNone(read["text"])
        path.unlink()
        read = qs.read_question(self.writer, "babb-work", q["digest"])
        self.assertEqual(read["material_state"], "missing")
        self.writer.cas.put(original)
        read = qs.read_question(self.writer, "babb-work", q["digest"])
        self.assertEqual(read["text"], text)
        orphan = self.writer.cas.put(b"refusal leftover")
        self.assertEqual(qs.writer_status(self.writer)["cas_orphans"],
                         [orphan])

    def test_stranger_facet_assert_cannot_lower_private_to_public(self):
        # Board owner is "root" (grant_demo_envelopes); "ada" is an
        # admitted member, neither owner nor capturer.
        result = qs.capture(
            self.writer, principal="root", text="private matter",
            topic="stream", sensitivity="private",
            request_key="q-stranger-target")
        self.assertEqual(result["status"], "accepted", result)
        digest = result["capture"]["act_digest"]
        fact = gen2_adapter.facet_assertion_act(
            "babb-work", "ada", digest, "sensitivity", "public")
        fact.pop("actor", None)
        fact.pop("board", None)
        fenv = qs._envelope(
            "babb-work", "ada", None, "operator", "stranger-downgrade",
            qs.FACET_BRIDGE_ID,
            {"topic": "stream", "service": "questions", "sensitivity": "public"},
            fact)
        receipt = self.writer.submit(fenv)
        self.assertEqual(receipt["status"], "accepted", receipt)
        listed = qs.list_questions(self.writer)
        q = next(x for x in listed["questions"] if x["digest"] == digest)
        # The write itself is allowed (kernel only checks facet
        # vocabulary and a real target), but an unverified, non-
        # owner, non-capturer assertion is recorded and never
        # trusted: the fold stays at the captured value.
        self.assertEqual(q["sensitivity"], "private")
        self.assertEqual(q["captured_sensitivity"], "private")
        # capture() itself submits a self facet-assertion right after
        # capturing, so this is root's own "private" plus ada's claim.
        history = q["facet_history"]["sensitivity"]
        self.assertEqual(len(history), 2)
        self.assertEqual(history[-1]["value"], "public")
        self.assertEqual(history[-1]["assertor"], "ada")
        self.assertEqual(history[-1]["authentication"], "label-only")
        # No signed claim at all here, so no verified operator either.
        self.assertIsNone(history[-1]["operator"])
        # The positive case (a verified board-owner/capturer assertion
        # does lower it) is covered where that algorithm is defined
        # and tested: viewer_auth.record_sensitivity, which this fold
        # now calls directly instead of re-deciding authority itself.

    def test_reader_views_wired(self):
        html = (APP / "index.html").read_text()
        for marker in ('id="writer-menu"', 'data-writer-tab="writer">Free Form',
                       'data-writer-tab="questions">Questions',
                       'data-command="writer"',
                       'data-command="questions"',
                       "renderWriter", "renderQuestions",
                       "/api/questions/capture", "/api/questions/list",
                       "/api/questions/read", "/api/writer/status"):
            self.assertIn(marker, html)
        server = (APP / "server.py").read_text()
        for route in ("/api/questions/capture", "/api/questions/list",
                      "/api/questions/read", "/api/writer/status"):
            self.assertIn(route, server)


if __name__ == "__main__":
    unittest.main()
