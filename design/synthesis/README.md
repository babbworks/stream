# STREAM synthesis — outside comparisons to spec v0.1d

Standing: research synthesis record. Nothing here is adopted. Registration,
comparison, extraction, ranking, and disposition are all proposals; the owner
disposes. No spec text changes from this directory without an owner decision
in a Draft Spec Amendment session.

## Canonical files and generated views

Uniform method: [`../outside-comparisons/METHOD.md`](../outside-comparisons/METHOD.md).
Concepts are canonical in `concept-register.csv` (no duplicate
`concepts.csv`); sources/observations/work remain canonical in
`design/outside-comparisons/`; findings remain canonical in
`design/registers/findings.csv`. Fuse decision/cost/test tracking for all
52 concepts is canonical in `fuse-tracking.csv`. Pure statements — English
expressions of the operations, laws and rules the system is composed of,
as points/subpoints with adopted/part/candidate/parked/rejected markers —
are canonical in `statements.csv`; `statements.md` is its generated
classical-story view (`python3 design/synthesis/build_statements.py --write`).
The gen-spec re-mine is a generated view:

```sh
python3 design/synthesis/build_fuse_tracking.py --check
python3 design/synthesis/build_fuse_tracking.py --write-remine
```

## Why this home

`design/synthesis/` sits beside `design/outside-comparisons/` (the register:
sources, observations, suggested work), `design/registers/` (findings), and
`design/mathematical-atlas/` (measured computations). Synthesis is none of
those: it points at register rows and finding rows, clusters them into
concepts, and prepares candidates for owner decision. It does not duplicate
the register; EXT ids and FND ids are cited bare and remain canonical in
their home files.

## Unit of synthesis

Rank concepts, not sources. A source is evidence. The unit that can
strengthen or advance the spec is a candidate concept, deduplicated across
every source that touched it, with convergence recorded as a signal, not a
vote. Three weak analogies do not outweigh one measured finding.

## Phases

1. **Master inventory + A/B coverage audit** (this phase, 2026-12-12).
   Every EXT-SRC source: citation, read status and version actually read,
   licence, comparison depth, observation/work ranges, Posture A done?,
   Posture B done?, B-gap flag with reason, standing note.
   Files: `master-source-inventory.csv`, `master-source-inventory.md`.
2. **Concept extraction + clustering** (groundwork in this phase).
   Concept atoms from observations, work rows, and comparison documents,
   normalized into STREAM terms and deduplicated across sources.
   Files: `concept-register.csv`, `concept-register.md`.
   Ranking/disposition are phases 3-4, recorded in concept-register.csv columns and ranking-disposition.md.
3. **Ranking rubric** (executed 2026-12-12, provisional pending Phase 5). Multi-axis, no fake single score:
   leverage on spec operation, STREAM-side evidence strength (measured
   finding/vector, structural analogy, verbal analogy), invariant risk,
   reversibility, spec/implementation cost, v0.1d blocking or deferrable.
   Tiers derived with hard gates: kernel-invariant breaks are major owner
   decisions regardless of leverage; analogy-only candidates cannot reach
   the top tier; vocabulary candidates rank separately from kernel ones.
4. **Disposition classes** (executed 2026-12-12, provisional pending Phase 5). Exactly one per candidate:
   v0.1d amendment candidate; probe-before-decision with settling test
   named; Reader/profile only; vocabulary only; stream-irl only; parked
   horizon; reject-as-divergence (recorded divergences become guardrails
   in spec rationale).
5. **Cross-synthesis with the findings inventory** (executed 2026-12-12). Files: `phase5-crosswalk.csv`, `grand-synthesis.md`, `grand-synthesis.pdf`. Both
   syntheses emit candidates in the shared schema below; the join is
   mechanical and human attention goes to the four quadrants: finding +
   concept (strongest), finding only (internal repair), concept only
   (opportunity/speculation, probe or park), concept contradicting finding
   (explicit owner decision). Output assembles into Draft Spec Amendment
   batches A-G: A kernel safety, B authority, C frame fence, D
   phase/derivation, E naming/signatures last, F measured baselines as
   evidence, G parked.

Phases 3-4 rank and disposition the outside-comparison concepts. Phase 5 is
the cross-comparison against the findings inventory and spec-side analysis.
Phases 1-2 run in parallel with foundational/findings work because the
shared schema is the only dependency; Phase 3 ranking was provisional until the findings inventory completed;
Phase 5 re-ranked once from recorded axes (see grand-synthesis.md).

## Shared candidate schema (Phase 5 join)

Both syntheses emit one row per candidate with: candidate id; canonical
name; spec sections touched; layer (kernel / Reader-profile / vocabulary /
stream-irl / method); verb positions if any; finding ids; EXT-SRC/OBS/WORK
ids; evidence type (measured / structural analogy / verbal analogy /
divergence guardrail); options; recommendation; settling vector or test;
reversibility; invariants at stake; owner decision needed.

Concept ids in Phase 2 are `SYN-C###`: SYN marks synthesis-layer identity,
distinct from EXT (outside register) and FND (findings) so a concept never
masquerades as a source observation or a measured finding. Phase 5
candidates may keep SYN-C ids or mint amendment ids referencing them.

## Limits

- Comparison depth is uneven: full comparisons, one mapped cluster
  (origami, 13 sources sharing one document), one abstract-only parked
  source. Inventory states depth per source; extraction inherits it.
- Posture B coverage is uneven and partly cluster-level. B gaps are
  flagged, not backfilled, in phases 1-2; backfill only where a concept
  shows leverage and the owner asks (source rule, 2026-12-12).
- Convergence and eloquence are not evidence. Several deep comparisons
  are with mathematics that does not transfer; evidence type is recorded
  per concept so Phase 3 can penalize verbal analogy explicitly.
- Observation counts per source double-count shared rows (polycursion and
  origami cluster rows cite several sources). Counts are reach, not weight.

Discernment note (owner direction 2026-12-12): this is a highly conceptual
mapping exercise. Quality over speed; adversarial second pass recorded in
ranking-disposition.md; uncertainty per concept in concept-register.csv;
unmappable concepts parked with reason rather than forced.
