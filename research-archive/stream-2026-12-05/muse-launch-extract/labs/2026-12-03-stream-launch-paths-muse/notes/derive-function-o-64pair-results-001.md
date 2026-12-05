# 64-pair earn-its-bit test — results (2026-12-03)

**Status: probe results. The O rule is accepted as the working O function
(owner, 2026-12-03, `notes/o-rule-accepted-001.md`); this note reports the
test the owner directed as the next step. Analysis only: nothing here
changes the kernel, the reader, the spec, or the corpus.** Specified in
`notes/derive-function-o-64pair-001.md`, implemented in
`notes/derive_function_o_64pair_probe.py`, run over the 128 constructed
entries in `traces/derive-function-o-64pair-entries-001.json` (SHA-256
`3c41c56e406ae1e6702e4f21330bd182d461dd3d5bbfec520a893fc0f0fa9372`). The
per-entry table is `traces/derive-function-o-64pair-results-001.csv`
(128 rows); the per-cell consequence detail is
`traces/derive-function-o-64pair-consequences.txt` (64 lines). Evidence
run `20261203T212256232410Z` (exit 0, self-tests pass).

## Headline

**64 of 64 pairs pass.** All 128 entries are fully correct (computed F,
S, O match expected on every entry: F 128/0/0, S 128/0/0, O 128/0/0
correct/ambiguous/wrong). No entry is refused where an answer was
expected (no AMB anywhere in the 128). No cell fails. Per R: `in` 16/16,
`is` 16/16, `may` 16/16, `to` 16/16.

## What passes, and how strongly

