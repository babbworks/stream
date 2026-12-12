#!/usr/bin/env python3
"""Print (or with --run, execute) regeneration commands for the
three-layer dataset base. Stdlib only.

Default is print-only: regeneration runs in-repo generators and
kernel code, which is an owner/CI action, not an assembly action.
Recorded verdicts and hashes live in ../manifest.json; after a
--run, compare regenerated manifest hashes against them and record
any difference as a findings row, never silently.
"""
import argparse
import subprocess
import sys

COMMANDS = [
    ("reader-study-33 (curated, v0.1c)",
     "python3 kernel/v0.1c/examples/make_reader_study.py <new-directory>"),
    ("workshop tier 100 (synthetic, v0.1b, seed 20261201)",
     "python3 labs/2026-12-01-mixed-synthetic-stream-workload-codex/files/"
     "experiments/mixed-workload/generate.py --out <out-dir> "
     "--seed 20261201 --jobs 100"),
    ("workshop tier 300 (synthetic, v0.1b, seed 20261201)",
     "python3 labs/2026-12-01-mixed-synthetic-stream-workload-codex/files/"
     "experiments/mixed-workload/generate.py --out <out-dir> "
     "--seed 20261201 --jobs 300"),
    ("workshop tier 1200 (synthetic, v0.1b, seed 20261201)",
     "python3 labs/2026-12-01-mixed-synthetic-stream-workload-codex/files/"
     "experiments/mixed-workload/generate.py --out <out-dir> "
     "--seed 20261201 --jobs 1200"),
    ("handoffs tiers 15/50 (synthetic, v0.1b)",
     "NO GENERATOR YET: tiers are defined episode prefixes, counts "
     "unmeasured (FND-032). Do not cite invented counts."),
    ("native vectors 52 (curated, v0.1c)",
     "NO REGENERATION: handcrafted vectors at "
     "kernel/v0.1c/vectors/native-v0.1c.jsonl; replay via kernel "
     "test suite and compare verdicts to correctness-labels.csv."),
    ("gap scenarios layer 3 (synthetic, v0.1c semantics)",
     "NO ENCODER YET: definitions in layer3-gap-scenarios.jsonl, "
     "expected verdicts not measured (FND-033)."),
]

EXPECTED = {
    "workshop_log_sha256":
        "af17098c01fbf2d7d5c9b0cf0525f51eb099fe7687cab761ac3d61699c84a6f6",
    "workshop_generator_sha256":
        "cfe781a954b83dde61a798f84c9fa1dd930fe673761424f5966cde083621191f",
    "handoffs_sha256":
        "76a31832e566fc7923037b3e9e5311190cfc23545941607fc2eb32c199681bc6",
}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--run", action="store_true",
                    help="execute commands with <placeholders> replaced "
                         "only if you edited them; default prints")
    args = ap.parse_args()
    for name, cmd in COMMANDS:
        print(f"# {name}\n{cmd}\n")
    print("# expected recorded hashes (manifest.json)")
    for k, v in EXPECTED.items():
        print(f"{k} = {v}")
    if args.run:
        print("\n--run given but commands contain placeholders; "
              "edit COMMANDS with real output dirs first.",
              file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
