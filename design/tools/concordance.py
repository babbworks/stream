"""Concordance: where every tracked id is defined and where it is referenced.

    python3 design/tools/concordance.py build    # writes design/registers/stream-concordance.xlsx
    python3 design/tools/concordance.py show d-057

Ids tracked (by pattern): decisions d-NNN, proposals p-NNN, and the ids in column A
of the register workbooks (BL, OA, RD, K, DOC, TR, G, A, ST ... whatever the sheets
hold). Topics (sheet Topics in stream-spec-register, or TOPICS below) group ids and
search words into one row, so a design choice such as v0.1c C9 can be followed
across the spec, the decision log, the registers, the code, the vectors and the labs.

The .xlsx is generated. After building, write the .ods counterpart with LibreOffice
so the pair matches, as for the other registers.
"""
import collections
import re
import subprocess
import sys
from pathlib import Path

import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "design/registers/stream-concordance.xlsx"
TEXT = {".md", ".csv", ".py", ".json", ".jsonl", ".rs", ".c", ".h", ".asm", ".toml", ".txt", ".html", ".yml", ".yaml", ".sh"}
AREAS = [
    ("spec/versions/", "Spec"), ("spec/decisions/", "Decisions"), ("spec/", "Spec other"),
    ("design/registers/", "Registers"), ("design/stream/", "Design prose"), ("design/", "Design other"),
    ("kernel/", "Kernel"), ("crates/", "Crates"), ("labs/", "Labs"), ("docs/", "Docs"),
    ("packs/", "Packs"), ("web/", "Web"), ("experiments/", "Experiments"),
    ("reader/", "Reader"), ("research-archive/", "Archive"),
]
AREA_NAMES = [a for _, a in AREAS] + ["Other"]
FIXED = re.compile(r"\b(d-\d{3}|p-\d{3})\b")
SKIP = {"design/registers/stream-concordance.xlsx", "design/registers/stream-concordance.ods"}

# Topics: name -> (summary, ids and words to follow). Words are matched case-sensitively.
TOPICS = {
    "v0.1c C1 control records": ("Framing only as control codes; anchor, bind, peer pin as entries", ["d-059", "d-003", "BL31", "control record"]),
    "v0.1c C2 lead byte": ("Entry bit plus seven presence flags", ["d-060", "lead byte"]),
    "v0.1c C3 inheritance": ("Header and values inherited from cited entry, previous fact, batch context", ["BL33", "inherits", "Inheritance"]),
    "v0.1c C4 carried values": ("V clear carries m only", ["carried-values mask", "carries `m`"]),
    "v0.1c C5 batches": ("Batch open/close with shared context", ["d-005", "d-048", "BL34", "batch open", "batch context"]),
    "v0.1c context scope": ("Contexts named only within the current segment (if BL40 is adopted)", ["d-063", "BL40", "BL43", "v01c-context-scope"]),
    "v0.1c C6 time delta": ("Varint delta with optional cadence", ["d-061", "d-037", "cadence"]),
    "v0.1c C7 chain": ("Chain over raw 32-byte values", ["d-062", "previous chain"]),
    "v0.1c C8 stored bits": ("All seven bits stored and checked", ["d-045", "d-024", "d-051"]),
    "v0.1c C9 quantities": ("Whole counts of a declared step; extra `step`; refusal 412", ["d-057", "BL14", "OA04", "G05", "A13", "`step`", "step extra", "k == \"step\"", "\"steps\""]),
    "v0.1c C10 register refs": ("Register indices in birth order; tagged refs", ["d-058", "birth order"]),
    "v0.1c C11 compound groups": ("Up to 16 facts per entry", ["d-044", "BL32", "compound group", "Compound group"]),
    "v0.1c C12 anchor authority": ("Root or `anchor` grant writes anchors", ["d-020", "d-038", "authority clock", "time anchor"]),
    "v0.1c C13 move records": ("Any non-empty combination of mu, nu, sigma", ["move record", "Move record", "move byte"]),
    "Seed A1": ("Nothing-to-system seed and its naming", ["BL24", "seed.py", "labels.py", "0698d3db"]),
}


def area(path):
    for prefix, name in AREAS:
        if path.startswith(prefix):
            return name
    return "Other"


def tracked():
    out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    return [p for p in out.splitlines() if p not in SKIP]


def register_ids():
    """Ids in column A of every register sheet: id -> 'workbook / sheet'."""
    home = {}
    for wb_path in sorted((ROOT / "design/registers").glob("*.xlsx")):
        if wb_path.name in {Path(s).name for s in SKIP}:
            continue
        wb = openpyxl.load_workbook(wb_path, read_only=True, data_only=True)
        for ws in wb.worksheets:
            for row in ws.iter_rows(min_row=2, max_col=1, values_only=True):
                v = row[0]
                if isinstance(v, str) and re.fullmatch(r"[A-Z]{1,4}\d{1,3}[a-z]?", v.strip()):
                    home.setdefault(v.strip(), f"{wb_path.stem} / {ws.title}")
    return home


