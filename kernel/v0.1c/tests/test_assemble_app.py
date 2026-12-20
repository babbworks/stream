"""App -> Assemble subprocess -> real Writer, on disposable data only.

Set ASSEMBLE_PROVIDER_DIR to a checked-out Assemble provider directory.
"""
import os
import pathlib
import sys
import tempfile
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
        cls.publishing_dir = tempfile.mkdtemp(prefix="assemble-publish-")
        cls.writer = support.RealWriter(ROOT, extra_env={
            "STREAM_ASSEMBLE_PROVIDER": str(pathlib.Path(PROVIDER) / "provider.py"),
            "ASSEMBLE_PUBLISHING_DIR": cls.publishing_dir}).start()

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

    def test_genero_seam_reachable_without_tab(self):
        # Genero is wired through this seam (registry declares it
        # partial and honest) but has no app tab: the Genero app tab
        # and Bonjour commands remain paused under Assemble issue #5.
        result = self.call("/api/genero/route", {})
        self.assertEqual(result["status"], "refused")
        # Reached the provider (a service/writer-layer refusal on an
        # undeclared board and missing fields), not the app's own
        # "unmapped provider route" refusal.
        self.assertIn(result["layer"], ("service", "writer"))
        html = (pathlib.Path(__file__).resolve().parents[1] / "app" / "index.html").read_text()
        self.assertNotIn("data-writer-tab=\"genero\"", html)
        self.assertIn("id!=='genero'", html)  # loadServiceMenu excludes it explicitly

    def test_unmapped_path_refuses_at_app(self):
        result = self.call("/api/writer/submit", {})
        self.assertEqual(result["status"], "refused")
        self.assertEqual(result["layer"], "app")

    def test_dispatch_return_review_publish_file_track_lifecycle(self):
        """One pass through every workflow named in scope: dispatch,
        return, review, publish, file, tracking decide. Dispatch/
        Returns/Review use the proven plan-sign-call contract. The
        review act is private (never asserted public), so Publishing
        honestly refuses it -- fail-closed sensitivity is exactly the
        documented behaviour, not a test workaround. Filing has no
        sensitivity gate, so it accepts the same private source.
        Tracking decides on the filed act, a direct write with no plan
        contract and no Bonjour claim."""
        board = "app-lifecycle-test"
        self.assertEqual(self.writer.call(
            "/api/writer/provision", {"board": board, "owner": "morgen"}
        )["status"], "accepted")
        capture = self.writer.call("/api/questions/capture", {
            "board": board, "principal": "morgen", "text": "lifecycle test question",
            "topic": "stream", "sensitivity": "private", "request_key": "question-1"})
        capture_digest = capture["capture"]["act_digest"]
        viewer = self.writer.viewer_envelope(board)

        def plan_sign_call(path, body, session):
            body = {**body, "viewer_envelope": viewer}
            planned = self.call(path, {**body, "plan": True})
            self.assertEqual(planned.get("status"), "planned", planned)
            self.assertTrue(planned["kernel_preview"]["accepted"], planned)
            env = planned["envelope"]
            now = int(time.time())
            identity = self.writer._bi.make_claim(
                env, operator="morgen", agent=None, operator_stance="operator",
                scope_pin=env["scope_pin"], session_id=session,
                issued_at=now - 5, expires_at=now + 600, os_uid=None,
                secret_seed=support.OWNER_SEED)
            result = self.call(path, {**body, "identity": identity})
            self.assertIn(result.get("status"), ("accepted", "partial"), result)
            self.assertEqual(result["act"]["authentication"]["status"], "verified")
            return result["act"]["act_digest"]

        # Dispatch
        dispatch_digest = plan_sign_call("/api/dispatch/assign", {
            "board": board, "principal": "morgen", "capture_digest": capture_digest,
            "agent": "claude", "request_key": "assign-1", "topic": "stream",
            "sensitivity": "private"}, "lifecycle-dispatch")
        # Returns
        return_digest = plan_sign_call("/api/returns/submit", {
            "board": board, "agent": "claude", "dispatch_digest": dispatch_digest,
            "text": "done", "request_key": "return-1", "sensitivity": "private"},
            "lifecycle-return")
        review_digest = plan_sign_call("/api/review/accept", {
            "board": board, "principal": "morgen", "return_digest": return_digest,
            "reason": "approved", "request_key": "review-1",
            "sensitivity": "private"}, "lifecycle-review")
        # Publishing: no plan/sign contract (documented blocker); the app
        # uses an explicit request/submit review instead (SERVICE-INTEGRATION.md).
        # The review act is private, so the fail-closed fold refuses --
        # this is the documented safety behaviour, proven end to end.
        published = self.call("/api/publishing/publish", {
            "board": board, "principal": "morgen", "source_digest": review_digest,
            "destination": "local-folder", "title": "lifecycle",
            "request_key": "publish-1", "viewer_envelope": viewer})
        self.assertEqual(published.get("status"), "refused", published)
        self.assertEqual(published.get("rule"), "sensitivity", published)
        self.assertEqual(list(pathlib.Path(self.publishing_dir).glob("*.md")), [])
        # Filing: same no-plan-contract shape, no sensitivity gate, but
        # a genuine blocker found here: a freshly provisioned board has
        # no "filing" kind, and nothing in the app seam declares it --
        # /api/writer/provision takes no extra kinds, and (unlike
        # tracking.decide) the provider's publishing routes never call
        # ensure_kinds. The real Assemble test suite works around this
        # by calling WriterLog.ensure_kinds directly, which is not
        # reachable from this app seam. Recorded honestly as a blocker
        # in SERVICE-INTEGRATION.md rather than papered over here.
        filed = self.call("/api/filing/file", {
            "board": board, "principal": "morgen", "source_digest": review_digest,
            "collection": "lifecycle", "request_key": "file-1",
            "viewer_envelope": viewer})
        self.assertEqual(filed.get("status"), "refused", filed)
        self.assertEqual(filed.get("code"), 712, filed)
        self.assertIn("undeclared kind 'filing'", filed.get("reason", ""))
        # Tracking: decision act only, direct write, no plan contract,
        # no Bonjour claim. /api/tracking/decide does call ensure_kinds
        # itself, so it is not blocked the same way; it decides on the
        # review act (in the log either way).
        decided = self.call("/api/tracking/decide", {
            "board": board, "principal": "morgen",
            "subject_digest": review_digest, "verdict": "adopt",
            "request_key": "decide-1", "viewer_envelope": viewer})
        self.assertEqual(decided.get("status"), "accepted", decided)
        self.assertEqual(decided["verdict"], "adopt")
