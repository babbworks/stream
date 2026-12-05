"""Lab experiment: 12-bit delta + two parity bits in the short header, an 18-bit delta in the extended one."""
import itertools
import random
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from stream01b import header as hdr  # noqa: E402
from stream01b.logfile import LogFile  # noqa: E402

OWN = "actor:owner"


def _flip(text, bit_positions):
    bits = []
    for ch in text:
        bits += [(hdr.INDEX[ch] >> (5 - i)) & 1 for i in range(6)]
    for p in bit_positions:
        bits[p] ^= 1
    return "".join(hdr.ALPHABET[int("".join(map(str, bits[i:i + 6])), 2)] for i in range(0, len(bits), 6))


def _rejected(text):
    try:
        hdr.decode(text)
    except hdr.HeaderError as e:
        return e.code == 300
    return False


class Ranges(unittest.TestCase):
    def test_boundaries(self):
        self.assertEqual(len(hdr.encode(hdr.Header(c=6, delta=4095))), 5)
        with self.assertRaises(hdr.HeaderError) as e:
            hdr.encode(hdr.Header(c=6, delta=4096))
        self.assertEqual(e.exception.code, 302)
        self.assertEqual(hdr.decode(hdr.encode(hdr.Header(c=6, delta=4096, extended=1))).delta, 4096)
        self.assertEqual(hdr.decode(hdr.encode(hdr.Header(c=6, delta=262143, extended=1))).delta, 262143)
        with self.assertRaises(hdr.HeaderError) as e:
            hdr.encode(hdr.Header(c=6, delta=262144, extended=1))
        self.assertEqual(e.exception.code, 302)

    def test_lengths(self):
        self.assertEqual(hdr.header_length(hdr.encode(hdr.Header(c=6))), 5)
        self.assertEqual(hdr.header_length(hdr.encode(hdr.Header(c=6, extended=1))), 11)


class Damage(unittest.TestCase):
    base = hdr.Header(c=77, phase="end", roles=(1, 0, 1, 0), estimate=1, delta=3000, change=1)

    def test_every_single_bit_flip_is_caught(self):
        text = hdr.encode(self.base)
        self.assertEqual(sum(_rejected(_flip(text, [i])) for i in range(30)), 30)

    def test_two_bit_flips(self):
        text = hdr.encode(self.base)
        pairs = list(itertools.combinations(range(30), 2))
        caught = sum(_rejected(_flip(text, p)) for p in pairs)
        # parity alone catches 225 of 435; the reader catches 14 more because a flipped
        # extended-follows bit (bit 8) also disagrees with the header's length
        self.assertEqual((caught, len(pairs)), (239, 435))

    def test_symbol_replacement(self):
        text = hdr.encode(self.base)
        caught = total = 0
        for pos in range(5):
            for ch in hdr.ALPHABET:
                if ch == text[pos]:
                    continue
                total += 1
                caught += _rejected(text[:pos] + ch + text[pos + 1:])
        # parity alone catches 240 of 315; 8 more disagree with the length through bit 8
        self.assertEqual((caught, total), (248, 315))

    def test_extended_fold_catches_every_symbol_change(self):
        text = hdr.encode(hdr.Header(c=77, delta=200000, extended=1, absence=(0, 2, 0, 3), index=1234))
        self.assertEqual(len(text), 11)
        for pos in range(11):
            for ch in hdr.ALPHABET:
                if ch != text[pos]:
                    self.assertTrue(_rejected(text[:pos] + ch + text[pos + 1:]), (pos, ch))


class AuthorityClock(unittest.TestCase):
    """F3: the clock that grant windows read advances by each line's own delta, chosen by the recorder."""

    def _log(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        log = LogFile(Path(tmp.name) / "t.log")
        log.init(OWN, log_name="log:t", t0=1_000_000)
        return log

    def _to(self, **kw):
        f = {"R": "to", "D": 0, "M": 0, "phase": "instant", "rec": OWN, "s": "outside:EUR", "o": "book:ops", "k": "EUR", "m": "1.00"}
        f.update(kw)
        return f

    def test_one_line_can_push_log_time_this_far(self):
        log = self._log()
        log.append([self._to()])
        r, _ = log.reader()
        before = r.time
        log.append([self._to(delta=262143)])        # one line, 72.8 hours at the 1 s unit
        r, _ = log.reader()
        self.assertEqual(r.time - before, 262143)
        self.assertGreater(262143, 16383 * 4)        # more than four times the 14-bit reach (16,383 s)


if __name__ == "__main__":
    unittest.main()
