"""The promotion queue: work from labs offered to the spec or a reader, as an append-only table.

Every change is a new row; the latest row for an id is its state. The CSV is the source of truth.
A lab is never changed by promoting something out of it.
"""
import csv
import io
import json
import re
from datetime import date as calendar

from . import labs, registers
from .repo import Refused, inside

PROPOSALS = "spec/versions/proposals.csv"
COLUMNS = ["id", "date", "state", "by", "lab", "ref", "kind", "summary", "target", "evidence", "adopted_in", "note"]
STATES = ("proposed", "queued", "adopted", "declined", "superseded")
KINDS = ("rule", "choice", "wording", "vector", "code")
OWNER = "peers8862"
TARGET = re.compile(r"(spec:v[0-9][0-9.]*[a-z]?(#[\w.\-]+)?|reader:[a-z0-9\-]+)$")
ADOPTED = re.compile(r"(v[0-9][0-9.]*[a-z]?@\d+|r\d+)$")


def rows(repo):
    return registers.read(repo.root / PROPOSALS)


def latest(repo):
    return {row["id"]: row for row in rows(repo)}


def _lab_runs(repo, lab_id):
    path = repo.root / "labs" / lab_id / "evidence/runs.jsonl"
    if not path.is_file():
        return {}
    return {r["id"]: r for r in (json.loads(x) for x in path.read_text(encoding="utf-8").splitlines() if x.strip())}


def _evidence(repo, lab_id, ids):
    runs = _lab_runs(repo, lab_id)
    for run_id in ids:
        if run_id not in runs:
            raise Refused(f"run {run_id} is not in the evidence of lab {lab_id}")
        if runs[run_id]["exit"] != 0:
            raise Refused(f"run {run_id} did not pass (exit {runs[run_id]['exit']})")


def _append(repo, row):
    path = inside(repo.root, PROPOSALS)
    path.parent.mkdir(parents=True, exist_ok=True)
    existing = path.read_text(encoding="utf-8") if path.is_file() else ",".join(COLUMNS) + "\n"
    if not existing.endswith("\n"):
        existing += "\n"
    line = io.StringIO()
    csv.DictWriter(line, fieldnames=COLUMNS, lineterminator="\n").writerow(row)
    path.write_text(existing + line.getvalue(), encoding="utf-8")


def _today(date):
    try:
        calendar.fromisoformat(date)
    except ValueError:
        raise Refused(f"date must be YYYY-MM-DD, not '{date}'")


def promote(repo, lab_id, ref, kind, target, summary, by, evidence, date):
    """Offer something a lab found. It starts as `proposed`."""
    labs.load(repo, lab_id)
    registers.require_author(repo, by)
    _today(date)
    if kind not in KINDS:
        raise Refused(f"kind must be one of {', '.join(KINDS)}")
    if not TARGET.match(target):
        raise Refused("target is spec:<version>[#section] or reader:<variant>")
    if not ref.strip() or not summary.strip():
        raise Refused("give a ref (what in the lab) and a summary")
    _evidence(repo, lab_id, evidence)
    number = 1 + max((int(r["id"][2:]) for r in rows(repo)), default=0)
    row = {"id": f"p-{number:03d}", "date": date, "state": "proposed", "by": by, "lab": lab_id, "ref": ref,
           "kind": kind, "summary": summary.strip(), "target": target, "evidence": ";".join(evidence),
           "adopted_in": "", "note": ""}
    _append(repo, row)
    return row


def move(repo, proposal_id, state, by, date, adopted_in="", note="", evidence=()):
    """Append a new state for a proposal. Earlier rows stay."""
    current = latest(repo).get(proposal_id)
    if not current:
        raise Refused(f"no proposal {proposal_id}")
    registers.require_author(repo, by)
    _today(date)
    if state not in STATES:
        raise Refused(f"state must be one of {', '.join(STATES)}")
    if state in ("adopted", "declined") and by != OWNER:
        raise Refused(f"{state} records the owner's decision; only {OWNER} can set it")
    ids = [e for e in current["evidence"].split(";") if e] + [e for e in evidence if e not in current["evidence"]]
    if state in ("queued", "adopted") and not ids:
        raise Refused(f"{state} needs a recorded passing run behind it; add one with --evidence")
    _evidence(repo, current["lab"], ids)
    if state == "adopted" and not ADOPTED.match(adopted_in):
        raise Refused("adopted needs --in <version>@<revision> (for example v0.1b@13) or a reader revision (r2)")
    row = {**current, "date": date, "state": state, "by": by, "evidence": ";".join(ids),
           "adopted_in": adopted_in if state == "adopted" else "", "note": note}
    _append(repo, row)
    return row


def check(repo):
    failures = []
    known_labs = {r["id"] for r in registers.read(repo.root / "labs/labs.csv")}
    seen = {}
    for number, row in enumerate(rows(repo), start=2):
        where = f"{PROPOSALS}:{number}"
        if set(row) != set(COLUMNS):
            failures.append(f"{where}: columns differ from the contract")
            continue
        if row["state"] not in STATES or row["kind"] not in KINDS:
            failures.append(f"{where}: unknown state or kind")
        if not TARGET.match(row["target"]):
            failures.append(f"{where}: bad target {row['target']!r}")
        if known_labs and row["lab"] not in known_labs:
            failures.append(f"{where}: lab {row['lab']} is not in labs/labs.csv")
        if row["state"] in ("adopted", "declined") and row["by"] != OWNER:
            failures.append(f"{where}: {row['state']} must be set by {OWNER}")
        if row["state"] in ("queued", "adopted") and not row["evidence"]:
            failures.append(f"{where}: {row['state']} has no evidence")
        if row["state"] == "adopted" and not ADOPTED.match(row["adopted_in"]):
            failures.append(f"{where}: adopted needs adopted_in")
        for run_id in [e for e in row["evidence"].split(";") if e]:
            run = _lab_runs(repo, row["lab"]).get(run_id)
            if run is None or run["exit"] != 0:
                failures.append(f"{where}: evidence run {run_id} is missing or did not pass")
        before = seen.get(row["id"])
        if before is not None and row["lab"] != before["lab"]:
            failures.append(f"{where}: {row['id']} changes lab")
        seen[row["id"]] = row
    return failures
