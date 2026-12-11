"""Snapshot the 16 proposed Flow/System reference rows from crosswalk 0.2.

The snapshot is source-attributed reference material, not a profile, mapping,
or permission to infer an archetype from a log.
"""
import argparse
import hashlib
import json
import re
from pathlib import Path

OUTPUT = Path(__file__).resolve().parent / "data" / "flow-archetypes.json"


def extract(path):
    raw = path.read_bytes()
    text = raw.decode("utf-8")
    start = text.index("## 4. Flow/System Lens:")
    end = text.index("## 5.", start)
    rows = []
    for line in text[start:end].splitlines():
        if not re.match(r"^\| `[01]{4}`", line):
            continue
        columns = [part.strip() for part in line.strip().strip("|").split("|")]
        if len(columns) != 4:
            raise ValueError("unexpected archetype row structure")
        match = re.fullmatch(r"`([01]{4})` — (.+)", columns[0])
        if match is None:
            raise ValueError("unexpected archetype identifier")
        rows.append({"code": match.group(1), "name": match.group(2),
                     "candidate_form": columns[1], "evidence_and_display": columns[2],
                     "status_and_fixtures": columns[3]})
    if [row["code"] for row in rows] != [f"{i:04b}" for i in range(16)]:
        raise ValueError("expected all 16 distinct archetype codes in order")
    return {"schema": "stream/reader-flow-reference/1",
            "status": "proposed source vocabulary; not an adopted profile",
            "source": "labs/2026-12-09-reader-crosswalk-completion-codex/files/notes/crosswalk-v0.2-2026-12-09.md",
            "source_sha256": hashlib.sha256(raw).hexdigest(), "archetypes": rows}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path, help="crosswalk edition 0.2 Markdown file")
    args = parser.parse_args()
    document = extract(args.source)
    OUTPUT.write_text(json.dumps(document, ensure_ascii=False, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(f"{len(document['archetypes'])} archetypes; source sha256:{document['source_sha256']}")


if __name__ == "__main__":
    main()
