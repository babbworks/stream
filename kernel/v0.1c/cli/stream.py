"""stream: the v0.1c command line (prototype).

  stream init <dir> --log <label> --root <label>[,<label>…] [options]   compute the seed, play the creation, write a new log
  stream view <dir> [--labels PACK] [--json] [--verdicts]                    read a log, with its label pack
  stream verify <dir>                                        check seals and the chain, and run the kernel
  stream genesis <dir> [log|roots|clock|seed|policy|verdict] [--json]
  stream workspace [directory]                               explore immediate child logs
  stream entries <dir> [--json]                             list entries
  stream entry <dir> <position> [--fact N] [--json]          inspect an entry or fact
  stream identity <dir> <path|rN> [--json]                  follow an identity
  stream packs [name] [--json]                              inspect available legacy packs
  stream labels <path> [--json]                             inspect a local label pack

init options:
  --theme nasa|murray|leibniz|sumer   how the creation is shown (default nasa)
  --pace fast|steady|slow|off         typing pace (default steady; off when not a terminal)
  --tz UTC  --clock ntp  --time-unit s   GENESIS settings
  --time <unix-seconds>               optionally write a first time anchor
  --accept                            explicitly accept GENESIS and policy
  --save-labels                       save an unbound local label pack
  --page                              also write creation.html, the paced replay, into <dir>

A log directory holds log.stream and policy.json; labels.json is optional and unbound.
GENESIS also carries descriptive log and root labels; identities are paths and Register indices.
"""
# implements: v01c-kernel-genesis v01c-label-pack v01c-bookkeeping-entries
import argparse
import fcntl
import hashlib
import json
import os
import shutil
import shlex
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


def prepare_genesis(a):
    """Construct and validate a proposed log without writing it."""
    import seed
    kernel = seed.SEED
    if hashlib.sha256(seed.CANON).hexdigest() != kernel:
        raise ValueError("seed tables do not hash to the seed")
    policy = getattr(a, "policy_document", None)
    if policy is None:
        policy = {"policy": "stream/0.1c", "values": dict(STARTER)}
    if not isinstance(policy, dict) or policy.get("policy") != "stream/0.1c" or not isinstance(policy.get("values"), dict):
        raise ValueError("policy must contain policy=stream/0.1c and a values object")
    values = policy["values"]
    missing = [key for key in STARTER if key not in values]
    if missing:
        raise ValueError("policy is missing required values: " + ", ".join(missing))
    for key, default in STARTER.items():
        if type(values[key]) is not type(default):
            raise ValueError(f"policy {key} must be {type(default).__name__}")
    if values["step.limit"] <= 0:
        raise ValueError("policy step.limit must be positive")
    policy_hash = hashlib.sha256(canonical(policy)).hexdigest()
    roots = [r.strip() for r in a.root.split(",") if r.strip()]
    if not roots:
        raise ValueError("at least one root is required")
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
    genesis = {"c": 0, "phase": "instant", "est": False, "roles": "s", "carry": {"s": {"new": True, "kind": log_kind}},
               "extras": {"rec": {"new": True, "kind": root_kind},
                          "genesis": {"clock": a.clock, "log": a.log, "policy": policy_hash, "seed": kernel,
                                      "roots": roots, "time-unit": a.time_unit, "tz": a.tz}}}
    items = [{"control": "preamble", "kernel": kernel}, {"control": "segment", "prev": "00" * 32},
             {"entry": [genesis] + more}]
    reg = w.read_log(w.encode(items + [{"control": "seal"}]))[2]
    log_reg, root_reg = reg.index("1.0.s"), reg.index("1.0.rec")
    if a.time is not None:
        items.append({"entry": [{"c": 34, "phase": "instant", "est": False, "roles": "skm",
                                 "carry": {"s": {"reg": log_reg}, "k": {"reg": 8}, "m": {"int": a.time}},
                                 "extras": {"rec": {"reg": root_reg}}}]})
    items.append({"control": "seal"})
    data = w.encode(items)
    parsed, entries, _ = w.read_log(data)
    pack = {"labels": dict(sorted(labels.items())), "pack": "stream/labels", "steps": {}, "version": 1}
    from kernel01c import Kernel
    verdicts = Kernel(lambda h: policy["values"] if h == policy_hash else None).run(data)
    if not all(v.accepted for v in verdicts.values()):
        raise ValueError(f"Proposed log refused: {verdicts}")
    return {"data": data, "parsed": parsed, "entries": entries, "policy": policy,
            "policy_hash": policy_hash, "roots": roots, "labels": labels, "pack": pack,
            "log_reg": log_reg, "root_reg": root_reg, "verdicts": verdicts, "kernel": kernel}


