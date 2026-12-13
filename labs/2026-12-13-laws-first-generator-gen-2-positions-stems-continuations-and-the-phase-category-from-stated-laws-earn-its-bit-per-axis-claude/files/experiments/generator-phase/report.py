"""Write generator-phase-results.json: every number in the lab README comes from here.

Standard library only. Run from the repo root: python3 -I experiments/generator-phase/report.py
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen2  # noqa: E402
import phase_laws as pl  # noqa: E402
import phase_vs_legal as pv  # noqa: E402
import settle_vs_draft as sd  # noqa: E402
import earn_o64 as eo  # noqa: E402

if __name__ == "__main__":
    g, _, _ = gen2.run()
    p, maps, table = pl.run()
    recs, changes = pv.collect()
    rows = eo.measure()
    out = {
        "generator": g,
        "settling against the draft table": sd.compare(),
        "phase laws": p,
        "phase against Legal() and v0.1c": dict(pv.analyse(recs, changes), **{"sample on a terminal item (alpha 8.3 rule 5), probe buckets": pv.sample_on_terminal_correction()}),
        "earn-its-bit": {"summary": eo.summary(rows), "dead positions": eo.dead_prediction(rows), "axis earn at the act": eo.axis_earn(rows),
                         "S witness (two acts)": eo.s_witness(), "rows": rows},
    }
    (HERE / "generator-phase-results.json").write_text(json.dumps(out, indent=1, sort_keys=True, default=str) + "\n", encoding="utf-8")
    (HERE / "phase-composition.csv").write_text(pl.composition_csv(sorted(maps), table), encoding="utf-8", newline="")
    print("wrote generator-phase-results.json and phase-composition.csv")
