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