def commit_genesis(directory, prepared, save_labels=False, page=False):
    """Write exactly the prepared bytes to a newly created log directory."""
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=False)
    (directory / "log.stream").write_bytes(prepared["data"])
    (directory / "policy.json").write_bytes(canonical(prepared["policy"]))
    if save_labels:
        (directory / "labels.json").write_bytes(canonical(prepared["pack"]))
    if page:
        shutil.copy(SEED_DIR / "creation.html", directory / "creation.html")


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
    print("Supplied premises:")
    for sid, category, premise in seed.STIPULATIONS:
        print(f"  {sid} ({category}): {premise}")
    print("Names are attached after computation:")
    for nid, what, how in NAMING:
        out(theme.detail(f"{nid}  {what}: {how}"), pace)
    print()

    d = Path(a.dir)
    if (d / "log.stream").exists():
        raise SystemExit(f"{d}/log.stream exists: a log is created once")
    if getattr(a, "policy", None):
        a.policy_document = json.loads(Path(a.policy).read_text(encoding="utf-8"))
    prepared = prepare_genesis(a)
    data, parsed, entries = prepared["data"], prepared["parsed"], prepared["entries"]
    policy, policy_hash, roots = prepared["policy"], prepared["policy_hash"], prepared["roots"]
    labels, pack = prepared["labels"], prepared["pack"]
    log_reg, root_reg, verdicts = prepared["log_reg"], prepared["root_reg"], prepared["verdicts"]
    print("\nProposed GENESIS (entry 1)")
    print(f"  log: {a.log} (1.0.s, Register {log_reg})")
    print(f"  roots: {', '.join(roots)}; recorder: {roots[0]} (1.0.rec, Register {root_reg})")
    print(f"  clock: {a.clock}; time unit: {a.time_unit}; zone: {a.tz}")
    print(f"  seed: {kernel}\n  policy SHA-256: {policy_hash}")
    print("  required policy values:")
    for key, value in sorted(policy["values"].items()):
        print(f"    {key} = {value}")
    print("  kernel verdict: accepted")
    print("  optional label pack: " + ("save locally (not bound)" if a.save_labels else "not saved"))
    print("  time anchor: " + (str(a.time) + " (entry 2)" if a.time is not None else "none"))
    if not a.accept:
        try:
            answer = input("Create this log and accept this policy? [y/N] ")
        except EOFError:
            answer = ""
        if answer.strip().lower() not in ("y", "yes"):
            print("Canceled; no log created.")
            return 1
    commit_genesis(d, prepared, save_labels=a.save_labels, page=a.page)
    print(f"Created {len(entries)} entries; chain {parsed[-1]['chain']}")
    import view as reader_view
    print(reader_view.View(data, labels if a.save_labels else {}).text(verdicts))
    return 0


# ---------------------------------------------------------------- view and verify
def load(d):
    d = Path(d)
    with (d / "log.stream").open("rb") as log:
        fcntl.flock(log.fileno(), fcntl.LOCK_SH)
        if (d / ".stream-anchor-pending.json").exists():
            raise ValueError("pending anchor append; use stream anchor-recover to inspect")
        data = log.read()
        policy = json.loads((d / "policy.json").read_text(encoding="utf-8")) if (d / "policy.json").exists() else None
    labels = {}  # Local label packs are applied only by explicit preview.
    return data, labels, policy


def kernel_for(policy):
    from kernel01c import Kernel
    h = hashlib.sha256(canonical(policy)).hexdigest() if policy else None
    return Kernel(lambda x: policy["values"] if policy and x == h else None)


