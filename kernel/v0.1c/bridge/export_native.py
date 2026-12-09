"""Export the native kernel's conformance fixtures for other implementations.

    python3 -I kernel/v0.1c/bridge/export_native.py

Writes kernel/v0.1c/vectors/native-v0.1c.jsonl: one line per kernel vector (the 52 run by
tests/test_kernel_native.py), with the exact log bytes the native kernel reads, the policy packs
it may resolve, and what the reference kernel (kernel01c) decided: each verdict (accepted, code,
warnings) and its whole end state, by Register index, in whole steps. Another kernel conforms when,
given the same bytes and packs, it gives the same verdicts and the same state. Reasons (text) are
not compared.
"""
# implements: v01c-native-fixtures
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE / "bridge"))
import v01b_bridge as b  # noqa: E402

OUT = HERE / "vectors" / "native-v0.1c.jsonl"
FILES = [(s, s.stem) for s in b.SOURCES] + [(HERE / "vectors" / n, n) for n in
                                            ("kernel-v0.1c-anchors.jsonl", "kernel-v0.1c-step2.jsonl",
                                             "kernel-v0.1c-step3.jsonl", "kernel-v0.1c-coverage.jsonl", "kernel-v0.1c-moves.jsonl")]


def act(a):
    return f"w:{a}" if isinstance(a, str) else f"c:{a}"


def limit(lim):
    return None if lim is None else [lim[0], lim[1]]


def owner(o):
    return list(o) if isinstance(o, tuple) else o


def state(k):
    """The kernel's whole end state, canonical: sorted lists of plain values."""
    return {
        "roots": list(k.roots), "log": k.log, "time": k.time,
        "books": sorted([p, bk, u, n] for p in ("auth", "obs") for (bk, u), n in k.books[p].items() if n),
        "reserved": sorted([bk, u, n] for (bk, u), n in k.reserved.items() if n),
        "members": sorted([p, t, bd, at] for p in ("auth", "obs") for t, where in k.members[p].items()
                          for bd, at in where.items()),
        "registry": sorted([p, s, o, v is not None] for p in ("auth", "obs") for (s, o), v in k.reg[p].items()),
        "items": sorted([pos, it.kind, it.state] for pos, it in k.items.items()),
        "grants": [[g["pos"], g["holder"], g["over"], [act(a) for a in g["actions"]], limit(g["limit"]), g["uses"],
                    g["live"], g["parent"], g["granter"], bool(g.get("delegated"))] for g in k.grants],
        "used": sorted([list(u) for u in k.used], key=json.dumps),
        "steps": sorted([u, p] for u, p in k.steps.items()),
        "issuers": sorted(k.issuers),
        "sym": sorted([r, s.kind, owner(s.owner), s.principal, s.cls] for r, s in k.sym.items()),
        "packs": len(k.packs), "peers": len(k.peers),
    }


def main():
    by_hash, _ = b.v1._packs()
    lines = [json.dumps({"packs": {h.removeprefix("sha256:"): {p: str(v) for p, v in pol.items()}
                                   for h, pol in sorted(by_hash.items())}}, sort_keys=True)]
    for src, stem in FILES:
        for raw in src.read_text(encoding="utf-8").splitlines():
            vec = json.loads(raw)
            data, wr, _, k = b.native(vec)
            verdicts = {str(p): [v.accepted, v.code, list(v.warnings)] for p, v in sorted(k.verdicts.items())}
            lines.append(json.dumps({"id": f"{stem}#{vec['id']}", "hex": data.hex(), "verdicts": verdicts,
                                     "state": state(k)}, sort_keys=True))
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {OUT.relative_to(HERE.parents[1])}: {len(lines) - 1} vectors")


if __name__ == "__main__":
    main()
