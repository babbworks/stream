"""App -> Assemble subprocess -> real Writer, on disposable data only.

Set ASSEMBLE_PROVIDER_DIR to a checked-out Assemble provider directory.
"""
import os
import pathlib
import sys
import time
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[3]
PROVIDER = os.environ.get("ASSEMBLE_PROVIDER_DIR", "")
if PROVIDER:
    sys.path.insert(0, str(pathlib.Path(PROVIDER) / "tests"))
    import support


@unittest.skipUnless(PROVIDER and (pathlib.Path(PROVIDER) / "provider.py").is_file(),
                     "ASSEMBLE_PROVIDER_DIR not configured")
class AssembleApp(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.writer = support.RealWriter(ROOT, extra_env={
            "STREAM_ASSEMBLE_PROVIDER": str(pathlib.Path(PROVIDER) / "provider.py")}).start()

    @classmethod
    def tearDownClass(cls):
        cls.writer.cleanup()

    def call(self, path, body):
        return self.writer.call("/api/assemble/call", {"path": path, "body": body})

    def test_private_board_plan_sign_assign_and_list(self):
        board = "app-provider-test"
        self.assertEqual(self.writer.call("/api/writer/provision", {"board": board, "owner": "morgen"})["status"], "accepted")
        capture = self.writer.call("/api/questions/capture", {
            "board": board, "principal": "morgen", "text": "private test question",
            "topic": "stream", "sensitivity": "private", "request_key": "question-1"})
        digest = capture["capture"]["act_digest"]
        unsigned = self.call("/api/dispatch/list", {"board": board})
        self.assertNotEqual(unsigned.get("status"), "accepted")
        self.assertNotIn("private test question", str(unsigned))
        viewer = self.writer.viewer_envelope(board)
        body = {"board": board, "principal": "morgen", "capture_digest": digest,
                "agent": "claude", "request_key": "assign-1", "topic": "stream",
                "sensitivity": "private", "viewer_envelope": viewer}
        planned = self.call("/api/dispatch/assign", {**body, "plan": True})
        self.assertEqual(planned.get("status"), "planned", planned)
        self.assertTrue(planned["kernel_preview"]["accepted"], planned)
        env = planned["envelope"]
        now = int(time.time())
        identity = self.writer._bi.make_claim(env, operator="morgen", agent=None,
            operator_stance="operator", scope_pin=env["scope_pin"], session_id="app-test",
            issued_at=now - 5, expires_at=now + 600, os_uid=None, secret_seed=support.OWNER_SEED)
        assigned = self.call("/api/dispatch/assign", {**body, "identity": identity})
        self.assertIn(assigned.get("status"), ("accepted", "partial"), assigned)
        self.assertEqual(assigned["act"]["authentication"]["status"], "verified")
        listed = self.call("/api/dispatch/list", {"board": board, "viewer_envelope": viewer})
        self.assertEqual(listed.get("status"), "read", listed)
        self.assertIn(digest, str(listed))

    def test_paused_genero_and_unknown_paths_refuse(self):
        for path in ("/api/genero/route", "/api/writer/submit"):
            result = self.call(path, {})
            self.assertEqual(result["status"], "refused")
            self.assertEqual(result["layer"], "app")
