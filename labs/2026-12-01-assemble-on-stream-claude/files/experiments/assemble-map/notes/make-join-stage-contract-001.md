# MAKE Join stage as a Genero service-effect boundary

## Scope

This probe invokes MAKE's real `services.join.integration.stage` function at
source commit `f670eb493f848a8aa4b121b7f294b97a4cc2cc9c`. The available local
`main` matched `origin/main` at that revision; its only uncommitted changes
were documentation files, not service code. All test actors, records, IDs,
hashes, packet bytes, CSV rows, and directories were invented in temporary
storage. No real research, Store, reviewer session, publication, or user
configuration was read or changed.

The test deliberately stops at `stage`, the MAKE service boundary most
closely related to J1's possible c80 placement. It does not run the entire
research pipeline or any real Join command.

## What the service actually checks

The code in `services/join/integration.py::stage` requires:

- a native authorization naming `staged-bay-only`;
- an accepted review with a reviewer identity and
  `reviewed_sha256 == proposal_sha256`;
- proposal bytes matching that exact hash;
- request/digest/Dispatch lineage matching across the authorization and
  proposal, plus the request's own accepted digest review and result hashes;
- the current source workspace matching the proposal's recorded source hashes;
- every proposed output CSV matching its declared output hash.

On success it builds a separate bay, writes a `join-receipt.json` with output
hashes, and explicitly records that owner merge/publication is still required.
Repeated staging with the same authorization verifies and returns the same
bay as a replay. Five synthetic mutations were refused before a visible bay
was created: wrong destination, wrong review hash, tampered proposal bytes,
wrong Dispatch lineage, and wrong proposed-output hash. Passing evidence is
`traces/make-join-stage-contract-001.json`, run
`20261204T063209305633Z`.

## Consequence for the Genero / Stream composition

The current Reader probe accepts c80 despite a c12 whose action, subject, or
target boundary does not match. MAKE's stage service separately enforces its
native exact-proposal authorization and artifact lineage. These are two real
contracts with no implemented bridge in the source inspected here:

1. **Stream Reader** checks c12/c80 record structure and derives c80's pending
   projection; it does not compare all grant payload operands to the c80
   record.
2. **MAKE Join stage** checks its native authorization, exact proposal and
   output artifacts; it does not read or verify a Stream c12/c80 pair.
3. **A Genero Pack/adapter would need to bridge them.** It must bind the
   Stream c10/c12 review and stage grant to MAKE's exact proposal hash,
   reviewer, destination, boundary, and the resulting stage receipt, while
   preserving c80 as `world/sign/possible/self/in/into` and c12 as
   `frame/sign/fact/other/may/into`.

The service test proves the existing MAKE checks, not that a proposed adapter
is implemented. A successful stage side effect and a pending c80 Reader item
can coexist: the possible record does not create actual Stream membership,
while the filesystem bay is a real isolated artifact. The exact event ordering
and whether c80 records an intended stage or a verified isolated placement
remain an explicit composition question. Do not reinterpret c80 as c64 to
make the physical effect appear in an authoritative membership projection;
that changes only M and the Reader probe shows a different state consequence.

## Next test

Prototype a Genero boundary validator with synthetic operands that consumes
the Stream review/grant record identities and MAKE's authorization/proposal
hashes. It should refuse a wrong action, proposal, baseline/boundary, reviewer,
or destination before calling `integration.stage`, then accept a matching
contract and bind the resulting receipt hash. Keep the prototype in the lab;
it is not a production Pack or a change to MAKE/Stream.
