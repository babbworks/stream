"""Item 4: does the generator's output equal the draft table's coordinates, stems and continuations exactly?

Standard library only. Run from the repo root: python3 -I experiments/generator-phase/settle_vs_draft.py [--json]

The draft table (design/verb-table/verb-table-draft.csv) is READ HERE ONLY, to compare. gen2.py never reads it.
Compared per row c: the coordinates (bits string F S M O R(rel) D), the stem (the draft's stem NAMES partition the 128; the
generator's stems are sets of positions: equal when the two partitions are equal), and continuation_neighbours (the set of
positions reachable from c by one monoid element, itself included). Names (attempt1_name, attempt2_name, proposed_v1_name) are
not compared: naming is not blocking and is a label.
"""
import csv
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import gen2  # noqa: E402

REL = ["in", "is", "may", "to"]
BITS = re.compile(r"^F(\d)S(\d)M(\d)O(\d)R(\d)\((\w+)\)D(\d)$")


def compare():
    with (ROOT / "design/verb-table/verb-table-draft.csv").open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    _, space, result = gen2.run()
    cont = {}
    for a, b in result["continuations"]:
        cont.setdefault(a, set()).add(b)
    out = {"rows": len(rows), "coordinates differ": [], "continuations differ": [], "unreadable": []}
    stem_by_name = {}
    for r in rows:
        c = int(r["c"])
        m = BITS.match(r["bits"])
        if not m:
            out["unreadable"].append(r["c"])
            continue
        F, S, M, O, R, rel, D = m.groups()
        vec = (int(F), int(S), int(M), int(O), int(R), int(D))
        if space.canonical(c) != vec or REL[int(R)] != rel:
            out["coordinates differ"].append({"c": c, "draft": r["bits"], "generator": space.canonical(c)})
        draft_nb = {int(x) for x in r["continuation_neighbours"].split()}
        if draft_nb != cont[c]:
            out["continuations differ"].append({"c": c, "draft": sorted(draft_nb), "generator": sorted(cont[c]),
                                                "draft_only": sorted(draft_nb - cont[c]), "generator_only": sorted(cont[c] - draft_nb)})
        stem_by_name.setdefault(r["stem"], set()).add(c)
    draft_stems = {frozenset(v) for v in stem_by_name.values()}
    gen_stems = {frozenset(m) for m in result["stems"]}
    out["stem names in draft"] = len(stem_by_name)
    out["stems equal (as partition)"] = draft_stems == gen_stems
    out["stems only in draft"] = sorted(sorted(x) for x in draft_stems - gen_stems)
    out["stems only in generator"] = sorted(sorted(x) for x in gen_stems - draft_stems)
    out["stem name per generator stem"] = {}
    for m in result["stems"]:
        names = sorted({r["stem"] for r in rows if int(r["c"]) in m})
        out["stem name per generator stem"][",".join(map(str, m[:3])) + "..."] = names
    out["exactly equal"] = not (out["coordinates differ"] or out["continuations differ"] or out["unreadable"]) and out["stems equal (as partition)"]
    return out


if __name__ == "__main__":
    res = compare()
    if "--json" in sys.argv:
        print(json.dumps(res, indent=1, default=str))
    else:
        for k, v in res.items():
            if k in ("coordinates differ", "continuations differ", "unreadable"):
                print(f"{k}: {len(v)}")
                for x in v[:12]:
                    print("   ", x)
            elif k != "stem name per generator stem":
                print(f"{k}: {v}")
