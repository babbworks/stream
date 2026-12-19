"""Case folding at the app/adapter surface (gen-spec-2 §2.4, CASE-01).

Fold A-Z before canonicalisation/digest/directory/idempotency;
closed lowercase ASCII grammar; units/digests/text exact.

Run: python3 -m unittest discover -s kernel/v0.1c/tests \
        -p 'test_case_folding_app.py'
"""
import pathlib
import sys
import tempfile
import unittest

APP = pathlib.Path(__file__).resolve().parent.parent / "app"
sys.path.insert(0, str(APP))

import bonjour_identity as bi  # noqa: E402
import frame_bridge  # noqa: E402
import gen2_adapter  # noqa: E402
import logger_service as ls  # noqa: E402
import namefold  # noqa: E402
import provision_service as ps  # noqa: E402
import questions_service as qs  # noqa: E402
import registry_service as rs  # noqa: E402
import writer_boundary as wb  # noqa: E402


def make_writer():
    return wb.Writer(pathlib.Path(tempfile.mkdtemp()),
                     gen2_adapter.judge,
                     canonicalize=gen2_adapter.canonical_act)


class BoardDirectory(unittest.TestCase):
    def test_board_directory_folds(self):
        writer = make_writer()
        a = writer.board("Babb-Work")
        b = writer.board("BABB-WORK")
        self.assertIs(a, b)
        self.assertEqual(a.dir.name, "babb-work")
        self.assertEqual(wb.validate_board_name("Babb-Work"), "babb-work")

    def test_board_grammar_refuses_traversal_and_non_ascii(self):
        writer = make_writer()
        for bad in ("../x", "a/b", "Board.2", "båbb", "open", "-board",
                    "board-", "bo--ard", "x" * 33):
            with self.assertRaises(wb.EnvelopeError, msg=bad):
                writer.board(bad)


class RequestKeyIdempotency(unittest.TestCase):
    def test_case_twin_retry_is_same_receipt(self):
        writer = make_writer()
        receipts = [writer.submit(e) for e in
                    gen2_adapter.grant_demo_envelopes("Babb-Work")]
        self.assertEqual([r["status"] for r in receipts],
                         ["accepted"] * 5)
        twin = gen2_adapter.grant_demo_envelopes("BABB-WORK")[-1]
        twin["request_key"] = "DEMO-POST-30"
        twin["principal"] = "ADA"
        twin["recorder"] = "Ada"
        twin["scope_pin"] = {"board": "Babb-Work",
                             "service": "Reader-Compose"}
        twin["facets"] = {"Topic": "Steel", "Sensitivity": "Internal"}
        again = writer.submit(twin)
        self.assertEqual(again["position"], receipts[-1]["position"])
        self.assertEqual(again["request_key"], "ada:demo-post-30")
        self.assertEqual(len(writer.board("babb-work").acts()), 5)
        # Receipt lookup folds board and key.
        got = writer.receipt("BABB-WORK", "ADA:DEMO-POST-30")
        self.assertEqual(got["position"], 5)


