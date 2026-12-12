"""Concordance v2: where every marked element is defined, and every explicit reference to it.

    python3 design/tools/concordance.py build            # writes the register and the id ledger
    python3 design/tools/concordance.py where <id>       # definition and every reference, by file and line
    python3 design/tools/concordance.py impact <id>      # everything that depends on <id>, transitively
    python3 design/tools/concordance.py check            # dangling references, duplicates; exit 1 on errors
    python3 design/tools/concordance.py new <id>         # is <id> free? prints the number it will get

Nothing is found by matching words. An element exists because it is marked (design/MARKING.md):
a Markdown mark `{: #id data-kind=... data-from=...}`, a decision row, a register row's id, or a
vector id. A reference exists because an id is written: a link `...#id`, `@id`, `implements: id`,
a vector's `covers`, a decision's target or supersedes, `data-from`, a register's Depends on or
Refs cell, or the id token itself.

Every id gets a sequence number the first time it is seen, kept in design/register/concordance-ids.csv;
numbers are never reused or changed. Historical folders are out of scope until indexed (SCOPE).
"""
import collections
import csv
import datetime
import json
import re
import subprocess
import sys
from pathlib import Path

import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "design/registers/stream-concordance.xlsx"
LEDGER = ROOT / "design/register/concordance-ids.csv"
BASELINE = ROOT / "design/register/concordance-ambiguous.txt"     # duplicates that predate d-088
REGISTERS = ROOT / "design/registers"
REGISTER_SCOPES = REGISTERS / "concordance-scopes.json"
LOCAL_KEY = re.compile(r"(?:(?=[A-Z0-9-]*\d)[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*|CR-[A-Z])")
SCOPE = ("spec/", "design/", "kernel/", "docs/wire/", "labs/", "AGENTS.md", "README.md", "crates/", "reader/")
TEXT = {".md", ".csv", ".py", ".json", ".jsonl", ".rs", ".c", ".h", ".asm", ".toml", ".txt", ".sh", ".html"}
AREAS = [("spec/versions/", "Spec"), ("spec/decisions/", "Decisions"), ("spec/", "Spec other"),
         ("design/registers/", "Registers"), ("design/stream/", "Design prose"), ("design/", "Design other"),
         ("kernel/", "Kernel"), ("crates/", "Crates"), ("reader/", "Reader"), ("docs/", "Docs"), ("labs/", "Labs")]
AREA_NAMES = [a for _, a in AREAS] + ["Other", "Lab copies"]

MARK = re.compile(r"^\{:\s*#([A-Za-z0-9][A-Za-z0-9_-]*)([^}]*)\}\s*$")
ATTR = re.compile(r'data-([a-z]+)="([^"]*)"')
FIXED = r"d-\d{3}|p-\d{3}|term-[a-z0-9-]+|v\d+[a-z0-9]*-[a-z0-9-]+"
IMPLEMENTS = re.compile(r"^\s*(?:#|//|;)\s*implements:\s*([A-Za-z0-9 _.-]+)")
AT = re.compile(r"(?<![\w@./])@([A-Za-z][A-Za-z0-9_-]+)(?![\w-]|\.\w)")
LINK = re.compile(r"\]\([^)#\s]*#([A-Za-z0-9_-]+)\)")

TOPICS = {  # name -> ids; a topic is the union of its ids' definitions and references
    "v0.1c C1 control records": ["d-059", "d-003", "BL31", "term-control-record"],
    "v0.1c C2 lead byte": ["d-060", "term-lead-byte"],
    "v0.1c C3/C5 contexts and batches": ["d-064", "d-063", "d-005", "d-048", "BL40", "term-context", "term-batch", "v01c-context-scope"],
    "v0.1c C4 default mask": ["d-065", "BL43"],
    "v0.1c C6 time delta": ["d-061", "d-037"],
    "v0.1c C7 chain": ["d-062", "term-chain"],
    "v0.1c C8 stored bits": ["d-045", "d-024", "d-051", "term-cell"],
    "v0.1c C9 quantities": ["d-057", "BL14", "OA04", "G05", "A13", "term-step"],
    "v0.1c C10 register refs": ["d-058", "term-register"],
    "v0.1c C11 compound groups": ["d-066", "d-044", "BL32", "term-compound-group"],
    "v0.1c C12 anchors": ["d-020", "d-038", "d-068", "BL39", "term-time-anchor", "term-authority-clock"],
    "v0.1c C13 move records": ["d-070", "term-move", "term-continuation"],
    "Grants and deference": ["d-067", "d-069", "BL41", "BL42", "term-grant", "term-deference"],
    "Seed A1": ["BL24", "term-seed-hash", "term-label-pack"],
}


