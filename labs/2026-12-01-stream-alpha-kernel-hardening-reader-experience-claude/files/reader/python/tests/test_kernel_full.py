"""The parts of the kernel beyond the shared vectors: framing, time, packs,
issuers, every evidence kind, grant chains, batches, absences."""
import sys
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from stream01b.logfile import LogFile  # noqa: E402
from stream01b.header import Header  # noqa: E402
from stream01b.kernel import EVIDENCE_CONTRACTS, LogError  # noqa: E402

OWN = "actor:owner"


def to(s, o, m, **kw):
    f = {"R": "to", "D": 0, "M": 0, "phase": "instant", "rec": OWN, "s": s, "o": o, "k": "EUR", "m": m}
    f.update(kw)
    return f


def may(holder, over, actions, **kw):
    f = {"R": "may", "D": 0, "M": 0, "phase": "instant", "rec": OWN, "s": holder, "o": over, "k": actions}
    f.update(kw)
    return f


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.log = LogFile(Path(self.tmp.name) / "t.log")
        self.log.init(OWN, log_name="log:t", t0=1_000_000)
        self.ok(to("outside:EUR", "book:ops", "500.00"))

    def tearDown(self):
        self.tmp.cleanup()

    def add(self, *fields):
        return self.log.append(list(fields))

    def ok(self, *fields):
        res = self.add(*fields)
        for r in res:
            self.assertTrue(r.accepted, f"{r.code} {r.reason}")
        return res

    def refused(self, code, *fields):
        res = self.add(*fields)
        self.assertFalse(res[-1].accepted)
        self.assertEqual(res[-1].code, code, res[-1].reason)
        return res

    def state(self):
        return self.log.reader()[0]


class Framing(Base):
    def test_seal_and_segment(self):
        self.log.seal()
        self.ok(to("book:ops", "book:acme", "1.00"))
        r = self.state()
        self.assertEqual(len(r.seals), 1)
        self.assertEqual(r.segment, 2)

    def test_tamper_is_caught(self):
        self.log.seal()
        text = self.log.path.read_text().replace('"500.00"', '"900.00"')
        self.log.path.write_text(text)
        with self.assertRaises(LogError) as e:
            self.log.reader()
        self.assertEqual(e.exception.code, 201)

    def test_refused_positions_survive_replay(self):
        self.refused(703, to("book:ops", "book:acme", "9999.00"))
        res = self.ok(to("book:ops", "book:acme", "1.00"))
        self.assertEqual(res[0].pos, 4)
        r = self.state()
        self.assertIn(3, r.refusals)


class Time(Base):
    def test_validity_window(self):
        self.ok(may("actor:alice", "log:t", ["record"]))
        self.ok(may("actor:alice", "book:ops", [14], m="50.00", valid={"until": 1_000_100}))
        self.ok(to("book:ops", "book:alice", "10.00", rec="actor:alice"))
        self.log.anchor(1_000_200)
        self.refused(705, to("book:ops", "book:alice", "10.00", rec="actor:alice"))


class Packs(Base):
    def test_tighten_alias_invalid(self):
        h = self.log.bind({"pack": "house", "policy": {"births.objects": "declare-first"},
                           "aliases": {"unit:€": "unit:EUR"}, "invalid": [[2, "sample"]]}, OWN)
        self.assertTrue(h.startswith("sha256:"))
        self.ok(to("book:ops", "book:acme", "5.00", k="€"))
        self.assertEqual(self.state().balances()["book:acme/EUR"], Decimal("5.00"))
        self.refused(401, {"R": "is", "D": 0, "M": 0, "phase": "instant", "rec": OWN, "s": "mug", "o": "colour", "m": "red"})

    def test_loosen_refused(self):
        self.log.bind({"pack": "strict", "policy": {"births.objects": "declare-first"}}, OWN)
        from stream01b.kernel import Refusal
        with self.assertRaises(Refusal) as e:
            self.log.bind({"pack": "loose", "policy": {"births.objects": "allow"}}, OWN)
        self.assertEqual(e.exception.code, 801)

    def test_invalid_fact_form(self):
        self.log.bind({"pack": "wb", "invalid": [[6, "sample"]]}, OWN)
        self.refused(700, to("book:ops", "book:acme", "1.00", phase="sample"))


