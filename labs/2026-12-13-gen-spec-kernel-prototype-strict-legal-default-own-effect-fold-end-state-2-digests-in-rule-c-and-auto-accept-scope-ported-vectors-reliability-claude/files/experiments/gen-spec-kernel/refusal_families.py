"""Item 3c: a proposed split of the refusal codes v0.1c shares across clauses (601, 603, 703), from what v0.1c said and what the prototype decided.

Standard library only (plus the lab's shadow harness). Run from the repo root: python3 -I experiments/gen-spec-kernel/refusal_families.py [--json] [--csv]

For every entry v0.1c refused with 601, 603 or 703 (all distinct log prefixes of the vectors, probes and corpora, strict mode): v0.1c's own reason text (digits
folded) against the clause and family the PROTOTYPE assigns the same entry (or that it accepts it, or does not model it, or the entry is downstream of an earlier
divergence). A family is PROPOSED when v0.1c's reason text is stable inside one prototype family. Nothing is adopted: this is the evidence for a typed-refusal table
(d-094: every illegal shape refused with a typed code), and for the owner's decision whether to split a code or add a clause field beside it.
"""
import collections
import csv
import io
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import strict_report as sr  # noqa: E402

CODES = (601, 603, 703)


def fold(text):
    return re.sub(r"\d+", "N", text or "")[:110]


def collect():
    _, log = sr.run_mode(True)
    rows = collections.Counter()
    for x in log:
        if x["v01c_accepted"] or x["v01c_code"] not in CODES:
            continue
        g = x["gen"]
        if x["downstream"]:
            where = "downstream of an earlier divergence"
        elif not g.modelled:
            where = "prototype: not modelled"
        elif g.accepted:
            where = "prototype accepts"
        else:
            where = f"clause {g.clause}: {g.family}"
        rows[(x["v01c_code"], fold(x["v01c_reason"]), where)] += 1
    return rows


def table(rows):
    out = []
    for (code, reason, where), n in sorted(rows.items(), key=lambda kv: (kv[0][0], -kv[1])):
        out.append({"code": code, "v0.1c reason (digits folded)": reason, "prototype": where, "entries": n})
    return out


def proposal(tab):
    """Per code: the families seen, with counts. A reason text that lands on two prototype families is flagged (the code shared a reason across clauses)."""
    by = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
    for r in tab:
        by[r["code"]][r["v0.1c reason (digits folded)"]][r["prototype"]] += r["entries"]
    out = {}
    for code, reasons in by.items():
        fams = collections.Counter()
        split_reasons = []
        for reason, wheres in reasons.items():
            for w, n in wheres.items():
                fams[w] += n
            clauses = {w for w in wheres if w.startswith("clause")}
            if len(clauses) > 1:
                split_reasons.append(reason)
        out[code] = {"entries": sum(fams.values()), "prototype families": dict(fams.most_common()),
                     "reason texts that land on more than one clause": split_reasons}
    return out


def csv_text(tab):
    o = io.StringIO()
    w = csv.DictWriter(o, fieldnames=list(tab[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(tab)
    return o.getvalue()


if __name__ == "__main__":
    tab = table(collect())
    prop = proposal(tab)
    if "--csv" in sys.argv:
        sys.stdout.write(csv_text(tab))
    elif "--json" in sys.argv:
        print(json.dumps({"table": tab, "proposal": prop}, indent=1))
    else:
        print(json.dumps(prop, indent=1))
        for r in tab[:40]:
            print(r)