class FacetsAndCoordinate(unittest.TestCase):
    def setUp(self):
        self.writer = make_writer()
        result = ps.provision(self.writer, board="Babb-Work",
                              owner="Morgen",
                              agents=("Claude", "Codex", "Muse"))
        assert result["status"] == "accepted", result

    def test_questions_topic_sensitivity_and_owner_coordinate_fold(self):
        result = qs.capture(self.writer, board="BABB-WORK",
                            principal="Morgen", text="Folded?",
                            topic="Stream", sensitivity="Private",
                            request_key="Q-Fold-1")
        self.assertEqual(result["status"], "accepted", result)
        q = result["question"]
        self.assertEqual(q["topic"], "stream")
        self.assertEqual(q["sensitivity"], "private")
        self.assertEqual(q["principal"], "morgen")
        # Owner capture is JOURNAL c66 whatever case was typed.
        acts = self.writer.board("babb-work").acts()
        capture = [r for r in acts
                   if r["envelope"]["request_key"] == "q-fold-1"][0]
        self.assertEqual(capture["envelope"]["act"]["c"], 66)
        listed = qs.list_questions(self.writer, board="Babb-Work",
                                   topic="STREAM",
                                   sensitivity="PRIVATE")
        self.assertEqual(listed["count"], 1)

    def test_logger_coordinate_case_independence(self):
        owner_note = ls.capture(self.writer, principal="MORGEN",
                                text="Owner note.", topic="Stream",
                                sensitivity="Internal",
                                request_key="Log-Fold-1")
        self.assertEqual(owner_note["status"], "accepted", owner_note)
        agent_note = ls.capture(self.writer, principal="Claude",
                                text="Agent note.", topic="stream",
                                sensitivity="internal",
                                request_key="log-fold-2")
        self.assertEqual(agent_note["status"], "accepted", agent_note)
        acts = {r["envelope"]["request_key"]: r["envelope"]["act"]["c"]
                for r in self.writer.board("babb-work").acts()}
        self.assertEqual(acts["log-fold-1"], 66)   # JOURNAL, owner
        self.assertEqual(acts["log-fold-2"], 74)   # NOTE, non-owner

    def test_reprovision_same_owner_other_case(self):
        again = ps.provision(self.writer, board="BABB-WORK",
                             owner="MORGEN")
        self.assertEqual(again["status"], "accepted", again)
        self.assertEqual(again["board"], "babb-work")
        self.assertEqual(again["sector_profile"]["id"],
                         "sector_profile/babb-work/1")


class AdapterFunnel(unittest.TestCase):
    def test_kind_folds_before_digest_and_judging(self):
        upper = {"kind": "POST", "actor": "Ada", "board": "Babb-Work",
                 "c": 14, "data": {"kernel": {
                     "from_boundary": "Outside:Steel",
                     "to_boundary": "BABB-WORK",
                     "kind": "STEEL-BAR-4140", "quantity": 24,
                     "unit": "kg"}}}
        lower = {"kind": "post", "actor": "ada", "board": "babb-work",
                 "c": 14, "data": {"kernel": {
                     "from_boundary": "outside:steel",
                     "to_boundary": "babb-work",
                     "kind": "steel-bar-4140", "quantity": 24,
                     "unit": "kg"}}}
        self.assertEqual(gen2_adapter.canonical_act(upper),
                         gen2_adapter.canonical_act(lower))
        # Unit case is meaning: KG is a different act and refuses.
        bad_unit = {**lower, "data": {"kernel": {
            **lower["data"]["kernel"], "unit": "KG"}}}
        self.assertNotEqual(gen2_adapter.canonical_act(bad_unit),
                            gen2_adapter.canonical_act(lower))
        writer = make_writer()
        for env in gen2_adapter.grant_demo_envelopes():
            writer.submit(env)
        log = [{**r["envelope"]["act"],
                "actor": r["envelope"]["principal"],
                "board": r["envelope"]["board"]}
               for r in writer.board("babb-work").acts()]
        verdict = gen2_adapter.judge(
            {**upper, "data": {"kernel": {
                **upper["data"]["kernel"], "quantity": 1}}}, log)
        self.assertTrue(verdict.accepted, verdict)

    def test_non_ascii_refuses_at_app_boundary(self):
        writer = make_writer()
        env = gen2_adapter.grant_demo_envelopes()[0]
        env["board"] = "båbb-work"
        with self.assertRaises(wb.EnvelopeError):
            writer.submit(env)
        verdict = gen2_adapter.judge(
            {"kind": "act", "c": 74, "actor": "Åda", "board": "babb-work",
             "roles": {"s": "Åda", "o": "babb-work",
                       "m": {"type": "text", "value": "text stays Å"}}},
            [])
        self.assertFalse(verdict.accepted)
        self.assertEqual(verdict.code, 711)

    def test_reserved_open_and_wildcard_refuse(self):
        for action in ("open", "*", "seed:item"):
            verdict = gen2_adapter.judge(
                {"kind": "grant", "actor": "root", "board": "babb-work",
                 "data": {"kernel": {
                     "holder": "ada", "actions": [action],
                     "placement": "OPEN",
                     "scope": {"counterparty": "OPEN", "kind": "OPEN",
                               "boundary": "babb-work", "uses": 1,
                               "expiry": "OPEN"}}},
                 "roles": {"for": "ada"}}, [])
            self.assertEqual(verdict.code, 711, action)


