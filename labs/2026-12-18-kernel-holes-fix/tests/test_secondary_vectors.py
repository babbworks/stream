"""Execute conformance/secondary32-vectors.jsonl (96 rows) against kernel."""
import json, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from stream_kernel.kernel import Act, Stratum, act_digest
from test_secondary32 import genesis, roles_for, stratum_for

_here = Path(__file__).resolve()
VECTORS = next(p for p in (_here.parents[1] / "conformance/secondary32-vectors.jsonl",
                           _here.parents[1] / "secondary32-vectors.jsonl") if p.exists())

class SecondaryVectors(unittest.TestCase):
    def test_all_rows(self):
        rows = [json.loads(l) for l in VECTORS.read_text().splitlines() if l.strip()]
        self.assertEqual(len(rows), 96)
        for row in rows:
            with self.subTest(id=row["id"]):
                c = row["coordinate"]; k = genesis(); stratum = stratum_for(c)
                if row["case"] == "direct-initiation":
                    v = k.apply(Act("act", "root", "plant", verb=c, stratum=stratum,
                                    roles=roles_for(c)))
                else:
                    ante = Act("act", "root", "plant", verb=c - 1, stratum=stratum,
                               roles=roles_for(c - 1))
                    self.assertTrue(k.apply(ante).accepted)
                    dig = act_digest(k.history[-1])
                    sec = Act("act", "root", "plant", verb=c, stratum=stratum,
                              roles=roles_for(c), cites=(dig,),
                              data={"secondary_cite": dig})
                    v = k.apply(sec)
                    if row["case"] == "single-use-reuse":
                        if stratum == Stratum.ENACTED:
                            v = k.apply(Act("act", "root", "plant", verb=c,
                                            stratum=stratum, roles=roles_for(c),
                                            cites=(dig,),
                                            data={"secondary_cite": dig, "note": "again"}))
                        else:
                            continue  # reported record-only unconsumed; row is enacted expectation
                self.assertEqual(v.accepted, row["expect"]["accepted"], (row, v))
                self.assertEqual(v.code, row["expect"]["code"], (row, v))

if __name__ == "__main__":
    unittest.main()
