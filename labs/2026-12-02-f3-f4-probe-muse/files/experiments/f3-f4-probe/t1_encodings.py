"""Produce the §9 expected T1 encodings and state hashes.

§9 of the spec says: "Expected T1 encodings and state hashes are added
once the reference reader produces them, and then checked by every later
implementation." This script produces them from the reference reader (r2):
for every vector in spec/core-v0.1b.jsonl (24) and
spec/hardening-v0.1c.jsonl (3), it records the T1 line of each entry (the
5- or 10-symbol header, one space, the canonical body) and a hash of the
fold state after the vector.

State hash definition (lab-local, offered for the spec addition): sha256 of
the canonical JSON of {books (auth), observed (obs), reserved, reg (auth),
members (auth), in_progress (live positions), grants (live, holder/over/
actions/limit/uses/valid), time} -- the same domains the vectors' own
state checks cover, plus the log's time. Decimals are rendered as strings;
keys are sorted.

The output is experiments/f3-f4-probe/t1-expected.jsonl. Adding it to §9
is a spec change and goes through the promotion queue, not this lab.
"""
import hashlib
import json
import sys
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent / "reader" / "python"))
from stream01b import canon, header as hdr, writer  # noqa: E402
from stream01b.vectors import _packs, run_vector  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent.parent
SPEC = ROOT / "reader" / "python" / "spec"
OUT = Path(__file__).resolve().parent / "t1-expected.jsonl"


def dec(x):
    return str(x) if isinstance(x, Decimal) else x


def state_snapshot(reader):
    grants = [
        {"pos": g["pos"], "holder": g["holder"], "over": g["over"],
         "actions": g["actions"], "limit": dec(g["limit"]) if g["limit"] is not None else None,
         "uses": g["uses"], "valid": g["valid"], "live": g["live"]}
        for g in sorted(reader.grants, key=lambda g: g["pos"]) if g["live"]
    ]
    return {
        "books": {k: dec(v) for k, v in sorted(reader.balances("auth").items())},
        "observed": {k: dec(v) for k, v in sorted(reader.balances("obs").items())},
        "reserved": {f"{b}/{u.split(':', 1)[1]}": dec(v)
                     for (b, u), v in sorted(reader.reserved.items())},
        "reg": {f"{s}/{p.split(':', 1)[1]}": v
                for (s, p), v in sorted(reader.reg["auth"].items()) if v is not None},
        "members": {b: sorted(m for m, where in reader.members["auth"].items() if b in where)
                    for b in sorted({bd for where in reader.members["auth"].values() for bd in where})},
        "in_progress": sorted(p for p, it in reader.items.items()
                              if it.kind == "inprogress" and it.state == "live"),
        "grants": grants,
        "time": str(reader.time) if reader.time is not None else None,
    }


def t1_lines(vec):
    """The T1 line of each entry line in the vector, as the reader encodes it."""
    by_hash, by_placeholder = _packs()
    from stream01b.kernel import Reader  # noqa: E402  (local: needs the K)
    reader = Reader(policy_resolver=by_hash.get)
    lines = []
    for fields in vec["lines"]:
        f = json.loads(json.dumps(fields))
        if "genesis" in f:
            f["genesis"]["seed"] = f"sha256:{reader.K}"
            f["genesis"]["policy"] = by_placeholder.get(
                f["genesis"]["policy"], f["genesis"]["policy"])
        try:
            lines.append(writer.line_of(f))
        except hdr.HeaderError as e:
            lines.append(f"<unencodable: {e.code} {e}>")
    return lines


def main():
    rows, failures = [], 0
    for name in ("core-v0.1b.jsonl", "hardening-v0.1c.jsonl"):
        for line in (SPEC / name).read_text().splitlines():
            vec = json.loads(line)
            fails, _, reader = run_vector(vec)
            failures += len(fails)
            for f in fails:
                print(f"  FAIL {f}")
            snap = state_snapshot(reader)
            digest = hashlib.sha256(
                canon.dumps(snap).encode("utf-8")).hexdigest()
            rows.append({"id": vec["id"], "t1": t1_lines(vec),
                         "state": snap, "state_hash": f"sha256:{digest}"})
    OUT.write_text("\n".join(canon.dumps(r) for r in rows) + "\n")
    print(f"{len(rows)} vectors, {failures} failures")
    print(f"wrote {OUT.relative_to(ROOT)}")
    assert failures == 0, "a vector failed"
    for r in rows:
        print(f"  {r['id']}: {len(r['t1'])} T1 lines, state {r['state_hash'][:19]}...")


if __name__ == "__main__":
    main()
