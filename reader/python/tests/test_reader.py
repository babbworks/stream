import json
import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from stream01b import canon, header as hdr, names, views  # noqa: E402
from stream01b.kernel import Reader  # noqa: E402
from stream01b.vectors import VECTORS, run_vector  # noqa: E402


class Header(unittest.TestCase):
    def test_round_trip_random(self):
        rnd = random.Random(1)
        for _ in range(5000):
            h = hdr.Header(c=rnd.randrange(128), phase=rnd.choice(list(hdr.PHASES)),
                           roles=tuple(rnd.randrange(2) for _ in range(4)), estimate=rnd.randrange(2),
                           delta=rnd.randrange(1 << hdr.DELTA_BITS), change=rnd.randrange(2))
            self.assertEqual(hdr.decode(hdr.encode(h)), h)

    def test_overflow_refused(self):
        with self.assertRaises(hdr.HeaderError) as e:
            hdr.encode(hdr.Header(c=6, delta=1 << hdr.DELTA_BITS))
        self.assertEqual(e.exception.code, 302)

    def test_alphabet(self):
        self.assertEqual(len(hdr.ALPHABET), 64)
        self.assertEqual(hdr.encode(hdr.Header(c=0, phase="sample", roles=(0, 0, 0, 0))), "AAAAA")


class Canonical(unittest.TestCase):
    def test_rules(self):
        self.assertEqual(canon.loads_canonical('{"a":1,"b":"x"}'), {"a": 1, "b": "x"})
        for bad in ('{"b":1,"a":2}', '{"a": 1}', '{"a":1.5}', '{"a":1,"a":2}'):
            with self.assertRaises(Exception):
                canon.loads_canonical(bad)


class Names(unittest.TestCase):
    def test_names(self):
        self.assertEqual(names.canonical("acme", "book"), "book:acme")
        self.assertEqual(names.canonical("book:acme:ops", "thing"), "book:acme:ops")
        # CASE-01: kind prefix and local fold; case twins are one name.
        self.assertEqual(names.canonical("Book:Ops", "book"), "book:ops")
        self.assertEqual(names.canonical("book:Ops", "thing"), "book:ops")
        self.assertEqual(names.canonical("ACME", "book"), "book:acme")
        # Units are exact by position, never folded.
        self.assertEqual(names.canonical("EUR", "unit"), "unit:EUR")
        self.assertEqual(names.canonical("Unit:EUR", "book"), "unit:EUR")
        self.assertNotEqual(names.canonical("eur", "unit"),
                            names.canonical("EUR", "unit"))
        for bad in ("", "a b", "x\ty", "book:Åcme", "book:open",
                    "book:-ops", "book:ops-", "book:op.s"):
            with self.assertRaises(names.NameError_, msg=bad):
                names.split(bad)


class StartUp(unittest.TestCase):
    def test_trace_and_laws(self):
        r = Reader(policy_resolver=lambda h: None)
        evs = [e["ev"] for e in r.trace]
        for ev in ("descriptor.load", "descriptor.hash", "laws.moves.check", "laws.ops.check", "state.init"):
            self.assertIn(ev, evs)
        self.assertEqual(len(r.K), 64)


class Views(unittest.TestCase):
    def test_hold(self):
        h = hdr.Header(c=22, phase="instant", roles=(1, 1, 1, 1), delta=4000)
        self.assertEqual(views.compact(h), "to+pend i sokm d4000")
        self.assertEqual(views.set_a(h), "⌜◇→⌟")
        self.assertEqual(views.set_b(h), "⠖⡾")
        self.assertEqual(views.reading(h), "pending transfer")


class Behaviour(unittest.TestCase):
    """Cases not yet in the shared vectors."""
    def _log(self):
        from stream01b.vectors import _packs
        from stream01b import writer
        by_hash, by_placeholder = _packs()
        r = Reader(policy_resolver=by_hash.get)
        g = {"genesis": {"clock": "ntp", "log": "log:t", "policy": by_placeholder["<starter-profile>"],
                         "roots": ["actor:owner"], "seed": f"sha256:{r.K}", "time-unit": "1s", "tz": "UTC"},
             "rec": "actor:owner"}
        lines = [f"STREAM/1 kernel=sha256:{r.K}", writer.line_of(g)]
        def to(m, M=0, **kw):
            f = {"R": "to", "D": 0, "M": M, "phase": "instant", "stored": {"F": 0, "S": 0, "O": 0},
                 "rec": "actor:owner", "s": "book:ops", "o": "book:acme", "k": "EUR", "m": m}
            f.update(kw)
            return writer.line_of(f)
        return r, lines, to

    def test_retire_releases_a_hold(self):
        r, lines, to = self._log()
        intake = to("500.00", s="outside:EUR", o="book:ops")
        res = r.open(lines + [intake, to("100.00", M=1), to("100.00", M=1, retire=3)])
        self.assertTrue(all(x.accepted for x in res), [(x.code, x.reason) for x in res])
        self.assertEqual(sum(r.reserved.values()), 0)
        res2 = r.submit(to("100.00", M=1, retire=3))
        self.assertEqual(res2.code, 602)

    def test_refused_position_kept_on_replay(self):
        r, lines, to = self._log()
        lines = lines + [to("1.00")]
        res = r.open(lines)
        self.assertEqual((res[-1].pos, res[-1].code), (2, 703))
        r2, _, _ = self._log()
        res2 = r2.open(lines[:2] + ["STREAM/1 refused pos=2 digest=x code=703", to("500.00", s="outside:EUR", o="book:ops")])
        self.assertEqual(res2[-1].pos, 3)


class Vectors(unittest.TestCase):
    def test_all(self):
        for line in VECTORS.read_text().splitlines():
            v = json.loads(line)
            with self.subTest(v["id"]):
                failures, _, _ = run_vector(v)
                self.assertEqual(failures, [])


if __name__ == "__main__":
    unittest.main()
