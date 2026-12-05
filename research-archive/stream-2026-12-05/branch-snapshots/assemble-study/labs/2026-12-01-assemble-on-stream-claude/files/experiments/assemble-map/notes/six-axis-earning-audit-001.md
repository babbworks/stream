# Six-axis earning audit against Assemble compositions

## Purpose

Stream's relation-and-matrix design says each coordinate split must earn its
bit: cases alike in every other coordinate should differ in a calculable
consequence. This audit gathers the current source-grounded Genero probes by
axis. It checks candidate relationships and contracts, not whether every
position is inhabited or whether the proposed labels have been adopted.

The coordinate remains
`c = 64F + 32S + 16M + 8O + 2R + D`. Phase is separate. A changed axis
constrains the record's nature; operands, definitions, frame, evidence,
authority and service behavior still determine whether a composition is
valid.

## Evidence by axis

| Axis | One-axis contrast | Calculable difference observed | Evidence strength and remaining condition |
| --- | --- | --- | --- |
| F frame/world | c2 CREATE ↔ c66 JOURNAL | A frame-side c10 may continue c2 and carry `ev.records` to a world-side c66 with the same S/R. Direct continuation to c66 fails 601. | Direct v0.1b Reader probe. The structural link accepts a mismatched hash, so Pack/service must bind content identity. This does not solve D1 c64→Dispatch provenance. |
| S sign/substance | c96 ACT ↔ c64 CAPTURE | A provider invocation may occur without a verified artifact arrival; a verified arrival may exist without validated process attribution. Keep the actual work and its receipt separate. | Source-grounded synthetic contract test. c96 O=self remains unearned because the run/invocation owner mapping is unresolved. |
| M fact/possible | c64 CAPTURE ↔ c80 STAGE | Holding F/S/O/R/D, subject, boundary, grant, source, and phase fixed, c64 enters the world-side `obs` membership projection; c80 is pending and enters no membership projection. | Controlled v0.1b Reader comparison, run `20261204T061653521830Z`. A prior assertion looked only in `auth` and failed; the corrected fixture checks all partitions. This earns the tested fact/possible projection difference. c80 remains a proposed label; scope/hash guards belong to Join/Pack. |
| O self/other | c64 CAPTURE ↔ c72 JOIN | The same world/sign/fact/in/into shape differs by whether it is the recorder's arrival or another's Store membership. The c72 subject owner must be Join for O=other; if Store first owns it, Reader derives c64. | Direct Reader and Store projection evidence. Subject ownership and service actor enrollment remain explicit contracts. |
| R relation | c8 ADMIT ↔ c12 GRANT; c10 ATTEST ↔ c12 GRANT | Membership does not grant execution; exact active Run permission does. A claim does not itself grant an action. A c10 `records` link to c66 passes, but to c64 fails because R differs. | Reader plus source-grounded synthetic service probes. Exact grant scope/action/hash still needs Pack/service enforcement; generic Reader accepts mismatched labels. |
| D into/out-of | c2 CREATE ↔ c3 SUPERSEDE | Establishing successor standing and withdrawing prior standing have opposite directional consequences; history remains, the old claim is no longer current, and the successor is current. | Candidate state calculus and S1 Reader traces. c3 vs WITHDRAW without successor remains an open naming/contract decision; grouped atomicity is not a kernel guarantee. |

## What this says about Genero composition

The positions behave as a typed matrix. Their combinatory value comes from
which operands they can describe, which evidence links the Reader permits,
and which state projection follows—not from adding coordinates or composing
verb words. Examples:

- c8 and c12 share five facets but differ on R, and assignment alone does
  not pass the execution gate.
- c96 and c64 share five facets but differ on S, and work occurrence does
  not prove a valid receipt or its attribution.
- c2 and c3 share five facets but differ on D, and the register projection
  moves from old standing to retained history plus a new current value.
- c64 and c72 share five facets but differ on O, and the Reader's derived
  subject owner changes which coordinate is actually earned.
- c2/c66 and c10/c66 show that changing F changes which link form is valid;
  continuation and `records` are not interchangeable.

These consequences support preserving all six bits as primary constraints
for Genero. They do not prove the table's full interpretation, exhaust the
128 positions, or make the names normative. Several rows above are synthetic
candidate mappings whose subject ownership, exact identity, or authority
still needs review.

## Next work

1. Turn the source-grounded workflow into typed input/output signatures,
   including Run permission, provider invocation, return, Digest receipt,
   Digest review, Join staging, Store promotion, and Publish receipt.
2. Add invalid-composition cases for stale identity, wrong subject owner,
   wrong relation, unauthorized effect, missing evidence, and partial commit.
3. Keep Stream-core gaps distinct from Genero Pack guards and service
   adapters; then revisit the Pack/system activation boundary.
4. Defer Reader and View product architecture until those workflow contracts
   are reconciled.

## Evidence index

- F: `notes/frame-world-records-link-001.md`,
  `traces/frame-world-records-link-001.json`
- S: `notes/sign-substance-earning-001.md`,
  `traces/sign-substance-earning-001.json`
- M: `notes/fact-possible-projection-001.md`,
  `traces/fact-possible-projection-001.json`
- R: `traces/r3-approval-stage-001/results.json`,
  `traces/dispatch-authority-001/results.json`
- O/D: `notes/join-promotion-genesis-001.md`,
  `notes/plan-bound-promotion-recovery-001.md`
- Full six-composition kernel/service split:
  `notes/composition-enforcement-audit-001.md`
