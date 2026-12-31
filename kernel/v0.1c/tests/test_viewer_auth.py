"""Viewer authorization boundary for raw Writer reads.

Private CAS material, board export, and receipts for private acts
reveal only to an authenticated board-owner viewer (Bonjour signed
claim bound to route+target). Unauthenticated, label-only,
unverified, and verified non-owner viewers get distinct named
refusals; public/internal material keeps token-gated behaviour.

Run: python3 -m unittest discover -s kernel/v0.1c/tests \
    -p 'test_viewer_auth.py'
"""
import importlib.util
import io
import json
import os
import pathlib
import sys
import tempfile
import time
import unittest

HERE = pathlib.Path(__file__).resolve().parents[1]
APP = HERE / "app"
sys.path.insert(0, str(APP))

import act_views  # noqa: E402
import bonjour_identity as bi  # noqa: E402
import viewer_auth  # noqa: E402
import writer_service  # noqa: E402

spec = importlib.util.spec_from_file_location(
    "reader_app_viewer", APP / "server.py")
server = importlib.util.module_from_spec(spec)
spec.loader.exec_module(server)

OWNER_SEED = bytes.fromhex("11" * 32)
ADA_SEED = bytes.fromhex("22" * 32)
SECRET = "private-question-secret-text"
BOARD = "babb-work"


def signed_viewer(route, target, principal="morgen", seed=OWNER_SEED,
                  operator=None):
    env = viewer_auth.make_viewer_envelope(
        BOARD, principal, route, target,
        request_key=f"viewer-{route}-{principal}")
    now = int(time.time())
    env["identity"] = bi.make_claim(
        env, operator=operator or principal, agent=None,
        operator_stance=env["operator_stance"],
        scope_pin=env["scope_pin"], session_id="viewer-session",
        issued_at=now - 60, expires_at=now + 600, os_uid=1000,
        secret_seed=seed)
    return {"viewer_envelope": env}


