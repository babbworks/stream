# Fact/possible contrast in the Reader projection

## Question

When two world-side `in` entries have the same subject, boundary, authority,
and all other facets, what does M=fact versus M=possible change?

## Controlled comparison

The fixture writes the same Join proposal into the same isolated bay with
identical `F/S/O/R/D`, subject, target boundary, `under` grant, source, and
phase. It changes only M:

- c64: world · sign · **fact** · self · in · into
- c80: world · sign · **possible** · self · in · into

The Reader accepts both. c64 creates actual membership in the `obs`
projection. c80 is a pending item and creates no membership. This means the
possible stage can be recorded without making the proposal an actual member;
settling the candidate requires a separate later act.

Passing run: `20261204T061653521830Z`. Result:
`traces/fact-possible-projection-001.json`.

## Failed first attempt

Run `20261204T061608141271Z` checked only `members["auth"]` and incorrectly
expected c64 to appear there. Its failure exposed that a world-side `in`
entry lands in `obs`, not `auth`. The corrected fixture checks every
projection partition; the failed attempt remains recorded.

## Significance and limits

This earns a concrete M consequence for the tested relation: fact membership
updates an observation projection, while possible membership stays pending
and changes no membership projection. The c80 label remains a proposal; the
test demonstrates v0.1b Reader behavior for the controlled coordinates and
does not run MAKE or Join. Production promotion remains a separate c72 S1
operation with its own authority, identity, and recovery contract.