def parse_label_pack(raw):
    doc = json.loads(raw.decode("utf-8"))
    if not isinstance(doc, dict) or set(doc) != {"pack", "version", "labels", "steps"} or doc["pack"] != "stream/labels" or type(doc["version"]) is not int or doc["version"] != 1:
        raise ValueError("expected a stream/labels version 1 pack")
    if not isinstance(doc["labels"], dict) or not all(isinstance(k, str) and isinstance(v, str) for k, v in doc["labels"].items()):
        raise ValueError("label pack labels must map paths to strings")
    if not isinstance(doc["steps"], dict):
        raise ValueError("label pack steps must be an object")
    if canonical(doc) != raw:
        raise ValueError("label pack must be canonical JSON (sorted keys, no spaces, UTF-8)")
    return doc, hashlib.sha256(raw).hexdigest()


def replay_kernel(data, policy):
    """Replay only when the named kernel and policy bytes are available."""
    import seed
    items, entries, _ = w.read_log(data)
    if not items or items[0].get("kernel") != seed.SEED:
        return {"status": "unavailable", "reason": "kernel not supported by this Reader"}, None
    if not entries or not entries[0].get("facts"):
        return {"status": "unavailable", "reason": "GENESIS is missing"}, None
    genesis = entries[0]["facts"][0].get("extras", {}).get("genesis")
    if not genesis:
        return {"status": "unavailable", "reason": "entry 1 has no GENESIS metadata"}, None
    if not isinstance(policy, dict):
        return {"status": "unavailable", "reason": "named policy is unavailable"}, None
    if hashlib.sha256(canonical(policy)).hexdigest() != genesis.get("policy"):
        return {"status": "unavailable", "reason": "local policy does not match GENESIS hash"}, None
    if not isinstance(policy.get("values"), dict):
        return {"status": "unavailable", "reason": "local policy values are unreadable"}, None
    kernel = kernel_for(policy)
    kernel.run(data)
    return {"status": "complete", "reason": None}, kernel


def replay_log(data, policy):
    result, kernel = replay_kernel(data, policy)
    return result, kernel.verdicts if kernel else {}


def read_label_pack(path):
    return parse_label_pack(Path(path).read_bytes())


def label_pack_info(a):
    doc, digest = read_label_pack(a.path)
    output_result({"schema": "stream/reader-label-pack/1", "format": "stream/labels",
                   "sha256": digest, "use": "available locally; binding not checked",
                   "labels": doc["labels"], "steps": doc["steps"]}, a.json)
    return 0


def labels_from_genesis(a):
    data, _, _ = load(a.dir)
    _, entries, _ = w.read_log(data)
    if not entries or entries[0]["pos"] != 1:
        raise ValueError("log has no GENESIS entry")
    facts = entries[0]["facts"]
    genesis = facts[0].get("extras", {}).get("genesis")
    if genesis is None:
        raise ValueError("entry 1 has no GENESIS extra")
    names = genesis.get("roots", [])
    labels = {}
    if genesis.get("log"):
        labels["1.0.s"] = genesis["log"]
    if names:
        labels["1.0.rec"] = names[0]
    for n, name in enumerate(names[1:], 1):
        if n < len(facts) and name:
            labels[f"1.{n}.s"] = name
    doc = {"labels": labels, "pack": "stream/labels", "steps": {}, "version": 1}
    raw = canonical(doc)
    with Path(a.output).open("xb") as out:
        out.write(raw)
    print(f"Created local label pack {a.output} · sha256:{hashlib.sha256(raw).hexdigest()} · not bound")
    return 0


def view(a):
    import view as v
    data, _, policy = load(a.dir)
    label_path = getattr(a, "labels", None)
    labels = {}
    source = {"control": "label_source", "mode": "plain"}
    if label_path:
        doc, digest = read_label_pack(label_path)
        labels = doc["labels"]
        source = {"control": "label_source", "mode": "local preview", "sha256": digest,
                  "binding": "not checked", "path": str(label_path)}
    replay, replay_verdicts = replay_log(data, policy)
    verdicts = replay_verdicts if a.verdicts else None
    source["replay"] = replay
    vw = v.View(data, labels)
    if replay["status"] == "complete":
        import support
        assessments = support.assess(data, policy)
    else:
        assessments = {}
    if a.json:
        print(json.dumps(source, ensure_ascii=False, sort_keys=True))
        for r in vw.records(verdicts, assessments, replay_verdicts):
            print(json.dumps(r, ensure_ascii=False, sort_keys=True))
    else:
        if label_path:
            print(f"Labels: local preview · sha256:{source['sha256']} · binding not checked · {label_path}")
        else:
            print("Labels: plain reading")
        if replay["status"] != "complete":
            print("Support assessment and kernel verdicts unavailable: " + replay["reason"])
        print(vw.text(verdicts, assessments, replay_verdicts))
    return 0


