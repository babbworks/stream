"""Check current Stream scenario crosswalks and ODS/XLSX agreement.

Pass the register directory as an argument. No workbook is changed. Existing
unrelated rows are preserved and are not interpreted as proof of correctness.
"""
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET
from zipfile import ZipFile

T = "urn:oasis:names:tc:opendocument:xmlns:table:1.0"
X = "urn:oasis:names:tc:opendocument:xmlns:text:1.0"
M = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
P = "http://schemas.openxmlformats.org/package/2006/relationships"


def ods_rows(path, sheet):
    with ZipFile(path) as archive:
        root = ET.fromstring(archive.read("content.xml"))
    table = next(t for t in root.iter(f"{{{T}}}table") if t.get(f"{{{T}}}name") == sheet)
    result = []
    for row in table.findall(f"{{{T}}}table-row"):
        cells = []
        for cell in row.findall(f"{{{T}}}table-cell"):
            value = " ".join("".join(p.itertext()) for p in cell.findall(f"{{{X}}}p"))
            repeat = int(cell.get(f"{{{T}}}number-columns-repeated", "1"))
            # Trailing blank cells may repeat to the maximum spreadsheet width.
            if value:
                cells.extend([value] * repeat)
            elif len(cells) < 32:
                cells.extend([""] * min(repeat, 32 - len(cells)))
        if any(cells):
            result.append(cells)
    return result


def xlsx_rows(path, sheet):
    with ZipFile(path) as archive:
        wb = ET.fromstring(archive.read("xl/workbook.xml"))
        entry = next(s for s in wb.iter(f"{{{M}}}sheet") if s.get("name") == sheet)
        rels = ET.fromstring(archive.read("xl/_rels/workbook.xml.rels"))
        target = next(r.get("Target") for r in rels.findall(f"{{{P}}}Relationship")
                      if r.get("Id") == entry.get(f"{{{R}}}id"))
        member = target.lstrip("/") if target.startswith("/") else "xl/" + target
        strings = []
        if "xl/sharedStrings.xml" in archive.namelist():
            shared = ET.fromstring(archive.read("xl/sharedStrings.xml"))
            strings = ["".join(t.text or "" for t in si.iter(f"{{{M}}}t"))
                       for si in shared.findall(f"{{{M}}}si")]
        root = ET.fromstring(archive.read(member))
    rows = []
    for row in root.iter(f"{{{M}}}row"):
        values = []
        for cell in row.findall(f"{{{M}}}c"):
            letters = re.match(r"[A-Z]+", cell.get("r")).group()
            index = 0
            for ch in letters:
                index = index * 26 + ord(ch) - ord("A") + 1
            while len(values) < index:
                values.append("")
            value = cell.findtext(f"{{{M}}}v", default="")
            if cell.get("t") == "s":
                value = strings[int(value)]
            elif cell.get("t") == "inlineStr":
                value = "".join(x.text or "" for x in cell.iter(f"{{{M}}}t"))
            values[index - 1] = value
        if any(values):
            rows.append(values)
    return rows


def content(rows, width):
    return [tuple((row + [""] * width)[:width]) for row in rows]


def main():
    reg = Path(sys.argv[1])
    org = reg / "stream-organization-unfolding.ods"
    test = reg / "stream-test-results.ods"
    scenarios = ods_rows(org, "Scenarios")
    links = ods_rows(test, "Scenario links")
    claims = ods_rows(test, "Claims index")
    runs = ods_rows(test, "Test runs")
    seeds = ods_rows(org, "Seeds")
    questions = ods_rows(org, "Questions")
    findings = ods_rows(org, "Findings")
    traces = ods_rows(org, "Traces")

    def ids(rows):
        return {row[0] for row in rows[1:]}

    scenario_ids = ids(scenarios)
    claim_ids = ids(claims)
    assert len(scenario_ids) == len(scenarios) - 1, "duplicate scenario ID"
    assert len(ids(links)) == len(links) - 1, "duplicate scenario link ID"
    assert {"SC-S01", "SC-S02", "SC-P01", "SC-P02", "SC-P03", "SC-X01"} <= scenario_ids
    for link in links[1:]:
        assert link[1] in scenario_ids, ("unknown scenario", link[0], link[1])
        assert link[2].startswith("test:") and link[2][5:] in claim_ids, ("unknown claim", link[0], link[2])

    lookup = {"SEED": ids(seeds), "Q": ids(questions), "F": ids(findings), "TR-": ids(traces)}
    tests = {"CL": claim_ids, "TR": ids(runs)}
    for row in scenarios[1:]:
        for ref in re.findall(r"\b(org|test):((?:SEED-\d+|TR-\d+|TR\d+|CL\d+|Q\d+|F\d+))", " ".join(row)):
            prefix, ident = ref
            groups = lookup if prefix == "org" else tests
            family = next((kind for kind in sorted(groups, key=len, reverse=True) if ident.startswith(kind)), None)
            assert family and ident in groups[family], ("unresolved scenario reference", row[0], ref)

    for path, sheet, width in ((org, "Scenarios", 11), (test, "Scenario links", 7)):
        counterpart = path.with_suffix(".xlsx")
        assert content(ods_rows(path, sheet), width) == content(xlsx_rows(counterpart, sheet), width), (sheet, "ODS/XLSX differ")

    root = reg.parent.parent
    for rel in ("labs/2026-12-09-lean-v0-1c-verification-preparation-codex/evidence/20261210T031628672567Z.stdout",
                "labs/2026-12-09-lean-v0-1c-verification-preparation-codex/evidence/20261210T033119523455Z.stdout"):
        assert (root / rel).is_file(), ("missing Lean lab evidence", rel)
    print(f"PASS: {len(scenario_ids)} scenarios, {len(links)-1} scenario links; referenced claims and ODS/XLSX cells agree; Lean evidence exists")
    print("LIMIT: IDs and file existence do not establish semantic entailment or proof-to-code correspondence")


if __name__ == "__main__":
    main()
