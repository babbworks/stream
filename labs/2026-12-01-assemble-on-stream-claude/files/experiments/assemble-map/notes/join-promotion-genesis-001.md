# S1 promotion through a synthetic Genesis log

## Result

The v0.1b reference Reader accepted a complete synthetic log containing
Genesis, recorder grants, a Join-authored proposal record, the Store promotion
grant, the Store membership report, and withdrawal of the prior Store
standing. The accepted effect positions were exactly:

| Position | Header nature | Fixture role |
|---|---|---|
| c12 | frame · sign · fact · other · may · into | scoped Store promotion authority |
| c72 | world · sign · fact · other · in · into | Store reports Join entering production |
| c3 | frame · sign · fact · self · is · out of | Store withdraws its prior standing |

The complete recorded rows also include c12 grants for log writing and
recording for the reviewer, Join service, and Store service. `rec` is the
Genero adapter on reviewed/Store rows; `for` carries the accountable actor.
Genesis makes the reviewer a root. The reviewer authorizes the adapter to
record for itself; Store separately authorizes the adapter to record for
Store. The Join service has its own log-record grant and writes the Join
proposal record, so that record is owned by Join when Store later reports it.

This directly checks the six-bit invariant: each line's header coordinate is
derived from its encoded nature. c72 requires `src` because F=world, and its
O=other bit follows from the Join record being owned by Join while Store acts.
c3 cites the earlier c2 standing record and withdraws that register value.
Phase remains separate from the six nature bits.

## What the earlier refusals taught

The first fixture let Store create the Join record as it reported membership.
The Reader correctly derived O=self, so the claimed c72 O=other header was
invalid; the later authority refusal was also correct because the required
position was then c64, not c72. The corrected fixture has Join author the
record first. The intermediate failures are retained in the lab evidence
(`20261204T043718703351Z`, `20261204T043905355653Z`,
`20261204T043931512918Z`, `20261204T043950800692Z`,
`20261204T044035057752Z`, `20261204T044105493871Z`, and
`20261204T044127208345Z`); the corrected full-log pass is
`20261204T044341862810Z`.

## Limits and next work

This is a synthetic reference-reader acceptance test. It does not run MAKE's
Store, Join, reviewer-enrollment mechanism, or Genero adapter. It does not
bind the reviewed plan hash to c12: the candidate c12 carries native roles
`s/o/k`, while exact plan identity must be supplied by a Pack/service guard or
a separate identity-bearing plan record. No c80 stage receipt is required by
the current MAKE promotion path. The explicit `under` evidence link was not
needed for the accepted S1 membership; authority came from the live matching
c12 grant.

Next, test the plan identity object/Pack guard against a changed proposal,
baseline, and Join order, then connect this accepted S1 slice to the existing
Digest→Join composition and its partial-commit/recovery cases. Keep the 128
position nature checks exact. Reader and View product architecture remains
deferred.
