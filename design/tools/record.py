#!/usr/bin/env python3
"""Keep STREAM's record: the element index and labs.

Commands never commit, push or fetch. See design/README.md.
"""
import argparse
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recordlib import elements, engage, evidence, labs, proposals, publish, reader, status, working  # noqa: E402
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


def lab_test(repo, args):
    run = evidence.run(repo, labs.load(repo, args.lab), args.command, args.by)
    print(f"recorded run {run['id']}: exit {run['exit']}" + (" (it changed lab files)" if run["changed_files"] else ""))
    return 0


def lab_note(repo, args):
    path = evidence.note(repo, labs.load(repo, args.lab), args.text, args.by)
    print(f"noted in {path.relative_to(repo.root)}")
    return 0


def lab_attach(repo, args):
    path = evidence.attach(labs.load(repo, args.lab), args.path, args.kind)
    print(f"attached {path.relative_to(repo.root)}")
    return 0


def lab_status(repo, args):
    status.append(repo, args.lab, args.status, args.by, args.date, args.learned)
    print(f"{args.lab} is {args.status}; run: record.py lab index")
    return 0


def lab_index(repo, args):
    status.write_index(repo)
    print("labs/labs.csv and labs/engagements.csv written")
    return 0


def lab_check(repo, args):
    failures, warnings = publish.problems(repo, args.lab)
    for warning in warnings:
        print(f"warn: {warning}")
    for failure in failures:
        print(f"FAIL: {failure}")
    print(f"{len(failures)} failure(s), {len(warnings)} warning(s)")
    return 1 if failures else 0


def lab_publish(repo, args):
    for warning in publish.publish(repo, labs.load(repo, args.lab), args.date):
        print(f"warn: {warning}")
    print(f"{args.lab} is frozen. It is published when this reaches main.")
    return 0


def reader_test(repo, args):
    run = reader.run(repo, args.variant, args.command, args.by)
    print(f"recorded run {run['id']}: exit {run['exit']}"
          + (" (uncommitted changes in the reader folder)" if run["uncommitted_changes"] else "")
          + (" (it changed reader files)" if run["changed_files"] else ""))
    return 0


def reader_check(repo, args):
    failures, warnings = reader.check(repo)
    for line in warnings:
        print(f"warn: {line}")
    for line in failures:
        print(f"fail: {line}", file=sys.stderr)
    print(f"{len(failures)} failure(s), {len(warnings)} warning(s)")
    return 1 if failures else 0


def lab_promote(repo, args):
    row = proposals.promote(repo, args.lab, args.ref, args.kind, args.target, args.summary, args.by,
                            args.evidence, args.date)
    print(f"proposed {row['id']}: {row['summary']}")
    return 0


def proposal_list(repo, args):
    for row in proposals.latest(repo).values():
        if args.state in (None, row["state"]):
            print(f"{row['id']}  {row['state']:<10} {row['target']:<22} {row['summary']}")
    return 0


def proposal_move(repo, args):
    row = proposals.move(repo, args.id, args.state, args.by, args.date, args.adopted_in, args.note, args.evidence)
    print(f"{row['id']} is now {row['state']}")
    return 0


def proposal_check(repo, args):
    failures = proposals.check(repo)
    for line in failures:
        print(f"fail: {line}", file=sys.stderr)
    print(f"{len(failures)} failure(s)")
    return 1 if failures else 0


def proposal_commands(areas):
    area = areas.add_parser("proposal", help="the promotion queue: lab work offered to the spec or a reader").add_subparsers(
        dest="action", required=True)
    listing = area.add_parser("list", help="each proposal's current state")
    listing.add_argument("--state", choices=proposals.STATES)
    listing.set_defaults(handler=proposal_list)
    state = area.add_parser("state", help="move a proposal; earlier rows stay")
    state.add_argument("id")
    state.add_argument("state", choices=proposals.STATES)
    state.add_argument("--by", required=True)
    state.add_argument("--in", dest="adopted_in", default="", help="for adopted: <version>@<revision> or r<n>")
    state.add_argument("--note", default="")
    state.add_argument("--evidence", action="append", default=[], help="a passing run id from the lab; repeatable")
    state.add_argument("--date", default=date.today().isoformat())
    state.set_defaults(handler=proposal_move)
    area.add_parser("check", help="run every proposal rule; writes nothing").set_defaults(handler=proposal_check)
    return area


