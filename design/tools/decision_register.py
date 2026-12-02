#!/usr/bin/env python3
"""Check the Decisions log, spec/decisions/decisions.csv + options.csv.

    python3 design/tools/decision_register.py check [repository-root]

Exit 0 when the log is sound, 1 when it lists problems.
"""
import csv
import re
import sys
from pathlib import Path

D_COLS = ["id", "date", "question", "target", "status", "decided_by", "decided_in",
          "supersedes", "superseded_by", "proposal", "note"]
O_COLS = ["decision", "option", "date", "status", "grounding", "summary", "evidence", "note"]
D_STATUSES = ("open", "decided", "superseded")
O_STATUSES = ("proposed", "selected", "set-aside", "rejected", "superseded", "withdrawn")
GROUNDING = ("possible", "potential", "supported", "established")
OWNER = "peers8862"
ADOPTED = re.compile(r"(v[0-9][0-9.]*[a-z]?@\d+|r\d+|pre-v0\.1b)$")
TARGET = re.compile(r"(spec:v[0-9][0-9.]*[a-z]?(#[\w.\-]+)?|reader:[a-z0-9\-]+|lab:[\w.\-]+)$")
DATE = re.compile(r"\d{4}-\d{2}-\d{2}$")


def _read(path):
    if not path.is_file():
        return None, [f"{path} is missing"]
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f)), []


def problems(root):
    root = Path(root)
    found = []
    drows, err = _read(root / "spec/decisions/decisions.csv")
    if err:
        return err, 0, 0
    orows, err = _read(root / "spec/decisions/options.csv")
    if err:
        return err, 0, 0
    if drows and list(drows[0]) != D_COLS:
        found.append("spec/decisions/decisions.csv: columns differ from the contract")
    if orows and list(orows[0]) != O_COLS:
        found.append("spec/decisions/options.csv: columns differ from the contract")

    labs = set()
    labs_csv = root / "labs/labs.csv"
    if labs_csv.is_file():
        labs = {row["id"] for row in csv.DictReader(labs_csv.open(encoding="utf-8"))}
    proposals = set()
    props_csv = root / "spec/versions/proposals.csv"
    if props_csv.is_file():
        proposals = {row["id"] for row in csv.DictReader(props_csv.open(encoding="utf-8"))}

    latest = {}
    for n, row in enumerate(drows, start=2):
        where = f"spec/decisions/decisions.csv:{n}"
        if set(row) != set(D_COLS):
            found.append(f"{where}: columns differ from the contract")
            continue
        if row["status"] not in D_STATUSES:
            found.append(f"{where}: unknown decision status {row['status']!r}")
        if not DATE.match(row["date"] or ""):
            found.append(f"{where}: date must be YYYY-MM-DD")
        if not row["question"].strip():
            found.append(f"{where}: a decision needs a question")
        if not TARGET.match(row["target"] or ""):
            found.append(f"{where}: bad target {row['target']!r}")
        elif row["target"].startswith("lab:") and labs and row["target"][4:] not in labs:
            found.append(f"{where}: lab {row['target'][4:]!r} is not in labs/labs.csv")
        if row["proposal"] and proposals and row["proposal"] not in proposals:
            found.append(f"{where}: proposal {row['proposal']!r} is not in proposals.csv")
        latest[row["id"]] = row

    options = {}
    for n, row in enumerate(orows, start=2):
        where = f"spec/decisions/options.csv:{n}"
        if set(row) != set(O_COLS):
            found.append(f"{where}: columns differ from the contract")
            continue
        if row["status"] not in O_STATUSES:
            found.append(f"{where}: unknown option status {row['status']!r}")
        if row["grounding"] not in GROUNDING:
            found.append(f"{where}: unknown grounding {row['grounding']!r}")
        if not DATE.match(row["date"] or ""):
            found.append(f"{where}: date must be YYYY-MM-DD")
        if not row["summary"].strip():
            found.append(f"{where}: an option needs a summary")
        if row["decision"] not in latest:
            found.append(f"{where}: option for unknown decision {row['decision']!r}")
        if row["status"] in ("set-aside", "rejected") and not row["note"].strip():
            found.append(f"{where}: a {row['status']} option needs its reason in note")
        options[(row["decision"], row["option"])] = row

    for did, row in latest.items():
        where = f"decision {did}"
        mine = [o for (d, _), o in options.items() if d == did]
        selected = [o for o in mine if o["status"] == "selected"]
        if row["status"] == "decided":
            if row["decided_by"] != OWNER:
                found.append(f"{where}: decided must be set by {OWNER}")
            if not ADOPTED.match(row["decided_in"] or ""):
                found.append(f"{where}: decided needs decided_in <version>@<revision>")
            if len(selected) != 1:
                found.append(f"{where}: decided needs exactly one selected option, has {len(selected)}")
        if row["status"] == "open":
            if selected:
                found.append(f"{where}: open but has a selected option")
            if row["decided_by"] or row["decided_in"]:
                found.append(f"{where}: open but names a decider or a revision")
        if row["status"] == "superseded":
            nxt = row["superseded_by"]
            if not nxt or nxt not in latest:
                found.append(f"{where}: superseded needs a superseded_by decision that exists")
            elif latest[nxt].get("supersedes") != did:
                found.append(f"{where}: {nxt} does not list this decision in supersedes")
        if row["supersedes"] and row["supersedes"] not in latest:
            found.append(f"{where}: supersedes names unknown decision {row['supersedes']!r}")
        for o in mine:
            if o["status"] == "selected" and row["status"] != "decided":
                found.append(f"{where}: option {o['option']} is selected but the decision is {row['status']}")
            if o["status"] == "superseded" and row["status"] != "superseded":
                found.append(f"{where}: option {o['option']} is superseded but the decision is {row['status']}")
    return found, len(latest), len(options)


def main(argv):
    args = argv[1:]
    if args and args[0] == "check":
        args = args[1:]
    if len(args) > 1:
        print("usage: decision_register.py check [repository-root]")
        return 2
    root = Path(args[0]) if args else Path(__file__).resolve().parents[2]
    found, nd, no = problems(root)
    if found:
        print("\n".join(found))
        return 1
    print(f"decisions log ok ({nd} decisions, {no} options)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
