"""CSV registers. The CSV files are the source of truth."""
import csv
import io
from pathlib import Path

from .repo import Refused

AUTHORS = "design/register/authors.csv"


def text(columns, rows):
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=columns, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()


def line_ending(raw):
    """The ending a file mostly uses: "\r\n" if CRLF lines outnumber bare LF lines, else "\n". An empty file gets "\n"."""
    crlf = raw.count(b"\r\n")
    return "\r\n" if crlf > raw.count(b"\n") - crlf else "\n"


def to_ending(text, ending):
    return text.replace("\r\n", "\n").replace("\n", ending)


def write_like(path, new_text):
    """Write text so a file that already exists keeps its own line ending (a CRLF register stays CRLF)."""
    path = Path(path)
    ending = line_ending(path.read_bytes()) if path.is_file() else "\n"
    path.write_bytes(to_ending(new_text, ending).encode("utf-8"))


def read(path):
    path = Path(path)
    if not path.is_file():
        return []
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def write(path, columns, rows):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    write_like(path, text(columns, rows))


def require_author(repo, author):
    known = [row["id"] for row in read(repo.root / AUTHORS)]
    if author not in known:
        raise Refused(f"unknown author '{author}'; add them to {AUTHORS} (known: {', '.join(known) or 'none'})")