def area(path):
    if path.startswith("labs/") and ("/files/" in path or "/artifacts/" in path):
        return "Lab copies"
    for prefix, name in AREAS:
        if path.startswith(prefix):
            return name
    return "Other"


def in_scope(path):
    if path.startswith("docs/") and not path.startswith("docs/wire/"):
        return False
    return path.startswith(SCOPE)


def tracked():
    out = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"], cwd=ROOT,
                         capture_output=True, text=True, check=True).stdout
    skip = {str(OUT.relative_to(ROOT)), str(OUT.with_suffix(".ods").relative_to(ROOT)), str(LEDGER.relative_to(ROOT)),
            str(BASELINE.relative_to(ROOT))}
    return sorted({p for p in out.splitlines() if p not in skip and in_scope(p)})


class Index:
    def __init__(self):
        self.defs, self.dups = {}, collections.defaultdict(list)
        self.refs = collections.defaultdict(list)   # id -> [(where, how)]
        self.edges, self.cited = [], []              # (from, to, relation, where); (id, where, how)
        self.pending = []                            # data-from values resolved once every mark is known
        self.ambiguous = {}                          # short register id -> its qualified homes
        self.qualified = {}                          # short id -> its qualified ids (workbook:sheet:id or file:id)

    def define(self, eid, **kw):
        qualified_only = kw.pop("qualified_only", False)
        short = kw["kind"].startswith("row:") or kw["kind"] == "vector"
        if short:                                    # every short id also has a qualified id, unique by its home
            q = qualify(eid, kw)
            if qualified_only and q in self.defs:
                self.dups[q].append(fmt_where(kw))
            else:
                self.defs[q] = dict(kw, short=eid)
            if qualified_only:
                return                               # local key is never introduced as a short id
            self.qualified.setdefault(eid, []).append(q)
        if short and (eid in self.ambiguous or (eid in self.defs and (self.defs[eid]["kind"].startswith("row:")
                                                                     or self.defs[eid]["kind"] == "vector"))):
            first = self.defs.pop(eid, None)
            self.ambiguous.setdefault(eid, [fmt_where(first)] if first else []).append(fmt_where(kw))
            return
        if eid in self.defs:
            self.dups[eid].append(kw["home"] + (f":{kw['line']}" if ":" not in kw["home"] and "#" not in kw["home"] else ""))
        else:
            self.defs[eid] = kw

    def ref(self, eid, where, how, explicit=False):
        self.refs[eid].append((where, how))
        if explicit:
            self.cited.append((eid, where, how))


def scan_markdown(ix, path, lines):
    section, block_start = "", 1
    prose = path.startswith("design/stream/") and "persistent-questions" not in path
    sec = Path(path).stem
    fence = False
    for n, line in enumerate(lines, 1):
        if line.lstrip().startswith("```"):
            fence = not fence
            continue
        if fence:
            continue
        if line.startswith("#"):
            section = line.lstrip("#").strip()
        if not line.strip():
            block_start = n + 1
            continue
        m = MARK.match(line.strip())
        if not m:
            continue
        eid = f"{sec}-{m.group(1)}" if prose else m.group(1)
        attrs = dict(ATTR.findall(m.group(2)))
        ix.define(eid, kind=attrs.get("kind", ""), name=attrs.get("name", ""), home=path, line=block_start,
                  end=n, section=section, frm=attrs.get("from", ""))
        for f in re.split(r"[,\s]+", attrs.get("from", "")):
            if f:
                ix.pending.append((eid, f, sec if prose else "", f"{path}:{n}"))


