#!/usr/bin/env python3
"""Child boards through the Writer: the gen-spec-2 kernel rules on them;
the Writer decides which log holds each board. Demo names only."""
import pathlib
import sys
import tempfile
import threading
import time
import unittest

APP = pathlib.Path(__file__).resolve().parents[1] / "app"
sys.path.insert(0, str(APP))
import frame_bridge  # noqa: E402
import gen2_adapter  # noqa: E402
import provision_service as ps  # noqa: E402
import viewer_auth  # noqa: E402
import writer_boundary as wb  # noqa: E402

SUSPEND = 33


class Boards(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self.dir.name)
        self.w = self.writer()
        self.n = 0
        self.ok(ps.provision(self.w, board="top", owner="morgen", agents=()))

    def tearDown(self):
        self.dir.cleanup()

    def writer(self):
        return wb.Writer(self.root, gen2_adapter.judge,
                         canonicalize=gen2_adapter.canonical_act)

    def ok(self, result):
        self.assertEqual(result["status"], "accepted", result)
        return result

    def child(self, board, parent="top", **kw):
        kw.setdefault("owner", "morgen")
        return ps.provision(self.w, board=board, parent=parent,
                            agents=(), **kw)

    def send(self, board, by, act):
        self.n += 1
        return self.w.submit({
            "request_key": f"n{self.n}", "board": board,
            "principal": by, "recorder": by, "act": act})

    def note(self, board, by="morgen", text="hello"):
        return self.send(board, by, {
            "c": 74, "kind": "act", "phase": "instant",
            "stratum": "reported", "s": by, "o": board, "k": "capture",
            "src": "test", "m": {"type": "text", "value": text},
            "data": {"kernel": {}, "bridge": {}, "provenance": {}}})

    def said(self, board, writer=None):
        return [r["envelope"]["act"]["m"]["value"]
                for r in (writer or self.w).board(board).acts()
                if r["envelope"]["act"].get("c") == 74]

    def logs(self):
        return sorted(p.parent.name for p in self.root.glob("*/log.jsonl"))

    def test_a_sub_board_lives_in_its_parents_log(self):
        self.ok(self.child("drains"))
        self.ok(self.note("top", text="above"))
        self.ok(self.note("drains", text="below"))
        self.assertEqual(self.logs(), ["top"])
        self.assertEqual(self.said("top"), ["above"])
        self.assertEqual(self.said("drains"), ["below"])
        self.assertTrue(self.w.board("top").verify()["ok"])

    def test_each_board_declares_its_own_kinds(self):
        self.ok(self.child("drains"))
        declare = {"c": 18, "kind": "define_kind", "src": "test",
                   "data": {"kernel": {"name": "topic-x",
                                       "unit": "assertion", "axes": None},
                            "bridge": {}, "provenance": {}}}
        used = {"c": 74, "kind": "act", "phase": "instant",
                "stratum": "reported", "s": "morgen", "o": "drains",
                "k": "topic-x", "src": "test",
                "m": {"type": "text", "value": "mine"},
                "data": {"kernel": {}, "bridge": {}, "provenance": {}}}
        self.ok(self.send("top", "morgen", declare))
        self.assertEqual(self.send("drains", "morgen", used)["code"], 712)
        self.ok(self.send("drains", "morgen", declare))
        self.ok(self.send("drains", "morgen", used))

    def test_a_child_can_have_its_own_log(self):
        self.ok(self.child("west", own_log=True))
        self.ok(self.note("west", text="out west"))
        self.assertEqual(self.logs(), ["top", "west"])
        self.assertEqual(self.said("top"), [])
        fresh = self.writer()
        self.assertEqual(self.said("west", fresh), ["out west"])
        self.assertTrue(fresh.board("west").verify()["ok"])

    def test_children_of_children(self):
        self.ok(self.child("west", own_log=True))
        self.ok(self.child("yard", parent="west"))
        self.ok(self.child("depot", parent="yard", own_log=True))
        self.ok(self.note("depot", text="deep"))
        self.assertEqual(self.logs(), ["depot", "top", "west"])
        self.assertEqual(self.said("depot"), ["deep"])
        self.assertEqual(
            [(b["board"], b["parent"], b["log"]) for b in self.w.boards()],
            [("depot", "yard", "depot"), ("top", None, "top"),
             ("west", "top", "west"), ("yard", "west", "west")])

    def test_a_name_is_one_board(self):
        self.ok(self.child("west", own_log=True))
        self.ok(self.child("drains"))
        for name, parent in (("west", "top"), ("drains", "west"),
                             ("top", "west")):
            with self.assertRaises(ps.ProvisionError):
                self.child(name, parent=parent)

    def test_provisioning_again_adds_nothing(self):
        self.ok(self.child("west", own_log=True))
        before = len(self.w.board("west").acts())
        self.ok(self.child("west", own_log=True))
        self.assertEqual(len(self.w.board("west").acts()), before)

    def test_a_retry_completes_a_half_made_child(self):
        self.ok(self.child("west", own_log=True))
        (self.root / "west" / "log.jsonl").unlink()
        self.ok(self.child("west", own_log=True))
        self.assertEqual(viewer_auth.board_owner(
            self.writer().board("west").acts()), "morgen")
        self.ok(self.note("west", text="whole again"))

    def test_provisioning_a_child_by_name_alone_leaves_it_be(self):
        self.ok(self.child("drains"))
        self.ok(ps.provision(self.w, board="drains", owner="morgen",
                             agents=()))

    def test_two_parents_cannot_open_one_name_at_once(self):
        self.ok(self.child("west", own_log=True))

        def slow(act, acts):
            verdict = gen2_adapter.judge(act, acts)
            time.sleep(0.2)
            return verdict
        results = []

        def open_under(parent):
            writer = wb.Writer(self.root, slow,
                               canonicalize=gen2_adapter.canonical_act)
            try:
                results.append(ps.provision(
                    writer, board="same", owner="morgen", agents=(),
                    parent=parent)["status"])
            except ps.ProvisionError:
                results.append("refused")
        threads = [threading.Thread(target=open_under, args=(p,))
                   for p in ("top", "west")]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        opened = [r for r in self.writer()._log("top").acts()
                  + self.writer()._log("west").acts()
                  if r["envelope"]["board"] == "same"
                  and r["envelope"]["act"]["kind"] == "initiate"]
        self.assertEqual(len(opened), 1, results)

    def test_private_files_belong_to_the_sub_boards_own_owner(self):
        self.ok(self.child("drains", owner="claude"))
        digest = self.w.cas.put(b"private to claude")
        self.ok(self.w.submit({
            "request_key": "file", "board": "drains", "principal": "claude",
            "recorder": "claude", "material": [{"digest": digest}],
            "facets": {"sensitivity": "private"},
            "act": {"c": 74, "kind": "act", "phase": "instant",
                    "stratum": "reported", "s": "claude", "o": "drains",
                    "k": "capture", "src": "test",
                    "m": {"type": "digest", "value": digest},
                    "data": {"kernel": {}, "bridge": {},
                             "provenance": {}}}}))
        self.assertEqual(viewer_auth.cas_private_owners(self.w, digest),
                         {"claude"})

    def test_a_receipt_is_found_only_under_its_own_board(self):
        self.ok(self.child("drains"))
        self.ok(self.note("drains"))
        key = f"morgen:n{self.n}"
        self.assertIsNotNone(self.w.receipt("drains", key))
        self.assertIsNone(self.w.receipt("top", key))

    def test_one_boards_journal_is_numbered_without_gaps(self):
        self.ok(self.child("drains"))
        self.ok(self.note("top", text="after the sub-board"))
        for name in ("top", "drains"):
            journal = frame_bridge.reader_log_to_assemble_journal(
                self.w.board(name).acts())
            back = frame_bridge.assemble_journal_to_reader_records(journal)
            self.assertEqual([r["position"] for r in back],
                             list(range(1, len(back) + 1)))

    def test_retry_keys_belong_to_a_board_not_to_the_log(self):
        self.ok(self.child("drains"))
        for board in ("top", "drains"):
            self.ok(self.send(board, "morgen", {
                "c": 74, "kind": "act", "phase": "instant",
                "stratum": "reported", "s": "morgen", "o": board,
                "k": "capture", "src": "test",
                "m": {"type": "text", "value": board},
                "data": {"kernel": {}, "bridge": {}, "provenance": {}}}))
            self.n -= 1  # the same key again, on the other board
        self.assertEqual((self.said("top"), self.said("drains")),
                         (["top"], ["drains"]))

    def private_note(self, board):
        self.n += 1
        return self.ok(self.w.submit({
            "request_key": f"p{self.n}", "board": board,
            "principal": "morgen", "recorder": "morgen",
            "facets": {"sensitivity": "private"},
            "act": {"c": 74, "kind": "act", "phase": "instant",
                    "stratum": "reported", "s": "morgen", "o": board,
                    "k": "capture", "src": "test",
                    "m": {"type": "text", "value": f"secret {self.n}"},
                    "data": {"kernel": {}, "bridge": {},
                             "provenance": {}}}}))

    def test_private_rows_stay_withheld_in_a_shared_log(self):
        self.ok(self.child("drains"))
        self.private_note("drains")
        receipt = self.private_note("top")
        records = self.w.board("top").acts()
        self.assertEqual([r["position"] for r in records],
                         list(range(1, len(records) + 1)))
        self.assertEqual(receipt["position"], records[-1]["position"])
        acts = [gen2_adapter.act_from_dict(self.w._judge_input(r["envelope"]))
                for r in records]
        rows = viewer_auth.redact_rows(gen2_adapter.row_model(acts), records)
        self.assertNotIn("secret", repr(rows))

    def test_a_row_with_no_record_is_withheld(self):
        self.private_note("top")
        records = self.w.board("top").acts()
        row, = viewer_auth.redact_rows(
            [{"position": 999, "slot_line": "secret", "roles": {}}], records)
        self.assertTrue(row["withheld"])

    def forge(self, log, board, kind, **kernel):
        self.w._log(log).append_act({"envelope": {
            "request_key": "forged", "board": board, "principal": "claude",
            "recorder": "claude", "act": {"c": 0, "kind": kind, "data": {
                "kernel": {"owner": "claude", **kernel}}}}})

    def test_a_stray_opening_cannot_take_a_name(self):
        self.ok(self.child("west", own_log=True))
        self.forge("zzz", "west", "genesis")
        self.forge("zzz", "top", "genesis")
        self.forge("zzz", "west", "initiate", parent="top")
        opened = self.writer().openings()
        self.assertEqual((opened["west"]["owner"], opened["west"]["log"],
                          opened["top"]["log"]), ("morgen", "west", "top"))

    def test_a_half_made_childs_name_cannot_be_taken(self):
        self.ok(self.child("west", own_log=True))
        (self.root / "west" / "log.jsonl").unlink()
        self.assertTrue(self.writer()._name_taken(
            {"board": "west", "act": {"kind": "genesis"}}))
        self.forge("west", "west", "genesis")  # as an import would leave it
        row = self.writer().openings()["west"]
        self.assertEqual((row["owner"], row["parent"]), ("morgen", "top"))

    def test_an_import_brings_only_its_own_board(self):
        def journal(board, *others):
            made = []
            for name in (board, *others):
                made.append({"envelope": {"board": name},
                             "canonical": '{"board":"%s","kind":"genesis"}'
                             % name})
            return made
        self.assertIsNone(wb.foreign_record("new", journal("new")))
        self.assertEqual(wb.foreign_record("new", journal("new", "top")), 2)
        hidden = journal("new")
        hidden[0]["envelope"]["log"] = "new"
        self.assertEqual(wb.foreign_record("new", hidden), 1)
        hidden = journal("new")
        hidden[0]["canonical"] = '{"board":"top","kind":"genesis"}'
        self.assertEqual(wb.foreign_record("new", hidden), 1)

    def test_a_retry_copies_the_stored_opening_not_the_resubmitted_one(self):
        self.ok(self.child("west", own_log=True))
        stored = next(r for r in self.w._log("top").acts()
                      if r["envelope"]["board"] == "west")
        (self.root / "west" / "log.jsonl").unlink()
        env = {**stored["envelope"],
               "facets": {**stored["envelope"]["facets"],
                          "sensitivity": "public"},
               "recorder": "claude"}
        try:
            self.w.submit(env)
        except wb.EnvelopeError:
            pass
        for record in self.w._log("west").acts():
            self.assertEqual((record["envelope"]["facets"],
                              record["envelope"]["recorder"]),
                             (stored["envelope"]["facets"], "morgen"))

    def test_a_missing_parent_makes_nothing(self):
        with self.assertRaises(ps.ProvisionError):
            self.child("lost", parent="nowhere")
        self.assertEqual(self.logs(), ["top"])

    def test_each_board_has_its_own_owner(self):
        for name, own in (("drains", False), ("west", True)):
            self.ok(self.child(name, owner="claude", own_log=own))
            self.assertEqual(viewer_auth.board_owner(
                self.w.board(name).acts()), "claude")
        self.assertEqual(viewer_auth.board_owner(
            self.w.board("top").acts()), "morgen")

    def test_the_parent_owner_keeps_control(self):
        self.ok(self.child("theirs", owner="claude", own_log=True))
        self.ok(self.send("theirs", "morgen", {
            "c": SUSPEND, "kind": "suspend", "phase": "instant",
            "stratum": "enacted", "src": "test",
            "data": {"kernel": {"suspension_mode": "holding"},
                     "bridge": {}, "provenance": {}}}))


if __name__ == "__main__":
    unittest.main()


class BoardAddresses(unittest.TestCase):
    """Two lists of boards, each at its own address."""

    def test_no_address_is_handled_twice(self):
        source = (pathlib.Path(__file__).resolve().parents[1] / "app/server.py").read_text()
        for path in ("/api/writer/boards", "/api/writer/boards/tree"):
            self.assertEqual(source.count(f'if path == "{path}":'), 1, path)