def reader_commands(areas):
    area = areas.add_parser("reader", help="the readers: versions, revisions and recorded test runs").add_subparsers(
        dest="action", required=True)
    test = area.add_parser("test", help="run a command in a reader's folder and record it",
                           usage="record.py reader test <variant> --by <author> -- <command> ...")
    test.add_argument("variant")
    test.add_argument("--by", required=True)
    test.set_defaults(handler=reader_test)
    area.add_parser("check", help="run every reader rule; writes nothing").set_defaults(handler=reader_check)
    return area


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
    test = lab.add_parser("test", help="run a command in the working folder and record it",
                          usage="record.py lab test <id> --by <author> -- <command> ...")
    test.add_argument("lab")
    test.add_argument("--by", required=True)
    test.set_defaults(handler=lab_test)
    note = lab.add_parser("note", help="record a dated observation")
    note.add_argument("lab")
    note.add_argument("text")
    note.add_argument("--by", required=True)
    note.set_defaults(handler=lab_note)
    attach = lab.add_parser("attach", help="copy a file into the lab")
    attach.add_argument("lab")
    attach.add_argument("path")
    attach.add_argument("--as", dest="kind", required=True, choices=["artifact", "evidence"])
    attach.set_defaults(handler=lab_attach)
    state = lab.add_parser("status", help="add a status row; earlier rows stay")
    state.add_argument("lab")
    state.add_argument("status", choices=status.STATUSES)
    state.add_argument("--by", required=True)
    state.add_argument("--learned", default="")
    state.add_argument("--date", default=date.today().isoformat())
    state.set_defaults(handler=lab_status)
    promote = lab.add_parser("promote", help="offer something this lab found to the spec or a reader; the lab does not change")
    promote.add_argument("lab")
    promote.add_argument("ref", help="what in the lab, e.g. file:experiments/v01b-reader/stream01b/kernel.py")
    promote.add_argument("--kind", required=True, choices=proposals.KINDS)
    promote.add_argument("--target", required=True, help="spec:<version>[#section] or reader:<variant>")
    promote.add_argument("--summary", required=True)
    promote.add_argument("--by", required=True)
    promote.add_argument("--evidence", action="append", default=[], help="a passing run id from this lab; repeatable")
    promote.add_argument("--date", default=date.today().isoformat())
    promote.set_defaults(handler=lab_promote)
    lab.add_parser("index", help="rewrite the generated lab tables").set_defaults(handler=lab_index)
    check = lab.add_parser("check", help="run every rule; writes nothing")
    check.add_argument("lab", nargs="?")
    check.set_defaults(handler=lab_check)
    freeze = lab.add_parser("publish", help="check, then freeze a lab")
    freeze.add_argument("lab")
    freeze.add_argument("--date", default=date.today().isoformat())
    freeze.set_defaults(handler=lab_publish)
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
    reader_commands(areas)
    proposal_commands(areas)
    return top


def split_command(argv):
    """For `lab test`, everything after -- is the command to run, not our options."""
    if "--" in argv:
        cut = argv.index("--")
        if ("lab", "test") in zip(argv[:cut], argv[1:cut]) or ("reader", "test") in zip(argv[:cut], argv[1:cut]):
            return argv[:cut], argv[cut + 1:]
    return argv, []


def main(argv=None):
    own, command = split_command(list(sys.argv[1:] if argv is None else argv))
    try:
        args = parser().parse_args(own)
    except SystemExit as stop:
        return int(stop.code or 0)
    if getattr(args, "action", None) == "test":
        args.command = command
    try:
        return args.handler(Repo(args.repo), args)
    except Refused as refusal:
        print(f"record: {refusal}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
