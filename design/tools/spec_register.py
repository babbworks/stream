#!/usr/bin/env python3
"""Check the spec version register, spec/versions/index.json.

    python3 design/tools/spec_register.py check [repository-root]

Exit 0 when the register is sound, 1 when it lists problems.
"""
import csv
import json
import re
import sys
from pathlib import Path

STATUSES = ("draft", "under-consideration", "adopted", "released", "superseded")
FORMATS = ("markdown", "text")
ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9.\-]*$")
FIELDS = {"id", "label", "title", "date", "summary", "format", "source", "related",
          "status", "labs", "release", "issues", "discussions", "supersedes"}
LINK = re.compile(r"https://github\.com/[\w.\-]+/[\w.\-]+/(issues|discussions|pull)/\d+$")


def _inside(root, relative):
    path = (root / relative).resolve()
    return path if root.resolve() in path.parents or path == root.resolve() else None


def problems(root):
    root = Path(root)
    register = root / "spec/versions/index.json"
    if not register.is_file():
        return ["spec/versions/index.json is missing"]
    data = json.loads(register.read_text(encoding="utf-8"))
    found = []
    labs = set()
    labs_csv = root / "labs/labs.csv"
    if labs_csv.is_file():
        labs = {row["id"] for row in csv.DictReader(labs_csv.open(encoding="utf-8"))}
    releases = {p.name for p in (root / "releases").glob("*") if p.is_dir()}
    versions = data.get("versions", [])
    ids = [v.get("id") for v in versions]
    if data.get("schema") != 1:
        found.append("schema must be 1")
    if len(set(ids)) != len(ids):
        found.append("version ids must be unique")
    if data.get("default") not in ids:
        found.append(f"default {data.get('default')!r} is not a listed version")
    for v in versions:
        name = v.get("id", "?")
        unknown = set(v) - FIELDS
        missing = FIELDS - set(v)
        if unknown or missing:
            found.append(f"{name}: unknown fields {sorted(unknown)} / missing fields {sorted(missing)}")
            continue
        if not ID.match(v["id"]):
            found.append(f"{name}: id may use letters, digits, dots and hyphens only")
        if v["status"] not in STATUSES:
            found.append(f"{name}: status must be one of {', '.join(STATUSES)}")
        if v["format"] not in FORMATS:
            found.append(f"{name}: format must be markdown or text")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", v["date"]):
            found.append(f"{name}: date must be YYYY-MM-DD")
        for key in ("label", "title", "summary"):
            if not str(v[key]).strip():
                found.append(f"{name}: {key} is empty")
        source = _inside(root, v["source"])
        if source is None or not source.is_file():
            found.append(f"{name}: source {v['source']} is not a file in the repository")
        for item in v["related"]:
            path = _inside(root, item.get("path", ""))
            if path is None or not path.exists():
                found.append(f"{name}: related path {item.get('path')} does not exist")
        for lab in v["labs"]:
            if labs and lab not in labs:
                found.append(f"{name}: lab {lab} is not in labs/labs.csv")
        if v["release"] is not None and v["release"] not in releases:
            found.append(f"{name}: release {v['release']} has no folder in releases/")
        if v["status"] == "released" and v["release"] is None:
            found.append(f"{name}: status released needs a release")
        if v["release"] is not None and v["status"] in ("draft", "under-consideration"):
            found.append(f"{name}: a version in a release cannot be {v['status']}")
        for kind in ("issues", "discussions"):
            for link in v[kind]:
                if set(link) != {"title", "url"} or not LINK.match(link.get("url", "")):
                    found.append(f"{name}: each {kind[:-1]} needs a title and a GitHub {kind[:-1]} url")
        if v["supersedes"] is not None and v["supersedes"] not in ids:
            found.append(f"{name}: supersedes {v['supersedes']}, which is not listed")
    return found


def main(argv):
    if not argv or argv[0] != "check":
        print(__doc__)
        return 2
    root = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parents[2]
    found = problems(root)
    for line in found:
        print(f"spec register: {line}", file=sys.stderr)
    if not found:
        print("spec register: ok")
    return 1 if found else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
