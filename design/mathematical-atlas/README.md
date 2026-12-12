# Mathematical atlas

Baseline enumeration of STREAM's mathematical spaces: what is mapped,
what is started but incomplete, and primitive computations over the
spaces already claimed understood. Lab/baseline standing, never
normative; nothing here changes the spec. Owner direction 2026-12-12:
atlas before trace testing, so views are not built before the shape
of the whole space is known. Paused queue recorded in
`design/sessions/2026-12-12-atlas-pause.md`.

Regenerate: `python3 design/mathematical-atlas/scripts/primitive_computations.py`
(stdlib only; reads `design/focus-verb-map/positions.csv`, kernel
source, and the mixed-workload workshop log; writes `data/`).

Coordinate: `c = 64F + 32S + 16M + 8O + 2R + D`. Continuation rule
and moves follow `kernel/v0.1c/tests/test_laws.py`: a continuation
may change D, O, M only, M only set-to-clear; moves mu (flip D),
nu (flip O), sigma (clear M).

## Mapped spaces (existing record)

- 128 positions, axis splits, 16 stems, phase outside c (512
  fact-forms).
- 768 lawful continuation pairs; Lean ContinuationAudit: spec rule
  iff generated monoid image on all 128x128 pairs.
- 8-element link monoid, generators and relations.
- Wire encoding and seals; fuzz checks in kernel tests.
- F/S/O derivation with refusal 500; both O readings preserved,
  freeze decides.

## Computations run (2026-12-12, `data/summary.json`)

- **Continuation graph** (`continuation-graph.csv`,
  `continuation-edges.csv`): 768 directed edges, 128 self-loops.
  Out-degree and in-degree each split 64 positions at 4, 64 at 8
  (the M bit: pending positions have more continuations). 192
  symmetric unordered pairs, 256 asymmetric ordered pairs — asymmetry
  is exactly sigma settling, M set-to-clear with no return. 32
  strongly connected components of 4: F, S, R fixed by continuation,
  so reachability never leaves the 8-position D/O/M cube, and sigma
  splits each cube into pending and committed halves of 4. Reachable
  diameter 1 beyond self within the component structure as counted
  (640 ordered pairs at distance 1, 15,616 unreachable). Plainly:
  continuation is a local relation, not a traversal of the 128;
  fold-distance-style quantities over this graph would mostly
  measure unreachability. Definitions before quantities, confirmed
  by enumeration.
- **Position twins** (`position-twins.csv`): all 128 positions carry
  seed verb labels in `positions.csv`, every twin pair on every axis
  both-labelled. Caveat: status for all 128 is "seed label only;
  per-verb argument signature not defined" — label presence is not
  semantic occupancy. Earlier occupancy counts (named/proposed/open)
  are not reproduced by this file and need their own source before
  reuse.
- **Monoid action** (`monoid-action.csv`): exactly 8 distinct maps;
  16 orbits of 8 under the generators — the D/O/M cubes at fixed
  F, S, R, matching the 16 stems. Fixed points and image sizes per
  map in the CSV; sigma-containing maps have image 64.
- **Refusal inventory** (`refusal-codes.csv`): 30 codes raised in
  the native kernel, by hundred-family: 1 form, 6 state/time,
  4 quantity/step, 2 derivation, 6 continuation/link,
  11 authority/guard, 0 policy raise sites in kernel source.
  Raise-site inventory only, not reachability.
- **Anchor abstract enumeration**: 84 clock states to depth 6 with
  anchor times in {1,2,3}, authority abstracted away. Shape only.
- **Workshop contact counts**: 9,108 entries parsed, 2,307 cites,
  1,441 distinct subjects, 26 recorders, 800 books touched.
  Explicit fields only; v0.1b synthetic log, no refusals. Top
  subject is `outside:credit` (560), then jobs at 7 each — contact
  concentration in this corpus sits in credit intake, not jobs.
  Recorder counts are near-uniform (top 461). Cite targets are
  diffuse (max 1 in parsed count as recorded; cites name positions
  in a numbering the parser does not resolve to entries — treat
  cite-target concentration as unmeasured, staged below).

## Incomplete spaces and staged computations

- F/S/O derivation census: needs generated entries with role
  context; position alone does not determine derivation. Both O
  readings to be counted when run.
- Quantity conservation sweep: generated settlement traces against
  the native kernel; invariants stated before running.
- Refusal reachability matrix: code by position and phase, via
  generated-entry sweeps. Family classification authority/state/form
  to be tested against neighbourhoods, per trace commentary.
- Authority reachability: grant attenuation, delegation depth,
  revocation and reversal as reachability; needs scenario generator.
- Contact graph proper: resolve cites to entries, reduced workshop
  tiers (100/300/1,200 jobs by regeneration), hub concentration
  with stated metrics; feeds replay probe independence criterion.
- Verb semantics occupancy: reconcile seed labels with named/
  proposed/open counts from their original source.
- View space: composition and hiding parked, undefined.
- Trait space Q3: undefined until freeze.
- Dataset space: three-layer base awaiting owner decision
  (session note).

## Standing

Enumeration confirms or finds holes in claimed maps; it adopts
nothing. Results bearing on the spec enter Backlog or Decisions
only through the owner gate.
