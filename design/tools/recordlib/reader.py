"""The reader register (reader/index.json), its recorded test runs and its checks."""
import csv
import json
import os
import re
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

from . import evidence, registers
from .repo import Refused, inside, sha256

REGISTER = "reader/index.json"
EVIDENCE = "reader/evidence"
ID = re.compile(r"[a-z0-9][a-z0-9\-]*$")
REV = re.compile(r"r\d+$")
SPEC = re.compile(r"v[0-9][0-9.]*[a-z]?$")
VARIANT_FIELDS = {"id", "title", "summary", "language", "folder", "state", "revisions"}
REVISION_FIELDS = {"id", "date", "summary", "status", "labs", "tag", "targets", "conformance",
                   "issues", "discussions", "supersedes"}
LINK = re.compile(r"https://github\.com/[\w.\-]+/[\w.\-]+/(issues|discussions|pull)/\d+$")
SKIP = ("__pycache__",)


def load(repo):
    path = repo.root / REGISTER
    if not path.is_file():
        raise Refused(f"{REGISTER} is missing")
    return json.loads(path.read_text(encoding="utf-8"))


def variant(repo, name):
    found = next((v for v in load(repo).get("variants", []) if v.get("id") == name), None)
    if not found:
        raise Refused(f"no reader variant {name!r} in {REGISTER}")
    return found


def tree_hash(folder):
    """One hash for every source file under `folder` (bytecode caches left out)."""
    folder = Path(folder)
    lines = []
    for path in sorted(folder.rglob("*")):
        if path.is_file() and not any(part in SKIP or part.endswith(".pyc") for part in path.parts):
            lines.append(f"{path.relative_to(folder).as_posix()}\0{sha256(path.read_bytes())}\n")
    return sha256("".join(lines).encode())