def verify(a):
    data, labels, policy = load(a.dir)
    try:
        items, entries, _ = w.read_log(data)
    except w.WireError as e:
        print(f"refused {e.code}: {e}")
        return 1
    seals = [i for i in items if i.get("control") == "seal"]
    replay, verdicts = replay_log(data, policy)
    if replay["status"] != "complete":
        print("kernel replay unavailable: " + replay["reason"])
        return 1
    refused = {p: v.code for p, v in verdicts.items() if not v.accepted}
    print(f"{len(data)} bytes · {len(entries)} entries · {len(seals)} seals · chain {seals[-1]['chain'] if seals else 'none'}")
    print("kernel: all accepted" if not refused else f"kernel: refused {refused}")
    return 0 if not refused else 1


def output_result(value, as_json):
    if as_json:
        print(json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2))
    else:
        print(json.dumps(value, ensure_ascii=False, indent=2))


def decoded_log(directory):
    data, labels, policy = load(directory)
    items, entries, register = w.read_log(data)
    _, verdicts = replay_log(data, policy)
    return items, entries, register, verdicts, labels


def verdict_data(verdict):
    return {"accepted": verdict.accepted, "code": verdict.code,
            "reason": verdict.reason, "warnings": verdict.warnings} if verdict else None


def state_details(directory):
    data, _, policy = load(directory)
    replay, kernel = replay_kernel(data, policy)
    if kernel is None:
        return {"schema": "stream/reader-state/1", "replay": replay, "state": None}
    import support
    assessments = support.assess(data, policy)
    books = [{"partition": part, "book": book, "unit": unit, "steps": str(amount),
              "decimal_places": kernel.steps.get(unit)}
             for part in ("auth", "obs") for (book, unit), amount in sorted(kernel.books[part].items())]
    members = [{"partition": part, "identity": identity, "boundary": boundary, "since": position}
               for part in ("auth", "obs") for identity, where in sorted(kernel.members[part].items())
               for boundary, position in sorted(where.items())]
    grants = [{"position": g["pos"], "holder": g["holder"], "over": g["over"],
               "actions": g["actions"], "limit": None if g["limit"] is None else
                   {"unit": g["limit"][0], "steps": str(g["limit"][1])},
               "uses": None if g["uses"] is None else str(g["uses"]),
               "valid": {k: str(v) for k, v in (g.get("valid") or {}).items()}, "granter": g["granter"], "parent": g["parent"],
               "live": g["live"], "delegated": bool(g.get("delegated"))} for g in kernel.grants]
    return {"schema": "stream/reader-state/1", "replay": replay,
            "basis": "original kernel replay; unsupported entries retain their recorded effects",
            "unsupported_positions": sorted(assessments),
            "state": {"log": kernel.log, "roots": list(kernel.roots),
                      "authority_clock": None if kernel.time is None else str(kernel.time),
                      "balances": books, "memberships": members, "grants": grants,
                      "reserved": [{"book": b, "unit": u, "steps": str(n)}
                                   for (b, u), n in sorted(kernel.reserved.items())],
                      "issuers": sorted(kernel.issuers)}}


def state_command(a):
    result = state_details(a.dir)
    output_result(result, a.json)
    return 0 if result["state"] is not None else 1


def entries_command(a):
    _, entries, _, verdicts, _ = decoded_log(a.dir)
    result = [{"position": e["pos"], "facts": len(e["facts"]),
               "cells": [f["c"] for f in e["facts"]],
               "verdict": verdict_data(verdicts.get(e["pos"]))} for e in entries]
    output_result({"schema": "stream/reader-entries/1", "entries": result}, a.json)
    return 0


