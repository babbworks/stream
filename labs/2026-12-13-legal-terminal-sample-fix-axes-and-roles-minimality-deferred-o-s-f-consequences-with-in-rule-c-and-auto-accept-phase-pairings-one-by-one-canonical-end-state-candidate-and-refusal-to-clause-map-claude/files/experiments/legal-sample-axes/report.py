"""Write legal-sample-axes-results.json and refusal-to-clause.csv: every number in the lab README comes from here.

Standard library only. Run from the repo root: python3 -I experiments/legal-sample-axes/report.py
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import sample_fix as sf  # noqa: E402
import coords_one_by_one as co  # noqa: E402
import refusal_map as rm  # noqa: E402
import axes_minimal as am  # noqa: E402
import deferred as df  # noqa: E402
import end_state_v2 as e2  # noqa: E402
import end_state as es  # noqa: E402

if __name__ == "__main__":
    checks = [dict(kernel=n, **e2.check(k)) for n, _d, k in es.vector_kernels()]
    out = {
        "1 sample fix and effect audit": sf.run(),
        "5a end-state candidate 2": {"vector kernels": len(checks), "all partition and determinism checks pass": all(all(v for kk, v in c.items() if kk != "kernel") for c in checks)},
        "4 phase coordinates one by one": co.run(),
        "5b refusal to clause": rm.build(),
        "5c init sketch codes against the map": rm.sketch_alignment(rm.build()),
        "2 axes": am.run(),
        "3 deferred consequences": df.run(),
    }
    (HERE / "legal-sample-axes-results.json").write_text(json.dumps(out, indent=1, sort_keys=True, default=str) + "\n", encoding="utf-8")
    (HERE / "refusal-to-clause.csv").write_text(rm.csv_text(out["5b refusal to clause"]), encoding="utf-8", newline="")
    print("wrote legal-sample-axes-results.json and refusal-to-clause.csv")
