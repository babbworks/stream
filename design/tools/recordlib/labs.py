"""Lab folders: their names, their contents and lab.json."""
import json
import os
import re
from dataclasses import dataclass
from datetime import date as calendar
from pathlib import Path

from . import registers
from .repo import MAIN, Refused, inside

LAB_ID = re.compile(r"\d{4}-\d{2}-\d{2}-[a-z0-9]+(?:-[a-z0-9]+)*")

GUIDE = """# Lab {id}

Question: {question}
Base: {base}
Working folder: {work}

- Read `design/README.md` first.
- Change files in the working folder, never in `files/`. Run
  `record.py lab save {id}` to capture them.
- Run every test through `record.py lab test {id} --by <author> -- <command>`.
  Never write or edit anything in `evidence/` by hand.
- Record what you touched with `record.py lab engage`.
- Keep failed attempts. Say what each one showed in `README.md`.
- Put no secrets, personal data or paths from this machine in the lab.
- Do not mark a lab accepted or rejected unless the owner decided it.
- A published lab does not change. Add to `notes/` or start a new lab.
"""

README = """# {title}

## Question

{question}

## What was done

## What was learned
"""


@dataclass
class Lab:
    id: str
    folder: Path
    data: dict


def folder(repo, lab_id):
    if not LAB_ID.fullmatch(lab_id):
        raise Refused(f"'{lab_id}' is not a lab id (YYYY-MM-DD-title-author)")
    return inside(repo.root, f"labs/{lab_id}")


def new_id(date, title, author):
    try:
        calendar.fromisoformat(date)
    except ValueError:
        raise Refused(f"date must be YYYY-MM-DD, not '{date}'")
    slug = "-".join(re.findall(r"[a-z0-9]+", title.lower()))
    if not slug:
        raise Refused(f"the title '{title}' has no letters or digits to name a folder with")
    return f"{date}-{slug}-{author}"


def work_label(lab_id):
    """The working folder as written into the lab: never a path from one machine."""
    if os.environ.get("STREAM_LAB_WORK"):
        return f"$STREAM_LAB_WORK/stream-lab--{lab_id}"
    return f"~/work/stream-lab--{lab_id}"


def resolve_base(repo, ref):
    """{"commit", "from"} for a new lab's base."""
    if not repo.has_main():
        raise Refused(f"{MAIN} is not here; fetch it first")
    if ref and LAB_ID.fullmatch(ref):
        parent = load(repo, ref)
        if not (parent.folder / "published.json").is_file():
            raise Refused(f"lab {ref} is not published, so it cannot be a base")
        return {"commit": parent.data["base"]["commit"], "from": ref}
    sha = repo.commit(ref or MAIN)
    if not repo.on_main(sha):
        raise Refused(f"base {sha[:12]} is not on {MAIN}")
    return {"commit": sha, "from": None}


def save(lab):
    path = lab.folder / "lab.json"
    if path.is_symlink():
        raise Refused(f"{lab.id}/lab.json is a symbolic link")
    path.write_text(json.dumps(lab.data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def load(repo, lab_id):
    home = folder(repo, lab_id)
    path = inside(repo.root, f"labs/{lab_id}/lab.json")
    if not path.is_file():
        raise Refused(f"no lab {lab_id}")
    return Lab(lab_id, home, json.loads(path.read_text(encoding="utf-8")))


def all_labs(repo):
    root = repo.root / "labs"
    if not root.is_dir():
        return []
    return [load(repo, p.name) for p in sorted(root.iterdir()) if (p / "lab.json").is_file()]


def create(repo, title, question, author, base, date, in_place):
    registers.require_author(repo, author)
    lab_id = new_id(date, title, author)
    home = folder(repo, lab_id)
    if home.exists():
        raise Refused(f"lab {lab_id} already exists")
    chosen = resolve_base(repo, base)
    for path in in_place:
        parts = Path(path).parts
        if not parts or Path(path).is_absolute() or ".." in parts or \
                repo.run("cat-file", "-e", f"{chosen['commit']}:{path.rstrip('/')}").returncode:
            raise Refused(f"in-place path {path} is not in the base commit")
    data = {"id": lab_id, "title": title, "question": question, "author": author, "created": date,
            "kind": "in-place" if in_place else "changes", "base": chosen, "removed": [], "engages": []}
    if in_place:
        data["paths"] = list(in_place)
    home.mkdir(parents=True)
    lab = Lab(lab_id, home, data)
    save(lab)
    stated = chosen["commit"] + (f" (from {chosen['from']})" if chosen["from"] else "")
    (home / "AGENTS.md").write_text(
        GUIDE.format(id=lab_id, question=question, base=stated, work=work_label(lab_id)), encoding="utf-8")
    (home / "CLAUDE.md").write_text("@AGENTS.md\n", encoding="utf-8")
    (home / "README.md").write_text(README.format(title=title, question=question), encoding="utf-8")
    for name in ([] if in_place else ["files"]) + ["artifacts", "evidence", "notes"]:
        (home / name).mkdir()
        (home / name / ".gitkeep").write_text("")
    from . import status  # status reads labs from here
    status.append(repo, lab_id, "open", author, date)
    return lab
