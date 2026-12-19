#!/usr/bin/env python3
"""Seed a rich demo dataset into a Stream workspace.

The app is hard to judge empty. This writes demo content through the
real Writer/provisioning path (never by editing log files): a
provisioned babb-work board with questions, logger notes, facet
assertions (topic/service/sensitivity, private included), dispatch ->
return -> review -> join acts in three lifecycle states, refusal
journal samples, and long CAS material; a demo-factory board; and a
demo-books board carrying the grant demo (books fold +54/-54).

Safety: every request key is fixed, so re-running is idempotent and
adds nothing. A board that already has acts but is not listed in the
demo marker (workspace/.writer/demo-seed.json) is never touched:
the run refuses before writing anything unless --force-demo is
given. Nothing is ever deleted or overwritten.

Usage:
    python3 -I kernel/v0.1c/app/seed_demo.py [--workspace DIR]
    python3 -I kernel/v0.1c/app/seed_demo.py --doctor
    python3 -I kernel/v0.1c/app/server.py [WORKSPACE]
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import gen2_adapter  # noqa: E402
import logger_service  # noqa: E402
import provision_service  # noqa: E402
import questions_service  # noqa: E402
import writer_boundary  # noqa: E402

MARKER_NAME = "demo-seed.json"
BOARDS = ("babb-work", "demo-factory", "demo-books")
LONG_TEXT = (
    "Demo long-form note. " + " ".join(
        f"Sentence {i}: the log records acts, not calculations; "
        "views fold the log and can be rebuilt at any time."
        for i in range(1, 16)))

QUESTIONS = [
    # key, principal, topic, sensitivity, text
    ("demo-q-join", "morgen", "join",
     "internal", "What completeness predicate should gate a "
     "multi-return join: all-of, any-of, or n-of-m?"),
    ("demo-q-private", "morgen", "privacy",
     "private", "Private demo question: who may reveal private "
     "text in the side panel?"),
    ("demo-q-reader", "claude", "reader",
     "internal", "Which board header facts help most at a glance: "
     "owner, members, grants, books, or head digest?"),
    ("demo-q-kernel", "codex", "stream",
     "public", "Does the independent kernel refuse an undeclared "
     "kind in the sample stratum with 712?"),
    ("demo-q-factory", "muse", "manufacturing",
     "internal", "What would a machine-shop cell sign-off predicate "
     "name: roles, counts, or named people?"),
    ("demo-q-books", "morgen", "accounting",
     "public", "Do the demo books fold to +54 / -54 kg of "
     "steel-bar-4140?"),
    ("demo-q-long", "claude", "design",
     "internal", LONG_TEXT.replace("note", "question", 1)),
    ("demo-q-bonjour", "morgen", "bonjour",
     "internal", "Is the laptop witness two-phase ordering clear "
     "enough to run without help?"),
]

NOTES = [
    ("demo-n-landed", "muse", "stream", "internal",
     "Demo note: dispatch, returns and review services merged; "
     "join promotes a single return today."),
    ("demo-n-private", "morgen", "operations", "private",
     "Private demo note: sensitivity facet hides this by default "
     "in list rows."),
    ("demo-n-public", "claude", "design", "public",
     "Public demo note: mono base, meaning carried by glyph, "
     "weight and text prefix."),
    ("demo-n-audit", "codex", "security", "internal",
     "Demo note: board-name traversal closed; ../../x refuses "
     "before any directory is created."),
    ("demo-n-cas", "muse", "writer", "internal", LONG_TEXT),
    ("demo-n-facets", "morgen", "registry", "internal",
     "Demo note: topic, service and sensitivity are facet "
     "assertions citing the capture digest."),
    ("demo-n-refusal", "codex", "authority", "internal",
     "Demo note: refusals are durable, operator-only, and never "
     "board-visible."),
    ("demo-n-steel", "claude", "machine-shop", "public",
     "Demo note: 24 kg plus 30 kg of steel-bar-4140 posted under "
     "grant on the demo-books board."),
]

FACTORY_QUESTIONS = [
    ("demo-fq-cell", "morgen", "manufacturing", "internal",
     "Which sensor pair must both report before the cell joins?"),
    ("demo-fq-signoff", "claude", "machine-shop", "public",
     "Who signs off a finished part: operator, inspector, or both?"),
]
FACTORY_NOTES = [
    ("demo-fn-shift", "muse", "operations", "internal",
     "Demo factory note: shift handover recorded as acts, "
     "not as a mutable status field."),
    ("demo-fn-private", "morgen", "finance", "private",
     "Private demo factory note: unit cost stays CAS-bound."),
]


class SeedRefusal(RuntimeError):
    pass


def make_writer(workspace: pathlib.Path) -> writer_boundary.Writer:
    return writer_boundary.Writer(
        workspace / ".writer", gen2_adapter.judge,
        canonicalize=gen2_adapter.canonical_act)


def marker_path(workspace: pathlib.Path) -> pathlib.Path:
    return workspace / ".writer" / MARKER_NAME


def read_marker(workspace: pathlib.Path) -> dict:
    path = marker_path(workspace)
    if path.exists():
        try:
            return json.loads(path.read_text())
        except (ValueError, OSError):
            return {}
    return {}


def guard(writer, workspace, force_demo: bool) -> None:
    """Refuse before writing if a target board has acts that this
    seeder did not put there (no marker entry) and --force-demo
    was not given. Existing non-demo boards are never overwritten."""
    marked = set(read_marker(workspace).get("boards", []))
    blocked = [b for b in BOARDS
               if writer.board(b).acts() and b not in marked]
    if blocked and not force_demo:
        raise SeedRefusal(
            f"board(s) {blocked} already have acts and no demo "
            f"marker; refusing to seed into them. Re-run with "
            f"--force-demo to add demo acts alongside (nothing is "
            f"deleted), or choose another --workspace.")


def _env(board, principal, key, act, service, topic="dispatch",
         sensitivity="internal"):
    return {"request_key": key, "board": board,
            "principal": principal, "recorder": principal,
            "operator_stance": "operator",
            "scope_pin": {"board": board, "service": service},
            "bridge": {"id": f"bridge/demo-seed-{service}/1"},
            "facets": {"topic": topic, "service": service,
                       "sensitivity": sensitivity},
            "act": act}


def _facets(writer, board, principal, key, digest, topic, service,
            sensitivity="internal"):
    out = []
    for facet, value in (("topic", topic), ("service", service),
                         ("sensitivity", sensitivity)):
        fact = gen2_adapter.facet_assertion_act(
            board, principal, digest, facet, value)
        fact.pop("actor", None)
        fact.pop("board", None)
        out.append(writer.submit(_env(
            board, principal, f"{key}:facet:{facet}", fact, service,
            topic, sensitivity)))
    return out


def _dispatch_loop(writer, board, slug, agent, stage):
    """One dispatch in a chosen lifecycle state: assigned, returned,
    or joined (dispatch ASSIGN c124 reported, return NOTE c74
    reported, review GRADE c42 enacted, join ATTEST c10 enacted;
    kinds dispatch/return/review/join declared at provisioning)."""
    receipts = []
    dispatch = {"kind": "act", "c": 124, "phase": "instant",
                "stratum": "reported", "s": "morgen", "o": agent,
                "k": "dispatch",
                # ASSIGN m is the may-limit (ordinal/quantity/void);
                # void = explicit-open, text m refuses 710.
                "m": {"type": "void"},
                "src": "demo-seed",
                "data": {"kernel": {},
                         "bridge": {"dispatch": {
                             "assignee": agent, "slug": slug}},
                         "provenance": {"source": "demo-seed"}}}
    r = writer.submit(_env(board, "morgen", f"demo-dispatch-{slug}",
                           dispatch, "dispatch"))
    receipts.append(r)
    if r["status"] == "accepted":
        receipts += _facets(writer, board, "morgen",
                            f"demo-dispatch-{slug}",
                            r["act_digest"], "dispatch", "dispatch")
    if stage == "assigned" or r["status"] != "accepted":
        return receipts
    ret = {"kind": "act", "c": 74, "phase": "instant",
           "stratum": "reported", "s": agent, "o": board,
           "k": "return",
           "m": {"type": "text",
                 "value": f"demo return {slug} from {agent}"},
           "src": "demo-seed",
           "cites": [r["act_digest"].removeprefix("sha256:")],
           "data": {"kernel": {},
                    "bridge": {"return": {"slug": slug}},
                    "provenance": {"source": "demo-seed"}}}
    rr = writer.submit(_env(board, agent, f"demo-return-{slug}",
                            ret, "returns", topic="returns"))
    receipts.append(rr)
    if rr["status"] == "accepted":
        receipts += _facets(writer, board, agent,
                            f"demo-return-{slug}", rr["act_digest"],
                            "returns", "returns")
    if stage == "returned" or rr["status"] != "accepted":
        return receipts
    review = {"kind": "act", "c": 42, "phase": "instant",
              "stratum": "enacted", "s": "morgen", "o": board,
              "k": "review",
              "m": {"type": "text",
                    "value": f"demo review accept {slug}"},
              "src": "demo-seed",
              "cites": [rr["act_digest"].removeprefix("sha256:")],
              "data": {"kernel": {},
                       "bridge": {"review": {"verdict": "accept"}},
                       "provenance": {"source": "demo-seed"}}}
    rv = writer.submit(_env(board, "morgen", f"demo-review-{slug}",
                            review, "review", topic="review"))
    receipts.append(rv)
    if rv["status"] == "accepted":
        receipts += _facets(writer, board, "morgen",
                            f"demo-review-{slug}", rv["act_digest"],
                            "review", "review")
    join = {"kind": "act", "c": 10, "phase": "instant",
            "stratum": "enacted", "s": "morgen", "o": board,
            "k": "join",
            "m": {"type": "text",
                  "value": f"demo join {slug}: return promoted"},
            "src": "demo-seed",
            "cites": [rr["act_digest"].removeprefix("sha256:")],
            "data": {"kernel": {},
                     "bridge": {"join": {"slug": slug}},
                     "provenance": {"source": "demo-seed"}}}
    jn = writer.submit(_env(board, "morgen", f"demo-join-{slug}",
                            join, "review", topic="join"))
    receipts.append(jn)
    if jn["status"] == "accepted":
        receipts += _facets(writer, board, "morgen",
                            f"demo-join-{slug}", jn["act_digest"],
                            "join", "review")
    return receipts


def _refusal_samples(writer, board):
    """Two durable refusal-journal samples: undeclared kind (712)
    and a stranger defining a kind without grant (702). Fixed keys,
    so re-runs return the same receipts, never a second refusal."""
    ghost = {"kind": "act", "c": 74, "phase": "instant",
             "stratum": "reported", "s": "morgen", "o": board,
             "k": "ghost-kind",
             "m": {"type": "text", "value": "demo refusal sample"},
             "src": "demo-seed",
             "data": {"kernel": {}, "bridge": {},
                      "provenance": {"source": "demo-seed"}}}
    stranger = {"kind": "define_kind", "c": 18,
                "data": {"kernel": {"name": "smuggled",
                                    "unit": "assertion",
                                    "axes": None},
                         "bridge": {},
                         "provenance": {"source": "demo-seed"}}}
    return [
        writer.submit(_env(board, "morgen", "demo-refusal-ghost-kind",
                           ghost, "writer", topic="authority")),
        writer.submit(_env(board, "stranger",
                           "demo-refusal-stranger-define",
                           stranger, "writer", topic="authority")),
    ]


def seed(workspace: pathlib.Path, force_demo: bool = False) -> dict:
    workspace.mkdir(parents=True, exist_ok=True)
    writer = make_writer(workspace)
    guard(writer, workspace, force_demo)
    summary = {"workspace": str(workspace), "boards": {}}

    provision_service.provision(writer, board="babb-work")
    for key, principal, topic, sensitivity, text in QUESTIONS:
        questions_service.capture(
            writer, board="babb-work", principal=principal,
            text=text, topic=topic, sensitivity=sensitivity,
            request_key=key)
    for key, principal, topic, sensitivity, text in NOTES:
        logger_service.capture(
            writer, board="babb-work", principal=principal,
            text=text, topic=topic, sensitivity=sensitivity,
            request_key=key)
    _dispatch_loop(writer, "babb-work", "joined-loop", "claude",
                   "joined")
    _dispatch_loop(writer, "babb-work", "awaiting-review", "codex",
                   "returned")
    _dispatch_loop(writer, "babb-work", "just-assigned", "muse",
                   "assigned")
    _refusal_samples(writer, "babb-work")

    provision_service.provision(writer, board="demo-factory")
    for key, principal, topic, sensitivity, text in FACTORY_QUESTIONS:
        questions_service.capture(
            writer, board="demo-factory", principal=principal,
            text=text, topic=topic, sensitivity=sensitivity,
            request_key=key)
    for key, principal, topic, sensitivity, text in FACTORY_NOTES:
        logger_service.capture(
            writer, board="demo-factory", principal=principal,
            text=text, topic=topic, sensitivity=sensitivity,
            request_key=key)
    _dispatch_loop(writer, "demo-factory", "cell-signoff", "claude",
                   "returned")

    for env in gen2_adapter.grant_demo_envelopes(board="demo-books"):
        writer.submit(env)

    marker = {"demo": True, "version": 1, "boards": list(BOARDS),
              "seeded_by": "seed_demo.py"}
    marker_path(workspace).write_text(
        json.dumps(marker, indent=2, sort_keys=True) + "\n")
    summary["boards"] = doctor(writer)["boards"]
    return summary


def doctor(writer=None, workspace: pathlib.Path | None = None) -> dict:
    if writer is None:
        writer = make_writer(workspace)
    boards = {}
    for board in BOARDS:
        acts = writer.board(board).acts()
        facets = sum(
            1 for rec in acts
            if isinstance(((rec["envelope"]["act"].get("data") or {})
                           .get("kernel") or {}).get(
                               "facet_assertion"), dict))
        boards[board] = {
            "acts": len(acts),
            "questions": questions_service.list_questions(
                writer, board)["count"] if acts else 0,
            "notes": logger_service.list_notes(
                writer, board)["count"] if acts else 0,
            "facet_assertions": facets,
            "refusals": len(writer.board(board).refusals()),
            "chain": writer.board(board).verify(),
        }
    return {"boards": boards}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Seed Stream demo data through the real Writer")
    parser.add_argument("--workspace", default="~/stream-workspace",
                        help="workspace directory "
                             "(default ~/stream-workspace)")
    parser.add_argument("--doctor", action="store_true",
                        help="print board counts and exit")
    parser.add_argument("--force-demo", action="store_true",
                        help="seed even if a target board already "
                             "has non-demo acts (adds alongside, "
                             "never deletes)")
    args = parser.parse_args(argv)
    workspace = pathlib.Path(args.workspace).expanduser()
    if args.doctor:
        print(json.dumps(doctor(workspace=workspace), indent=2))
        return 0
    try:
        summary = seed(workspace, force_demo=args.force_demo)
    except SeedRefusal as exc:
        print(f"refused: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(summary, indent=2))
    print(f"\nSeeded. Run the app:\n"
          f"  python3 -I kernel/v0.1c/app/server.py "
          f"{workspace}\n"
          f"then open http://127.0.0.1:8765/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