The consequence differs as specified in every cell, but not every
consequence is equally strong. 52 cells have a **strong** consequence
(a state or authority computation); 12 cells have a **record**
consequence (a recorded legs' side, not a balance change):

- **Strong — authorization (`in`, `is`; 32 cells):** the self entry is
  authorized by the actor's own authority ("own"); the other entry is
  authorized by a live grant from the affected thing's owner
  (`grant:G1` for task-83, `grant:G2` for book:acme enclose/release,
  `grant:G3` for book:acme assert/withdraw). Computed by the authority
  model consulting the Auth grants in the state — separate machinery
  from the derive function.
- **Strong — effect holder (`may`; 16 cells):** the new / pending /
  in-progress / revoked grant's holder is actor:owner (self) vs
  actor:alice (other), verified by inspecting Auth (or the pending /
  in-progress / reading record) after applying the entry — not just by
  reading the entry's `for_party` field.
- **Strong — inside-total delta (`to` posting cells; 4 cells: 49, 51,
  57, 59):** self delta 0.00 (within the boundary); other transfer
  −10.00 (quantity leaves, cells 49/51); other reversal +10.00
  (quantity returns, cells 57/59). Computed from the Books state
  before vs after.
- **Record — legs' side (`to` non-posting cells; 12 cells):** the
  quantity does not move yet (pending / in-progress / reading), so the
  inside-total is unchanged in both. The consequence is the recorded
  legs' side in the pending / in-progress / reading record: self →
  wholly inside, other → spanning. A real, calculable difference in
  the recorded state — but weaker than a balance change, and the
  results note says so rather than counting it as strong.

## Coordinate coverage — the honest limit of this grid

The 128 entries exhibit **32 (F, S, M, R, D) coordinate positions**
and **16/64 coordinate self/other pairs** (pairs [0, 1, 2, 3, 4, 5, 16,
17, 18, 19, 20, 21, 102, 103, 118, 119]; no position has one O only).
That extends the O probe's coordinate coverage from 4/64 pairs to
16/64 — but it is not the full 64. The reason is structural: with one
template per (R, D), F and S are tied to R (anchor-relation "defines"
→ F=0 for `in`/`is`/`may`, "uses" → F=1 for `to`; representation →
S=0 for `in`/`is`/`may`, conserved-effect → S=1 for `to`). So the 64
(R, D, M, phase) cells collapse onto 16 (F, S, M, R, D) pairs, each
exhibited at 4 phases. Covering all 64 coordinate pairs needs F and S
varied independently of R — e.g. a measure (`is`, S=1) with anchor
"defines" (F=0) and "reads" (F=1), a note (`is`, S=0) with "about"
(F=1), a query (`may`, S=0) with "about" (F=1), a reported transfer
(`to`, F=1) with a representation effect class (S=0) — which is a
different grid (a (F, S, M, R, D) grid), not an extension of this one.
**Follow-on work:** a coordinate-grid test varying F and S
independently of R, to cover the remaining 48 coordinate pairs. This
test does not claim them.

## What this proves and what it does not

**It proves:** for every act type × phase cell in the (R, D, M, phase)
grid, a self entry and an other entry differing only in O can be
exhibited with different calculable consequences — authorization path,
inside-total, effect holder, or recorded legs' side. The O distinction
is earned for all 64 cells in that grid. The per-act O rule (O-relevant
principal by relation; the legs rule for `to`; the beneficiary for
`may`) is implementable and self-consistent across the full act grid,
and the consequence is computed by separate machinery (the state /
authority model), so the pass is not just the derive function agreeing
with itself on the O bit.

**It does not prove:** that the O rule is right. The expectations are
written from the same rule the derive function implements, so the O
check (check 1) is a consistency check — it confirms the rule *can* be
satisfied by entries carrying the roles, not that it is true. The
substantive evidence is check (2) (the consequence), and it is computed
by separate machinery — but the consequence *rules* (which consequence
each act has) are also the test author's design, not an independent
oracle. Nor does it prove step 9 is strong in the derivation's sense:
the derivation's 64 positions are (F, S, M, R, D), and this grid covers
16/64 of those pairs (see above). The claim "step 9 is strong" is
therefore **not established by this test alone** — it is established
for the 64 (R, D, M, phase) cells and for 16/64 coordinate pairs, and
the remaining 48 coordinate pairs are open until the coordinate-grid
follow-on runs. The O rule's correctness remains the owner's working
decision, not a proof.

## Caveats (recorded, not hidden)

- **M=1 + phase=end (8 cells: 7, 15, 23, 31, 39, 47, 55, 63):** the
  phase is inert on a pending opening (a pending opening is not a
  closing). The entries pass as pending openings with the phase
  carried; the M=1 + phase=end interaction is under-specified in the
  spec. These cells pass on the consequence (authorization / holder /
  legs' side), but the phase=end in them does no closing work.
- **`to` non-posting cells (12 cells):** the consequence is the
  recorded legs' side, not a balance change (see above). Counted as
  passing, flagged as weaker.
- **The `in` consequence vs the reader's guard:** the minimal model
  checks authority over the O-relevant principal's thing (the member);
  the reader's `in` guard checks authority over the boundary instead
  (spec §5.6.1 item 3). The consequence here is a probe consequence,
  not a claim about the reader's guards.
- **The actor is the root in all 128 entries** (actor:owner), whose own
  authority covers the owner boundary. The "own vs grant" consequence
  is therefore about the O-relevant principal's owner, not about a
  non-root actor's authority. A non-root actor's version of this test
  is not run.
- **The `is` rule** ("named thing's owner") coincides with the O
  probe's CREATE rule (the created principal itself) on this fixture;
  the probe asserts this in its self-tests. The two rules could differ
  on a fixture where an owner and their thing are on different sides
  of the boundary.

## Run notes

Two `record.py lab test` invocations failed (exit 2) before the evidence
run, both on the command's path form: a relative path is resolved under
the lab's working folder (`<work>/…`), and a literal `<lab>/…` is
treated as a relative path, not substituted. The working form is an
absolute path to the script (`record.py` redacts it to `<lab>` in the
record, as it did for the O probe's run). The failed runs are recorded
in `evidence/runs.jsonl` (20261203T212224735147Z,
20261203T212241230280Z); they changed nothing.
