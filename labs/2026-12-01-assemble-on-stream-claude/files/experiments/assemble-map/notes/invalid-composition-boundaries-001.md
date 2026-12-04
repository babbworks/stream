# Invalid-composition boundaries from the current Genero corpus

## Purpose

The typed workflow signatures make candidate chains inspectable. This note
collects the already-tested mutations that show where a bad composition is
refused, where the generic Reader accepts a structurally valid but semantically
wrong chain, and where the service contract must decide. It is a test plan for
the next focused cases, not a claim that every guard is implemented.

Each coordinate below retains its full F/S/M/O/R/D meaning. A mutation that
changes one of those bits is a different record nature; no Pack rule may treat
the changed record as the original coordinate under a new label.

## Mutation register

| Mutation | Full coordinate consequence | Observed layer/result | Action for Genero |
| --- | --- | --- | --- |
| Replace possible c80 with factual c64 for an isolated proposal | c80 `world/sign/possible/self/in/into` → c64 `world/sign/fact/self/in/into`; only M changes | Reader accepts both, but c64 enters the `obs` membership projection while c80 remains pending and changes no membership (`20261204T061653521830Z`) | Require explicit intent before using a fact position; do not let stage serialization promote membership by aliasing c80 to c64. |
| Use c80 under a live c12 whose action/boundary/proposal do not match | c80 stays world/sign/possible/self/in/into; c12 is frame/sign/fact/other/may/into | Original combined mismatch was accepted in `r3-approval-stage-001`. The follow-up isolates action, proposal subject, and baseline-bearing target boundary: each c80 stays pending and is accepted. A c64 case with the same `[64,80]` authority changes only M and creates `obs` membership (`stage-operand-mutations-001`). MAKE's stage service independently rejects invalid native authorization/proposal cases, but it does not read Stream records (`make-join-stage-contract-001`). | Enforce action, proposal hash, baseline and boundary as one service guard. `under` alone proves only a live grant reference; a Genero adapter must bind this to MAKE's exact native authorization and receipt. |
| Carry `records` from c64 to the frozen Dispatch | c64 remains world/sign/fact/self/in/into; the D1 provenance kind has no coordinate | v0.1b Reader refuses with 610 because the link polarity is frame→world and R must match. `acknowledges` parses but means something else (`composition-enforcement-audit-001`) | Preserve D1's owner-confirmed form and the explicit Reader incompatibility; do not relabel evidence. |
| Let c10 review a mismatched hash while structurally continuing c2 | c10 is frame/sign/fact/other/is/into; c2 is frame/sign/fact/self/is/into | Reader accepts structural continuation even with a mismatched content hash; c10→c66 direct continuation fails 601 (`frame-world-records-link-001`) | Pack binds exact claim hash to the cited identity and content; link acceptance is not identity equality. |
| Use assignment c8 as if it were execution permission c12 | Both are frame/sign/fact/other/in-or-may/into; only R changes | c8 assignment alone fails the active execution gate; c12 must scope the exact Run/Dispatch/tool/machine/actor (`dispatch_authority_test.py`) | Keep assignment, permission, and actual provider invocation as distinct inputs/effects. |
| Reuse a leftover S1 grant for another Join after partial batch commit | c12 remains frame/sign/fact/other/may/into; operand plan and ordered Join set have changed | Generic Reader accepts B under a still-live use-count grant if Pack guard is bypassed. Guarded recovery revokes/reviews the remainder plan (`plan-bound-promotion-recovery-001`) | After partial effect, derive the remaining work from durable Store history and obtain fresh plan-bound review/authority. |
| Treat a captured return as proof of which process produced it | c64 is world/sign/fact/self/in/into; c98/c99 candidate invocation records are world/substance/fact/self/is/into and out-of | MAKE byte validation can pass without joining the child-process activity into the Digest (`run-digest-attribution-001`) | Keep receipt integrity and process attribution separate; a future composition needs source/process identity and recorder-failure policy. |

## Enforcement split

- **Stream Reader:** coordinate/header derivation; accepted or refused record
  shape; link polarity and relation constraints; grant liveness/ownership;
  membership projection (including fact versus possible).
- **Genero Pack:** exact hashes and identities across records; action and
  boundary matching; intended composition membership; no silent coordinate
  substitution; required evidence bundle.
- **Service/transaction protocol:** authenticated human/service principals;
  external effects; exact current Run and Dispatch; atomicity or partial-commit
  recovery; idempotency and provider receipt reconciliation.

This division is evidence-driven, not a universal rule that every check should
live in one layer. If a guard is required for security or consistency, the
active layer must be named and tested; an accepted Reader record alone is not
proof that an Assemble operation was valid.

## Next focused test

The c80 Reader harness now varies the action list, proposal subject, and
baseline-bearing target boundary one at a time, and includes a c64 M-only
contrast. A synthetic disposable test also exercised MAKE's stage validator;
it verifies exact native authorization and artifact lineage but does not read
Stream. Next, prototype the missing Pack/adapter bridge and test its mutations
before the service call. Keep Reader projection separate from service
acceptance.