class Issuer(Base):
    def test_declared_issuer_may_go_negative(self):
        self.refused(703, to("book:credits", "book:ops", "10.00"))
        self.ok({"R": "is", "D": 0, "M": 0, "phase": "instant", "rec": OWN, "s": "book:credits", "o": "issuer", "m": "true"})
        self.ok(to("book:credits", "book:ops", "10.00"))
        self.assertEqual(self.state().balances()["book:credits/EUR"], Decimal("-10.00"))


class EvidencePositions(unittest.TestCase):
    def test_overlap_with_the_continuation_monoid(self):
        positions = [Header(c) for c in range(128)]
        overlaps = {kind: set() for kind in EVIDENCE_CONTRACTS}
        for cited in positions:
            for citing in positions:
                changed = cited.c ^ citing.c
                if changed & ~0b0011001 or (not cited.M and citing.M):
                    continue
                # For one target shared by cites and ev, settle requires a 1 → 0 M change.
                link = "settle" if cited.M and not citing.M else "other continuation"
                for kind, contract in EVIDENCE_CONTRACTS.items():
                    for phase in ("instant", "begin"):
                        if contract.matches(citing, Header(cited.c, phase), link):
                            overlaps[kind].add((cited.c, citing.c))

        self.assertEqual({kind: len(pairs) for kind, pairs in overlaps.items()}, {
            "records": 0, "actuates": 0, "anticipates": 0,
            "realises": 128, "under": 192,
        })


class Evidence(Base):
    def test_actuates(self):
        self.ok(to("book:ops", "book:acme", "20.00", M=1))                    # 3: intent (hold)
        self.ok(to("book:ops", "book:acme", "20.00", src="bank", ev={"actuates": [3]}, outcome="completed"))
        self.refused(611, to("book:ops", "book:acme", "20.00", src="bank", ev={"actuates": [3]}, outcome="completed"))

    def test_anticipates(self):
        self.ok(to("book:ops", "book:acme", "20.00", M=1, ev={"anticipates": [2]}, model="flat", horizon="30d"))
        self.refused(610, to("book:ops", "book:acme", "20.00", M=1, ev={"anticipates": [2]}))

    def test_realises(self):
        self.ok(to("book:ops", "book:acme", "20.00", M=1))                    # 3 hold
        self.ok(to("book:ops", "book:acme", "20.00", src="bank"))             # 4 observation
        self.ok(to("book:ops", "book:acme", "20.00", cites=3, ev={"realises": [4]}))

    def test_realises_can_share_the_settlement_target(self):
        fields = to("book:ops", "book:acme", "20.00", src="bank")
        pending = self.ok(dict(fields, M=1))[0].pos
        result = self.ok(dict(fields, cites=pending, ev={"realises": [pending]}))[0]
        self.assertEqual(result.link, "settle")
        self.assertEqual(self.state().items[pending].state, "settled")

    def test_under_can_share_the_continuation_target(self):
        fields = may(OWN, "book:ops", ["grant"])
        grant = self.ok(fields)[0].pos
        result = self.ok(dict(fields, cites=grant, ev={"under": [grant]}))[0]
        self.assertEqual(result.link, "same act")
        self.assertEqual([g["pos"] for g in self.state().grants], [grant, result.pos])

    def test_under_with_uses(self):
        self.ok(may("actor:alice", "log:t", ["record"]))                     # 3
        self.ok(may("actor:alice", "book:ops", [14], uses=1))               # 4
        self.ok(to("book:ops", "book:alice", "1.00", rec="actor:alice", ev={"under": [4]}))
        self.refused(705, to("book:ops", "book:alice", "1.00", rec="actor:alice"))

    def test_records_adjust(self):
        self.ok(to("outside:EUR", "book:ops", "100.00", src="bank"))           # 3 reported
        self.refused(610, to("outside:EUR", "book:ops", "99.00", ev={"records": [3]}))
        self.ok(to("outside:EUR", "book:ops", "99.00", ev={"records": [3]}, adjust=True, reason="fee"))


