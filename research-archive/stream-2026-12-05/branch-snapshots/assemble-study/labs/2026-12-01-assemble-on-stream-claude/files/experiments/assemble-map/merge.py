#!/usr/bin/env python3
"""Merge the phase 2 reader parts into one file per table, check them, and derive the matrices.

    python3 merge.py --arch <notes/architecture> --repo <assemble clone>

Writes, into the architecture folder: <table>.csv (merged), problems.csv, matrices/*.csv and
map-summary.md. Standard library only. Never edits the parts or the Assemble clone.
"""
import argparse
import collections
import csv
import glob
import os
import re
import subprocess
from pathlib import Path

TABLES = {
    "capabilities": ["id", "component", "capability", "kind", "inputs", "outputs", "status", "source"],
    "records": ["id", "name", "owner_component", "id_scheme", "store_format", "writers", "readers", "revision_rule", "states", "bound_by", "status", "source"],
    "contracts": ["id", "name", "version", "provider", "consumers", "fixes", "keys", "status", "source"],
    "exchanges": ["id", "from", "to", "trigger", "via", "payload", "identity_key", "acknowledgement", "on_failure", "ordering", "contract", "status", "source"],
    "roles": ["id", "role", "scope", "powers", "limits", "established_by", "verified_by", "source"],
    "dependencies": ["id", "from", "to", "kind", "strength", "source"],
    "lifecycles": ["id", "object", "from_state", "to_state", "trigger", "by_role", "guard", "source"],
    "decisions": ["id", "native_id", "subject", "state", "affects", "source"],
    "overlaps": ["id", "topic", "claimants", "what_overlaps", "kind", "evidence", "source", "redesign_note"],
    "glossary": ["term", "definition", "component", "aliases", "adoption_state", "source"],
}
COMPONENT_COLS = ["id", "name", "layer", "responsibility", "does_not", "sole_writer_of", "reads", "owner", "native_terms", "status", "source"]
COMP_FIELDS = {"capabilities": ["component"], "records": ["owner_component", "writers", "readers"], "contracts": ["provider", "consumers"],
               "exchanges": ["from", "to"], "roles": ["scope"], "dependencies": ["from", "to"], "decisions": ["affects"],
               "overlaps": ["claimants"], "glossary": ["component"]}
CID = re.compile(r"C-[A-Z0-9][A-Z0-9-]*")
PATH = re.compile(r"[A-Za-z0-9_./@+-]+\.(?:md|json|csv|svg|py|txt|sha256|jsonl)")


