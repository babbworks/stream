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

## Lab-only Stream-to-MAKE bridge prototype

The follow-up extends the same disposable test with a candidate Pack guard. It
builds an actual v0.1b Reader log containing a J1 proposal fact and baseline
fact, two c10 claims, a c12 stage grant, and a c80 possible-stage entry. It
checks their accepted Reader coordinates and bit-derived natures against
`positions-128.csv`:

- c2 facts: `frame/sign/fact/self/is/into`;
- c10 claims: `frame/sign/fact/other/is/into`;
- c12 stage grant: `frame/sign/fact/other/may/into`;
- c80 stage entry: `world/sign/possible/self/in/into`.

The candidate Pack guard then binds the two c10 hashes to the exact MAKE
proposal and baseline, the c10 reviewer to MAKE's native reviewer, c12 action
80 to Join and the exact staging boundary, and c80's subject, target and
`under` reference to that grant. It also checks that the Reader derives the
c80 subject owner as the actor, so the `self` bit is earned. Only the matching
case reaches the real MAKE `integration.stage` function.

The valid synthetic composition stages an isolated bay and returns a hashed
receipt while c80 is pending. It retries the same native stage authorization
and verifies that MAKE returns the same bay and receipt bytes. After that
confirmed effect, a separate action-64 c12 grant supports a c64 world fact
that carries the exact SHA-256 of `join-receipt.json`, cites the earlier c80,
and uses `ev.realises` to settle it. The Reader changes c80's state from
`pending` to `settled`; c64 enters the observed `obs` membership, while `auth`
remains empty. The c80/c64 XOR is 16: only the M bit changes, from possible to
fact. Their natures remain respectively `world/sign/possible/self/in/into`
and `world/sign/fact/self/in/into`.

The receipt hash is an ordinary payload value in this candidate record. The
Pack guard, not generic Reader semantics, compares it to the actual MAKE
receipt bytes. This sequencing and mapping are a testable Genero composition
hypothesis, not a production adapter or a claim that c64 universally means
"service receipt." Six mutations—wrong action, grant
boundary, Join subject, reviewer, proposal hash, and baseline hash—are all
accepted by the generic Reader but refused by the candidate Pack before the
service call; no bay is created for those cases. Final integrated run:
`20261204T065542018876Z`; its predecessor
`20261204T064620647040Z` covered the bridge before receipt settlement. The first bridge run
(`20261204T064350747060Z`) exposed two fixture-reporting issues: all mutation
cases shared the already-created valid bay path, and the wrong-reviewer case
lacked the matching 706 record-for setup grant, so its result was misleadingly
classified as a Reader refusal. The corrected run isolates each service
fixture and gives each reviewer the necessary record-for grant; it confirms
Reader acceptance followed by candidate Pack refusal.

This is an executable contract sketch inside a lab test, not a production
Genero Pack, deployed adapter, or change to Stream/MAKE. It shows a concrete
way to preserve the positions' bit natures while relating Stream review and
authority to MAKE's existing exact authorization and effect receipt.

## Consequence for the Genero / Stream composition

The current Reader probe accepts c80 despite a c12 whose action, subject, or
target boundary does not match. MAKE's stage service separately enforces its
native exact-proposal authorization and artifact lineage. The lab-only guard
bridges these checks in a prototype, but the source has no deployed bridge:

1. **Stream Reader** checks c12/c80 record structure and derives c80's pending
   projection; it does not compare all grant payload operands to the c80
   record.
2. **MAKE Join stage** checks its native authorization, exact proposal and
   output artifacts; it does not read or verify a Stream c12/c80 pair.
3. **A Genero Pack/adapter must bridge them.** The tested candidate binds the
   Stream c10/c12 review and stage grant to MAKE's exact proposal hash,
   reviewer, destination, boundary, and the resulting stage receipt, while
   preserving c80 as `world/sign/possible/self/in/into` and c12 as
   `frame/sign/fact/other/may/into`.

The service test proves the existing MAKE checks, while the candidate Pack
guard is only a lab prototype. A successful stage effect precedes settlement
of c80: before c64 is appended, the possible record creates no Stream
membership while the filesystem bay is already a real isolated artifact. The
tested c64 records a post-effect observation and settles c80 into observed
membership; it does not create authoritative membership. A production Pack
must define whether this is the intended lifecycle, verify receipt identity
and replay, and determine what additional record or authorization owner merge
or publication requires. Do not infer promotion from c64 alone.

## Next composition question

Trace the downstream owner merge/promotion step and determine whether it has a
native exact authorization and receipt comparable to `stage`. Model it as a
separate effect with its own permission and record lifecycle; staging c64 must
not imply merge or publication. Then compare the candidate Pack guard with
other tested workflow compositions and identify which identity, review,
grant, effect, and receipt checks belong in reusable Pack contracts versus
service-specific adapters.
