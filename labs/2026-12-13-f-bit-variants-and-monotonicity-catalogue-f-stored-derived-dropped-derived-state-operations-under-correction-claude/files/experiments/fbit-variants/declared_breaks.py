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


# Part A2 (rule level, owner direction 2026-12-12): each break at the numbered alpha rule that declares it.
# (rule id, alpha heading (checked against the spec text), area, v0.1c behaviour, alpha rule, legal clause, source finding)
# Rule ids are the ids legal_core.py returns. 'modelled' says whether Legal() judges it today.
RULES = [
    ("4.2", "4.2 Absent required roles refuse 704", "Absent roles", "a missing role is accepted with a degenerate effect or crashes", "refuse 704 before guards, every frame, class and phase", 2, "FND-021, FND-036, FND-047, FND-075", True),
    ("4.3", "4.3 Dead and shadowed sites; taxonomy", "Undo of an is-fact", "a second withdraw is accepted (the registry key is kept as null)", "a second withdraw of the same property is refused 704", 3, "FND-022, FND-076", True),
    ("5.3", "5.3 Signatures", "Signatures", "required roles are semantic, not kernel-enforced; reported facts and quantity below 1 differ by phase", "required roles kernel-enforced; reported facts carry src; quantity at least 1", 2, "FND-036, FND-052", True),
    ("5.4", "5.4 One place, same boundary", "One place", "same-boundary re-enclose accepted; reported placement not partition-local", "same boundary again refused 702; reported placement partition-local", 6, "FND-046, FND-062", True),
    ("6.1", "6.1 Grant form and limit unit", "Authority limit and unit", "limit checked in one unit with mixed-unit chains clipped", "same unit within the limit; mixed units cover nothing", 4, "d-089", True),
    ("6.2", "6.2 Amending a grant", "Amend", "amend ignores valid, c bits, phase and the o slot; resurrects exhausted grants; a third party can widen", "re-run creation guards; frame pinned; no resurrection; widening needs the grant action", 4, "FND-023, FND-080", True),
    ("6.3", "6.3 Uses: once per act", "Uses", "sample and begin each consume; begin and end double-charge; record-over-log grants never consumed", "once per act by a stated lattice", None, "FND-024", False),
    ("6.4", "6.4 Validity windows", "Validity", "an inverted window is stored never-live", "an inverted window is refused 704 at creation and amendment", 4, "FND-025, FND-087", True),
    ("6.5", "6.5 Reach", "Reach", "reach is in the spec and not implemented", "reach implemented: holder, direct, transitive", None, "FND-056", False),
    ("6.6", "6.6 Deference, deferred lifecycle stated", "Deference", "acknowledge keeps the act pending in spec text and not in the kernel", "warnings kept; acknowledge lifecycle deferred, said so", None, "FND-060", False),
    ("6.7", "6.7 Context authority and source inheritance", "Context authority", "write right unchecked; src not inherited; effects can ride inside a context", "write right enforced; src inherited; context entry single-fact", None, "FND-059, FND-088", False),
    ("6.8", "6.8 Anchors: shape, bootstrap, reversal", "Anchor shape", "anchor shape routed on relation and property; reported and non-c34 shapes move the clock", "exactly c34 instant enacted, no src; negative refused 203", 4, "FND-080, FND-086", True),
    ("7.1", "7.1 Partitions", "Frame partitions", "grants, reserves and evidence use are global", "frame field on grants, reserves and evidence use, filtered in every guard", 5, "FND-051, FND-057", True),
    ("7.2", "7.2 Reported authority and reserves do not act enacted", "Reported authority", "a reported grant covers an enacted act; a reported reserve blocks an enacted posting; cross-frame amend accepted", "reported grants and reserves never act enacted; cross-frame amend, revoke and under refused 601", 5, "FND-077, FND-078", True),
    ("7.4", "7.4 Records promotion: the sole crossing", "Promotion", "a reported fact can be promoted to a second destination; altered scope promoted", "promotion once per reported fact, same s o k, amount exact unless adjusted", 5, "FND-079", True),
    ("8.1", "8.1 Item identity and axes", "Item identity", "item keyed by entry position, kind by precedence", "item identity pos.fact; modality and lifecycle as two axes", 3, "FND-058, FND-095", False),
    ("8.3-r1", "8.3 Pairing rules", "Phase rule 1", "an end cites only an in-progress begin; a pending begin cannot end (603)", "an end of a pending begin closes the interval only; reserve stays until settle or retire", 3, "FND-093, FND-094", True),
    ("8.3-r2", "8.3 Pairing rules", "Phase rule 2", "begin or sample settlement accepted (state change without effect)", "settlement is instant only; begin or sample settlement refused 601", 3, "FND-092", True),
    ("8.3-r3", "8.3 Pairing rules", "Phase rule 3", "a sample with D=1 or a begin undo transitions the target without the effect", "undo is instant or a reversal interval; sample D=1 refused 601", 3, "FND-092, FND-096", True),
    ("8.3-r4", "8.3 Pairing rules", "Phase rule 4", "instant and begin same-act citations of a live item accepted", "one open item per act identity; same-act citations refused 601 or 602", 3, "FND-094", True),
    ("8.3-r5", "8.3 Pairing rules", "Phase rule 5", "citations of done, settled, retired or undone items accepted", "citations of terminal items refused 602 except sample readings", 3, "FND-094", True),
    ("8.3-r6", "8.3 Pairing rules", "Phase rule 6", "retire in any phase; retiring an establishment accepted", "retire is instant only; retiring an establishment or reading refused", 3, "FND-093", True),
    ("8.3-r7", "8.3 Pairing rules", "Phase rule 7", "mu with sigma accepted; M=1 D=1 citations accepted", "mu with sigma refused 601; pending items are retired or settled, never reversed", 3, "FND-037, FND-095", True),
    ("8.3-r8", "8.3 Pairing rules", "Phase rule 8", "settlement O derived loosely", "settlement amount and identity follow 13.5; O derived at the settlement position", 3, "FND-006, FND-092", True),
]
# the one row whose decision is open (owner choice 2026-12-12, pending gen-spec-1 text and the Decisions log)
OPEN_RULES = {"OPEN-in-both": "authority for in acts is undecided: A boundary only (v0.1c), B member only, C both (owner has not decided; "
                              "the earlier lean toward both is not a decision); variants are tested in labs/2026-12-13-in-act-authority-variants-*"}