def entry_command(a):
    _, entries, _, verdicts, _ = decoded_log(a.dir)
    entry = next((e for e in entries if e["pos"] == a.position), None)
    if entry is None:
        print(f"No entry at position {a.position}", file=sys.stderr)
        return 1
    facts = entry["facts"]
    if a.fact is not None:
        if a.fact < 0 or a.fact >= len(facts):
            print(f"No fact {a.fact} at position {a.position}", file=sys.stderr)
            return 1
        facts = [facts[a.fact]]
    output_result({"schema": "stream/reader-entry/1", "position": a.position,
                   "verdict": verdict_data(verdicts.get(a.position)), "facts": facts}, a.json)
    return 0


def identity_details(directory, key):
    _, entries, register, verdicts, labels = decoded_log(directory)
    if not isinstance(key, str):
        raise ValueError("identity must be a path or Register index")
    if key.startswith("r") and key[1:].isdigit():
        index = int(key[1:])
        if index >= len(register):
            raise ValueError(f"Unknown identity {key}")
    else:
        try:
            index = register.index(key)
        except ValueError:
            raise ValueError(f"Unknown identity {key}")
    path = register[index]
    occurrences = []
    def visit(value, location, position, fact):
        if isinstance(value, dict):
            if value.get("reg") == index and "id" in value:
                occurrences.append({"position": position, "fact": fact, "field": location,
                                    "birth": value.get("id") == location,
                                    "verdict": verdict_data(verdicts.get(position))})
                return
            for name, item in value.items():
                visit(item, f"{location}.{name}", position, fact)
        elif isinstance(value, list):
            for n, item in enumerate(value):
                visit(item, f"{location}[{n}]", position, fact)
    for entry in entries:
        for n, fact in enumerate(entry["facts"]):
            for role, value in fact.get("slots", {}).items():
                visit(value, f"{entry['pos']}.{n}.{role}", entry["pos"], n)
            for role in ("rec", "for", "src", "unit"):
                if role in fact.get("extras", {}):
                    visit(fact["extras"][role], f"{entry['pos']}.{n}.{role}", entry["pos"], n)
            if "rec_from_context" in fact:
                visit(fact["rec_from_context"], f"{entry['pos']}.{n}.rec_from_context", entry["pos"], n)
    return {"schema": "stream/reader-identity/1", "path": path, "register": index,
            "kind_register": register.kinds[index], "label": labels.get(path),
            "occurrences": occurrences,
            "scope": "decoded identity references in fact roles and rec, for, src, unit extras"}


def identity_command(a):
    output_result(identity_details(a.dir, a.identity), a.json)
    return 0


def packs_command(a):
    directory = ROOT / "packs"
    paths = sorted(directory.glob("*.pack"))
    if a.name:
        paths = [p for p in paths if p.name == a.name or p.stem == a.name]
        if not paths:
            print(f"Unknown available pack: {a.name}", file=sys.stderr)
            return 1
    result = []
    for path in paths:
        raw = path.read_bytes()
        lines = raw.decode("utf-8").splitlines()
        item = {"name": path.stem, "file": path.name, "format": "PACK/1" if lines and lines[0].startswith("PACK/1 ") else "unknown", "sha256": hashlib.sha256(raw).hexdigest(), "status": "available; adoption not checked"}
        if a.name:
            item["lines"] = lines
        result.append(item)
    output_result({"schema": "stream/reader-packs/1", "packs": result}, a.json)
    return 0

