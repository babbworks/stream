"""Logger service on Writer + third Writer header tab."""
import pathlib
import sys
import tempfile
import unittest

APP = pathlib.Path(__file__).resolve().parent.parent / "app"
sys.path.insert(0, str(APP))

import gen2_adapter  # noqa: E402
import logger_service as ls  # noqa: E402
import questions_service as qs  # noqa: E402
import writer_boundary as wb  # noqa: E402


class LoggerService(unittest.TestCase):
    def setUp(self):
        self.writer = wb.Writer(
            pathlib.Path(tempfile.mkdtemp()), gen2_adapter.judge,
            canonicalize=gen2_adapter.canonical_act)
        for env in gen2_adapter.grant_demo_envelopes("babb-work"):
            assert self.writer.submit(env)["status"] == "accepted"

    def test_capture_list_read_search_and_cas(self):
        result = ls.capture(self.writer, text="Kernel immutability noted.",
                            topic="stream", sensitivity="internal",
                            request_key="log-1")
        self.assertEqual(result["status"], "accepted", result)
        self.assertEqual(result["note"]["facets"]["service"], "logger")
        long_text = "Long log note. " * 200
        long_result = ls.capture(self.writer, text=long_text,
                                 topic="writer", request_key="log-2")
        self.assertEqual(long_result["note"]["text"], long_text)
        self.assertEqual(long_result["note"]["material_state"],
                         "present-verified")
        listed = ls.list_notes(self.writer, search="immutability")
        self.assertEqual(listed["count"], 1)
        self.assertEqual(ls.list_notes(self.writer)["count"], 2)
        self.assertEqual(qs.writer_status(self.writer)["notes"], 2)
        again = ls.capture(self.writer, text="Kernel immutability noted.",
                           topic="stream", sensitivity="internal",
                           request_key="log-1")
        self.assertEqual(again["capture"]["position"],
                         result["capture"]["position"])
        with self.assertRaises(ls.LoggerError):
            ls.capture(self.writer, text="Bad", topic="nope")

    def test_stranger_facet_assert_cannot_lower_private_to_public(self):
        # Board owner is "root" (grant_demo_envelopes); "ada" is an
        # admitted member, neither owner nor capturer.
        result = ls.capture(
            self.writer, principal="root", text="private matter",
            topic="stream", sensitivity="private",
            request_key="log-stranger-target")
        self.assertEqual(result["status"], "accepted", result)
        digest = result["capture"]["act_digest"]
        fact = gen2_adapter.facet_assertion_act(
            "babb-work", "ada", digest, "sensitivity", "public")
        fact.pop("actor", None)
        fact.pop("board", None)
        fenv = qs._envelope(
            "babb-work", "ada", None, "operator", "stranger-downgrade",
            ls.FACET_BRIDGE_ID,
            {"topic": "stream", "service": "logger", "sensitivity": "public"},
            fact)
        fenv["scope_pin"] = {"board": "babb-work", "service": "logger"}
        receipt = self.writer.submit(fenv)
        self.assertEqual(receipt["status"], "accepted", receipt)
        listed = ls.list_notes(self.writer)
        note = next(x for x in listed["notes"] if x["digest"] == digest)
        self.assertEqual(note["sensitivity"], "private")
        self.assertEqual(note["captured_sensitivity"], "private")
        history = note["facet_history"]["sensitivity"]
        self.assertEqual(len(history), 2)  # root's own + ada's claim
        self.assertEqual(history[-1]["value"], "public")
        self.assertEqual(history[-1]["assertor"], "ada")
        self.assertEqual(history[-1]["authentication"], "label-only")
        self.assertIsNone(history[-1]["operator"])

    def test_third_writer_tab_wired(self):
        html = (APP / "index.html").read_text()
        for marker in ('data-writer-tab="writer">Free Form',
                       'data-writer-tab="questions">Questions',
                       'data-writer-tab="logger">Logger',
                       "renderLogger", "/api/logger/capture",
                       "/api/logger/list", "/api/logger/read"):
            self.assertIn(marker, html)
        self.assertLess(html.index('data-writer-tab="writer"'),
                        html.index('data-writer-tab="questions"'))
        self.assertLess(html.index('data-writer-tab="questions"'),
                        html.index('data-writer-tab="logger"'))


if __name__ == "__main__":
    unittest.main()
