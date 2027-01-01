"""D1: awaiting-me fold (owner-verified only) and snapshot head freshness.

Run: python3 -m unittest discover -s kernel/v0.1c/tests -p 'test_board_awaiting.py'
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

APP = pathlib.Path(__file__).resolve().parents[1] / "app"
sys.path.insert(0, str(APP))
import board_index  # noqa: E402
import bonjour_identity as bi  # noqa: E402
import seed_demo  # noqa: E402
import viewer_auth  # noqa: E402

spec = importlib.util.spec_from_file_location("reader_app_awaiting", APP / "server.py")
server = importlib.util.module_from_spec(spec)
spec.loader.exec_module(server)

OWNER_SEED, ADA_SEED = bytes.fromhex("11" * 32), bytes.fromhex("22" * 32)
BOARD = "babb-work"


def claim(board=BOARD, principal="morgen", seed=OWNER_SEED, operator=None):
    env = viewer_auth.make_viewer_envelope(board, principal, "board-read", {"board": board},
                                           request_key=f"viewer-{principal}")
    now = int(time.time())
    env["identity"] = bi.make_claim(env, operator=operator or principal, agent=None,
                                    operator_stance=env["operator_stance"], scope_pin=env["scope_pin"],
                                    session_id="s", issued_at=now - 60, expires_at=now + 600,
                                    os_uid=1000, secret_seed=seed)
    return env


class Awaiting(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls._keys = os.environ.get("STREAM_BONJOUR_TRUSTED_KEYS")
        os.environ["STREAM_BONJOUR_TRUSTED_KEYS"] = (
            f"morgen={bi.public_key_hex(OWNER_SEED)},ada={bi.public_key_hex(ADA_SEED)}")
        cls.app = server.App(cls.tmp.name)
        cls.app.port = 8765
        cls.post("/api/writer/provision", {"board": BOARD, "owner": "morgen"})
        for slug, agent, stage in (("done", "claude", "joined"), ("owed", "codex", "returned"),
                                   ("fresh", "muse", "assigned")):
            seed_demo._dispatch_loop(cls.app.writer, BOARD, slug, agent, stage)

    @classmethod
    def tearDownClass(cls):
        if cls._keys is None:
            os.environ.pop("STREAM_BONJOUR_TRUSTED_KEYS", None)
        else:
            os.environ["STREAM_BONJOUR_TRUSTED_KEYS"] = cls._keys
        cls.tmp.cleanup()

    @classmethod
    def post(cls, path, body):
        raw = json.dumps(body).encode()
        h = server.handler(cls.app).__new__(server.handler(cls.app))
        h.headers = {"Host": "127.0.0.1:8765", "Content-Length": str(len(raw)),
                     "X-Stream-Token": cls.app.token, "Content-Type": "application/json"}
        h.command, h.path, h.rfile, out = "POST", path, io.BytesIO(raw), {}
        h.send_data = lambda status, payload, content_type="": out.update(s=status, b=payload)
        h.do_POST()
        return out["s"], json.loads(json.dumps(out["b"]))

    def row(self, claims):
        status, body = self.post("/api/writer/boards/awaiting", {"claims": claims})
        self.assertEqual(status, 200, body)
        return next(b for b in body["boards"] if b["name"] == BOARD)

    def test_unauthenticated_is_unverified_not_empty(self):
        row = self.row({})
        self.assertEqual((row["status"], row["reason"], row["items"]),
                         ("unverified", "viewer-unauthenticated", []))

    def test_wrong_owner_or_unsigned_is_refused_not_empty(self):
        self.assertEqual(self.row({BOARD: claim(principal="ada", seed=ADA_SEED)})["status"], "refused")
        env = claim(); env.pop("identity")
        self.assertEqual(self.row({BOARD: env})["status"], "refused")

    def test_verified_owner_sees_only_undecided_returns(self):
        row = self.row({BOARD: claim()})
        self.assertEqual(row["status"], "verified")
        self.assertEqual([i["slug"] for i in row["items"]], ["owed"])
        self.assertEqual(row["items"][0]["assignee"], "codex")
        self.assertTrue(row["items"][0]["return_visible"])

    def test_latest_return_predominates_and_hidden_slug_withheld(self):
        records = self.app.writer.board(BOARD).acts()
        owed = awaiting_for(records, visible=set())
        self.assertEqual(len(owed), 1)
        self.assertIsNone(owed[0]["slug"])
        self.assertFalse(owed[0]["return_visible"])

    def test_freshness_current_stale_missing_and_no_traversal(self):
        head = board_index.discover(self.app.workspace)["boards"][0]["chain"]["head"]
        ask = lambda heads: self.post("/api/writer/boards/freshness", {"heads": heads})[1]["boards"]
        self.assertEqual(ask({BOARD: head})[BOARD]["status"], "current")
        status, body = self.post("/api/questions/capture", {"board": BOARD, "principal": "morgen",
            "text": "late public question", "topic": "stream", "sensitivity": "public",
            "request_key": "q-late"})
        self.assertEqual(body["status"], "accepted", body)
        got = ask({BOARD: head, "../etc": head, "absent": head})
        self.assertEqual(got[BOARD]["status"], "stale")
        self.assertNotEqual(got[BOARD]["head"], head)
        self.assertEqual(got["../etc"]["status"], "missing")
        self.assertEqual(got["absent"]["status"], "missing")


def awaiting_for(records, visible):
    return board_index.awaiting_review(records, visible)


if __name__ == "__main__":
    unittest.main()


class ReviewAuthority(unittest.TestCase):
    def rec(self, pos, k, principal, cites=(), digest=None):
        return {'position': pos, 'act_digest': digest or f'sha256:{pos:064d}',
                'envelope': {'principal': principal, 'act': {**({'kind': 'genesis'} if k == 'genesis' else {}), 'k': k, 'cites': [c.removeprefix('sha256:') for c in cites],
                             'data': {'kernel': {'owner': 'morgen'}} if k == 'genesis' else {}}}}

    def test_only_owner_review_by_non_author_decides_and_kind_is_folded(self):
        g = self.rec(1, 'genesis', 'morgen'); d = self.rec(2, 'dispatch', 'morgen')
        r = self.rec(3, 'Return', 'codex', [d['act_digest']])
        vis = {x['act_digest'] for x in (g, d, r)}
        stranger = self.rec(4, 'review', 'ada', [r['act_digest']])
        self.assertEqual(len(board_index.awaiting_review([g, d, r, stranger], vis)), 1)
        owner = self.rec(5, 'review', 'morgen', [r['act_digest']])
        self.assertEqual(board_index.awaiting_review([g, d, r, stranger, owner], vis), [])
        self_return = self.rec(6, 'return', 'morgen', [d['act_digest']])
        selfrev = self.rec(7, 'review', 'morgen', [self_return['act_digest']])
        self.assertEqual(len(board_index.awaiting_review([g, d, self_return, selfrev], vis)), 1)

    def test_stranger_return_cannot_displace_assignee_return_and_multi_cite_is_ambiguous(self):
        g = self.rec(1, 'genesis', 'morgen')
        d = self.rec(2, 'dispatch', 'morgen'); d['envelope']['act']['data'] = {'bridge': {'dispatch': {'assignee': 'codex', 'slug': 's'}}}
        real = self.rec(3, 'return', 'codex', [d['act_digest']])
        fake = self.rec(4, 'return', 'ada', [d['act_digest']])
        vis = {x['act_digest'] for x in (g, d, real, fake)}
        owner = self.rec(5, 'review', 'morgen', [real['act_digest']])
        got = board_index.awaiting_review([g, d, real, fake, owner], vis)
        self.assertEqual([i['return_position'] for i in got], [4])
        d2 = self.rec(6, 'dispatch', 'morgen')
        multi = self.rec(7, 'return', 'codex', [d['act_digest'], d2['act_digest']])
        got = board_index.awaiting_review([g, d, d2, multi], vis | {d2['act_digest'], multi['act_digest']})
        self.assertEqual([i['return_position'] for i in got], [7])

    def test_lone_stranger_return_is_not_bound_and_malformed_dispatch_data_is_tolerated(self):
        g = self.rec(1, 'genesis', 'morgen')
        d = self.rec(2, 'dispatch', 'morgen'); d['envelope']['act']['data'] = {'bridge': {'dispatch': {'assignee': 'codex', 'slug': 's'}}}
        fake = self.rec(3, 'return', 'ada', [d['act_digest']])
        vis = {x['act_digest'] for x in (g, d, fake)}
        got = board_index.awaiting_review([g, d, fake], vis)
        self.assertEqual((got[0]['return_position'], got[0]['returned_by']), (3, 'ada'))
        bad = self.rec(4, 'dispatch', 'morgen'); bad['envelope']['act']['data'] = {'bridge': 'x'}
        ret = self.rec(5, 'return', 'codex', [bad['act_digest']])
        got = board_index.awaiting_review([g, bad, ret], {g['act_digest'], bad['act_digest'], ret['act_digest']})
        self.assertEqual(len(got), 1)
