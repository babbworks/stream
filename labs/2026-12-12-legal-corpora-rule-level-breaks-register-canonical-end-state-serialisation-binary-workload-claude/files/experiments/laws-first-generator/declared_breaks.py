"""Stage 2 (re-scoped): the declared-breaks register for gen-spec.

Standard library only. Run: python3 -I experiments/laws-first-generator/declared_breaks.py [--csv]

Owner direction 2026-12-12: v0.1c is evidence, not oracle. The right test of a successor is
whether it diverges from v0.1c exactly where it declared, and nowhere else. That needs the list
of declared breaks. This builds it.

Part A (mechanical): every row of alpha section 1, "What changes from v0.1c", parsed from the
spec text. These are alpha's declared breaks.
Part B (reading): for each, whether gen-spec-1 (PR #95, spec/gen-spec-1, not yet on main) STATES
the rule or is SILENT. The stance map is the author's reading of gen-spec-1 and is marked as such;
it is the part to challenge.
Part C (reading): gen-spec-1's own departures from v0.1c that alpha does not declare.

Research guidance; nothing adopted. A row marked silent is not an error: it asks whether gen-spec
inherits alpha's declared breaks, which gen-spec-1 does not say.
"""
import csv
import io
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ALPHA = ROOT / "spec/versions/v0.1d-alpha.md"

# Part B: author's reading of gen-spec-1 (read in full 2026-12-12). area -> (stance, where, note)
STANCE = {
    "Wire version": ("silent", "", "gen-spec-1 section 9 states transmission in principle; no wire version, parity or refusal 129"),
    "Bounds": ("silent", "", ""),
    "Digest meaning": ("silent", "", "section 10 requires a canonical end-state serialisation, which is a different object"),
    "Seals": ("stated", "section 10", "prefix integrity, external finality; cadence and witness not stated"),
    "Absent roles": ("stated", "section 3", "clause: roles present (704 class), all phases incl. sample"),
    "Signatures/names": ("silent", "", "section 1 says names not case-sensitive; no signature table, no verb names"),
    "Amend": ("stated", "section 3", "amend re-runs creation guards"),
    "Uses": ("partial", "section 3", "grant live with uses remaining; the once-per-act lattice is not stated"),
    "Validity": ("silent", "", ""),
    "Reach": ("silent", "", ""),
    "Deference": ("silent", "", "section 7 covers suspension and closure, not the deference lifecycle"),
    "Context authority": ("silent", "", ""),
    "Frame fence": ("stated", "section 4", "strata as boards; PROMOTE the only crossing; F-bit placement open (KEX-Q005)"),
    "Phase/items": ("partial", "sections 3 and 5", "phase sequence legal; partial monoid; item identity pos.fact not stated"),
    "Anchors": ("silent", "", ""),
    "Reader": ("partial", "section 10", "labelled views, hiding rules, no-supremum; the clock and unsupported duties are not stated"),
    "Performance": ("partial", "open gates", "benchmark harness listed as an open gate"),
}