# rule tags Legal() puts on divergences that depend on the undecided in-act rule; all are the one open row above
OPEN_TAGS = set(OPEN_RULES) | {"OPEN-in-A", "OPEN-in-B", "OPEN-in-C", "OPEN-F-b", "OPEN-F-c"}   # OPEN-F-*: the F-bit disposition is undecided (KEX-Q005)


def declared_rule_ids():
    return {r[0] for r in RULES}


def alpha_headings():
    text = ALPHA.read_text()
    import re
    return {m.group(1).strip() for m in re.finditer(r"^#{2,3} (.+)$", text, re.M)}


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
    for r in RULES:
        rid, heading, area, old, new, clause, finding, modelled = r
        out.append({"id": f"DB-R{rid}", "part": "alpha-rule", "area": area, "v0.1c": old, "rule": new,
                    "status": "proposed (alpha)", "declared_in": "alpha " + heading,
                    "gen_spec_1_stance": "", "gen_spec_1_where": "",
                    "note": f"{finding}; legal clause {clause}; modelled by Legal(): {'yes' if modelled else 'no'}"})
    for rid, text in OPEN_RULES.items():
        out.append({"id": f"DB-{rid}", "part": "alpha-rule", "area": "Authority for in acts", "v0.1c": "authority over the boundary only",
                    "rule": text, "status": "OPEN: owner choice, pending gen-spec-1 text and the Decisions log",
                    "declared_in": "owner choice 2026-12-12 (conversation)", "gen_spec_1_stance": "", "gen_spec_1_where": "",
                    "note": "stays OPEN: results that depend on it are reported as open, never as declared"})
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
            "gen_spec_1_own": sum(1 for r in rows if r["part"] == "gen-spec-1 own"),
            "alpha_rules": sum(1 for r in rows if r["part"] == "alpha-rule" and r["status"].startswith("proposed")),
            "open_rules": sum(1 for r in rows if r["part"] == "alpha-rule" and r["status"].startswith("OPEN"))}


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