def read(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write(path, cols, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, cols, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arch", required=True)
    ap.add_argument("--repo", required=True)
    a = ap.parse_args()
    arch, repo = Path(a.arch), Path(a.repo)
    files = set(subprocess.check_output(["git", "-C", str(repo), "ls-files"], text=True).splitlines())
    problems = []

    comps = {r["id"]: r for r in read(arch / "components.csv")}
    added = 0
    for f in sorted(glob.glob(str(arch / "parts" / "components-additions-*.csv"))):
        for r in read(f):
            if r["id"] in comps:
                problems.append(("components", r["id"], "addition duplicates an existing component id", os.path.basename(f)))
            else:
                comps[r["id"]] = dict(r, status=(r.get("status") or "") + "", source=r.get("source", ""))
                added += 1
    write(arch / "components.merged.csv", COMPONENT_COLS, list(comps.values()))

    merged, counts = {}, {}
    for table, cols in TABLES.items():
        rows = []
        for f in sorted(glob.glob(str(arch / "parts" / f"{table}-*.csv"))):
            batch = os.path.basename(f)[len(table) + 1:-4]
            got = read(f)
            if got and set(got[0].keys()) != set(cols):
                problems.append((table, batch, "header differs from TABLES.md", ",".join(got[0].keys())))
            for r in got:
                r["_batch"] = batch
                rows.append(r)
        merged[table] = rows
        counts[table] = len(rows)
        # glossary.csv is the hand-built spine seed, not a generated output.
        # Preserve it and include its rows explicitly in the merged result.
        if table == "glossary":
            seed = read(arch / "glossary.csv")
            rows = [dict(r, _batch="spine") for r in seed] + rows
            merged[table] = rows
            counts[table] = len(rows)
        output = arch / ("glossary.merged.csv" if table == "glossary" else f"{table}.csv")
        write(output, cols + ["_batch"], rows)
        for r in rows:
            rid = r.get("id") or r.get("term", "")
            for field in COMP_FIELDS.get(table, []):
                for cid in CID.findall(r.get(field, "")):
                    if cid not in comps:
                        problems.append((table, rid, f"unknown component {cid} in {field}", r["_batch"]))
            for p in PATH.findall(r.get("source", "")):
                if p not in files:
                    problems.append((table, rid, f"source path not in the repository: {p}", r["_batch"]))
            if table != "glossary" and not CID.search(" ".join(r.get(f, "") for f in COMP_FIELDS.get(table, []))) and table not in ("decisions", "lifecycles", "overlaps"):
                problems.append((table, rid, "no component id in any component column", r["_batch"]))

    mdir = arch / "matrices"
    mdir.mkdir(exist_ok=True)
    ids = sorted(comps)
    # 1. component by component exchanges
    cell = collections.defaultdict(list)
    for r in merged["exchanges"]:
        for s in CID.findall(r["from"]):
            for t in CID.findall(r["to"]):
                cell[(s, t)].append(r.get("contract") or "(no contract)")
    used = sorted({k[0] for k in cell} | {k[1] for k in cell})
    with open(mdir / "exchanges-by-component.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["from \\ to"] + used)
        for s in used:
            w.writerow([s] + [len(cell.get((s, t), [])) or "" for t in used])
    write(mdir / "exchanges-long.csv", ["from", "to", "count", "contracts"],
          [{"from": s, "to": t, "count": len(v), "contracts": " | ".join(sorted(set(v)))} for (s, t), v in sorted(cell.items())])
    # 2. component by record
    rw = []
    for r in merged["records"]:
        rw.append({"record": r["name"], "id": r["id"], "owner": " ".join(CID.findall(r["owner_component"])),
                   "writers": " ".join(CID.findall(r["writers"])), "readers": " ".join(CID.findall(r["readers"])),
                   "store_format": r["store_format"], "revision_rule": r["revision_rule"]})
    write(mdir / "records-by-component.csv", ["record", "id", "owner", "writers", "readers", "store_format", "revision_rule"], rw)
    # 3. role by component
    write(mdir / "roles-by-component.csv", ["role", "id", "components", "powers", "established_by", "verified_by"],
          [{"role": r["role"], "id": r["id"], "components": " ".join(CID.findall(r["scope"])), "powers": r["powers"],
            "established_by": r["established_by"], "verified_by": r["verified_by"]} for r in merged["roles"]])
    # 4. contract coverage
    used_contracts = collections.Counter()
    for r in merged["exchanges"]:
        used_contracts[r.get("contract", "").strip()] += 1
    cov = []
    for r in merged["contracts"]:
        n = sum(v for k, v in used_contracts.items() if k and (k.lower() == r["name"].lower() or k == r["id"]))
        cov.append({"contract": r["name"], "id": r["id"], "version": r["version"], "exchanges_using_it": n, "status": r["status"]})
    write(mdir / "contract-coverage.csv", ["contract", "id", "version", "exchanges_using_it", "status"], cov)
    no_contract = [r["id"] for r in merged["exchanges"] if not r.get("contract", "").strip()]
    # 5. storage format by record
    fmt = collections.Counter()
    for r in merged["records"]:
        key = re.sub(r"\s+", " ", r["store_format"].strip().lower()) or "(not stated)"
        fmt[key] += 1
    write(mdir / "storage-formats.csv", ["store_format", "records"], [{"store_format": k, "records": v} for k, v in fmt.most_common()])

    write(arch / "problems.csv", ["table", "row", "problem", "where"],
          [dict(zip(["table", "row", "problem", "where"], p)) for p in problems])
    out = ["# Map summary (generated by merge.py)", "", "| Table | Rows |", "|---|---|", f"| components | {len(comps)} ({added} added by readers) |"]
    out += [f"| {t} | {n} |" for t, n in counts.items()]
    out += ["", f"Exchanges with no named contract: {len(no_contract)} of {counts['exchanges']}.",
            f"Problems found while checking: {len(problems)} (see problems.csv).", "",
            "Storage formats across records: " + (", ".join(f"{k} {v}" for k, v in fmt.most_common(8)) or "none yet") + "."]
    (arch / "map-summary.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
