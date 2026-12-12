# Testing a plan-hash identity in c12

## Source constraint

MAKE's `assembly/promote.py` at source commit `f670eb4` hashes the initial
Store state, the ordered Joins (including proposal and baseline hashes),
resolutions, and the unreviewed flag. `apply_plan` rebuilds and compares that
hash before the write, after requiring a verified enrolled reviewer and a
rehearsal or live Store. MAKE processes each Join in its own transaction.
The promotion id is assigned only after each commit. The plan hash is therefore
known at review time; the generated promotion id is not.

Stream v0.1b c12 `may` has the native roles `s/o/k/m`: holder, scope, action
list, and optional quantity limit. Extra body keys are refused. c12 `m` cannot
carry the plan hash because its meaning is a quantity limit.

## Candidate explored

The test derives a principal name from the full plan digest:
`service:store-promote-<64-hex-digest>`. The reviewer grants that principal
action c72 over `boundary:store-production` in a c12 record. The c72 actor in
`for` is the same plan-specific principal; `src` remains `service:store`, so
the world report still records its source. The adapter has a separate record
grant over that principal. c12 stays `frame · sign · fact · other · may ·
into`; c72 stays `world · sign · fact · other · in · into`. The name is an
ordinary principal identity to the generic Reader; no bit or relation meaning
changes.

The full synthetic plan identity admitted c12 and c72. A different plan
identity, with recorder permission deliberately added so the authority check
was isolated, was refused at c72 with 705 because no Store grant existed for
that principal. Evidence: `20261204T045053700240Z`; machine-readable rows are
in `traces/promotion-plan-identity-001/results.json`.

## Finding and limits

This is a viable identity-bearing candidate for a Pack/service protocol: the
hash is visible in c12's holder identity, and a changed plan yields a
different holder, so the old grant cannot authorize it. It avoids putting the
hash in a non-native c12 field. It also changes the actor model: the c72
accountable actor becomes a plan-scoped Store principal rather than the stable
`service:store` principal. A Lens or audit view would need the mapping from
that principal to Store and its reviewed plan. The adapter/Store service must
authenticate and create the mapping; the generic Reader does not understand
that the local name is a digest.

Most importantly, the c12 still grants all c72 actions over the Store
boundary. A plan-scoped name alone does not restrict the member to the ordered
Join set or verify its proposal/baseline hashes. The Pack/service must check
each reported Join and current Store state against the exact plan before
effect, and bind the new plan identity after any partial commit. Thus this
candidate narrows authorization across plans, while ordered-plan validation
remains a service contract. Compare it with the stable `service:store` actor
plus an external plan guard in `join-promotion-genesis-001.md`; neither is an
approved Genero contract yet.

The follow-up `review-plan-binding-001.md` compares this with a stable
`service:store` actor and a logged c2→c10 plan attestation followed by a c12
grant. That composition keeps the native actor stable and currently has the
stronger audit trail, while still requiring a Pack guard for plan contents.
The next check is multi-Join partial-commit and remainder recovery with that
third composition. Keep c12/c72/c3 coordinates and all six header bits fixed.