def scan_text(ix, path, lines, idpat):
    fence = False
    for n, line in enumerate(lines, 1):
        where = f"{path}:{n}"
        if path.endswith(".md") and line.lstrip().startswith("```"):
            fence = not fence
            continue
        if fence:
            continue
        for m in LINK.finditer(line):
            ix.ref(m.group(1), where, "link", True)
        if path.endswith(".md"):
            for m in AT.finditer(line):
                ix.ref(m.group(1), where, "at", True)
        im = IMPLEMENTS.search(line)
        if im:
            for x in im.group(1).split():
                ix.ref(x, where, "implements", True)
        if MARK.match(line.strip()):
            continue
        for m in idpat.finditer(line):
            ix.ref(m.group(1), where, "mention")


def scan_decisions(ix):
    path = "spec/decisions/decisions.csv"
    last = {}
    for i, r in enumerate(csv.DictReader((ROOT / path).open(encoding="utf-8", newline="")), 2):
        last[r["id"]] = (i, r)
    for did, (line, r) in last.items():
        ix.define(did, kind="decision", name=r["question"], home=path, line=line, end=line, section=r["status"], frm="")
        tgt = r.get("target", "")
        if "#" in tgt and not re.fullmatch(r"[\d.]+", tgt.split("#", 1)[1]):
            a = tgt.split("#", 1)[1]
            ix.edges.append((did, a, "decides", f"{path}:{line}"))
            ix.ref(a, f"{path}:{line}", "decides", True)
        if r.get("supersedes"):
            ix.edges.append((did, r["supersedes"], "supersedes", f"{path}:{line}"))
            ix.ref(r["supersedes"], f"{path}:{line}", "supersedes", True)


def scan_registers(ix):
    paths = sorted(REGISTERS.glob("*.xlsx"))
    scopes = json.loads(REGISTER_SCOPES.read_text(encoding="utf-8")) if REGISTER_SCOPES.exists() else {}
    local = scopes.get("qualified_only_workbooks", [])
    local_sheets = scopes.get("qualified_only_sheets", {})
    if not isinstance(local, list) or any(not isinstance(n, str) or Path(n).name != n or not n.endswith(".xlsx") for n in local):
        raise ValueError("qualified_only_workbooks must list workbook filenames")
    if len(local) != len(set(local)):
        raise ValueError("qualified_only_workbooks contains a duplicate")
    if not isinstance(local_sheets, dict) or any(not isinstance(n, str) or Path(n).name != n or not n.endswith(".xlsx")
            or not isinstance(s, list) or not s or any(not isinstance(x, str) or not x for x in s)
            or len(s) != len(set(s)) for n, s in local_sheets.items()):
        raise ValueError("qualified_only_sheets must map workbook filenames to distinct sheet names")
    missing = (set(local) | set(local_sheets)) - {p.name for p in paths}
    if missing:
        raise ValueError("qualified-only workbook missing: " + ", ".join(sorted(missing)))
    for wb_path in paths:
        if wb_path == OUT:
            continue
        rel = str(wb_path.relative_to(ROOT))
        wb = openpyxl.load_workbook(wb_path, read_only=True, data_only=True)
        missing_sheets = set(local_sheets.get(wb_path.name, [])) - set(wb.sheetnames)
        if missing_sheets:
            raise ValueError(f"qualified-only sheets missing in {wb_path.name}: " + ", ".join(sorted(missing_sheets)))
        for ws in wb.worksheets:
            rows = list(ws.iter_rows(values_only=True))
            if not rows:
                continue
            head = [str(h or "").strip().lower() for h in rows[0]]
            scoped = wb_path.name in local or ws.title in local_sheets.get(wb_path.name, [])
            trace_steps = {}
            for r_i, row in enumerate(rows[1:], 2):
                v = row[0] if row else None
                pattern = LOCAL_KEY if scoped else re.compile(r"[A-Z]{1,4}\d{1,3}[a-z]?")
                if not (isinstance(v, str) and pattern.fullmatch(v.strip())):
                    continue
                v = v.strip()
                name = next((str(x) for x in row[1:3] if isinstance(x, str)), "")
                home = f"{rel}#{ws.title}!A{r_i}"
                is_trace = scoped and ws.title == "Traces" and "step" in head
                if is_trace:
                    column = head.index("step")
                    step = row[column] if column < len(row) else None
                    if not isinstance(step, int) or isinstance(step, bool) or step < 1:
                        raise ValueError(f"trace step must be a positive integer: {home}")
                    if v in trace_steps:
                        q = qualify(v, {"kind": f"row:{ws.title}", "home": home})
                        if step in trace_steps[v]:
                            ix.dups[q].append(home + f" (duplicate step {step})")
                        else:
                            trace_steps[v].add(step)
                            ix.ref(q, home, "trace-step")
                        continue
                    trace_steps[v] = {step}
                ix.define(v, kind=f"row:{ws.title}", name=name[:80], home=f"{rel}#{ws.title}!A{r_i}",
                          line=r_i, end=r_i, section=f"{wb_path.stem} / {ws.title}", frm="",
                          qualified_only=scoped)
                for c_i, h in enumerate(head):
                    if h in ("depends on", "refs") and c_i < len(row) and row[c_i]:
                        cellref = f"{rel}#{ws.title}!{openpyxl.utils.get_column_letter(c_i + 1)}{r_i}"
                        for x in re.split(r"[,;\s]+", str(row[c_i])):
                            if re.fullmatch(r"[A-Z]{1,4}\d{1,3}[a-z]?|" + FIXED, x):
                                ix.edges.append((v, x, "depends", cellref))
                                ix.ref(x, cellref, "depends", True)


