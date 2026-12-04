# S1 promotion does not consume the J1 bay receipt

**Question:** Does MAKE's promotion plan depend on the exact c80 staged-bay
receipt, and what should the S1 c12 grant bind in Genero?

**Source basis:** MAKE `assembly/promote.py` (`plan_join`, `build_plan`,
`apply_plan`) plus `docs/store.md`, local source snapshot `f670eb4`. The test
mirrors selected plan inputs; it does not execute MAKE or a real Store.

## Source finding

`store promote` accepts Join IDs and computes a plan directly from each
accepted Join's bound proposal and the current Store snapshot. `plan_join`
calls the native Join binding and verifies its request/review, then records the
proposal path/hash, compares proposal source hashes and seed rows to the Store,
and derives the row delta. `build_plan` binds ordered Join IDs, proposal
hashes, each planned predecessor state, row/id-map decisions, starting Store
state, resolutions, and the rehearsal-only unreviewed flag into the plan hash.
`apply_plan` requires a verified reviewer, rebuilds the same plan, compares its
hash before effect, takes a Store lock, and checks each per-Join baseline
inside that Join's transaction.

Neither `build_plan` nor `plan_join` accepts a bay path, c80 record,
`join-receipt.json`, authorization hash, or staged output hashes. The source
and `docs/store.md` describe promotion of accepted Joins, so J1 staging is not
an enforced prerequisite to S1. It may still be useful for an isolated review
or preview. Do not imply that MAKE's promotion consumed its c80 receipt.

## Genero implication (candidate, not owner decision)

For an S1 flow matching this implementation, c12 GRANT gives the promoter
permission for the Store actions. The Genero Pack/service contract must bind
the verified review to the exact plan hash, starting Store state, ordered Join
IDs, and proposal hashes through a separate identity-bearing plan record or
service check; those hashes are not native c12 body fields. The c72 JOIN
reports the per-Join database membership effect; c3 SUPERSEDE withdraws the
prior standing value. The Store-generated promotion ID remains post-commit
evidence. The three full candidate natures stay:

- c12: `frame · sign · fact · other · may · into`
- c72: `world · sign · fact · other · in · into`
- c3: `frame · sign · fact · self · is · out of`

Phase stays separate (`instant`, proposed). c80 remains its own J1 staging
effect and is not silently inserted into the S1 authorization chain. If a
future Genero Pack chooses to require stage-before-promote, it must add that as
an explicit service contract and test the receipt binding; the current MAKE
implementation does not establish it.

## Probe

`promotion_stage_independence_test.py` reconstructs the relevant hash-input
shape and checks that a c80 receipt does not affect S1's plan identity, while
changing the Join proposal hash, Store baseline, or Join order changes the
plan hash. It emits a candidate c12→c72→c3 record sequence and asserts all
F/S/M/O/R/D natures against `positions-128.csv`. Passing evidence:
`20261204T034614074832Z`.

This is a source-level conclusion about plan inputs, not an executed MAKE
promotion or proof that the optional bay workflow is never used in practice.
It adjusts the earlier proposed next step: S1 should be tested against its
plan/proposal/baseline bindings first, not against an assumed c80 dependency.
