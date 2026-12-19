"""Provision babb-work: owner Morgen, named agents, grant basis."""
import pathlib
import sys
import tempfile
import unittest

APP = pathlib.Path(__file__).resolve().parent.parent / "app"
sys.path.insert(0, str(APP))

import gen2_adapter  # noqa: E402
import logger_service as ls  # noqa: E402
import provision_service as ps  # noqa: E402
import questions_service as qs  # noqa: E402
import writer_boundary as wb  # noqa: E402


class ProvisionService(unittest.TestCase):
    def setUp(self):
        self.writer = wb.Writer(
            pathlib.Path(tempfile.mkdtemp()), gen2_adapter.judge,
            canonicalize=gen2_adapter.canonical_act)

    def test_provision_idempotent_and_agents_capture(self):
        result = ps.provision(self.writer)
        self.assertEqual(result["status"], "accepted", result)
        self.assertEqual(result["nature"]["owner"], "morgen")
        for agent in ("claude", "codex", "muse"):
            self.assertIn(agent, result["nature"]["members"])
        again = ps.provision(self.writer)
        self.assertEqual([r["position"] for r in again["receipts"]],
                         [r["position"] for r in result["receipts"][:7]])
        q = qs.capture(self.writer, principal="morgen",
                       text="Is the board real now?", request_key="pq-1")
        self.assertEqual(q["status"], "accepted", q)
        note = ls.capture(self.writer, principal="muse",
                          text="Provisioned babb-work.", request_key="pl-1")
        self.assertEqual(note["status"], "accepted", note)
        status = qs.writer_status(self.writer)
        self.assertEqual(status["questions"], 1)
        self.assertEqual(status["notes"], 1)

    def test_refuses_reprovision_other_owner(self):
        for env in gen2_adapter.grant_demo_envelopes("babb-work"):
            self.writer.submit(env)
        with self.assertRaises(ps.ProvisionError):
            ps.provision(self.writer)

    def test_templates_plain_work_factory(self):
        plain = ps.provision(self.writer, board="plain-board",
                             template="plain")
        self.assertEqual(plain["status"], "accepted", plain)
        self.assertEqual(plain["declared_kinds"], [])
        self.assertNotIn("capture",
                         qs._declared_kinds(self.writer, "plain-board"))
        factory = ps.provision(self.writer, board="factory-board",
                               template="factory")
        self.assertEqual(factory["status"], "accepted", factory)
        for kind in ("capture", "dispatch", "route", "publication"):
            self.assertIn(kind, factory["declared_kinds"])
        with self.assertRaises(ps.ProvisionError):
            ps.provision(self.writer, board="x-board",
                         template="everything")


if __name__ == "__main__":
    unittest.main()