def pack_status(a):
    raw = Path(a.pack).read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if raw.startswith(b"PACK/1 "):
        fmt, validation = "PACK/1", "format recognized; declarations not validated"
    else:
        try:
            read_label_pack(a.pack)
            fmt, validation = "stream/labels", "canonical label-pack structure checked"
        except (ValueError, UnicodeError):
            fmt, validation = "unknown", "not recognized as a supported pack"
    _, entries, _, verdicts, _ = decoded_log(a.dir)
    genesis = verdicts.get(1)
    replay_ready = bool(genesis and genesis.accepted)
    matches = []
    for entry in entries:
        for number, fact in enumerate(entry["facts"]):
            slots = fact.get("slots", {})
            prop = slots.get("k")
            measure = slots.get("m")
            if ((fact["c"] >> 1) & 3) != 1 or not isinstance(prop, dict) or prop.get("reg") != 9:
                continue
            if not isinstance(measure, dict) or measure.get("hash") != digest:
                continue
            verdict = verdicts.get(entry["pos"])
            matches.append({"position": entry["pos"], "fact": number,
                            "verdict": verdict_data(verdict) if replay_ready else None})
    accepted = any(m["verdict"] and m["verdict"]["accepted"] for m in matches)
    state = "accepted bind recorded" if accepted else ("no accepted bind found" if replay_ready else "unknown: GENESIS replay failed")
    output_result({"schema": "stream/reader-pack-status/1", "sha256": digest,
                   "local_bytes": "available", "format": fmt, "validation": validation,
                   "binding": state, "matching_entries": matches,
                   "note": "A bind verdict does not validate pack contents."}, a.json)
    return 0


# GENESIS inspection uses decoded paths and the policy actually named by the entry.
def genesis_details(directory):
    data, labels, policy = load(directory)
    items, entries, register = w.read_log(data)
    if not entries or entries[0]["pos"] != 1:
        raise ValueError("log has no GENESIS entry")
    facts = entries[0]["facts"]
    fact = facts[0]
    genesis = fact.get("extras", {}).get("genesis")
    if genesis is None:
        raise ValueError("entry 1 has no GENESIS extra")
    replay, verdicts = replay_log(data, policy)
    verdict = verdicts.get(1)
    actual_hash = hashlib.sha256(canonical(policy)).hexdigest() if policy else None
    def identity(ref):
        if not isinstance(ref, dict):
            return None
        return {"path": ref.get("id"), "register": ref.get("reg"),
                "kind_register": ref.get("kind"), "label": labels.get(ref.get("id"))}
    roots = [identity(fact.get("extras", {}).get("rec"))]
    roots.extend(identity(f.get("slots", {}).get("s")) for f in facts[1:])
    return {
        "schema": "stream/reader-genesis/1",
        "position": 1,
        "log": {"meaning": "The boundary born for this log", "identity": identity(fact["slots"].get("s")), "recorded_label": genesis.get("log"), "rule": "v01c-kernel-genesis"},
        "roots": {"meaning": "Root principals; the first is GENESIS recorder", "identities": roots, "recorded_labels": genesis.get("roots"), "rule": "v01c-several-roots"},
        "clock": {"meaning": "Clock configuration; this does not itself set an authority time anchor", "source": genesis.get("clock"), "unit": genesis.get("time-unit"), "zone": genesis.get("tz"), "rule": "v01c-kernel-genesis"},
        "seed": {"meaning": "Seed hash named by GENESIS and the preamble", "genesis_hash": genesis.get("seed"), "preamble_hash": items[0].get("kernel"), "rule": "v01c-kernel-genesis"},
        "policy": {"meaning": "Policy required for kernel replay", "named_hash": genesis.get("policy"), "local_hash": actual_hash, "matches": actual_hash == genesis.get("policy") if actual_hash else False, "values": policy.get("values") if policy and actual_hash == genesis.get("policy") else None, "rule": "v01c-kernel-genesis"},
        "replay": replay,
        "verdict": {"accepted": verdict.accepted, "code": verdict.code, "reason": verdict.reason, "warnings": verdict.warnings} if verdict else None,
    }


def inspect_genesis(a):
    try:
        result = genesis_details(a.dir)
    except (OSError, ValueError, w.WireError, KeyError) as exc:
        print(f"Cannot inspect GENESIS: {exc}", file=sys.stderr)
        return 1
    if a.field:
        result = {"schema": result["schema"], "position": 1, a.field: result[a.field]}
    if a.json:
        print(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2))
    else:
        for key, value in result.items():
            if key in ("schema", "position"):
                continue
            print(f"\n{key.upper()}")
            print(json.dumps(value, ensure_ascii=False, indent=2))
    return 0


