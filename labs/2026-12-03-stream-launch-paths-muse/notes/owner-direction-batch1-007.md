# Owner direction 007 — the 128 is not built before the laws are computed (2026-12-03)

**Status: owner direction.** The owner (2026-12-03): "We don't want
the 128 to be built before laws etc are computed."

## The direction, as read

The laws are computed first; the 128 is generated from them — not built
as a table beforehand and then checked against the laws. The current
order inverts this twice over:

- In the kernel's construction (Z2): Z2.3 builds the table (the 128
  positions) and Z2.4/Z2.5 then *check* the laws against it (the
  768-comparison move-law check, the operation-law check). The table is
  primary; the laws are a verification.
- In the Lean probe (Phase 1, just delivered): `Stream.Coordinate`
  defines the coordinate (c) and the 128, and `Stream.Moves` then proves
  the move laws over it. The encoding is primary; the laws are proved
  over it.

The direction inverts both: the laws are primary, and the 128 is
*derived* from them. The table is a cache of the generated positions,
not the starting point; the encoding (c) is the *naming* of the
generated positions, not their definition. This is the unfoldment
principle (P11) applied to the construction: the construction should
follow the derivation's order, not invert it — the operations and the
laws come first, the 128 unfolds from them.

## The generative reading (mine, not decided)

The laws are *generators*. Start from one position (c=0, the mark) and
apply the laws, and the reachable set is the 128 positions. The table
is the *result* of that generation (a cache), not the starting point.
The 768-comparison check then becomes redundant as a check — the
generation *is* the proof (the positions are what the laws produce, so
they satisfy the laws by construction); what remains is a *generation*
check (the generated set has 128 positions). The Lean formalization
should likewise be reordered: the laws (the generators, the monoid)
first, the 128 generated from them, then the encoding as the naming of
the generated positions.

## Open — which laws generate the 128 (not yet settled)

The move laws (μ/ν/σ) as generators produce the 8-element link monoid,
not the 128 positions directly; the 128 positions are produced by the
*splits* (the derivation steps 6–9: fact/possible, frame/world,
sign/substance, self/other — each split doubling the positions
16 → 32 → 64 → 128). So the "laws etc" that generate the 128 are the
derivation steps (the splits) *plus* the move laws — the full law set —
and the exact generative construction (the orbit from the mark: which
laws generate the positions, which laws act on them) is the design work
to be done, not something asserted here. The direction states the order
(laws first, 128 derived); the mechanism is open.

## Consequences

**(a) Z2 (Construction) is reordered.** Law computation (Z2.4/Z2.5)
comes before the table build (Z2.3), and Z2.3's meaning changes from
"build the table" to "generate the positions from the laws" (the table
is the cached result). The zone map's Z2 section and the launch-paths
rows L0.1/L0.2 need updating to the new order. Follow-on work — not yet
done.

**(b) The Lean Phase 1 order is inverted.** `Stream.Coordinate` first,
then `Stream.Moves`, is the order this direction rejects. The rework
(laws first, generate the 128, then the encoding) is a new phase of the
Lean work. The *theorems* still hold (the coordinate round-trip, the
move laws, the 768 — all true); what is wrong is the *structure* (which
comes first). The rework is structural, not a refutation of the theorems.

**(c) The derivation's order is the construction's order.** The
construction should follow the derivation (operations and laws first,
the 128 unfolding from them), not invert it. This is the same principle
as direction 006 (the 1 unit of kind as the start): the start is the
laws (and the mark), and everything unfolds from them.

## Refinement — the monoid through steps (owner-confirmed 2026-12-03)

The owner confirmed: "the monoid through steps gets us laws and the
128." This settles the open question above and refines 007's mechanism.
The laws and the 128 are *co-derived* from the monoid via the steps —
not one derived from the other. The monoid (the generators + their
relations, compressed) through the steps (the derivation, including the
splits) yields *both* the laws (explicit rules, including the
continuation rule with its 768 pairs — the monoid's image, a consequence
not a check) and the 128 (the positions). 007's *order* stands (neither
is built as a table before the other; both come after the monoid and the
steps); the *mechanism* is the monoid through steps. Full restatement:
`notes/monoid-steps-laws-128-001.md`.

## Next step (offered, not yet selected)

Rework the Lean project to the new order (laws first, generate the 128,
then the encoding), and/or update the zone map's Z2 to the new order.
The generative mechanism (which laws generate the 128) needs settling
first, or the rework will encode a guess.
