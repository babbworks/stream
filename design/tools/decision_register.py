#!/usr/bin/env python3
"""Check and list the Decisions log, spec/decisions/decisions.csv + options.csv.

    python3 design/tools/decision_register.py check [repository-root]
    python3 design/tools/decision_register.py list [repository-root]
        [--status S] [--option-status S] [--grounding G]
        [--reversibility R] [--decided-by X]

`check` exits 0 when the log is sound, 1 when it lists problems.
`list` prints the latest row of each matching decision with its options;
filters combine. A dimension earns its column by being queryable, so
`list` is how the verdict, grounding and reversibility dimensions are read.
"""
import csv
import re
import sys
from pathlib import Path

D_COLS = ["id", "date", "question", "target", "status", "decided_by", "decided_in",
          "supersedes", "superseded_by", "proposal", "reversibility", "revisit", "note"]
O_COLS = ["decision", "option", "date", "status", "grounding", "summary", "evidence", "note"]
D_STATUSES = ("open", "decided", "provisional", "deferred", "contested", "superseded")
O_STATUSES = ("proposed", "selected", "set-aside", "rejected", "superseded", "withdrawn")
GROUNDING = ("possible", "potential", "supported", "established")
REVERSIBILITY = ("cheap", "costly", "frozen")
# Decided in the strong sense: a choice was made and stands. Provisional and
# contested are decided decisions with a condition attached, so they share
# the decided rules (owner, revision, exactly one selected option).
FIRM = ("decided", "provisional", "contested")
OWNER = "peers8862"
ADOPTED = re.compile(r"(v[0-9][0-9.]*[a-z]?@\d+|r\d+|pre-v0\.1b)$")
TARGET = re.compile(r"(spec:v[0-9][0-9.]*[a-z]?(#[\w.\-]+)?|reader:[a-z0-9\-]+|lab:[\w.\-]+)$")
DATE = re.compile(r"\d{4}-\d{2}-\d{2}$")


def _read(path):
    if not path.is_file():
        return None, [f"{path} is missing"]
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f)), []


def _load(root):
    root = Path(root)
    drows, err = _read(root / "spec/decisions/decisions.csv")
    if err:
        return None, None, err
    orows, err = _read(root / "spec/decisions/options.csv")
    if err:
        return None, None, err
    return drows, orows, []


def _latest(drows, orows):
    latest = {}
    for row in drows:
        latest[row["id"]] = row
    # An option may be restated on a later row (for example when a provisional
    # choice is reversed); the latest row for each option is its current state.
    current = {}
    for row in orows:
        current[(row["decision"], row["option"])] = row
    options = {}
    for (did, _), row in current.items():
        options.setdefault(did, []).append(row)
    return latest, options


def problems(root):
    root = Path(root)
    drows, orows, err = _load(root)
    if err:
        return err, 0, 0
    found = []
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

    for n, row in enumerate(drows, start=2):
        where = f"spec/decisions/decisions.csv:{n}"
        if set(row) != set(D_COLS):
            found.append(f"{where}: columns differ from the contract")
            continue
        if row["status"] not in D_STATUSES:
            found.append(f"{where}: unknown decision status {row['status']!r}")
        if row["reversibility"] not in REVERSIBILITY:
            found.append(f"{where}: unknown reversibility {row['reversibility']!r}")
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

    latest, options = _latest(drows, orows)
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

    for did, row in latest.items():
        where = f"decision {did}"
        mine = options.get(did, [])
        selected = [o for o in mine if o["status"] == "selected"]
        if row["status"] in FIRM:
            if row["decided_by"] != OWNER:
                found.append(f"{where}: {row['status']} must be set by {OWNER}")
            if not ADOPTED.match(row["decided_in"] or ""):
                found.append(f"{where}: {row['status']} needs decided_in <version>@<revision>")
            if len(selected) != 1:
                found.append(f"{where}: {row['status']} needs exactly one selected option, has {len(selected)}")
        if row["status"] in ("open", "deferred"):
            if selected:
                found.append(f"{where}: {row['status']} but has a selected option")
            if row["decided_by"] or row["decided_in"]:
                found.append(f"{where}: {row['status']} but names a decider or a revision")
        if row["status"] in ("provisional", "deferred") and not row["revisit"].strip():
            found.append(f"{where}: {row['status']} needs a named revisit condition in revisit")
        if row["status"] == "contested" and not row["note"].strip():
            found.append(f"{where}: contested needs the dissent recorded in note")
        if row["status"] == "superseded":
            nxt = row["superseded_by"]
            if not nxt or nxt not in latest:
                found.append(f"{where}: superseded needs a superseded_by decision that exists")
            elif latest[nxt].get("supersedes") != did:
                found.append(f"{where}: {nxt} does not list this decision in supersedes")
        if row["supersedes"] and row["supersedes"] not in latest:
            found.append(f"{where}: supersedes names unknown decision {row['supersedes']!r}")
        for o in mine:
            if o["status"] == "selected" and row["status"] not in FIRM:
                found.append(f"{where}: option {o['option']} is selected but the decision is {row['status']}")
            if o["status"] == "superseded" and row["status"] != "superseded":
                found.append(f"{where}: option {o['option']} is superseded but the decision is {row['status']}")
    return found, len(latest), sum(len(v) for v in options.values())