class RegistryAndIdentity(unittest.TestCase):
    def test_registry_describe_folds_path_id(self):
        decl = rs.describe("Service/Questions")
        self.assertEqual(decl["id"], "service/questions")
        self.assertTrue(decl["hash_verified"])
        with self.assertRaises(rs.RegistryError):
            rs.describe("service/quéestions")
        with self.assertRaises(rs.RegistryError):
            rs.describe("service")

    def test_bonjour_claim_names_fold(self):
        seed = bytes.fromhex(
            "9d61b19deffebc3a642a89f1b37b51f9f58e1a5e1a2c3d4e5f60718293a4b5c6")
        now = 1_800_000_000
        env = {"request_key": "Bonjour-Fold-1", "board": "Babb-Work",
               "principal": "Claude", "recorder": "Claude",
               "operator_stance": "Operator",
               "scope_pin": {"board": "BABB-WORK", "service": "Questions"},
               "bridge": {"id": "Bridge/Questions-Capture/1"},
               "facets": {"Topic": "Stream", "Sensitivity": "Private"},
               "act": {"kind": "act", "c": 74, "phase": "instant",
                       "stratum": "reported", "s": "claude",
                       "o": "babb-work", "src": "note",
                       "data": {"kernel": {}, "bridge": {},
                                "provenance": {}}}}
        env["identity"] = bi.make_claim(
            env, operator="Morgen", agent="Claude",
            operator_stance=env["operator_stance"],
            scope_pin=env["scope_pin"], session_id="session-1",
            issued_at=now - 60, expires_at=now + 600, os_uid=1000,
            secret_seed=seed)
        writer = wb.Writer(pathlib.Path(tempfile.mkdtemp()),
                           lambda act, log: wb.Verdict(True),
                           trusted_identity_keys={
                               "MORGEN": bi.public_key_hex(seed)},
                           now=lambda: now)
        receipt = writer.submit(env)
        self.assertEqual(receipt["status"], "accepted", receipt)
        self.assertEqual(receipt["authentication"]["operator"], "morgen")
        self.assertEqual(receipt["authentication"]["agent"], "claude")
        self.assertEqual(receipt["board"], "babb-work")
        self.assertEqual(receipt["request_key"],
                         "morgen:bonjour-fold-1")


class FrameSeam(unittest.TestCase):
    def test_canonical_bytes_never_refolded(self):
        writer = make_writer()
        for env in gen2_adapter.grant_demo_envelopes():
            writer.submit(env)
        records = writer.board("babb-work").acts()
        journal = frame_bridge.reader_log_to_assemble_journal(records)
        back = frame_bridge.assemble_journal_to_reader_records(journal)
        self.assertEqual([r["canonical"] for r in back],
                         [r["canonical"] for r in records])
        self.assertEqual([r["act_digest"] for r in back],
                         [r["act_digest"] for r in records])


class NamefoldGrammar(unittest.TestCase):
    def test_tiers(self):
        self.assertEqual(namefold.fold_boundary("Outside:Stores"),
                         "outside:stores")
        self.assertEqual(namefold.fold_path_id("Bridge/X-Capture/1"),
                         "bridge/x-capture/1")
        self.assertEqual(
            namefold.fold_request_key("Question-9ABC:Facet:Topic"),
            "question-9abc:facet:topic")
        for bad in ("ops:reserve", "a/b", "open", "Åda"):
            with self.assertRaises(namefold.NameFoldError, msg=bad):
                namefold.fold_boundary(bad)


if __name__ == "__main__":
    unittest.main()