# Part C: gen-spec-1's own departures from v0.1c (area, v0.1c, gen-spec-1 rule, where, status, settling test)
OWN = [
    ("Initiation and boards", "none; a log has one boundary (GENESIS)", "INITIATE creates a child board with purpose, horizon, pace, suspend mode declared once", "section 2", "new; stipulations unrecorded", "KEX-Q003; list the stipulations against the owner boundary"),
    ("Address", "computed coordinate plus Register and birth paths", "board path + position + phase; scale lives in the path", "section 2", "new; encoding undefined", "state an encoding; price W02 and a cross-board citation"),
    ("Legality", "post-hoc guards in pipeline order", "legality is a total function of (board path, c, phase, state)", "section 3", "new; Legal() not built", "this lab: executable core"),
    ("Strata", "frame bit F inside c", "enacted, reported, projected as boards; PROMOTE the only crossing", "section 4", "new; F-bit placement open", "KEX-Q005 options a and b, on the fence vectors"),
    ("Phase algebra", "phase a bare 2x2 product", "Klein four, sample identity, partial monoid restricted by legality", "section 5", "new; partly tested", "this lab stage 1: holds on interval phase, breaks at settlement and retirement"),
    ("Variant boards", "none", "variant only with a homomorphism to base 128 preserving composition, conservation, refusal, phase, strata", "section 6", "new; no pilot", "KEX-Q005; examination 2 example fails against alpha section 8"),
    ("Suspension and closure", "retire, undo, grant exhaustion", "exhausted and closed dead; suspended held open; suspend mode declared at initiation; closed continues by re-initiation", "section 7", "new; levels mixed", "KEX-Q006; define resume as a board move or an item move"),
    ("Books and outside identity", "Register books; outside kind", "books per board per unit; per-counterparty outside identity as law", "section 8", "stated without a strength; alpha makes it profile-enforced because the kernel cannot enforce labels", "layer 3 outside-split scenario"),
    ("Authority for in acts", "authority over the boundary only; the member's owner has no consequence at creation (measured, lab stage 2 slice 1)", "both: the boundary governs admission, the member governs standing, so the O twins differ in consequence", "owner choice 2026-12-12 (conversation)", "OPEN: declared by the owner, pending gen-spec-1 text and the Decisions log", "Legal() clause 4 over the in vectors; check that the O twins differ and that no committed in act is admitted without both"),
    ("Genesis unit and P12", "freeze items", "declared parameters pending owner decision", "section 8", "declared; undecided", "owner"),
    ("Transmission", "inheritance, contexts, move records", "sender and receiver hold the fold; receiver recomputes address and legality", "section 9", "restates v0.1c in new terms; cross-board open", "transport accounting contract (Codex)"),
    ("Canonical end-state", "none (FND-055)", "required before conformance claims; assigned to the generator lab", "section 10", "required; not built", "this lab stage 3"),
]


def parse_alpha_rows():
    text = ALPHA.read_text()
    section = text.split("## 1. What changes from v0.1c", 1)[1].split("\n## 2.", 1)[0]
    rows = []
    for line in section.splitlines():
        if not line.startswith("| "):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) != 4 or cells[0] in ("Area", "") or set(cells[0]) <= {"-", " "}:
            continue
        rows.append(cells)
    return rows


def build():
    out = []
    for i, (area, old, new, ev) in enumerate(parse_alpha_rows(), 1):
        st = STANCE.get(area)
        out.append({"id": f"DB-A{i:02d}", "part": "alpha-declared", "area": area, "v0.1c": old, "rule": new,
                    "status": "proposed (alpha)", "declared_in": "alpha section 1 (" + ev + ")", "gen_spec_1_stance": st[0] if st else "UNMAPPED",
                    "gen_spec_1_where": st[1] if st else "", "note": st[2] if st else ""})
    for j, (area, old, new, where, status, test) in enumerate(OWN, 1):
        out.append({"id": f"DB-G{j:02d}", "part": "gen-spec-1 own", "area": area, "v0.1c": old, "rule": new,
                    "status": ("OPEN: owner choice, pending gen-spec-1 text and the Decisions log" if area == "Authority for in acts"
                               else "proposed (gen-spec-1)"),
                    "declared_in": "gen-spec-1 " + where, "gen_spec_1_stance": "stated", "gen_spec_1_where": where,
                    "note": f"{status}; settling test: {test}"})
    return out


def summary(rows):
    a = [r for r in rows if r["part"] == "alpha-declared"]
    count = lambda k: sum(1 for r in a if r["gen_spec_1_stance"] == k)
    return {"alpha_declared": len(a), "stated": count("stated"), "partial": count("partial"),
            "silent": count("silent"), "unmapped": count("UNMAPPED"),
            "gen_spec_1_own": sum(1 for r in rows if r["part"] == "gen-spec-1 own")}


def to_csv(rows):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=list(rows[0].keys()), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


if __name__ == "__main__":
    rows = build()
    if "--csv" in sys.argv:
        sys.stdout.write(to_csv(rows))
    else:
        print(summary(rows))
        for r in rows:
            if r["part"] == "alpha-declared" and r["gen_spec_1_stance"] != "stated":
                print(f"{r['id']} {r['area']:20} gen-spec-1: {r['gen_spec_1_stance']}")
