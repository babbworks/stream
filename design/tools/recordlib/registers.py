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


def read(path):
    path = Path(path)
    if not path.is_file():
        return []
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def write(path, columns, rows):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text(columns, rows), encoding="utf-8")


def require_author(repo, author):
    known = [row["id"] for row in read(repo.root / AUTHORS)]
    if author not in known:
        raise Refused(f"unknown author '{author}'; add them to {AUTHORS} (known: {', '.join(known) or 'none'})")
