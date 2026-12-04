# Join staging: atomic exposure and exact replay

**Question:** After J1 authorizes an accepted proposal, what does staging need
to record so retries distinguish an incomplete attempt from a completed bay?

**Source boundary:** MAKE `assembly/pipeline.py` (`release`),
`assembly/regional_route.py` (`stage`), and
`services/join/integration.py` (`stage`), source snapshot `f670eb4`. The
synthetic test does not invoke MAKE, the Join service, Stream, or live data.

## What the implementation does

1. `pipeline.release` re-derives authorization from the immutable accepted
   Join record, its exact proposal hash, review, Dispatch/Digest lineage and
   staged-bay-only destination. `write_once` refuses a pre-existing artifact
   with different bytes.
2. `regional_route.stage` checks the route's Dispatch, writes that exact
   authorization, then calls the Join service.
3. `services.join.integration.stage` checks the accepted review against the
   proposal hash, checks the proposal and request hashes, validates lineage,
   and compares the live source workspace with the source hashes frozen in the
   proposal.
4. Under a parent-directory lock, the service builds a temporary bay,
   rechecks copied workspace hashes, applies reviewed writes, creates the
   derived SQLite mirror and optional typed extension, copies the authorization
   and proposal, and writes `join-receipt.json` with authorization/proposal
   hashes and output hashes. It exposes the bay by atomic rename.
5. If the destination already exists, replay requires the same authorization
   hash and verifies every receipted output hash. A changed authorization or
   tampered bay is refused; an exact retry returns the existing bay.

## Candidate Stream composition

The composition remains the owner-confirmed J1 relationship: c10 ATTEST
(proposal review) + c12 GRANT (scoped staging authority) → c80 STAGE (isolated
bay). The service's source-hash check, output-hash receipt, lock, and atomic
rename are domain rules; the coordinate sequence does not provide them by
itself. The coordinates keep their full table nature:

- c10: `frame · sign · fact · other · is · into`
- c12: `frame · sign · fact · other · may · into`
- c80: `world · sign · possible · self · in · into`

Phase is shown separately (`instant`, proposed). c80 is a candidate for a
service staging action; its possible/in-world nature means it must not be
reported as established production membership. The receipt is the stable
evidence object to bind a later, separately authorized S1 promotion. No
promotion or publication occurs here.

## Probe outcomes

`join_stage_recovery_test.py` checks: failure before rename leaves no visible
bay or c80 effect; a changed source workspace is refused; interruption after
rename but before the route returns leaves one receipted bay; exact retry
recovers it without another c80; a changed native authorization artifact is
refused by the route's re-derived/write-once boundary; changed proposal bytes
fail the reviewed hash; and the c10/c12/c80 rows retain their exact F/S/M/O/R/D
values. Passing evidence: `20261204T034119090780Z`.

The first two recorded attempts are preserved. Run
`20261204T033940612205Z` exposed that changing only the reviewer's label does
not invalidate the proposal hash inside the Join service; that scenario must
be rejected one layer earlier by the native route's re-derived `write_once`
authorization. Run `20261204T034010852922Z` then caught a stale expected-result
string in the harness after source-workspace mismatch was classified
separately. Neither failure indicates a MAKE runtime defect.

## Limits and next case

The test models exception cleanup and atomic-rename boundaries; it does not
fault-inject MAKE. An abrupt kill can leave an unexposed `.join-*` temporary
directory because Python `finally` cleanup is not guaranteed after SIGKILL;
stale-temp discovery/cleanup policy is not specified in this source review.
The next useful case is to keep the c80 receipt as optional review evidence
and compare it with MAKE's direct S1 plan path. If a Genero Pack requires
stage-before-promotion, that is an explicit stricter contract; it must not be
inferred from current `store promote` inputs. Keep c72/c3 post-commit reporting
distinct from the c80 staging receipt.
