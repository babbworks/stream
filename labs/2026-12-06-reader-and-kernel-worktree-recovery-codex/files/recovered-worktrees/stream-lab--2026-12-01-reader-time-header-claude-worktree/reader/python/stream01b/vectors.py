"""Run the conformance vectors: spec/core-v0.1b.jsonl, then the v0.1c hardening vectors."""
import hashlib
import json
from decimal import Decimal
from pathlib import Path

from . import canon, header as hdr, writer
from .kernel import Reader, POLICIES

SPEC = Path(__file__).resolve().parent.parent / "spec"
VECTORS = SPEC / "core-v0.1b.jsonl"
HARDENING = SPEC / "hardening-v0.1c.jsonl"     # canonical copy: kernel/v0.1c/vectors/
TIME = SPEC / "time-header-v0.1b.jsonl"        # lab experiment: 12-bit delta, parity, 18-bit extended delta

STARTER = {"births.objects": "allow", "births.books": "allow", "births.kinds": "allow",
           "births.units": "allow", "births.principals": "allow", "class.inference": "location",
           "ownership.for-without-grant": "offer", "resource.second-place": "refuse",
           "issuer": "declared-only", "wire.type": "7-bit-checked", "time.unit": "1s",
           "verbose-genesis": "off", "step.limit": 100000}


def _packs():
    variants = {
        "<starter-profile>": dict(STARTER),
        "<starter-profile-missing-births.books>": {k: v for k, v in STARTER.items() if k != "births.books"},
        "<starter-profile with births.objects=declare-first>": dict(STARTER, **{"births.objects": "declare-first"}),
    }
    by_hash, by_placeholder = {}, {}
    for placeholder, pack in variants.items():
        doc = {"policy": "stream/0.1b", "values": pack}
        h = "sha256:" + hashlib.sha256(canon.dumps(doc).encode()).hexdigest()
        by_hash[h] = pack
        by_placeholder[placeholder] = h
    return by_hash, by_placeholder


def run_vector(vec: dict):
    by_hash, by_placeholder = _packs()
    reader = Reader(policy_resolver=by_hash.get)
    preamble = f"STREAM/1 kernel=sha256:{reader.K}"
    reader.open([preamble])
    results = []
    failures = []
    expect = {e["pos"]: e for e in vec["expect"]}
    for fields in vec["lines"]:
        f = json.loads(json.dumps(fields))
        if "genesis" in f:
            f["genesis"]["seed"] = f"sha256:{reader.K}"
            f["genesis"]["policy"] = by_placeholder.get(f["genesis"]["policy"], f["genesis"]["policy"])
            f["rec"] = f["genesis"]["roots"][0] if f["genesis"]["roots"] else "actor:none"
        try:
            line = writer.line_of(f)
            res = reader.submit(line)
        except hdr.HeaderError as e:
            res = reader.refuse_unencodable(canon.dumps(writer.body_of(f)), e.code, str(e))
        results.append(res)
        e = expect.get(res.pos)
        if e:
            failures += _check_pos(vec["id"], e, res, reader)
    if "state" in vec:
        failures += _check_state(vec["id"], "end", vec["state"], reader)
    return failures, results, reader


def _check_pos(vid, e, res, reader):
    out = []
    where = f"{vid} pos {res.pos}"
    if e["accept"] != res.accepted:
        out.append(f"{where}: expected {'accept' if e['accept'] else 'refusal'}, got "
                   f"{'accept' if res.accepted else f'refusal {res.code} ({res.reason})'}")
        return out
    if not e["accept"] and e.get("code") != res.code:
        out.append(f"{where}: expected code {e.get('code')}, got {res.code} ({res.reason})")
    if e.get("c") is not None and res.accepted and e["c"] != res.c:
        out.append(f"{where}: expected c {e['c']}, got {res.c}")
    for b in e.get("births", []):
        if res.accepted and b not in res.births:
            out.append(f"{where}: expected birth {b}, births were {res.births}")
    if "state" in e:
        out += _check_state(vid, f"pos {res.pos}", e["state"], reader)
    if "scale" in e:
        for unit, sc in e["scale"].items():
            if reader.scales.get(f"unit:{unit}") != sc:
                out.append(f"{where}: expected scale {sc} for {unit}, got {reader.scales.get('unit:' + unit)}")
    return out


def _check_state(vid, when, state, reader):
    out = []
    def num(x): return Decimal(x)
    if "books" in state:
        have = reader.balances("auth")
        for k, v in state["books"].items():
            if num(v) != have.get(k, Decimal(0)):
                out.append(f"{vid} {when}: book {k} expected {v}, got {have.get(k)}")
    if "observed" in state:
        have = reader.balances("obs")
        for k, v in state["observed"].items():
            if num(v) != have.get(k, Decimal(0)):
                out.append(f"{vid} {when}: observed {k} expected {v}, got {have.get(k)}")
    if "reserved" in state:
        have = {f"{b}/{u.split(':', 1)[1]}": v for (b, u), v in reader.reserved.items()}
        for k, v in state["reserved"].items():
            if num(v) != have.get(k, Decimal(0)):
                out.append(f"{vid} {when}: reserved {k} expected {v}, got {have.get(k)}")
    if "reg" in state:
        have = {f"{s}/{p.split(':', 1)[1]}": v for (s, p), v in reader.reg["auth"].items()}
        for k, v in state["reg"].items():
            if have.get(k) != v:
                out.append(f"{vid} {when}: reg {k} expected {v}, got {have.get(k)}")
    if "owners" in state:
        for k, v in state["owners"].items():
            got = reader.sym.get(k).owner if k in reader.sym else None
            if got != v:
                out.append(f"{vid} {when}: owner of {k} expected {v}, got {got}")
    if "members" in state:
        for boundary, members in state["members"].items():
            have = sorted(m for m, where in reader.members["auth"].items() if boundary in where)
            if have != sorted(members):
                out.append(f"{vid} {when}: members of {boundary} expected {members}, got {have}")
    if "in_progress" in state:
        have = sorted(p for p, it in reader.items.items() if it.kind == "inprogress" and it.state == "live")
        if have != sorted(state["in_progress"]):
            out.append(f"{vid} {when}: in-progress expected {state['in_progress']}, got {have}")
    if "grants" in state:
        for g in state["grants"]:
            ok = any(x["live"] and x["holder"] == g["holder"] and x["over"].endswith(g["over"].split(":", 1)[-1])
                     and x["actions"] == g["actions"] and (g.get("limit") is None or x["limit"] == num(g["limit"]))
                     for x in reader.grants)
            if not ok:
                out.append(f"{vid} {when}: grant {g} not found in {reader.grants}")
    return out


def main():
    files = [VECTORS] + [f for f in (HARDENING, TIME) if f.is_file()]
    vectors = [json.loads(l) for f in files for l in f.read_text().splitlines() if l.strip()]
    total_fail = 0
    for v in vectors:
        failures, _, _ = run_vector(v)
        status = "ok  " if not failures else "FAIL"
        print(f"{status} {v['id']:4} {v['title']}")
        for f in failures:
            print("       " + f)
        total_fail += bool(failures)
    print(f"\n{len(vectors) - total_fail} of {len(vectors)} vectors pass")
    return 1 if total_fail else 0


if __name__ == "__main__":
    raise SystemExit(main())