def runs(repo, name):
    path = repo.root / EVIDENCE / name / evidence.RUNS
    if not path.is_file():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def run(repo, name, command, by):
    """Run `command` in the variant's folder and record what happened under reader/evidence/<name>/."""
    registers.require_author(repo, by)
    if not command:
        raise Refused("give the command to run after --")
    entry = variant(repo, name)
    work = inside(repo.root, entry["folder"])
    if not work.is_dir():
        raise Refused(f"{entry['folder']} is not a folder")
    home = inside(repo.root, f"{EVIDENCE}/{name}")
    home.mkdir(parents=True, exist_ok=True)
    before = tree_hash(work)
    commit = repo.git("rev-parse", "HEAD").strip()
    dirty = bool(repo.git("status", "--porcelain", "--", entry["folder"]).strip())
    started, clock = evidence._now(), time.monotonic()
    try:
        done = subprocess.run(command, cwd=work, capture_output=True, env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
        code, out, err = done.returncode, done.stdout, done.stderr
    except OSError as failure:
        code, out, err = 127 if isinstance(failure, FileNotFoundError) else 126, b"", f"{failure}\n".encode()
    seconds = round(time.monotonic() - clock, 3)
    run_id = started.strftime("%Y%m%dT%H%M%S%fZ")
    places = [(str(work), "<reader>"), (str(repo.root), "<repo>"), (str(Path.home()), "~")]
    record = {"id": run_id, "time": started.isoformat(timespec="seconds"), "by": by, "command": [],
              "variant": name, "commit": commit, "uncommitted_changes": dirty, "state": before,
              "exit": code, "seconds": seconds}
    replaced = 0
    for argument in command:
        clean, count = evidence.redact(argument.encode("utf-8", errors="surrogateescape"), places)
        record["command"].append(clean.decode("utf-8", errors="replace"))
        replaced += count
    for stream, data in (("stdout", out), ("stderr", err)):
        clean, count = evidence.redact(data, places)
        replaced += count
        file = f"{run_id}.{stream}"
        with open(inside(home, file), "xb") as handle:
            handle.write(clean)
        record[stream] = {"file": file, "sha256": sha256(clean)}
    record.update(redactions=replaced, changed_files=tree_hash(work) != before)
    evidence._append(home / evidence.RUNS, record)
    return record


def _labs(repo):
    path = repo.root / "labs/labs.csv"
    if not path.is_file():
        return set()
    with path.open(encoding="utf-8", newline="") as handle:
        return {row["id"] for row in csv.DictReader(handle)}


def _spec_versions(repo):
    path = repo.root / "spec/versions/index.json"
    if not path.is_file():
        return {}
    return {v["id"]: v for v in json.loads(path.read_text(encoding="utf-8")).get("versions", [])}


def check(repo):
    """(failures, warnings) for the register, its evidence and its pairing with the spec."""
    failures, warnings = [], []
    try:
        data = load(repo)
    except (Refused, ValueError) as problem:
        return [str(problem)], []
    labs, specs = _labs(repo), _spec_versions(repo)
    if data.get("schema") != 1:
        failures.append("schema must be 1")
    seen = set()
    for v in data.get("variants", []):
        name = v.get("id", "?")
        if set(v) != VARIANT_FIELDS:
            failures.append(f"{name}: fields differ from the contract")
            continue
        if not ID.match(name) or name in seen:
            failures.append(f"{name}: id must be lowercase letters, digits and hyphens, and unique")
        seen.add(name)
        if v["state"] not in ("current", "retired"):
            failures.append(f"{name}: state must be current or retired")
        folder = repo.root / v["folder"]
        if v["folder"] != f"reader/{name}" or not folder.is_dir():
            failures.append(f"{name}: folder must be reader/{name} and exist")
            continue
        recorded = {r["id"]: r for r in runs(repo, name)}
        ids, current = [], [r for r in v["revisions"] if r.get("status") == "current"]
        if v["state"] == "current" and len(current) != 1:
            failures.append(f"{name}: exactly one revision must be current")
        for r in v["revisions"]:
            rid = r.get("id", "?")
            if set(r) != REVISION_FIELDS:
                failures.append(f"{name} {rid}: fields differ from the contract")
                continue
            if not REV.match(rid) or rid in ids:
                failures.append(f"{name} {rid}: revision ids are r1, r2, … and unique")
            ids.append(rid)
            if r["status"] not in ("draft", "current", "superseded"):
                failures.append(f"{name} {rid}: status must be draft, current or superseded")
            if r["supersedes"] is not None and r["supersedes"] not in ids[:-1]:
                failures.append(f"{name} {rid}: supersedes an unknown earlier revision")
            for lab in r["labs"]:
                if labs and lab not in labs:
                    failures.append(f"{name} {rid}: lab {lab} is not in labs/labs.csv")
            for kind in ("issues", "discussions"):
                for link in r[kind]:
                    if set(link) != {"title", "url"} or not LINK.match(link.get("url", "")):
                        failures.append(f"{name} {rid}: each {kind[:-1]} needs a title and a GitHub url")
            targeted = set()
            for t in r["targets"]:
                if set(t) != {"spec", "spec_sha256"} or not SPEC.match(t.get("spec", "")):
                    failures.append(f"{name} {rid}: a target is {{spec, spec_sha256}}")
                    continue
                targeted.add(t["spec"])
                if specs and t["spec"] not in specs:
                    failures.append(f"{name} {rid}: target {t['spec']} is not in spec/versions/index.json")
                    continue
                if r["status"] == "current" and t["spec"] in specs:
                    canonical = repo.root / specs[t["spec"]]["source"]
                    if canonical.is_file() and sha256(canonical.read_bytes()) != t["spec_sha256"]:
                        warnings.append(f"{name} {rid}: spec {t['spec']} has changed since this revision was built from it")
                    own = next(iter(sorted(folder.glob(f"spec/spec-{t['spec']}.md"))), None)
                    if own and sha256(own.read_bytes()) != t["spec_sha256"]:
                        failures.append(f"{name} {rid}: the spec copy in {v['folder']}/spec does not match the target hash")
            for c in r["conformance"]:
                if set(c) != {"spec", "run", "vectors", "tests"} or c["spec"] not in targeted:
                    failures.append(f"{name} {rid}: a conformance entry is {{spec, run, vectors, tests}} for a targeted spec")
                    continue
                run_ = recorded.get(c["run"])
                if not run_:
                    failures.append(f"{name} {rid}: run {c['run']} is not in {EVIDENCE}/{name}/runs.jsonl")
                elif run_["exit"] != 0:
                    failures.append(f"{name} {rid}: run {c['run']} did not pass (exit {run_['exit']})")
                elif r["status"] == "current" and run_["state"] != tree_hash(folder):
                    failures.append(f"{name} {rid}: {v['folder']} has changed since run {c['run']}; run reader test again")
            if r["status"] == "current" and not r["conformance"]:
                warnings.append(f"{name} {rid}: current, but no conformance run is recorded")
    return failures, warnings