def workspace(a):
    root = Path(a.directory).expanduser().resolve()
    if not root.is_dir():
        print(f"Workspace is not a directory: {root}", file=sys.stderr)
        return 1
    def show():
        logs = sorted(p.parent for p in root.glob("*/log.stream") if p.is_file())
        print(f"\nSTREAM Reader · {len(logs)} local log(s) in immediate child directories of {root}")
        for path in logs:
            print(f"  {path.name}")
        print("Commands: list, open NAME, preview NAME PACK, genesis NAME [FIELD], entries NAME, entry NAME POS, identity NAME ID, init NAME LOG ROOT, packs [NAME], help, quit")
    show()
    if not sys.stdin.isatty():
        return 0
    while True:
        try:
            words = shlex.split(input("stream> "))
        except EOFError:
            print()
            return 0
        except ValueError as exc:
            print(f"{exc}")
            continue
        if not words:
            continue
        command, *args = words
        if command in ("quit", "exit"):
            return 0
        if command in ("list", "help") and not args:
            show()
        elif command == "packs" and len(args) <= 1:
            packs_command(argparse.Namespace(name=args[0] if args else None, json=False))
        elif command in ("open", "preview", "genesis", "init", "entries", "entry", "identity") and args:
            name = args[0]
            if name in (".", "..") or Path(name).name != name:
                print("Use a direct child name in this workspace.")
                continue
            path = root / name
            try:
                if command == "open" and len(args) == 1:
                    view(argparse.Namespace(dir=str(path), json=False, verdicts=True, labels=None))
                elif command == "preview" and len(args) == 2:
                    view(argparse.Namespace(dir=str(path), json=False, verdicts=True, labels=args[1]))
                elif command == "genesis" and len(args) in (1, 2) and (len(args) == 1 or args[1] in INSPECT_FIELDS):
                    inspect_genesis(argparse.Namespace(dir=str(path), field=args[1] if len(args) == 2 else None, json=False))
                elif command == "entries" and len(args) == 1:
                    entries_command(argparse.Namespace(dir=str(path), json=False))
                elif command == "entry" and len(args) == 2 and args[1].isdigit():
                    entry_command(argparse.Namespace(dir=str(path), position=int(args[1]), fact=None, json=False))
                elif command == "identity" and len(args) == 2:
                    identity_command(argparse.Namespace(dir=str(path), identity=args[1], json=False))
                elif command == "init" and len(args) == 3:
                    main(["init", str(path), "--log", args[1], "--root", args[2]])
                else:
                    print("Invalid arguments; type help.")
            except (OSError, ValueError, w.WireError) as exc:
                print(f"Cannot {command}: {exc}")
        else:
            print("Unknown command or arguments; type help.")


INSPECT_FIELDS = ("log", "roots", "clock", "seed", "policy", "verdict")

def anchor_command(a):
    import actions
    recorder = int(a.rec[1:]) if a.rec and a.rec.startswith("r") and a.rec[1:].isdigit() else None
    if a.rec and recorder is None:
        raise ValueError("recorder must be a Register index such as r14")
    result = actions.commit(a.dir, a.time, recorder, a.confirm) if a.confirm else actions.preview(a.dir, a.time, recorder)
    output_result(result, a.json)
    return 0 if result["verdict"]["accepted"] else 1


def recovery_command(a):
    import actions
    result = actions.recover(a.dir, a.confirm) if a.confirm else actions.recovery_preview(a.dir)
    output_result(result, a.json)
    return 0


def catalog_command(a):
    sys.path.insert(0, str(HERE.parent / "app"))
    import catalog
    result = catalog.inspect(a.name) if a.name else {"catalog": catalog.catalog()}
    output_result(result, a.json)
    return 0


