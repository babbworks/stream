#!/usr/bin/env python3
"""Keep STREAM's record: the element index and labs.

Commands never commit, push or fetch. See design/README.md.
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recordlib import elements  # noqa: E402
from recordlib.repo import Refused, Repo  # noqa: E402


def elements_command(repo, args):
    if args.action == "build":
        print(f"{elements.INDEX}: {len(elements.build(repo))} elements")
    else:
        elements.check(repo)
        print(f"{elements.INDEX} is current")
    return 0


def parser():
    top = argparse.ArgumentParser(prog="record.py", description=__doc__)
    top.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[2],
                     help="checkout to work on (default: the one holding this tool)")
    areas = top.add_subparsers(dest="area", required=True)
    element = areas.add_parser("elements", help="the element index")
    element.add_argument("action", choices=["build", "check"])
    element.set_defaults(handler=elements_command)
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
