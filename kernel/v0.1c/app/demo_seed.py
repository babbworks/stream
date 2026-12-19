#!/usr/bin/env python3
"""Seed a workspace with demonstration boards, deliberately.

    python3 demo_seed.py WORKSPACE

Marker-guarded and idempotent: a workspace that already carries the marker is left
alone, and a workspace with other content but no marker is refused. It writes through
the Writer boundary in-process and never talks to a running server.
"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MARKER = ".stream-demo-seed"


def load(name):
    sys.path.insert(0, str(HERE))
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def seed(workspace):
    ws = Path(workspace).expanduser()
    ws.mkdir(parents=True, exist_ok=True)
    if (ws / MARKER).exists():
        return "already seeded; nothing changed"
    if any(ws.iterdir()):
        raise SystemExit(f"{ws} has content but no {MARKER}; refusing to seed a workspace that is not an empty demo")
    server, qs, ls, g2 = load("server"), load("questions_service"), load("logger_service"), load("gen2_adapter")
    w = server.App(ws).writer
    for env in g2.grant_demo_envelopes("babb-work"):
        w.submit(env)
    items = [("question", qs, "Which facets may a member assert?", "stream", "private"),
             ("question", qs, "Who reviews returns before they post?", "returns", "internal"),
             ("question", qs, "Is the registry listing public?", "registry", "public"),
             ("note", ls, "Replay matched the stored chain head.", "stream", "internal"),
             ("note", ls, "Vendor call moved to Thursday.", "operations", "private")]
    captured = []
    for kind, svc, text, topic, sensitivity in items:
        r = svc.capture(w, board="babb-work", principal="root", text=text, topic=topic, sensitivity=sensitivity)
        captured.append(r["capture"].get("act_digest"))
    # a later, rival assertion by another principal: latest predominates, history keeps both
    rival = g2.facet_assertion_act("babb-work", "ada", captured[1], "topic", "operations")
    rival.pop("actor", None), rival.pop("board", None)
    w.submit({"request_key": "demo-rival-topic", "board": "babb-work", "principal": "ada", "recorder": "ada",
              "operator_stance": "operator", "scope_pin": {"board": "babb-work", "service": "questions"},
              "bridge": {"id": qs.FACET_BRIDGE_ID}, "facets": {"service": "questions"}, "act": rival})
    # demonstration refusals: one judged refusal, one unknown outcome (journal only, never a log act)
    w.submit({"request_key": "demo-ada-declares-kind", "board": "babb-work", "principal": "ada", "recorder": "ada",
              "operator_stance": "operator", "scope_pin": {"board": "babb-work", "service": "questions"},
              "bridge": {"id": qs.FACET_BRIDGE_ID}, "facets": {"service": "questions"},
              "act": {"kind": "define_kind", "c": 18, "data": {"kernel": {"name": "invoice", "unit": "assertion", "axes": None},
                                                               "bridge": {}, "provenance": {"source": "demo"}}}})
    w.board("babb-work").append_refusal({
        "status": "unknown", "request_key": "demo-unknown-write", "proposed_request_key": "demo-unknown-write",
        "caller": "morgen", "board": "babb-work", "authentication": {"status": "label-only"},
        "envelope_digest": "sha256:" + "0" * 64,
        "reason": "write outcome uncertain; retry with same request_key to resolve"})
    (ws / MARKER).write_text("demo data written by demo_seed.py; delete this folder to start over\n")
    return f"seeded babb-work in {ws}"


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    print(seed(sys.argv[1]))
