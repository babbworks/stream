"""Write fbit-monotonicity-results.json: every number in the lab README comes from here.

Standard library only. Run from the repo root: python3 -I experiments/fbit-variants/report.py
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import fbit_classify as fc  # noqa: E402
import fbit_attacks as fa  # noqa: E402
import monotone_probe as mp  # noqa: E402
import invariance_audit as ia  # noqa: E402
import survey_f as sf  # noqa: E402

if __name__ == "__main__":
    counts, detail = fc.measure()
    kernel_rows, board_rows = fa.run_all()
    cells, examples, stats = mp.collect()
    summ = mp.summarise(cells)
    survey = {n: {" | ".join(k): v for k, v in sorted(t.items())} for n, t in sf.crosstab(sf.collect()).items()}
    out = {
        "f_variants": {"counts": counts, "divergent entries": {v: {s: len(r) for s, r in d.items()} for v, d in detail.items()}},
        "f_survey": survey,
        "f_attacks_kernel": kernel_rows,
        "f_attacks_board": board_rows,
        "monotonicity": {"accepted entries counted": dict(stats), "chain-state automaton": mp.automaton_check(),
                         "projections": {n: {"counts": dict(s["counts"]), "breaks": s["breaks"]} for n, s in summ.items()},
                         "examples": {" | ".join(k): v for k, v in examples.items()}},
        "invariance": ia.audit(),
    }
    (HERE / "fbit-monotonicity-results.json").write_text(json.dumps(out, indent=1, sort_keys=True, default=str) + "\n", encoding="utf-8")
    print("wrote", HERE / "fbit-monotonicity-results.json")