def serve_command(a):
    import importlib.util
    path = HERE.parent / "app" / "server.py"
    spec = importlib.util.spec_from_file_location("stream_reader_server", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    try:
        page = module.resolve_app(a.app)
    except ValueError as exc:
        print(f"stream serve: {exc}", file=sys.stderr)
        return 2
    module.serve(a.directory, a.port, page)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(prog="stream", description="STREAM v0.1c (prototype)")
    sub = ap.add_subparsers(dest="cmd")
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
    i.add_argument("--accept", action="store_true", help="accept the displayed GENESIS and policy without a prompt")
    i.add_argument("--save-labels", action="store_true", help="save an optional local label pack (not bound)")
    i.add_argument("--policy", help="JSON policy document to review instead of the starter")
    v = sub.add_parser("view", help="read a log; optionally preview local labels")
    v.add_argument("dir")
    v.add_argument("--json", action="store_true")
    v.add_argument("--verdicts", action="store_true")
    v.add_argument("--labels", help="preview a local canonical label pack; never binds it")
    lg = sub.add_parser("labels-from-genesis", help="create an optional local label pack from GENESIS labels")
    lg.add_argument("dir")
    lg.add_argument("output", help="new file to create; existing files are not overwritten")
    lp = sub.add_parser("labels", help="inspect a local canonical label pack")
    lp.add_argument("path")
    lp.add_argument("--json", action="store_true")
    r = sub.add_parser("verify", help="check seals and chain, run the kernel")
    r.add_argument("dir")
    st = sub.add_parser("state", help="inspect the original kernel state")
    st.add_argument("dir")
    st.add_argument("--json", action="store_true")
    es = sub.add_parser("entries", help="list log entries and verdicts")
    es.add_argument("dir")
    es.add_argument("--json", action="store_true")
    en = sub.add_parser("entry", help="inspect an entry or fact")
    en.add_argument("dir")
    en.add_argument("position", type=int)
    en.add_argument("--fact", type=int)
    en.add_argument("--json", action="store_true")
    ident = sub.add_parser("identity", help="inspect an identity and its references")
    ident.add_argument("dir")
    ident.add_argument("identity", help="birth path or Register index such as r14")
    ident.add_argument("--json", action="store_true")
    ps = sub.add_parser("pack-status", help="compare local pack bytes with bind entries")
    ps.add_argument("dir")
    ps.add_argument("pack")
    ps.add_argument("--json", action="store_true")
    pk = sub.add_parser("packs", help="inspect available legacy packs without adopting them")
    pk.add_argument("name", nargs="?")
    pk.add_argument("--json", action="store_true")
    anchor = sub.add_parser("anchor", help="review or append a time anchor")
    anchor.add_argument("dir")
    anchor.add_argument("--time", required=True, type=int)
    anchor.add_argument("--rec", help="recorder Register index, e.g. r14 (default first root)")
    anchor.add_argument("--confirm", help="review ID from an unchanged accepted preview")
    anchor.add_argument("--json", action="store_true")
    recovery = sub.add_parser("anchor-recover", help="review or complete an interrupted anchor append")
    recovery.add_argument("dir")
    recovery.add_argument("--confirm", help="recovery review ID")
    recovery.add_argument("--json", action="store_true")
    cat = sub.add_parser("catalog", help="list or inspect Reader default artifacts")
    cat.add_argument("name", nargs="?", help="catalog ID such as PK02 or PK03")
    cat.add_argument("--json", action="store_true")
    sv = sub.add_parser("serve", help="start the local Reader app")
    sv.add_argument("directory", nargs="?", default=".", help="workspace directory")
    sv.add_argument("--port", type=int, default=8765)
    sv.add_argument("--app", metavar="VARIANT", default=None, help="serve a frozen design variant from app/variants/")
    g = sub.add_parser("genesis", help="inspect GENESIS and its policy")
    g.add_argument("dir")
    g.add_argument("field", nargs="?", choices=INSPECT_FIELDS)
    g.add_argument("--json", action="store_true")
    ws = sub.add_parser("workspace", help="open the terminal workspace for a local directory")
    ws.add_argument("directory", nargs="?", default=".")
    a = ap.parse_args(argv)
    if a.cmd is None:
        return workspace(argparse.Namespace(directory="."))
    try:
        return {"init": init, "view": view, "verify": verify, "genesis": inspect_genesis, "workspace": workspace, "state": state_command, "entries": entries_command, "entry": entry_command, "identity": identity_command, "packs": packs_command, "pack-status": pack_status, "anchor": anchor_command, "anchor-recover": recovery_command, "catalog": catalog_command, "serve": serve_command, "labels": label_pack_info, "labels-from-genesis": labels_from_genesis}[a.cmd](a)
    except (OSError, ValueError, w.WireError, KeyError) as exc:
        print(f"stream: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