def _matches(row, mine, filters):
    if filters.get("status") and row["status"] != filters["status"]:
        return False
    if filters.get("reversibility") and row["reversibility"] != filters["reversibility"]:
        return False
    if filters.get("decided-by") and row["decided_by"] != filters["decided-by"]:
        return False
    if filters.get("option-status") and not any(o["status"] == filters["option-status"] for o in mine):
        return False
    if filters.get("grounding") and not any(o["grounding"] == filters["grounding"] for o in mine):
        return False
    return True


def list_decisions(root, filters):
    drows, orows, err = _load(root)
    if err:
        return "\n".join(err), 1
    latest, options = _latest(drows, orows)
    shown = 0
    lines = []
    for did in sorted(latest):
        row, mine = latest[did], options.get(did, [])
        if not _matches(row, mine, filters):
            continue
        shown += 1
        bits = [row["status"], row["reversibility"]]
        if row["revisit"]:
            bits.append(f"revisit {row['revisit']}")
        if row["decided_in"]:
            bits.append(row["decided_in"])
        lines.append(f"{did} [{' | '.join(bits)}] {row['question']}")
        for o in sorted(mine, key=lambda x: x["option"]):
            lines.append(f"  {o['option']} [{o['status']} | {o['grounding']}] {o['summary']}")
    lines.append(f"{shown} decision(s)")
    return "\n".join(lines), 0


def _root_and_filters(args):
    root = Path(__file__).resolve().parents[2]
    filters = {}
    i = 0
    while i < len(args):
        arg = args[i]
        if arg.startswith("--"):
            key = arg[2:]
            if i + 1 >= len(args):
                return None, None, f"missing value for {arg}"
            filters[key] = args[i + 1]
            i += 2
        else:
            root = Path(arg)
            i += 1
    known = {"status", "option-status", "grounding", "reversibility", "decided-by"}
    unknown = sorted(set(filters) - known)
    if unknown:
        return None, None, f"unknown filter(s): {', '.join('--' + u for u in unknown)}"
    return root, filters, ""


def main(argv):
    args = argv[1:]
    if not args or args[0] not in ("check", "list"):
        print("usage: decision_register.py check|list [repository-root] [--status S] [--option-status S] [--grounding G] [--reversibility R] [--decided-by X]")
        return 2
    command, args = args[0], args[1:]
    root, filters, err = _root_and_filters(args)
    if err:
        print(err)
        return 2
    if command == "check":
        if filters:
            print("check takes no filters")
            return 2
        found, nd, no = problems(root)
        if found:
            print("\n".join(found))
            return 1
        print(f"decisions log ok ({nd} decisions, {no} options)")
        return 0
    out, code = list_decisions(root, filters)
    print(out)
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv))