def scan_vectors(ix, path, lines):
    for n, line in enumerate(lines, 1):
        try:
            v = json.loads(line)
        except ValueError:
            continue
        if isinstance(v, dict) and "id" in v:
            ix.define(v["id"], kind="vector", name=str(v.get("note", ""))[:80], home=path, line=n, end=n, section="", frm="")
            for c in v.get("covers", []):
                ix.edges.append((v["id"], c, "tests", f"{path}:{n}"))
                ix.ref(c, f"{path}:{n}", "tests", True)


def build_index():
    ix = Index()
    scan_decisions(ix)
    scan_registers(ix)
    texts = {}
    for path in tracked():
        p = ROOT / path
        if p.suffix not in TEXT or not p.is_file() or p.stat().st_size > 2_000_000:
            continue
        try:
            texts[path] = p.read_text(encoding="utf-8").splitlines()
        except UnicodeDecodeError:
            continue
    for path, lines in texts.items():
        if path.endswith(".md") and not path.startswith("labs/"):   # labs cite elements; living copies define them
            scan_markdown(ix, path, lines)
        if path.endswith(".jsonl") and path.startswith("kernel/"):
            scan_vectors(ix, path, lines)
    for eid, f, sec, where in ix.pending:          # local names in design prose resolve within their section
        if f not in ix.defs and sec and f"{sec}-{f}" in ix.defs:
            f = f"{sec}-{f}"
        ix.edges.append((eid, f, "from", where))
        ix.ref(f, where, "from", True)
    reg = sorted((k for k, d in ix.defs.items() if d["kind"].startswith("row:") or d["kind"] == "vector"), key=len, reverse=True)
    idpat = re.compile(r"(?<![\w-])(" + FIXED + ("|" + "|".join(map(re.escape, reg)) if reg else "") + r")(?![\w-])")
    for path, lines in texts.items():
        if path != "spec/decisions/decisions.csv":
            scan_text(ix, path, lines, idpat)
    return ix


def ledger(ix, write):
    known = {}
    if LEDGER.exists():
        for r in csv.DictReader(LEDGER.open(encoding="utf-8", newline="")):
            known[r["id"]] = r
    nxt = max((int(r["number"]) for r in known.values()), default=0) + 1
    today = datetime.date.today().isoformat()
    for eid in sorted(ix.defs, key=lambda k: (ix.defs[k]["home"], ix.defs[k]["line"])):
        if eid not in known:
            known[eid] = {"number": str(nxt), "id": eid, "kind": ix.defs[eid]["kind"], "first_seen": today}
            nxt += 1
    if write:
        with LEDGER.open("w", encoding="utf-8", newline="") as f:
            wr = csv.DictWriter(f, ["number", "id", "kind", "first_seen"], lineterminator="\n", extrasaction="ignore")
            wr.writeheader()
            for r in sorted(known.values(), key=lambda r: int(r["number"])):
                wr.writerow(r)
    return known, nxt


