"""stream: the v0.1c command line (prototype).

  stream init <dir> --log <label> --root <label>[,<label>…] [options]   compute the seed, play the creation, write a new log
  stream view <dir> [--json] [--verdicts]                    read a log, with its label pack
  stream verify <dir>                                        check seals and the chain, and run the kernel

init options:
  --theme nasa|murray|leibniz|sumer   how the creation is shown (default nasa)
  --pace fast|steady|slow|off         typing pace (default steady; off when not a terminal)
  --tz UTC  --clock ntp  --time-unit s   GENESIS settings
  --time <unix-seconds>               the first time anchor (default now)
  --page                              also write creation.html, the paced replay, into <dir>

A log directory holds: log.stream (the v0.1c bytes), labels.json (the label pack),
policy.json (the policy pack GENESIS names by hash). Names live only in labels.json.
"""
# implements: v01c-kernel-genesis v01c-label-pack v01c-bookkeeping-entries
import argparse
import hashlib
import json
import os
import shutil
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SEED_DIR = ROOT / "kernel/v0.1c2/seed/a1"
for p in (HERE.parent / "wire", HERE.parent / "kernel", HERE.parent / "reader", SEED_DIR):
    sys.path.insert(0, str(p))
import stream_wire as w  # noqa: E402

STARTER = {"births.objects": "allow", "births.books": "allow", "births.kinds": "allow",
           "births.units": "allow", "births.principals": "allow", "class.inference": "location",
           "ownership.for-without-grant": "offer", "resource.second-place": "refuse",
           "issuer": "declared-only", "wire.type": "7-bit-checked", "time.unit": "1s",
           "verbose-genesis": "off", "step.limit": 100000}
SEED_KINDS = {"principal": 0, "boundary": 1, "kind": 2, "pack": 3, "book": 4, "thing": 5, "unit": 6, "item": 7,
              "outside": 11}

# ---------------------------------------------------------------- themes
ESC = "\033["


class Theme:
    name = "nasa"

    def __init__(self, color):
        self.color = color

    def c(self, code, s):
        return f"{ESC}{code}m{s}{ESC}0m" if self.color else s

    def title(self, s):
        return self.c("1;34", s.upper())

    def step(self, sid, name):
        return self.c("1", f"{sid}  {name.upper()}")

    def detail(self, s):
        return "    " + s

    def law(self, s):
        return "    " + self.c("32", "ok  ") + s

    def figure(self, sid, result):
        return None

    def seal(self, s):
        return self.c("1;31", s)


def caps(s):
    """Capitals, as the printing telegraph had; hashes, paths and labels keep their case."""
    import re
    return re.sub(r"[^\s]+", lambda m: m.group(0) if re.search(r"[0-9a-f]{12}|/|:[a-z]", m.group(0)) else m.group(0).upper(), s)


class Murray(Theme):
    """The printing telegraph: capitals only, and a strip of five-hole tape for each step."""
    name = "murray"

    def step(self, sid, name):
        n = int(sid[1:]) if sid[1:].isdigit() else 0
        holes = "".join("●" if n >> (4 - i) & 1 else "○" for i in range(5))
        return f"{holes} · {sid} {name.upper()}"

    def detail(self, s):
        return "      " + caps(s)

    def law(self, s):
        return "      OK " + caps(s)

    def title(self, s):
        return caps(s)

    def seal(self, s):
        return caps(s)


class Leibniz(Theme):
    """Binary arithmetic and the hexagrams: each step's number in binary, figures as broken and whole lines."""
    name = "leibniz"

    def step(self, sid, name):
        n = int(sid[1:]) if sid[1:].isdigit() else 0
        return self.c("1", f"{n:04b}  {sid}  {name}")

    def figure(self, sid, result):
        if sid == "S6":
            lines = []
            for c in (0, 6, 62, 98, 111, 127):
                hexa = " ".join("⚊" if c >> b & 1 else "⚋" for b in (6, 5, 4, 3, 2, 1))
                lines.append(f"    {c:>3} = {c:07b}   {hexa}")
            return "\n".join(lines)
        return None


