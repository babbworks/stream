"""The element index, read from the marks in the design prose."""
import json
import re

from . import registers
from .repo import Refused, inside

COLUMNS = ["id", "section", "kind", "name"]
INDEX = "design/register/elements.csv"


def _attributes(line):
    """(local id, data-* values) from an attribute line such as {: #x data-kind="math"}."""
    values = dict(re.findall(r'data-([a-z]+)="([^"]*)"', line))
    anchor = re.search(r"(?<!\S)#([\w-]+)", re.sub(r'"[^"]*"', '""', line.replace("{:", " ")))
    return (anchor.group(1) if anchor else ""), values


def parse_section(section_id, source, path):
    """Marked blocks and open questions, in file order."""
    found, questions, fenced = [], False, False
    lines = source.split("\n")
    skip = -1
    for number, line in enumerate(lines):
        if line.startswith(("```", "~~~")):
            fenced = not fenced
        if fenced or number == skip:
            continue
        if line.startswith("### "):
            questions = line[4:].strip().casefold() == "open questions"
        if questions and line.startswith("#### "):
            name = line[5:].strip()
            following = lines[number + 1] if number + 1 < len(lines) else ""
            local, values = _attributes(following) if following.startswith("{:") else ("", {})
            if not local:
                raise Refused(f"{path}: question '{name}' has no explicit id; add {{: #... }} on the next line")
            found.append((local, values.get("kind", "question"), values.get("name", name)))
            skip = number + 1
        elif line.startswith("{:") and "data-kind=" in line:
            local, values = _attributes(line)
            if not local or not values.get("name"):
                raise Refused(f"{path}: line {number + 1}: a marked element needs an id and data-name")
            found.append((local, values["kind"], values["name"]))
    return [{"id": f"{section_id}-{local}", "section": section_id, "kind": kind, "name": name}
            for local, kind, name in found]


def collect(repo):
    index = json.loads(inside(repo.root, "design/stream.json").read_text(encoding="utf-8"))
    found, seen = [], set()
    for section in index["sections"]:
        relative = f"design/stream/{section['id']}.md"
        path = inside(repo.root, relative)
        if not path.is_file():
            raise Refused(f"missing section file: {relative}")
        for element in parse_section(section["id"], path.read_text(encoding="utf-8"), relative):
            if element["id"] in seen:
                raise Refused(f"{relative}: duplicate element id {element['id']}")
            seen.add(element["id"])
            found.append(element)
    return found


def build(repo):
    found = collect(repo)
    registers.write(inside(repo.root, INDEX), COLUMNS, found)
    return found


def check(repo):
    path = inside(repo.root, INDEX)
    current = registers.text(COLUMNS, collect(repo))
    if not path.is_file() or path.read_text(encoding="utf-8") != current:
        raise Refused(f"{INDEX} is stale; run: record.py elements build")