def problems(ix):
    out, seen = [], set()
    allowed = set()
    if BASELINE.exists():
        allowed = {l.strip() for l in BASELINE.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")}
    for eid, homes in ix.ambiguous.items():
        if eid in allowed:
            out.append(("info", eid, "short id shared by several rows or vectors (before d-088); cite one by its qualified id",
                        ", ".join(ix.qualified.get(eid, homes))))
        else:                                       # d-088: new short ids must be unique
            out.append(("error", eid, "a new short id used more than once (d-088): give one of them another id", ", ".join(homes)))
    for eid, homes in ix.dups.items():
        out.append(("error", eid, "defined more than once", ", ".join([fmt_where(ix.defs[eid])] + homes)))
    for eid, where, how in ix.cited:
        if eid not in ix.defs and (eid, where) not in seen:
            seen.add((eid, where))
            if eid in ix.ambiguous:                   # a bare shared id names no single element
                out.append(("warn", eid, "cited bare but shared; use a qualified id: " + ", ".join(ix.qualified[eid]), where))
                continue
            if how == "link" and not re.fullmatch(FIXED, eid):
                level = "info"                            # a link to an ordinary heading, not an element
            else:
                level = "error" if how in ("from", "implements", "tests", "decides", "supersedes") else "warn"
            out.append((level, eid, f"cited ({how}) but not defined", where))
    for eid, d in ix.defs.items():
        if not ix.refs.get(eid) and d["kind"] not in ("decision", "vector") and not d["kind"].startswith("row:") and "short" not in d:
            out.append(("info", eid, "defined but never cited", fmt_where(d)))
    return out


def qualify(eid, kw):
    """The qualified id of a register row or vector: <workbook>:<sheet>:<id> or <vector file>:<id>."""
    if kw["kind"].startswith("row:"):
        wb = kw["home"].split("#")[0].rsplit("/", 1)[-1].rsplit(".", 1)[0]
        sheet = re.sub(r"[^a-z0-9]+", "-", kw["kind"][4:].lower()).strip("-")
        return f"{wb}:{sheet}:{eid}"
    return f"{kw['home'].rsplit('/', 1)[-1].removesuffix('.jsonl')}:{eid}"


def fmt_where(d):
    h = d["home"]
    return h if "#" in h else f"{h}:{d['line']}" + (f"-{d['end']}" if d["end"] != d["line"] else "")


def impact(ix, eid):
    rev = collections.defaultdict(set)
    for a, b, rel, _ in ix.edges:
        rev[b].add((a, rel))
    out, todo, seen = [], [(eid, 0)], {eid}
    while todo:
        cur, depth = todo.pop(0)
        for a, rel in sorted(rev.get(cur, ())):
            if a not in seen:
                seen.add(a)
                out.append((depth + 1, a, rel, cur))
                todo.append((a, depth + 1))
    return out


def build():
    ix = build_index()
    numbers, _ = ledger(ix, write=True)
    probs = problems(ix)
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

    wb.remove(wb.active)
    sheet("Read first", ["Item", "Text"], [
        ["What", "Every marked element of the standard, where it is defined (file and lines), and every explicit reference to it. Nothing is found by matching words."],
        ["Generated by", "python3 design/tools/concordance.py build. Do not edit: change the marks in the source files (design/MARKING.md)."],
        ["Numbers", "Each id's number is fixed the first time it is seen (design/register/concordance-ids.csv) and never reused."],
        ["Scope", "In: " + ", ".join(SCOPE) + ". Out until indexed: research-archive/, docs/ except docs/wire/. Lab copies (labs/*/files, labs/*/artifacts) are counted apart as evidence."],
        ["Sheets", "Elements: definitions. Edges: declared dependencies (from, decides, supersedes, depends, tests). Locations: every reference. Matrix: references per area. Topics: groups of ids. Check: problems."],
        ["Commands", "where <id> · impact <id> · check · new <id>"],
    ], [14, 110])
    order = sorted(ix.defs, key=lambda k: int(numbers[k]["number"]))
    sheet("Elements", ["No.", "Id", "Kind", "Name", "Defined at", "Section or sheet", "Depends on", "Refs"],
          [[int(numbers[e]["number"]), e, ix.defs[e]["kind"], ix.defs[e]["name"], fmt_where(ix.defs[e]),
            ix.defs[e]["section"], ix.defs[e]["frm"], len(set(ix.refs.get(e, [])))] for e in order],
          [6, 26, 16, 44, 46, 30, 24, 6])
    sheet("Edges", ["From", "To", "Relation", "Declared at"], [list(e) for e in ix.edges], [26, 26, 12, 50])
    sheet("Locations", ["Id", "How", "Where"],
          [[e, how, w] for e in sorted(ix.refs) for w, how in sorted(set(ix.refs[e]))], [26, 12, 70])
    mat = []
    for e in order:
        c = collections.Counter(area(re.split(r"[:#]", w)[0]) for w, _ in set(ix.refs.get(e, [])))
        mat.append([e] + [c.get(a, 0) for a in AREA_NAMES] + [sum(1 for a in AREA_NAMES if c.get(a))])
    sheet("Matrix", ["Id"] + AREA_NAMES + ["Areas"], mat, [26] + [8] * (len(AREA_NAMES) + 1))
    top = []
    for name, ids in TOPICS.items():
        places = sorted({w for i in ids for w, _ in ix.refs.get(i, [])} | {fmt_where(ix.defs[i]) for i in ids if i in ix.defs})
        top.append([name, " ".join(ids), " ".join(i for i in ids if i not in ix.defs), len(places), "\n".join(places[:150])])
    sheet("Topics", ["Topic", "Ids", "Ids not defined", "Places", "Definitions and references"], top, [28, 40, 18, 8, 80])
    sheet("Check", ["Level", "Id", "Problem", "Where"], [list(p) for p in probs], [8, 26, 34, 70])
    wb.save(OUT)
    e = sum(1 for p in probs if p[0] == "error")
    print(f"wrote {OUT.relative_to(ROOT)}: {len(ix.defs)} elements, {len(ix.edges)} edges, "
          f"{sum(len(set(v)) for v in ix.refs.values())} references, {e} errors, {len(probs) - e} warnings and notes")


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    cmd = argv[0]
    if cmd == "build":
        build()
        return 0
    ix = build_index()
    if cmd == "where" and len(argv) == 2:
        eid, d = argv[1], ix.defs.get(argv[1])
        if not d and eid in ix.ambiguous:
            print(f"{eid}: shared by several rows or vectors; name one:")
            for q in ix.qualified[eid]:
                print(f"  {q:50} {fmt_where(ix.defs[q])}")
            return 1
        print(f"{eid}: " + (f"{d['kind']} '{d['name']}' defined at {fmt_where(d)}" if d else "not defined"))
        for w, how in sorted(set(ix.refs.get(eid, []))):
            print(f"  {how:10} {w}")
        return 0 if d else 1
    if cmd == "impact" and len(argv) == 2:
        for depth, a, rel, via in impact(ix, argv[1]):
            d = ix.defs.get(a)
            print(f"{'  ' * depth}{a} ({rel} {via})" + (f"  {fmt_where(d)}" if d else ""))
        return 0
    if cmd == "check":
        probs = problems(ix)
        for p in probs:
            if p[0] != "info":
                print("\t".join(p))
        e = sum(1 for p in probs if p[0] == "error")
        print(f"concordance: {len(ix.defs)} elements, {e} errors, {sum(1 for p in probs if p[0] == 'warn')} warnings")
        return 1 if e else 0
    if cmd == "new" and len(argv) == 2:
        eid = argv[1]
        if eid in ix.defs:
            print(f"{eid} is taken: {fmt_where(ix.defs[eid])}")
            return 1
        known, nxt = ledger(ix, write=False)
        if eid in known:
            print(f"{eid} was used before (number {known[eid]['number']}); ids are never reused")
            return 1
        print(f"{eid} is free; it will get number {nxt}")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
