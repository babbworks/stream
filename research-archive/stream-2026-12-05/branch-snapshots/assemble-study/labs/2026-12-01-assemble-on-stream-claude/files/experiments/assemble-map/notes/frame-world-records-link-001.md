# Frame/world composition through `records`

## Question

What does the F frame/world bit contribute when a Digest identity, its
world-side journal fact, and a reviewer claim are composed?

## Probe

The published table gives c2 CREATE and c66 JOURNAL identical S/M/O/R/D
facets; only F changes (`frame` to `world`). The c10 reviewer claim is frame
side and other-authored. A v0.1b Reader fixture writes a Digest hash at c2,
records a world-side c66 report of that hash, and then tests three links:

1. c10 `cites` c66 as its continuation target;
2. c10 `cites` c2 and has `ev.records` pointing to c66;
3. the same structurally valid `records` form with a different c10 hash, and
   a `records` target at c64 whose R axis is `in` rather than `is`.

Run `20261204T060813893106Z`; machine-readable result:
`traces/frame-world-records-link-001.json`.

## Result

- Direct c10 continuation to c66 is refused with 601 because continuation
  cannot change F. The c10 claim can continue the frame-side c2 entry.
- With the same S and R, c10 can carry a separate `ev.records` link to the
  world-side c66 row. This is a distinct evidence relationship, not a
  continuation and not a change to either coordinate.
- `ev.records` from c10 to c64 is refused with 610 because the relation axes
  differ (`is` versus `in`). Thus the link's relation constraint has an
  observable consequence.
- The Reader accepts c10 `ev.records` to c66 even when the c10 hash differs
  from the c66 hash. The Reader checks the F/S/R structure, not domain hash
  equality. A Genero Pack/service must bind the reviewed hash to the target
  record and underlying bytes.

This sharpens the Digest→Join note: “c10 cannot cite c66” means it cannot
continue c66 through `cites`; a compatible `records` evidence link is
possible alongside continuation of c2. It does not solve D1: c64 is world
side with R=`in`, so c66 cannot `records`-link to it under this Reader rule.

## Significance and limits

Here F earns a concrete distinction: the frame-side review claim may
continue the frame-side identity claim, while its separate evidence link
records a same-class, same-relation world report. Treating all these links as
one generic “citation” would erase the tested difference. Relation R also
earns a distinction because the c64 target is rejected when R differs.

These are Reader behaviors for synthetic entries, not proof that a real MAKE
Digest uses this mapping or that the candidate words are adopted. The test
does not verify exact hash equality, source authenticity, subject ownership,
or bytes. Those remain domain/Pack/service guards.
