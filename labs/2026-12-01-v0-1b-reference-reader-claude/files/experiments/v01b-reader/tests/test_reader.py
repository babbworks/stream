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
        self.assertEqual(names.canonical("Book:Ops", "book"), "book:Book:Ops")  # not a kind prefix
        for bad in ("", "a b", "x\ty"):
            with self.assertRaises(names.NameError_):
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


class Vectors(unittest.TestCase):
    def test_all(self):
        for line in VECTORS.read_text().splitlines():
            v = json.loads(line)
            with self.subTest(v["id"]):
                failures, _, _ = run_vector(v)
                self.assertEqual(failures, [])


if __name__ == "__main__":
    unittest.main()