class Chains(Base):
    def test_revoking_a_parent_ends_the_child(self):
        self.ok(may("actor:alice", "log:t", ["record"]))                     # 3
        self.ok(may("actor:bob", "log:t", ["record"]))                       # 4
        self.ok(may("actor:alice", "book:ops", [14, 12], m="100.00"))       # 5 alice may pull and grant
        self.ok(may("actor:bob", "book:ops", [14], m="50.00", rec="actor:alice"))   # 6 alice -> bob
        self.ok(to("book:ops", "book:bob", "5.00", rec="actor:bob"))
        self.ok(may("actor:alice", "book:ops", [14, 12], D=1, cites=5, m="100.00"))  # revoke 5
        self.refused(705, to("book:ops", "book:bob", "5.00", rec="actor:bob"))


class Security(Base):
    def test_no_self_grant_over_anothers_book(self):
        self.ok(may("actor:alice", "log:t", ["record"]))
        self.refused(705, may("actor:alice", "book:ops", [14], rec="actor:alice"))

    def test_no_joining_anothers_boundary(self):
        self.ok(may("actor:alice", "log:t", ["record"]))
        self.ok({"R": "in", "D": 0, "M": 0, "phase": "instant", "rec": OWN, "s": "doc-1", "o": "team:core"})
        self.refused(705, {"R": "in", "D": 0, "M": 0, "phase": "instant", "rec": "actor:alice", "s": "note-9", "o": "team:core"})

    def test_only_granter_owner_or_root_revokes(self):
        self.ok(may("actor:alice", "log:t", ["record"]))                      # 3
        self.ok(may("actor:bob", "log:t", ["record"]))                        # 4
        self.ok(may("actor:bob", "book:ops", [14], m="10.00"))               # 5
        self.refused(705, may("actor:bob", "book:ops", [14], D=1, cites=5, m="10.00", rec="actor:alice"))

    def test_no_retiring_anothers_item(self):
        self.ok(may("actor:alice", "log:t", ["record"]))                                  # 3
        self.ok(to("book:ops", "book:acme", "50.00", M=1))                                # 4: owner's hold
        self.refused(601, to("book:alice", "book:acme", "50.00", M=1, retire=4, rec="actor:alice"))
        self.refused(601, to("book:ops", "book:acme", "50.00", M=1, retire=4, rec="actor:alice"))  # O differs, so the position does
        self.ok(to("book:ops", "book:acme", "50.00", M=1, retire=4, reason="cancelled"))

    def test_undo_must_match_the_cited_entry(self):
        self.ok(to("book:ops", "book:acme", "100.00"))                                     # 3
        self.refused(601, to("book:ops", "book:other", "100.00", D=1, cites=3))

    def test_settle_must_match_the_hold(self):
        self.ok(to("book:ops", "book:acme", "50.00", M=1))                                 # 3
        self.refused(601, to("book:ops", "book:acme", "500.00", cites=3))
        self.refused(601, to("book:ops", "book:elsewhere", "50.00", cites=3))

    def test_reversing_needs_authority_over_the_debited_book(self):
        self.ok(may("actor:alice", "log:t", ["record"]))                                   # 3
        self.ok(may("actor:alice", "book:ops", [14, 15]))                                  # 4 alice may pay from / reverse on ops
        self.ok(to("book:ops", "book:acme", "1.00"))                                       # 5 acme is born the owner's
        self.ok(to("book:ops", "book:acme", "10.00", rec="actor:alice"))                   # 6 alice pays acme (owner's book)
        self.refused(705, to("book:ops", "book:acme", "10.00", D=1, cites=6, rec="actor:alice"))

    def test_only_root_declares_issuer(self):
        self.ok(may("actor:alice", "log:t", ["record"]))
        self.refused(705, {"R": "is", "D": 0, "M": 0, "phase": "instant", "rec": "actor:alice", "s": "book:mint", "o": "issuer", "m": "true"})

    def test_regrant_needs_delegation_and_is_capped(self):
        self.ok(may("actor:alice", "log:t", ["record"]))                                   # 3
        self.ok(may("actor:bob", "log:t", ["record"]))                                     # 4
        self.ok(may("actor:alice", "book:ops", [14], m="100.00", uses=3))                  # 5 no delegation right
        self.refused(707, may("actor:bob", "book:ops", [14], m="10.00", uses=1, rec="actor:alice"))
        self.ok(may("actor:carol", "log:t", ["record"]))                                   # 7
        self.ok(may("actor:carol", "book:ops", [12, 14], m="100.00", uses=2))              # 8 may delegate, 2 uses
        self.refused(707, may("actor:bob", "book:ops", [14], m="10.00", uses=5, rec="actor:carol"))
        self.refused(707, may("actor:bob", "book:ops", [14], m="10.00", rec="actor:carol"))
        self.ok(may("actor:bob", "book:ops", [14], m="10.00", uses=1, rec="actor:carol"))   # carves 1 of carol's 2
        self.ok(may("actor:dan", "log:t", ["record"]))
        self.ok(may("actor:dan", "book:ops", [14], m="10.00", uses=1, rec="actor:carol"))   # carves the last one
        self.refused(705, may("actor:erin", "book:ops", [14], m="10.00", uses=1, rec="actor:carol"))   # carol's grant is used up
        self.refused(704, may("actor:dan", "book:ops", [14], uses=-1))

    def test_reversal_under_a_grant_spends_a_use(self):
        self.ok(may("actor:alice", "log:t", ["record"]))                                   # 3
        self.ok(to("book:ops", "book:acme", "1.00"))                                       # 4 acme is the owner's
        self.ok(may("actor:alice", "book:ops", [14, 15]))                                  # 5
        self.ok(may("actor:alice", "book:acme", ["pull"], m="100.00", uses=1))             # 6 one pull from acme
        self.ok(to("book:ops", "book:acme", "10.00", rec="actor:alice"))                   # 7
        self.ok(to("book:ops", "book:acme", "10.00", rec="actor:alice"))                   # 8
        self.ok(to("book:ops", "book:acme", "10.00", D=1, cites=7, rec="actor:alice"))     # spends the use
        self.refused(705, to("book:ops", "book:acme", "10.00", D=1, cites=8, rec="actor:alice"))

    def test_time_cannot_go_backwards(self):
        self.log.anchor(500)
        with self.assertRaises(LogError) as e:
            self.log.reader()
        self.assertEqual(e.exception.code, 203)

    def test_window_needs_time(self):
        with tempfile.TemporaryDirectory() as d:
            log = LogFile(Path(d) / "n.log")
            log.init(OWN, log_name="log:n")                                   # no time anchor
            log.append([to("outside:EUR", "book:ops", "5.00")])
            log.append([may("actor:alice", "log:n", ["record"])])
            log.append([may("actor:alice", "book:ops", [14], valid={"until": 9_999_999_999})])
            res = log.append([to("book:ops", "book:alice", "1.00", rec="actor:alice")])
            self.assertEqual(res[0].code, 705)