class ViewerAuth(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls._old_keys = os.environ.get("STREAM_BONJOUR_TRUSTED_KEYS")
        os.environ["STREAM_BONJOUR_TRUSTED_KEYS"] = (
            f"morgen={bi.public_key_hex(OWNER_SEED)},"
            f"ada={bi.public_key_hex(ADA_SEED)}")
        cls.app = server.App(cls.tmp.name)
        cls.app.port = 8765
        status, body = cls.request(
            "POST", "/api/writer/provision",
            {"board": BOARD, "owner": "morgen"})
        assert status == 200, body
        status, body = cls.request(
            "POST", "/api/questions/capture",
            {"board": BOARD, "principal": "morgen", "text": SECRET,
             "topic": "privacy", "sensitivity": "private",
             "request_key": "q-private-1"})
        assert status == 200 and body["status"] == "accepted", body
        cls.private_digest = body["question"]["material"]["digest"]
        cls.private_act = body["question"]["digest"]
        status, body = cls.request(
            "POST", "/api/questions/capture",
            {"board": BOARD, "principal": "morgen",
             "text": "public question text", "topic": "stream",
             "sensitivity": "public", "request_key": "q-public-1"})
        assert status == 200 and body["status"] == "accepted", body
        cls.public_text = "public long text " + "x" * 1100
        status, body = cls.request(
            "POST", "/api/questions/capture",
            {"board": BOARD, "principal": "morgen",
             "text": cls.public_text, "topic": "stream",
             "sensitivity": "public", "request_key": "q-public-long"})
        assert status == 200 and body["status"] == "accepted", body
        cls.public_digest = body["question"]["material"]["digest"]
        status, body = cls.request(
            "POST", "/api/logger/capture",
            {"board": BOARD, "principal": "morgen",
             "text": "private-note-secret", "topic": "privacy",
             "sensitivity": "private", "request_key": "note-private-1"})
        assert status == 200 and body["status"] == "accepted", body

    @classmethod
    def tearDownClass(cls):
        if cls._old_keys is None:
            os.environ.pop("STREAM_BONJOUR_TRUSTED_KEYS", None)
        else:
            os.environ["STREAM_BONJOUR_TRUSTED_KEYS"] = cls._old_keys
        cls.tmp.cleanup()

    @classmethod
    def request(cls, method, path, body=None, token=True):
        raw = json.dumps(body).encode() if body is not None else b""
        headers = {"Host": "127.0.0.1:8765",
                   "Content-Length": str(len(raw))}
        if token:
            headers["X-Stream-Token"] = cls.app.token
        if body is not None:
            headers["Content-Type"] = "application/json"
        handler = server.handler(cls.app).__new__(server.handler(cls.app))
        handler.headers = headers
        handler.command = method
        handler.path = path
        handler.rfile = io.BytesIO(raw)
        captured = {}

        def send(status, payload,
                 content_type="application/json; charset=utf-8"):
            captured["status"] = status
            captured["raw"] = payload if isinstance(payload, bytes) \
                else json.dumps(payload).encode()
        handler.send_data = send
        getattr(handler, "do_" + method)()
        return captured["status"], json.loads(captured["raw"])

    def assert_refusal(self, result, status, reason):
        code, body = result
        self.assertEqual(code, status, body)
        self.assertEqual(body["reason"], reason, body)
        raw = json.dumps(body)
        self.assertNotIn(SECRET, raw)
        self.assertNotIn(self.private_digest, raw)

    # -- CAS read ---------------------------------------------------
    def test_private_cas_refused_without_viewer(self):
        self.assert_refusal(
            self.request("POST", "/api/writer/cas/read",
                         {"digest": self.private_digest}),
            401, "viewer-unauthenticated")

    def test_private_cas_refused_label_only(self):
        self.assert_refusal(
            self.request("POST", "/api/writer/cas/read",
                         {"digest": self.private_digest,
                          "viewer": {"principal": "morgen"}}),
            403, "viewer-label-only")
        unsigned = viewer_auth.make_viewer_envelope(
            BOARD, "morgen", "cas-read", {"digest": self.private_digest})
        self.assert_refusal(
            self.request("POST", "/api/writer/cas/read",
                         {"digest": self.private_digest,
                          "viewer_envelope": unsigned}),
            403, "viewer-label-only")

    def test_private_cas_refused_non_owner_and_unverified(self):
        self.assert_refusal(
            self.request("POST", "/api/writer/cas/read",
                         {"digest": self.private_digest,
                          **signed_viewer(
                              "cas-read",
                              {"digest": self.private_digest},
                              principal="ada", seed=ADA_SEED)}),
            403, "viewer-not-owner")
        # Claim naming the owner but signed by another key.
        self.assert_refusal(
            self.request("POST", "/api/writer/cas/read",
                         {"digest": self.private_digest,
                          **signed_viewer(
                              "cas-read",
                              {"digest": self.private_digest},
                              principal="morgen", seed=ADA_SEED)}),
            403, "viewer-unverified")

    def test_private_cas_binding_mismatch(self):
        self.assert_refusal(
            self.request("POST", "/api/writer/cas/read",
                         {"digest": self.private_digest,
                          **signed_viewer("export-assemble",
                                          {"board": BOARD})}),
            403, "viewer-binding-mismatch")

    def test_private_cas_owner_reveals(self):
        status, body = self.request(
            "POST", "/api/writer/cas/read",
            {"digest": self.private_digest,
             **signed_viewer("cas-read",
                             {"digest": self.private_digest})})
        self.assertEqual(status, 200, body)
        self.assertEqual(body["text"], SECRET)

    def test_token_still_required_for_owner(self):
        status, body = self.request(
            "POST", "/api/writer/cas/read",
            {"digest": self.private_digest,
             **signed_viewer("cas-read",
                             {"digest": self.private_digest})},
            token=False)
        self.assertEqual(status, 401)
        self.assertEqual(body["reason"],
                         "missing-or-invalid-stream-token")

    def test_public_cas_still_token_only(self):
        status, body = self.request(
            "POST", "/api/writer/cas/read",
            {"digest": self.public_digest})
        self.assertEqual(status, 200, body)
        self.assertEqual(body["text"], self.public_text)

    def test_orphan_cas_never_reveals(self):
        status, body = self.request(
            "POST", "/api/writer/cas/put", {"text": "orphan secret"})
        self.assertEqual(status, 200, body)
        digest = body["digest"]
        for extra in ({}, signed_viewer("cas-read", {"digest": digest})):
            status, body = self.request(
                "POST", "/api/writer/cas/read",
                {"digest": digest, **extra})
            self.assertEqual(status, 403, body)
            self.assertEqual(body["reason"], "private-owner-unresolved")

    # -- Export -------------------------------------------------------
    def test_export_private_board_gated(self):
        self.assert_refusal(
            self.request("POST", "/api/writer/export-assemble",
                         {"board": BOARD}),
            401, "viewer-unauthenticated")
        self.assert_refusal(
            self.request("POST", "/api/writer/export-assemble",
                         {"board": BOARD,
                          "viewer": {"principal": "morgen"}}),
            403, "viewer-label-only")
        self.assert_refusal(
            self.request("POST", "/api/writer/export-assemble",
                         {"board": BOARD,
                          **signed_viewer("export-assemble",
                                          {"board": BOARD},
                                          principal="ada",
                                          seed=ADA_SEED)}),
            403, "viewer-not-owner")
        status, body = self.request(
            "POST", "/api/writer/export-assemble",
            {"board": BOARD,
             **signed_viewer("export-assemble", {"board": BOARD})})
        self.assertEqual(status, 200, body)
        self.assertIn("acts_log", body)
        self.assertNotIn(SECRET, body["acts_log"])

    def export(self, **extra):
        return self.request(
            "POST", "/api/writer/export-assemble",
            {"board": BOARD, **extra,
             **signed_viewer("export-assemble", {"board": BOARD})})

    def test_export_from_sequence_is_the_tail_of_the_full_journal(self):
        full = self.export()[1]["acts_log"].splitlines(True)
        self.assertGreater(len(full), 2)
        status, body = self.export(from_sequence=2)
        self.assertEqual(status, 200, body)
        self.assertEqual(body["from_sequence"], 2)
        self.assertEqual(body["acts_log"], "".join(full[2:]))
        status, body = self.export(from_sequence=len(full))
        self.assertEqual((status, body["acts_log"]), (200, ""))

    def test_export_from_sequence_is_still_gated(self):
        self.assert_refusal(
            self.request("POST", "/api/writer/export-assemble",
                         {"board": BOARD, "from_sequence": 2}),
            401, "viewer-unauthenticated")

    def test_export_from_sequence_must_be_a_count(self):
        for bad in (-1, "2", 1.5, True):
            status, body = self.export(from_sequence=bad)
            self.assertEqual(status, 400, (bad, body))

    # -- Receipt ------------------------------------------------------
    def test_receipt_private_gated_public_preserved(self):
        target = {"board": BOARD, "request_key": "q-private-1"}
        self.assert_refusal(
            self.request("POST", "/api/writer/receipt",
                         {"board": BOARD,
                          "request_key": "q-private-1"}),
            401, "viewer-unauthenticated")
        self.assert_refusal(
            self.request("POST", "/api/writer/receipt",
                         {"board": BOARD,
                          "request_key": "q-private-1",
                          "viewer": {"principal": "morgen"}}),
            403, "viewer-label-only")
        self.assert_refusal(
            self.request("POST", "/api/writer/receipt",
                         {"board": BOARD,
                          "request_key": "q-private-1",
                          **signed_viewer("receipt", target,
                                          principal="ada",
                                          seed=ADA_SEED)}),
            403, "viewer-not-owner")
        status, body = self.request(
            "POST", "/api/writer/receipt",
            {"board": BOARD, "request_key": "q-private-1",
             **signed_viewer("receipt", target)})
        self.assertEqual(status, 200, body)
        self.assertEqual(body["receipt"]["status"], "accepted")
        for key in ("q-public-1", "provision-babb-work-genesis"):
            status, body = self.request(
                "POST", "/api/writer/receipt",
                {"board": BOARD, "request_key": key})
            self.assertEqual(status, 200, (key, body))
            self.assertEqual(body["receipt"]["status"], "accepted")

    def test_writer_service_dispatch_receipt_gated(self):
        writer = self.app.writer
        with self.assertRaises(viewer_auth.ViewerRefusal) as ctx:
            writer_service.dispatch(
                writer, "/api/writer/receipt",
                {"board": BOARD, "request_key": "q-private-1"})
        self.assertEqual(ctx.exception.status, 401)
        self.assertEqual(ctx.exception.reason, "viewer-unauthenticated")
        out = writer_service.dispatch(
            writer, "/api/writer/receipt",
            {"board": BOARD, "request_key": "q-private-1",
             **signed_viewer("receipt",
                             {"board": BOARD,
                              "request_key": "q-private-1"})})
        self.assertEqual(out["receipt"]["status"], "accepted")
        out = writer_service.dispatch(
            writer, "/api/writer/receipt",
            {"board": BOARD, "request_key": "q-public-1"})
        self.assertEqual(out["receipt"]["status"], "accepted")

    # -- Rows / list / read ------------------------------------------
    def test_rows_withhold_private(self):
        status, body = self.request(
            "POST", "/api/writer/rows", {"board": BOARD})
        self.assertEqual(status, 200, body)
        raw = json.dumps(body)
        self.assertNotIn(SECRET, raw)
        self.assertNotIn(self.private_digest, raw)
        self.assertNotIn("topic=privacy", raw)
        self.assertTrue(any(r.get("withheld")
                            and r["slot_line"] == "private · withheld"
                            for r in body["rows"]))

    def test_list_read_hide_private_owner_reveals(self):
        status, body = self.request(
            "POST", "/api/questions/list", {"board": BOARD})
        self.assertEqual(status, 200, body)
        raw = json.dumps(body)
        self.assertNotIn(SECRET, raw)
        self.assertNotIn(self.private_digest, raw)
        private = [q for q in body["questions"]
                   if q["sensitivity"] == "private"]
        self.assertTrue(private)
        for q in private:
            self.assertIsNone(q["text"])
            self.assertNotIn("topic", q)
            self.assertNotIn("service", q)
        status, body = self.request(
            "POST", "/api/questions/read",
            {"board": BOARD, "digest": self.private_act})
        self.assertEqual(status, 200, body)
        self.assertIsNone(body["text"])
        self.assertNotIn("topic", body)
        status, body = self.request(
            "POST", "/api/questions/read",
            {"board": BOARD, "digest": self.private_act,
             **signed_viewer("board-read", {"board": BOARD})})
        self.assertEqual(status, 200, body)
        self.assertEqual(body["text"], SECRET)
        self.assertEqual(body["topic"], "privacy")

    def test_provision_route_exposes_filing_template_opt_in(self):
        status, body = self.request("POST", "/api/writer/provision",
                                    {"board": "filing-template", "owner": "morgen",
                                     "template": "factory"})
        self.assertEqual(status, 200, body)
        self.assertEqual(body["status"], "accepted")
        self.assertEqual(body["template"], "factory")
        self.assertIn("filing", body["declared_kinds"])

    def test_discovery_never_indexes_private_facets_even_for_owner(self):
        for claim in ({}, signed_viewer('board-read', {'board': BOARD})):
            status, body = self.request('POST', '/api/writer/boards', claim)
            self.assertEqual(status, 200, body)
            raw = json.dumps(body)
            self.assertNotIn(SECRET, raw)
            self.assertNotIn('privacy', raw)
            self.assertNotIn(self.private_digest, raw)
            self.assertNotIn(self.private_act, raw)

    def test_act_detail_and_nature_require_owner_for_private_fold(self):
        records = self.app.writer.board(BOARD).acts()
        private = next(r for r in records if r.get('act_digest') == self.private_act)
        target = {'board': BOARD, 'position': private['position']}
        self.assert_refusal(self.request('POST', '/api/writer/act', target),
                            401, 'viewer-unauthenticated')
        self.assert_refusal(self.request('POST', '/api/writer/act',
            {**target, **signed_viewer('board-read', {'board': BOARD}, principal='ada', seed=ADA_SEED)}),
            403, 'viewer-not-owner')
        status, detail = self.request('POST', '/api/writer/act',
            {**target, **signed_viewer('board-read', {'board': BOARD})})
        self.assertEqual(status, 200, detail)
        self.assertFalse(detail['withheld'])
        self.assertIsNotNone(detail['canonical'])
        status, nature = self.request('POST', '/api/writer/board-nature', {'board': BOARD})
        self.assertEqual(status, 200, nature)
        self.assertTrue(nature['partial'])
        self.assertNotIn('members', nature)
        status, nature = self.request('POST', '/api/writer/board-nature',
            {'board': BOARD, **signed_viewer('board-read', {'board': BOARD})})
        self.assertEqual(status, 200, nature)
        self.assertEqual(nature['owner'], 'morgen')

    def test_refusal_journal_requires_authenticated_owner(self):
        self.assert_refusal(self.request('POST', '/api/writer/refusals', {'board': BOARD}),
                            401, 'viewer-unauthenticated')
        status, body = self.request('POST', '/api/writer/refusals',
            {'board': BOARD, **signed_viewer('board-read', {'board': BOARD})})
        self.assertEqual(status, 200, body)
        self.assertTrue(body['operator_only'])

    def test_search_is_not_a_private_oracle(self):
        status, body = self.request(
            "POST", "/api/logger/list",
            {"board": BOARD, "search": "private-note-secret"})
        self.assertEqual(status, 200, body)
        self.assertEqual(body["notes"], [])
        status, body = self.request(
            "POST", "/api/writer/status", {"board": BOARD})
        self.assertEqual(status, 200, body)
        self.assertEqual(body["cas_orphans"], [])
        self.assertIn("cas_orphan_count", body)


class SensitivityRules(unittest.TestCase):
    def records(self, assertion_auth=None, assertor="ada",
                captured="private", operator=None):
        capture = {
            "position": 2, "act_digest": "sha256:" + "a" * 64,
            "envelope": {
                "principal": "morgen", "board": BOARD,
                "facets": {"sensitivity": captured} if captured else {},
                "material": [{"digest": "sha256:" + "b" * 64}],
                "act": {"kind": "act", "data": {"bridge": {
                    "question": {"text": None,
                                 "sensitivity": captured,
                                 "material": {
                                     "digest": "sha256:" + "b" * 64}}}}}}}
        genesis = {
            "position": 1, "act_digest": "sha256:" + "c" * 64,
            "envelope": {"principal": "morgen", "board": BOARD,
                         "act": {"kind": "genesis", "data": {"kernel": {
                             "owner": "morgen"}}}}}
        records = [genesis, capture]
        if assertion_auth is not None:
            rec = {
                "position": 3, "act_digest": "sha256:" + "d" * 64,
                "envelope": {
                    "principal": assertor, "board": BOARD,
                    "act": {"kind": "act", "data": {"kernel": {
                        "facet_assertion": {
                            "target_digest": capture["act_digest"],
                            "facet": "sensitivity",
                            "value": "public"}}}}}}
            if assertion_auth == "verified":
                rec["identity_verification"] = {
                    "status": "verified",
                    "operator": operator if operator is not None
                    else assertor}
            elif assertion_auth == "unverified-import":
                rec["envelope"]["identity"] = {"operator": assertor}
            records.append(rec)
        return records, capture

    def test_missing_sensitivity_material_is_private(self):
        records, capture = self.records(captured=None)
        self.assertEqual(
            viewer_auth.record_sensitivity(records, capture), "private")

    def test_label_only_lowering_never_declassifies(self):
        for auth in ("label-only", "unverified-import"):
            records, capture = self.records(assertion_auth=auth)
            self.assertEqual(
                viewer_auth.record_sensitivity(records, capture),
                "private", auth)

    def test_verified_owner_lowering_counts(self):
        records, capture = self.records(assertion_auth="verified",
                                        assertor="morgen")
        self.assertEqual(
            viewer_auth.record_sensitivity(records, capture), "public")

    def test_verified_claim_with_mismatched_operator_cannot_declassify(self):
        # The assertion's envelope claims principal "morgen" (the
        # owner), but the Bonjour claim that made it "verified" was
        # actually signed by a different trusted operator, "ada".
        # Trusting the claimed principal alone would let anyone
        # holding any trusted key declassify by simply naming the
        # owner as the envelope's principal; the verified operator
        # must match too.
        records, capture = self.records(assertion_auth="verified",
                                        assertor="morgen", operator="ada")
        self.assertEqual(
            viewer_auth.record_sensitivity(records, capture), "private")


class EffectiveSensitivity(unittest.TestCase):
    """act_views.effective_sensitivity: branch semantics shared with
    viewer_auth.record_sensitivity, including the operator check."""

    def item(self, assertor="morgen", operator="morgen", value="public"):
        return {"principal": "morgen", "captured_sensitivity": "private",
                "facet_history": {"sensitivity": [
                    {"value": value, "assertor": assertor,
                     "operator": operator, "authentication": "verified"}]}}

    def test_verified_owner_lowering_counts(self):
        self.assertEqual(
            act_views.effective_sensitivity(self.item(), "morgen"),
            "public")

    def test_verified_claim_with_mismatched_operator_cannot_declassify(self):
        # Claimed principal is the owner ("morgen"), but the verified
        # operator is a different trusted key ("ada").
        item = self.item(assertor="morgen", operator="ada")
        self.assertEqual(
            act_views.effective_sensitivity(item, "morgen"), "private")


if __name__ == "__main__":
    unittest.main()
