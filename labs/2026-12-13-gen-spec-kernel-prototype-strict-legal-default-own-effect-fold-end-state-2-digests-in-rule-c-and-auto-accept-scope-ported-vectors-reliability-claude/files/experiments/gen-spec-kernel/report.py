"""Write gen-spec-kernel-results.json, refusal-families.csv: every number in the lab README comes from here.

Standard library only. Run from the repo root: python3 -I experiments/gen-spec-kernel/report.py
"""
import collections
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import strict_report as sr  # noqa: E402
import vectors_port as vp  # noqa: E402
import vectors_new as vn  # noqa: E402
import run_vectors as rv  # noqa: E402
import reliability as rel  # noqa: E402
import refusal_families as rf  # noqa: E402

if __name__ == "__main__":
    ported = vp.port_all()
    built = vn.build()
    (HERE / "gen-vectors-ported.jsonl").write_text("".join(json.dumps(p, sort_keys=True) + "\n" for p in ported), encoding="utf-8")
    (HERE / "gen-vectors-new.jsonl").write_text("".join(json.dumps(p, sort_keys=True) + "\n" for p in built), encoding="utf-8")
    # independence is checked in a CLEAN interpreter: this process has imported the v0.1c-side harness itself, so it cannot answer
    proc = subprocess.run([sys.executable, "-I", str(HERE / "run_vectors.py")], capture_output=True, text=True, cwd=str(HERE))
    results = rv.main(rv.FILES)[0]
    independent = proc.returncode == 0 and "v0.1c kernel imported: False" in proc.stdout
    tab = rf.table(rf.collect())
    out = {
        "1 strict default": sr.run(),
        "3a ported vectors": vp.summarise(ported),
        "3b new vectors": {"vectors": len(built), "steps": sum(len(v["expect"]) for v in built),
                           "intent met": sum(1 for v in built for r in v["expect"] if r["intent met"]),
                           "classes": dict(collections.Counter(r["class"] for v in built for r in v["expect"]))},
        "3 replay on the prototype alone": {"vectors": len(results), "pass": sum(1 for _i, p in results if not p), "clean-interpreter run": proc.stdout.strip(),
                                           "v0.1c kernel imported": not independent},
        "3c refusal families": {"proposal": rf.proposal(tab), "table": tab},
        "4 reliability": rel.run(),
    }
    (HERE / "gen-spec-kernel-results.json").write_text(json.dumps(out, indent=1, sort_keys=True, default=str) + "\n", encoding="utf-8")
    (HERE / "refusal-families.csv").write_text(rf.csv_text(tab), encoding="utf-8", newline="")
    print("wrote gen-spec-kernel-results.json and refusal-families.csv")
