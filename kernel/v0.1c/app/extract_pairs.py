"""Extract the proposed accounting vocabulary from the repository ODS.

The generated file is an attributed Reader reference snapshot, not a profile,
pack adoption, or an inference from log entries.
"""
import hashlib
import json
import re
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SOURCE = ROOT / "design/registers/stream-accounting-pairs.ods"
OUTPUT = Path(__file__).resolve().parent / "data" / "accounting-pairs.json"
TABLE = "{urn:oasis:names:tc:opendocument:xmlns:table:1.0}"
TEXT = "{urn:oasis:names:tc:opendocument:xmlns:text:1.0}"


def rows(table):
    for row in table.iter(TABLE + "table-row"):
        cells = []
        for cell in row:
            if cell.tag not in (TABLE + "table-cell", TABLE + "covered-table-cell"):
                continue
            repeat = int(cell.get(TABLE + "number-columns-repeated", "1"))
            paragraphs = ["".join(p.itertext()) for p in cell.iter(TEXT + "p")]
            value = "\n".join(paragraphs)
            # Empty spreadsheet tails can repeat thousands of cells.
            if len(cells) < 100:
                cells.extend([value] * min(repeat, 100 - len(cells)))
        if any(cells):
            yield cells


def extract(path):
    data = path.read_bytes()
    with zipfile.ZipFile(path) as archive:
        root = ET.fromstring(archive.read("content.xml"))
    tables = {t.get(TABLE + "name"): t for t in root.iter(TABLE + "table")}
    result = {"schema": "stream/reader-accounting-reference/1", "status": "proposed source vocabulary; not an adopted profile",
              "source": "design/registers/stream-accounting-pairs.ods",
              "source_sha256": hashlib.sha256(data).hexdigest()}
    for name, key in (("Pairs", "pairs"), ("Phrases (56)", "phrases")):
        source_rows = list(rows(tables[name]))
        header = source_rows[0]
        result[key] = [dict(zip(header, row[:len(header)])) for row in source_rows[1:]
                       if row and re.fullmatch(r"[A-Z]\d{2}(?:-[UD])?", row[0])]
    if len(result["pairs"]) != 28 or len(result["phrases"]) != 56:
        raise ValueError("expected 28 pairs and 56 phrases; inspect the source workbook")
    return result


def main():
    doc = extract(SOURCE)
    OUTPUT.write_text(json.dumps(doc, ensure_ascii=False, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(f"{len(doc['pairs'])} pairs; {len(doc['phrases'])} phrases; source sha256:{doc['source_sha256']}")


if __name__ == "__main__":
    main()
