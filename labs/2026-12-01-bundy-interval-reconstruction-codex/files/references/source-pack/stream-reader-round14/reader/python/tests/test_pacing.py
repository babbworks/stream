import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from stream01b.logfile import LogFile  # noqa: E402
from stream01b.pacing import PacedOpening  # noqa: E402


class Pacing(unittest.TestCase):
    def test_paced_equals_unpaced(self):
        with tempfile.TemporaryDirectory() as d:
            log = LogFile(Path(d) / "p.log")
            log.init("actor:owner", t0=1000)
            log.append([{"R": "to", "D": 0, "M": 0, "phase": "instant", "rec": "actor:owner",
                         "s": "outside:EUR", "o": "book:ops", "k": "EUR", "m": "10.00"}])
            log.append([{"R": "to", "D": 0, "M": 1, "phase": "instant", "rec": "actor:owner",
                         "s": "book:ops", "o": "book:a", "k": "EUR", "m": "4.00"}])
            plain, _ = log.reader()
            p = PacedOpening(log)
            p.start()
            events = []
            while True:
                ev = p.next_event()
                if ev.get("done") or ev.get("ev") == "done":
                    break
                events.append(ev["ev"])
            self.assertEqual(events[0], "descriptor.load")
            self.assertIn("genesis", events)
            self.assertEqual(p.reader.books, plain.books)
            self.assertEqual(p.reader.reserved, plain.reserved)
            self.assertEqual([e["ev"] for e in plain.trace], events)


if __name__ == "__main__":
    unittest.main()