def scan():
    reg = register_ids()
    reg_pat = re.compile(r"\b(" + "|".join(sorted(map(re.escape, reg), key=len, reverse=True)) + r")\b") if reg else None
    words = sorted({w for _, (_, ws) in TOPICS.items() for w in ws})
    hits = collections.defaultdict(list)  # key -> [(path, line)]
    for path in tracked():
        p = ROOT / path
        if p.suffix not in TEXT or not p.is_file() or p.stat().st_size > 2_000_000:
            continue
        try:
            lines = p.read_text(encoding="utf-8").splitlines()
        except UnicodeDecodeError:
            continue
        for n, line in enumerate(lines, 1):
            for m in FIXED.finditer(line):
                hits[m.group(1)].append((path, n))
            if reg_pat:
                for m in reg_pat.finditer(line):
                    hits[m.group(1)].append((path, n))
            for w in words:
                if w in line:
                    hits["word:" + w].append((path, n))
    # register cells themselves
    for wb_path in sorted((ROOT / "design/registers").glob("*.xlsx")):
        if wb_path.name in {Path(s).name for s in SKIP}:
            continue
        rel = str(wb_path.relative_to(ROOT))
        wb = openpyxl.load_workbook(wb_path, read_only=True, data_only=True)
        for ws in wb.worksheets:
            for r, row in enumerate(ws.iter_rows(values_only=True), 1):
                for c, v in enumerate(row):
                    if not isinstance(v, str):
                        continue
                    where = (f"{rel}#{ws.title}!{openpyxl.utils.get_column_letter(c + 1)}{r}", 0)
                    for m in FIXED.finditer(v):
                        hits[m.group(1)].append(where)
                    if reg_pat:
                        for m in reg_pat.finditer(v):
                            hits[m.group(1)].append(where)
                    for w in words:
                        if w in v:
                            hits["word:" + w].append(where)
    return reg, hits


def home_of(key, reg):
    if key.startswith("d-"):
        return "spec/decisions/decisions.csv"
    if key.startswith("p-"):
        return "spec/proposals"
    return reg.get(key, "")


def counts(locs):
    c = collections.Counter(area(p.split("#")[0]) if not p.startswith("design/registers/") else "Registers" for p, _ in locs)
    return [c.get(a, 0) for a in AREA_NAMES]


def fmt(locs, limit=60):
    seen, out = set(), []
    for p, n in locs:
        s = f"{p}:{n}" if n else p
        if s not in seen:
            seen.add(s)
            out.append(s)
    more = len(out) - limit
    return "\n".join(out[:limit]) + (f"\n... {more} more" if more > 0 else "")


def build():
    reg, hits = scan()
    wb = openpyxl.Workbook()
    hf, fill = Font(name="Liberation Sans", size=10, bold=True, color="FFFFFFFF"), PatternFill("solid", fgColor="FF183B52")
    bf, wrap = Font(name="Liberation Sans", size=10), Alignment(wrap_text=True, vertical="top")

    def sheet(title, headers, rows, widths):
        ws = wb.create_sheet(title)
        ws.append(headers)
        for r in rows:
            ws.append(r)
        for c in ws[1]:
            c.font, c.fill, c.alignment = hf, fill, wrap
        for row in ws.iter_rows(min_row=2):
            for c in row:
                c.font, c.alignment = bf, wrap
        ws.freeze_panes = "B2"
        for i, w in enumerate(widths):
            ws.column_dimensions[openpyxl.utils.get_column_letter(i + 1)].width = w
        return ws

    wb.remove(wb.active)
    sheet("Read first", ["Item", "Text"], [
        ["What", "Where each tracked id and topic is defined and referenced across the repository: spec, decision log, registers, design prose, code, vectors, labs, docs."],
        ["Generated by", "python3 design/tools/concordance.py build (do not edit by hand; edit TOPICS in the script or the source files)"],
        ["Topics", "One row per design choice or theme; its ids and search words are followed everywhere. Columns are hit counts per area."],
        ["Matrix", "One row per id; columns are hit counts per area. A zero where you expect presence is a gap; a single area is an orphan."],
        ["Locations", "Every hit: file and line, or workbook#sheet!cell."],
        ["Areas", ", ".join(AREA_NAMES)],
    ], [16, 110])

    trows = []
    for name, (summary, keys) in TOPICS.items():
        locs = []
        for k in keys:
            locs += hits.get(k, []) if re.fullmatch(r"(d|p)-\d{3}|[A-Z]{1,4}\d{1,3}[a-z]?", k) else hits.get("word:" + k, [])
        trows.append([name, summary, ", ".join(keys)] + counts(locs) + [len({p for p, _ in locs}), fmt(sorted(set(locs)))])
    sheet("Topics", ["Topic", "Summary", "Follows"] + AREA_NAMES + ["Files", "Locations"], trows,
          [26, 36, 30] + [7] * len(AREA_NAMES) + [7, 70])

    keys = sorted({k for k in hits if not k.startswith("word:")} | set(reg), key=lambda k: (re.sub(r"\d", "", k), int(re.sub(r"\D", "", k) or 0), k))
    mrows = []
    for k in keys:
        locs = hits.get(k, [])
        c = counts(locs)
        spread = sum(1 for x in c if x)
        mrows.append([k, home_of(k, reg)] + c + [spread, "orphan" if spread <= 1 else ""])
    sheet("Matrix", ["Id", "Home"] + AREA_NAMES + ["Areas", "Flag"], mrows, [9, 34] + [7] * len(AREA_NAMES) + [7, 8])

    lrows = [[k, home_of(k, reg), fmt(sorted(set(hits.get(k, []))), 200)] for k in keys]
    sheet("Locations", ["Id", "Home", "Locations"], lrows, [9, 34, 110])
    wb.save(OUT)
    print(f"wrote {OUT.relative_to(ROOT)}: {len(trows)} topics, {len(mrows)} ids")


def show(key):
    reg, hits = scan()
    k = key if key in hits or key in reg else "word:" + key
    print(f"{key}  home: {home_of(key, reg)}")
    print(fmt(sorted(set(hits.get(k, []))), 500))


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "build":
        build()
    elif len(sys.argv) == 3 and sys.argv[1] == "show":
        show(sys.argv[2])
    else:
        print(__doc__)
        sys.exit(2)
