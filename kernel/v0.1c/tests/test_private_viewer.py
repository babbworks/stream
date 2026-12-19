"""Viewer authentication is required before private material can be revealed."""
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "app"))
import act_views


class PrivateViewerTest(unittest.TestCase):
    def test_verified_author_is_not_an_authenticated_viewer(self):
        item = {"principal": "owner", "sensitivity": "private",
                "authentication": {"status": "verified"}, "text": "secret",
                "topic": "private-topic", "service": "questions"}
        result = act_views.gate_read(item, "owner")
        self.assertFalse(result["reveal"]["allowed"])
        self.assertIsNone(result["text"])
        self.assertNotIn("topic", result)
        self.assertNotIn("service", result)

    def test_missing_or_unknown_sensitivity_fails_closed(self):
        for sensitivity in (None, "unknown"):
            with self.subTest(sensitivity=sensitivity):
                item = {"sensitivity": sensitivity, "text": "secret"}
                self.assertEqual(act_views.effective_sensitivity(item, "owner"), "private")
                self.assertIsNone(act_views.gate_read(item, "owner")["text"])

    def test_public_text_remains_available(self):
        item = {"sensitivity": "public", "text": "visible"}
        self.assertEqual(act_views.gate_read(item, "owner")["text"], "visible")


if __name__ == "__main__":
    unittest.main()
