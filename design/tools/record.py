#!/usr/bin/env python3
"""Keep STREAM's record: the element index and labs.

Commands never commit, push or fetch. See design/README.md.
"""
import argparse
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recordlib import elements, engage, labs, working  # noqa: E402
from recordlib.repo import Refused, Repo  # noqa: E402


def elements_command(repo, args):
    if args.action == "build":
        print(f"{elements.INDEX}: {len(elements.build(repo))} elements")
    else:
        elements.check(repo)
        print(f"{elements.INDEX} is current")
    return 0


def lab_new(repo, args):
    lab = labs.create(repo, args.title, args.question, args.author, args.base, args.date, args.in_place)
    print(f"Created labs/{lab.id}/\nRead labs/{lab.id}/AGENTS.md before working on it.")
    return 0


def lab_open(repo, args):
    lab = labs.load(repo, args.lab)
    print(f"Working folder: {working.open_lab(repo, lab)}")
    return 0


def lab_save(repo, args):
    lab = labs.load(repo, args.lab)
    changes = working.save_lab(repo, lab)
    for change in changes:
        print(f"  {change.status:8} {change.path}")
    print(f"{lab.id}: {len(changes)} changed file(s) saved")
    for ref in engage.suggestions(repo, changes):
        if all(e["ref"] != ref for e in lab.data["engages"]):
            print(f"  consider: record.py lab engage {lab.id} {ref} --how changes")
    return 0


def lab_engage(repo, args):
    engage.add(repo, labs.load(repo, args.lab), args.ref, args.how)
    print(f"{args.lab} {args.how} {args.ref}")
    return 0


def lab_find(repo, args):
    found = engage.find(repo, args.words)
    for ref, title in found:
        print(f"{ref}  {title}")
    if not found:
        print("nothing matches")
    return 0


def lab_commands(areas):
    lab = areas.add_parser("lab", help="dated, authored pieces of work").add_subparsers(dest="action", required=True)
    new = lab.add_parser("new", help="create a lab folder")
    new.add_argument("title")
    new.add_argument("--question", required=True)
    new.add_argument("--author", required=True)
    new.add_argument("--base", help="a commit on main, or a published lab id (default: origin/main)")
    new.add_argument("--date", default=date.today().isoformat())
    new.add_argument("--in-place", action="append", default=[], metavar="PATH",
                     help="work that lives at paths of the base commit; repeat for several")
    new.set_defaults(handler=lab_new)
    for name, handler, text in (("open", lab_open, "create the working folder"),
                                ("save", lab_save, "capture what differs from the base")):
        command = lab.add_parser(name, help=text)
        command.add_argument("lab")
        command.set_defaults(handler=handler)
    engaged = lab.add_parser("engage", help="record what the lab touched")
    engaged.add_argument("lab")
    engaged.add_argument("ref")
    engaged.add_argument("--how", required=True, choices=engage.HOW)
    engaged.set_defaults(handler=lab_engage)
    find = lab.add_parser("find", help="search the indexes for references")
    find.add_argument("words", nargs="+")
    find.set_defaults(handler=lab_find)
    return lab


def parser():
    top = argparse.ArgumentParser(prog="record.py", description=__doc__)
    top.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[2],
                     help="checkout to work on (default: the one holding this tool)")
    areas = top.add_subparsers(dest="area", required=True)
    element = areas.add_parser("elements", help="the element index")
    element.add_argument("action", choices=["build", "check"])
    element.set_defaults(handler=elements_command)
    lab_commands(areas)
    return top


def main(argv=None):
    try:
        args = parser().parse_args(argv)
    except SystemExit as stop:
        return int(stop.code or 0)
    try:
        return args.handler(Repo(args.repo), args)
    except Refused as refusal:
        print(f"record: {refusal}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
