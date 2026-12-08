"""Names given back to the computed structure (steps N1-N9), after the seal.

    python3 -I kernel/v0.1c2/seed/a1/labels.py            # writes stream-labels-en.json, prints its hash
    python3 -I kernel/v0.1c2/seed/a1/labels.py --report   # coverage and uniqueness report

Every name is keyed by a coordinate computed in seed.py, never by order or by word.
Sources: label_sources.json (extracted from design/registers/stream-init-ledger).
The pack is hashed on its own and never feeds the seed hash.
"""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import seed as s  # noqa: E402

SRC = json.loads((HERE / "label_sources.json").read_text(encoding="utf-8"))
REL_WORDS = ["in", "is", "may", "to"]


def key(*xs):
    return ",".join(str(x) for x in xs)


levels = {}
levels["N1 carrier"] = {key(s.ZERO): "unmarked", key(s.ONE): "marked"}
levels["N2 operations"] = {"table2": "crossing", "table3": "calling"}
levels["N3 relations"] = {key(d, q): REL_WORDS[i] for i, (d, q) in enumerate(s.RELATIONS)}
levels["N4 axes"] = {key(i): name for i, name in enumerate(s.AXES)}
levels["N4 axis readings"] = {"F,0": "enacted", "F,1": "reported", "S,0": "sign", "S,1": "substance",
                              "M,0": "fact", "M,1": "possible", "O,0": "self", "O,1": "other",
                              "D,0": "into", "D,1": "out of"}
levels["N5 generators"] = {key(s.FN_TOGGLE, s.A["D"]): "mu", key(s.FN_TOGGLE, s.A["O"]): "nu",
                           key(s.FN_CLEAR, s.A["M"]): "sigma"}
levels["N5 one-bit functions"] = {key(s.FN_IDENT): "identity", key(s.FN_SET): "set", key(s.FN_CLEAR): "clear",
                                  key(s.FN_TOGGLE): "toggle"}
levels["N6 roots"] = {key(r, d): SRC["roots"][key(r, d)] for _, r, d, _ in s.ROOTS}
stems = {}
for i, members in s.STEMS:
    p = s.POSITIONS[members[0]]
    stems[key(p[s.A["F"]], p[s.A["S"]], p[s.A["R"]])] = SRC["stems"][key(p[s.A["F"]], p[s.A["S"]], p[s.A["R"]])]
levels["N7 stems"] = stems
levels["N8 phases"] = {key(o, c): name for (o, c), name in zip(s.PHASES, ["sample", "end", "begin", "instant"])}
levels["N8 cells"] = {key(c): w for c, w in sorted(((int(k), v) for k, v in SRC["verbs"].items())) if w}
levels["N9 idioms"] = {key(98, 0, 0): "MEASURE"}


def reading(c):
    p = s.POSITIONS[c]
    stem = stems[key(p[s.A["F"]], p[s.A["S"]], p[s.A["R"]])]
    root = levels["N6 roots"][key(p[s.A["R"]], p[s.A["D"]])]
    mood = levels["N4 axis readings"][f"M,{p[s.A['M']]}"]
    person = levels["N4 axis readings"][f"O,{p[s.A['O']]}"]
    return f"{stem} / {root} / {mood} / {person}"


levels["N8 regular readings"] = {key(c): reading(c) for c in range(len(s.POSITIONS))}
PACK = {"pack": "stream-labels-en", "version": 1, "seed": s.SEED, "levels": levels}
CANON = json.dumps(PACK, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
HASH = hashlib.sha256(CANON).hexdigest()


def report():
    out = []
    cells = levels["N8 cells"]
    out.append(f"cells named: {len(cells)} of {len(s.POSITIONS)}; unnamed (regular reading only): "
               + ", ".join(str(c) for c in range(len(s.POSITIONS)) if key(c) not in cells))
    words = list(cells.values())
    dup = sorted({w for w in words if words.count(w) > 1})
    out.append(f"duplicate cell names: {dup or 'none'}")
    clash = sorted(set(levels["N7 stems"].values()) & set(words)) + sorted(set(levels["N6 roots"].values()) & set(words))
    out.append(f"stem or root names reused as verbs: {clash or 'none'}")
    out.append(f"roots {len(levels['N6 roots'])}, stems {len(levels['N7 stems'])}, phases {len(levels['N8 phases'])}, idioms {len(levels['N9 idioms'])}")
    out.append(f"label pack hash: {HASH}")
    return out


if __name__ == "__main__":
    if "--report" in sys.argv:
        print("\n".join(report()))
    else:
        (HERE / "stream-labels-en.json").write_text(json.dumps(PACK, sort_keys=True, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print(HASH)