class Sumer(Theme):
    """Clay-tablet counting: totals written in wedge signs (units 𒁹, tens 𒌋)."""
    name = "sumer"

    @staticmethod
    def wedges(n):
        return "𒌋" * (n // 10) + "𒁹" * (n % 10)

    def figure(self, sid, result):
        if not isinstance(result, dict):
            return None
        parts = [f"{k} {self.wedges(v)}" for k, v in result.items() if isinstance(v, int) and 0 < v <= 60]
        return ("    " + "   ".join(parts)) if parts else None


THEMES = {"nasa": Theme, "murray": Murray, "leibniz": Leibniz, "sumer": Sumer}
PACE = {"fast": 0.002, "steady": 0.012, "slow": 0.03, "off": 0}

STEP_NAMES = {"S0": "void", "S1": "distinction", "S2": "crossing and calling", "S3": "comparison", "S4": "change",
              "S5": "one-bit functions", "S6": "axes and positions", "S7": "moves and monoid", "S8": "relation laws",
              "S9": "seal"}
NAMING = [("N1", "carrier", "0 -> unmarked, 1 -> marked"), ("N2", "operations", "crossing, calling"),
          ("N3", "relations", "in, is, may, to"), ("N4", "axes", "F S M O R D"),
          ("N5", "generators", "mu, nu, sigma"), ("N6", "roots", "8 roots"), ("N7", "stems", "16 stems"),
          ("N8", "cells", "128 verbs"), ("N9", "idioms", "(98, sample) = MEASURE")]


def out(s, pace):
    if not pace:
        print(s)
        return
    for ch in s:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(pace)
    sys.stdout.write("\n")


# ---------------------------------------------------------------- init
def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


class Births:
    """Predicts Register indexes in decode order, so a kind born earlier in GENESIS can be named again."""
    def __init__(self, first=13):
        self.next, self.kinds = first, {}

    def kind_ref(self, label, default, labels, path):
        """The kind a birth states (d-081): a seed kind, a kind born earlier, or a new kind."""
        head = label.split(":", 1)[0] if ":" in label else None
        if head is None:
            kind = SEED_KINDS[default]
        elif head in SEED_KINDS:
            kind = SEED_KINDS[head]
        elif head in self.kinds:
            kind = self.kinds[head]
        else:
            labels[path + "~kind"] = "kind:" + head
            self.kinds[head] = self.next
            self.next += 1
            kind = "new"
        self.next += 1
        return kind


def init(a):
    import seed
    theme = THEMES[a.theme](color=sys.stdout.isatty())
    pace = PACE[a.pace] if sys.stdout.isatty() else 0
    out(theme.title("stream init"), pace)
    out(theme.detail("computing the kernel from one distinction (seed A1)"), pace)
    print()
    for r in seed.TRACE:
        sid = r["step"]
        out(theme.step(sid, STEP_NAMES.get(sid, "")), pace)
        out(theme.detail(r.get("op", "")), pace)
        laws = r.get("law") or []
        for law in (laws if isinstance(laws, list) else [laws]):
            out(theme.law(law), pace)
        fig = theme.figure(sid, r.get("result"))
        if fig:
            out(fig, pace)
    kernel = seed.SEED
    recomputed = hashlib.sha256(seed.CANON).hexdigest() if hasattr(seed, "CANON") else kernel
    if recomputed != kernel:
        raise SystemExit("seed tables do not hash to the seed: refusing to write a log")
    print()
    out(theme.seal(f"seed {kernel}"), pace)
    print()
    for nid, what, how in NAMING:
        out(theme.detail(f"{nid}  {what}: {how}"), pace)
    print()

    d = Path(a.dir)
    if (d / "log.stream").exists():
        raise SystemExit(f"{d}/log.stream exists: a log is created once")
    d.mkdir(parents=True, exist_ok=True)
    policy = {"policy": "stream/0.1c", "values": dict(STARTER)}
    policy_hash = hashlib.sha256(canonical(policy)).hexdigest()
    roots = [r.strip() for r in a.root.split(",") if r.strip()]
    labels = {"1.0.s": a.log, "1.0.rec": roots[0]}
    b = Births()
    log_kind = b.kind_ref(a.log, "boundary", labels, "1.0.s")
    root_kind = b.kind_ref(roots[0], "principal", labels, "1.0.rec")
    more = []                                       # each further root is born into the log (d-091)
    for i, r in enumerate(roots[1:], 1):
        labels[f"1.{i}.s"] = r
        more.append({"c": 0, "phase": "instant", "est": False, "roles": "so",
                     "carry": {"s": {"new": True, "kind": b.kind_ref(r, "principal", labels, f"1.{i}.s")},
                               "o": {"back": 0, "fact": 0, "role": "s"}}})
    t0 = a.time if a.time is not None else int(time.time())
    genesis = {"c": 0, "phase": "instant", "est": False, "roles": "s", "carry": {"s": {"new": True, "kind": log_kind}},
               "extras": {"rec": {"new": True, "kind": root_kind},
                          "genesis": {"clock": a.clock, "log": a.log, "policy": policy_hash, "seed": kernel,
                                      "roots": roots, "time-unit": a.time_unit, "tz": a.tz}}}
    items = [{"control": "preamble", "kernel": kernel}, {"control": "segment", "prev": "00" * 32},
             {"entry": [genesis] + more}]
    reg = w.read_log(w.encode(items + [{"control": "seal"}]))[2]
    log_reg, root_reg = reg.index("1.0.s"), reg.index("1.0.rec")
    items.append({"entry": [{"c": 34, "phase": "instant", "est": False, "roles": "skm",
                             "carry": {"s": {"reg": log_reg}, "k": {"reg": 8}, "m": {"int": t0}},
                             "extras": {"rec": {"reg": root_reg}}}]})
    items.append({"control": "seal"})
    data = w.encode(items)
    parsed, entries, _ = w.read_log(data)
    pack = {"labels": dict(sorted(labels.items())), "pack": "stream/labels", "steps": {}, "version": 1}
    (d / "log.stream").write_bytes(data)
    (d / "labels.json").write_bytes(canonical(pack))
    (d / "policy.json").write_bytes(canonical(policy))
    if a.page:
        shutil.copy(SEED_DIR / "creation.html", d / "creation.html")
    from kernel01c import Kernel
    verdicts = Kernel(lambda h: policy["values"] if h == policy_hash else None).run(data)
    ok = all(v.accepted for v in verdicts.values())
    out(theme.title("genesis"), pace)
    out(theme.detail(f"log {a.log} (1.0.s, Register {log_reg})   root {roots[0]} (1.0.rec, Register {root_reg})"
                     + "".join(f"   root {r} (1.{i}.s)" for i, r in enumerate(roots[1:], 1))), pace)
    out(theme.detail(f"time anchored at {t0}   policy sha256:{policy_hash[:16]}…"), pace)
    out(theme.detail(f"{len(data)} bytes, {len(entries)} entries, kernel verdicts: {'all accepted' if ok else verdicts}"), pace)
    out(theme.seal(f"chain {parsed[-1]['chain']}"), pace)
    out(theme.detail(f"written: {d}/log.stream  labels.json  policy.json" + ("  creation.html" if a.page else "")), pace)
    return 0 if ok else 1


# ---------------------------------------------------------------- view and verify
def load(d):
    d = Path(d)
    data = (d / "log.stream").read_bytes()
    labels = json.loads((d / "labels.json").read_text(encoding="utf-8"))["labels"] if (d / "labels.json").exists() else {}
    policy = json.loads((d / "policy.json").read_text(encoding="utf-8")) if (d / "policy.json").exists() else None
    return data, labels, policy


def kernel_for(policy):
    from kernel01c import Kernel
    h = hashlib.sha256(canonical(policy)).hexdigest() if policy else None
    return Kernel(lambda x: policy["values"] if policy and x == h else None)


def view(a):
    import view as v
    data, labels, policy = load(a.dir)
    verdicts = kernel_for(policy).run(data) if a.verdicts else None
    vw = v.View(data, labels)
    if a.json:
        for r in vw.records(verdicts):
            print(json.dumps(r, ensure_ascii=False, sort_keys=True))
    else:
        print(vw.text(verdicts))
    return 0


def verify(a):
    data, labels, policy = load(a.dir)
    try:
        items, entries, _ = w.read_log(data)
    except w.WireError as e:
        print(f"refused {e.code}: {e}")
        return 1
    seals = [i for i in items if i.get("control") == "seal"]
    verdicts = kernel_for(policy).run(data)
    refused = {p: v.code for p, v in verdicts.items() if not v.accepted}
    print(f"{len(data)} bytes · {len(entries)} entries · {len(seals)} seals · chain {seals[-1]['chain'] if seals else 'none'}")
    print("kernel: all accepted" if not refused else f"kernel: refused {refused}")
    return 0 if not refused else 1


def main(argv=None):
    ap = argparse.ArgumentParser(prog="stream", description="STREAM v0.1c (prototype)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    i = sub.add_parser("init", help="compute the seed, play the creation, write a new log")
    i.add_argument("dir")
    i.add_argument("--log", required=True, help="the log's label, such as log:ops")
    i.add_argument("--root", required=True, help="the roots' labels, such as actor:owner or actor:owner,actor:auditor")
    i.add_argument("--theme", choices=sorted(THEMES), default="nasa")
    i.add_argument("--pace", choices=sorted(PACE), default="steady")
    i.add_argument("--tz", default="UTC")
    i.add_argument("--clock", default="ntp")
    i.add_argument("--time-unit", default="1s")
    i.add_argument("--time", type=int)
    i.add_argument("--page", action="store_true", help="also write creation.html")
    v = sub.add_parser("view", help="read a log")
    v.add_argument("dir")
    v.add_argument("--json", action="store_true")
    v.add_argument("--verdicts", action="store_true")
    r = sub.add_parser("verify", help="check seals and chain, run the kernel")
    r.add_argument("dir")
    a = ap.parse_args(argv)
    return {"init": init, "view": view, "verify": verify}[a.cmd](a)


if __name__ == "__main__":
    raise SystemExit(main())
