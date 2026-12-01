"""A small terminal for v0.1b logs.

  python3 -I -m stream01b.cli init LOG --root actor:owner [--log log:mine]
  python3 -I -m stream01b.cli add LOG '<json fields>'      (fields as in the vectors)
  python3 -I -m stream01b.cli show LOG [--view compact|complete|a|b|reading|all]
  python3 -I -m stream01b.cli trace LOG
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

from . import canon, header as hdr, views, writer
from .kernel import Reader
from .vectors import STARTER


def _pack_files(log: Path):
    return log.with_suffix(log.suffix + ".policy.json")


def _reader(log: Path) -> Reader:
    pf = _pack_files(log)
    pack = json.loads(pf.read_text()) if pf.exists() else None
    h = "sha256:" + hashlib.sha256(canon.dumps(pack).encode()).hexdigest() if pack else None
    return Reader(policy_resolver=lambda x: pack["values"] if pack and x == h else None)


def cmd_init(a):
    log = Path(a.log)
    if log.exists():
        sys.exit(f"{log} exists")
    pack = {"policy": "stream/0.1b", "values": STARTER}
    _pack_files(log).write_text(canon.dumps(pack))
    r = _reader(log)
    g = {"genesis": {"clock": "system", "log": a.log_name, "policy": "sha256:" + hashlib.sha256(canon.dumps(pack).encode()).hexdigest(),
                     "roots": [a.root], "seed": f"sha256:{r.K}", "time-unit": "1s", "tz": "UTC"}, "rec": a.root}
    lines = [f"STREAM/1 kernel=sha256:{r.K}", writer.line_of(g)]
    res = r.open(lines)
    if not res[-1].accepted:
        sys.exit(f"GENESIS refused: {res[-1].code} {res[-1].reason}")
    log.write_text("\n".join(lines) + "\n")
    print(f"created {log} (kernel {r.K[:12]}…, root {a.root})")


def cmd_add(a):
    log = Path(a.log)
    lines = log.read_text().splitlines()
    r = _reader(log)
    r.open(lines)
    fields = json.loads(a.fields)
    try:
        line = writer.line_of(fields)
    except hdr.HeaderError as e:
        sys.exit(f"refused {e.code}: {e}")
    res = r.submit(line)
    if res.accepted:
        with log.open("a") as f:
            f.write(line + "\n")
        print(f"#{res.pos} accepted c={res.c}  {views.compact(hdr.decode(line.split(' ')[0]))}")
        if res.births:
            print("  born: " + ", ".join(res.births))
    else:
        digest = hashlib.sha256(line.encode()).hexdigest()
        with log.open("a") as f:
            f.write(f"STREAM/1 refused pos={res.pos} digest={digest} code={res.code}\n")
        print(f"#{res.pos} refused {res.code}: {res.reason}")


def cmd_show(a):
    lines = Path(a.log).read_text().splitlines()
    pos = 0
    for line in lines[1:]:
        if line.startswith("STREAM/1 "):
            print(f"      {line}")
            continue
        pos += 1
        h = hdr.decode(line.split(" ", 1)[0])
        body = line.split(" ", 1)[1]
        parts = {"compact": views.compact(h), "complete": views.complete(h), "a": views.set_a(h),
                 "b": views.set_b(h), "reading": views.reading(h)}
        if a.view == "all":
            print(f"#{pos:<4} {parts['b']}  {parts['a']:<10} {parts['compact']:<26} {parts['reading']}")
            print(f"      {body}")
        else:
            print(f"#{pos:<4} {parts[a.view]}   {body}")


def cmd_trace(a):
    log = Path(a.log)
    r = _reader(log)
    r.open(log.read_text().splitlines())
    for ev in r.trace:
        print(json.dumps(ev, ensure_ascii=False))


def main(argv=None):
    p = argparse.ArgumentParser(prog="stream01b")
    sub = p.add_subparsers(dest="cmd", required=True)
    i = sub.add_parser("init"); i.add_argument("log"); i.add_argument("--root", required=True); i.add_argument("--log-name", default="log:main")
    ad = sub.add_parser("add"); ad.add_argument("log"); ad.add_argument("fields")
    s = sub.add_parser("show"); s.add_argument("log"); s.add_argument("--view", default="all", choices=["compact", "complete", "a", "b", "reading", "all"])
    t = sub.add_parser("trace"); t.add_argument("log")
    a = p.parse_args(argv)
    {"init": cmd_init, "add": cmd_add, "show": cmd_show, "trace": cmd_trace}[a.cmd](a)


if __name__ == "__main__":
    main()