class Batches(Base):
    def test_all_or_nothing(self):
        self.ok(to("book:ops", "book:acme", "100.00", batch="x1"), to("book:acme", "book:ops", "40.00", batch="x1"))
        res = self.add(to("book:ops", "book:acme", "10.00", batch="x2"), to("book:ops", "book:acme", "9999.00", batch="x2"))
        self.assertTrue(all(not r.accepted for r in res))
        b = self.state().balances()
        self.assertEqual(b["book:acme/EUR"], Decimal("60.00"))


class Absence(Base):
    def test_unknown_value(self):
        self.ok({"R": "is", "D": 0, "M": 0, "phase": "instant", "rec": OWN, "s": "mug", "o": "colour",
                 "absent": {"m": "unknown"}})
        r = self.state()
        self.assertEqual(r.reg["auth"][("thing:mug", "thing:colour")], {"absent": "unknown"})


class Compose(Base):
    def test_stored_bits_filled_in(self):
        self.ok(may("actor:alice", "log:t", ["record"]))
        res = self.ok(to("book:ops", "book:acme", "1.00"))
        self.assertEqual(res[0].c, 6)
        prev = self.log.preview([may("actor:alice", "book:ops", [6])])
        self.assertEqual(prev[0]["c"], 12)


if __name__ == "__main__":
    unittest.main()
