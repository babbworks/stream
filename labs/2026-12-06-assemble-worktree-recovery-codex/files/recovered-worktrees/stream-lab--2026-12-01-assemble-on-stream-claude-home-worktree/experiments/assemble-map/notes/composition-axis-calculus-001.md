# Composition axis calculus: relationships between positions

## Question

What do the fixed six-bit positions tell us about how the owner-confirmed
Assemble compositions relate to one another, beyond assigning candidate names
to individual steps?

## Method and status

This comparison decodes each coordinate in the published 128-position
candidate table and compares selected positions by their exact F/S/M/O/R/D
values. It uses the six owner-confirmed compositions in
`traces/assemble-128-compositions.csv` and the separately source-grounded
Digest candidate sequence. Verb names are display references. The candidate
table remains open; the comparison does not adopt its labels or earning rules.

The bit structure is invariant:

```text
c = 64F + 32S + 16M + 8O + 2R + D
F frame/world · S sign/substance · M fact/possible · O self/other
R in/is/may/to · D into/out-of
```

Phase remains a separate field. Changing a position in a workflow changes its
meaning only through the corresponding axis or axes; application needs typed
subjects, evidence, identity, authority, and service rules too.

## Source-grounded contrasts

| Composition relationship | Positions | Exact nature difference | What the contrast tells us |
| --- | --- | --- | --- |
| Q2/J1 review claim paired with permission | c10 ATTEST → c12 GRANT | R only: `is` → `may` | A claim and a permission are distinct relations even when frame/world, sign/substance, fact/possible, party, and direction align. The permission still needs a separate exact-hash and scope contract. |
| B1 replacement pair | c2 CREATE ↔ c3 SUPERSEDE | D only: `into` ↔ `out of` | Establishing a new standing and ending the old standing are opposite directions in the same frame-side relation family. The new identity and old target remain different typed operands; this is not an in-place toggle. |
| Preparation membership compared with permission | c8 ADMIT ↔ c12 GRANT | R only: `in` → `may` | Membership does not encode authority. This is a particularly clean control: all other five facets match, yet the owner-confirmed compositions use the positions for different powers. |
| Captured arrival compared with Store membership | c64 CAPTURE ↔ c72 JOIN | O only: `self` → `other` | The work-side `in` relation stays constant while the party orientation flips. Arrival at the recorder's boundary and joining into another's Store must retain their distinct ownership/subject readings. |
| Captured arrival compared with Digest journal claim | c64 CAPTURE ↔ c66 JOURNAL | R only: `in` → `is` | A boundary arrival and a service-authored fact about a manifest are different relations. MAKE's hash binding between them is a domain contract; the coordinate contrast does not create a Reader link. |

The exact deltas were recomputed from `positions-128.csv` and checked against
the six-composition register. The automated result is
`traces/composition-axis-calculus-001.json`; the test run is
`20261204T055804751654Z`.

## Combinatory reading

The table's useful unit is the typed relationship, and a workflow composes
relationships under guards. It is not arithmetic on candidate verbs or a
claim that one coordinate mechanically produces the next. c10 and c12 have a
one-axis contrast, but the reviewer claim does not itself mint permission.
c8 and c12 have the same one-axis contrast, but their operands and powers are
different. c64 and c72 differ only on O, but one is an arrival and the other
is Store membership over separately identified records.

The richer S1 projection makes this especially clear: c72 records membership
in the owning Store, c3 withdraws the prior current-promotion standing, and
c2 establishes the new standing hash. c3/c2 differ only on D, while c72 is a
separate world-side membership relation. The three positions compose through
the promotion plan, Store history, exact identities, and recovery rule; they
cannot be collapsed into a single generic “promote” verb without losing what
each record asserts.

These contrasts are useful as design constraints for Genero Packs and
services. They do not establish universal validity for every combination in
the 128-position table, and they do not prove that the proposed labels are
formally sufficient. Keep unresolved table verdicts visible and keep the
owner-confirmed coordinate choices distinct from proposed explanations.

## Next

Use these relationships to review the full source-grounded workflows for
typed input/output signatures and invalid compositions. Then reconcile
identity, authority, phase, evidence, and external-effect rules across those
workflows. Reader and View product architecture remains deferred until that
composition work is complete.
