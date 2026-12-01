"""The v0.1b terminal.

  init   LOG --root actor:owner [--log-name log:main] [--unit 1s]   start a log
  add    LOG '<json fields>' ['<json fields>' …]                     append (several = one batch)
  show   LOG [--view all|compact|complete|a|b|reading]               list entries
  state  LOG                                                          balances, grants, open items
  trace  LOG                                                          the kernel's event trace
  anchor LOG [--t SECONDS]                                            add a time anchor
  seal   LOG                                                          seal the current segment
  bind   LOG PACK.json --rec actor:owner                              adopt a pack
  serve  LOG [--port 8765]                                            open the reader in a browser

F, S and O are worked out by the kernel; fields need R, D, M, phase, rec and the slots.
"""
import argparse
import json
import sys
import time

from . import header as hdr, model, views
from .kernel import Refusal, LogError
from .logfile import LogFile


def _views(line):
    n = hdr.header_length(line)
    return hdr.decode(line[:n]), line[n + 1:]


def cmd_init(a):
    try:
        LogFile(a.log).init(a.root, log_name=a.log_name, time_unit=a.unit, t0=int(time.time()))
    except (FileExistsError, Refusal) as e:
        sys.exit(f"not created: {e}")
    print(f"created {a.log} (root {a.root})")


def cmd_add(a):
    log = LogFile(a.log)
    entries = [json.loads(x) for x in a.fields]
    for res in log.append(entries):
        if res.accepted:
            print(f"#{res.pos} accepted  c={res.c}  {model.idiom(res.c) or ''}"
                  + (f"  link={res.link}" if res.link else "") + (f"  born: {', '.join(res.births)}" if res.births else ""))
        else:
            print(f"#{res.pos} refused {res.code}: {res.reason}")


def cmd_show(a):
    m = model.build(LogFile(a.log))
    if m.get("error"):
        sys.exit(f"log broken: {m['error']}")
    for e in m["entries"]:
        if not e["accepted"]:
            print(f"#{e['pos']:<4} ✕ refused {e['code']}: {e['reason']}")
            continue
        v = e["views"]
        if a.view == "all":
            print(f"#{e['pos']:<4} {v['b']}  {v['a']:<9} {v['compact']:<24} {(v['idiom'] or ''):<14} {v['reading']}")
            print(f"      {e['line'][hdr.header_length(e['line']) + 1:]}")
            for x in e["effects"]:
                print(f"      → {x}")
        else:
            print(f"#{e['pos']:<4} {v[a.view]}")


def cmd_state(a):
    m = model.build(LogFile(a.log))
    s = m["state"]
    print("Books"); [print(f"  {b['book']:<24} {b['unit']:<5} {b['auth']:>14}  reserved {b['reserved']}  observed {b['observed']}") for b in s["books"]]
    print("Grants"); [print(f"  #{g['pos']} {g['holder']} may {g['actions']} over {g['over']} limit {g['limit']} uses {g['uses']} {'live' if g['live_now'] else 'not live'}") for g in s["grants"]]
    print("Open"); [print(f"  #{o['pos']} {o['kind']} {o['idiom'] or ''} {o['reading']}") for o in s["open"]]
    print("Members"); [print(f"  {b}: {', '.join(x['member'] for x in ms)}") for b, ms in s["members"].items()]
    print("Values"); [print(f"  {r['bearer']} · {r['property']} = {r['value']}") for r in s["registry"]]


def cmd_trace(a):
    r, _ = LogFile(a.log).reader()
    for ev in r.trace:
        print(json.dumps(ev, ensure_ascii=False))


def cmd_anchor(a):
    LogFile(a.log).anchor(a.t or int(time.time()))
    print("time anchor added")


def cmd_seal(a):
    print(f"sealed; chain {LogFile(a.log).seal()}")


def cmd_bind(a):
    try:
        h = LogFile(a.log).bind(json.load(open(a.pack)), a.rec)
    except Refusal as e:
        sys.exit(f"not adopted: {e}")
    print(f"adopted {h}")


def cmd_serve(a):
    from .server import serve
    serve(a.log, a.port)


def main(argv=None):
    p = argparse.ArgumentParser(prog="terminal.py", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    i = sub.add_parser("init"); i.add_argument("log"); i.add_argument("--root", required=True)
    i.add_argument("--log-name", default="log:main"); i.add_argument("--unit", default="1s")
    ad = sub.add_parser("add"); ad.add_argument("log"); ad.add_argument("fields", nargs="+")
    s = sub.add_parser("show"); s.add_argument("log"); s.add_argument("--view", default="all", choices=["all", "compact", "complete", "a", "b", "reading"])
    for name in ("state", "trace", "seal"):
        sub.add_parser(name).add_argument("log")
    an = sub.add_parser("anchor"); an.add_argument("log"); an.add_argument("--t", type=int)
    b = sub.add_parser("bind"); b.add_argument("log"); b.add_argument("pack"); b.add_argument("--rec", required=True)
    sv = sub.add_parser("serve"); sv.add_argument("log"); sv.add_argument("--port", type=int, default=8765)
    a = p.parse_args(argv)
    try:
        {"init": cmd_init, "add": cmd_add, "show": cmd_show, "state": cmd_state, "trace": cmd_trace,
         "anchor": cmd_anchor, "seal": cmd_seal, "bind": cmd_bind, "serve": cmd_serve}[a.cmd](a)
    except LogError as e:
        sys.exit(f"log broken: {e}")


if __name__ == "__main__":
    main()
