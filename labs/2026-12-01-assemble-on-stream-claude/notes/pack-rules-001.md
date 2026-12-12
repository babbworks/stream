# Assemble Pack rule drafts — 001

Status: working drafts from the owner-confirmed coordinate compositions. These
are not a selected or executable Pack, and they do not change the Stream
standard. Each rule treats a coordinate as the six-part combination
`F·S·M·O·R·D`; phase stays separate. Operands and evidence give the domain
meaning. A coordinate alone does not authorize or validate an Assemble act.

## C-Q2 — approve an exact question revision

- **Sequence:** ATTEST c10 (frame/sign/fact/other/is/into) records the reviewer
  claim; GRANT c12 (frame/sign/fact/other/may/into) records permission to
  select the revision.
- **Required binding:** both entries cite the question revision and its
  content hash. The grant names the permitted action and validity. A candidate
  encoding is for c10 to name the immutable revision identity and c12 to name
  a revision-scoped selection boundary; the Pack/service must prove those
  identities commit to the same content hash.
- **Guard:** a grant for revision R does not authorize R+1. Rejection records
  the claim outcome and creates no selection grant.
- **Source status:** Preparation records accept/rework/reject with the exact
  question content hash on the authoritative question record; bundle readiness
  also requires a separate review of the exact composition. ATTEST + GRANT is
  the confirmed Stream mapping, not two existing Assemble records. Keep
  reviewer eligibility and who may grant selection explicit in the Pack.
- **r3 compatibility:** the Reader accepts the c10+c12 coordinates but also
  accepts deliberately mismatched claim and grant-boundary labels. It does not
  validate the identity-to-hash relationship. A hash cannot be put in c12 `m`
  (r3 refuses it with 710 because this is a sign-class quantity slot).

## C-B1 — bind Preparation Bundle members

- **Sequence:** CREATE c2 registers the bundle identity and composition hash;
  ADMIT c8 records each selected member and its snapshot hash; SUPERSEDE c3
  records replacement when membership changes.
- **Required binding:** hash the complete canonical bundle document, including
  request, title/framing/outcomes, ordered members and snapshot hashes,
  references and comments. The current serializer sorts object keys but keeps
  list order; the composition hash is not merely a hash of member hashes.
- **Guard:** any change to membership, ordering, or member revision changes the
  composition hash and requires a new bundle review. Duplicate question IDs
  are refused. The suggestion planner sorts its proposed list by ID, while a
  composed document preserves its submitted order. Do not use ACCEPT c6 for
  hash binding; it is quantity-specific.
- **Source status:** these rules match the imported Preparation Bundle contract
  and the checked `preparation.py` snapshot. The record harness tests full
  document hashing, order sensitivity, member mutation and duplicate refusal.

## C-D1 — receive a frozen Dispatch artifact

- **Sequence:** CAPTURE c64 (world/sign/fact/self/in/into) records arrival at
  the worker boundary; `records` cites the frozen Dispatch entry.
- **Required binding:** the received artifact hash equals the frozen Dispatch
  composition hash; record source and arrival time.
- **Guard:** capture only after equality. A mismatch is a refusal with evidence,
  not an arrival record. The physical copy is outside the log; do not represent
  it as a conserved `to` quantity.
- **Source status:** regional-routing says the receive command checks native
  Dispatch identity, input hashes and typed sealed-return validation before
  copying bytes. The Pack mapping must cite that verified source Dispatch and
  retain mismatch handling; it does not imply that Stream performed the copy.
- **r3 compatibility:** the exact owner-confirmed c64 + `records(Dispatch)`
  form was refused with 610 by the archived r3 reader because `records` requires
  reported→enacted polarity with matching relation/class, while c64 is F=world.
  A reader-accepted c64 + `acknowledges(Dispatch)` probe is semantically
  different and does not establish provenance. Keep the confirmed mapping
  unchanged; do not present this draft as r3-compatible until the owner reviews
  the conflict and the required relationship is tested.

## C-J1 — approve an exact Join proposal against a baseline

- **Sequence:** ATTEST c10 records the reviewer claim; GRANT c12 grants
  permission to stage the exact proposal. Staging remains a separate STAGE c80
  event (world/sign/possible/self/in/into).
- **Required binding:** the claim cites the proposal hash. The grant scope cites
  both proposal hash and baseline hash, plus the permitted staging action.
- **r3 compatibility:** c10+c12 record forms are accepted even when the
  candidate proposal and stage-boundary labels disagree. The Reader does not
  enforce proposal/baseline binding. c12 `m` is not a hash slot; use an
  explicit identity/evidence representation and require Join to validate it.
  A c10/c12/c80 sequence citing `under` was accepted even with a live grant for
  another boundary and action 10 rather than 80; c80 remained pending and did
  not change membership. `under` alone does not enforce the proposal, baseline,
  action or boundary relationship. Join must validate those before treating
  the possible entry as an accepted stage.
- **Guard:** Join compares the current baseline at commit and refuses if it no
  longer matches the grant. The reviewer cannot approve their own proposal.
  This is a Join-service guard, not a coordinate or kernel guarantee.
- **Source status:** regional-routing describes the commit-time comparison and
  separate isolated stage. Pack rules must preserve human record review and
  must not turn proposal acceptance into production authority.

## C-S1 — promote an accepted Join into production (staging optional)

- **Sequence:** GRANT c12 authorizes promotion; JOIN c72
  (world/sign/fact/other/in/into) maps to the production membership effect;
  SUPERSEDE c3 retains the prior production standing for recovery.
- **Required binding:** promotion grant and result cite the accepted Join,
  exact proposal and plan hash, distinct promotion id, optional stage receipt,
  and named store state. The design takes the accepted Join as input; a staged
  Bay is an optional cross-check, not the promotion's authority. Approval
  remains separate from digest/Join acceptance and staging. The source plan
  records reviewer names as unverified until reviewer authentication exists.
- **Guard:** use the documented Store Promote protocol: exclusive lock and
  database transaction; verify base and proposal; record the promotion with
  exports pending; commit the database; then write CSV exports and Git. A crash
  after database commit leaves visible pending state that `store sync`
  completes idempotently. Rollback is latest-promotion-only and records
  history. Preserve draft-id to production-id mapping and origin lineage.
- **Source status:** Plan 29 says this was built and rehearsed on a clone, not
  run on the live store; its AT8 pending-export recovery and AT9 rollback are
  recorded as passing. This is recoverable multi-store publication, not
  simultaneous atomic visibility across database, CSV and Git. Owner cutover
  remains a separate authority decision.

## C-P1 — release and acknowledge delivery

- **Sequence:** GRANT c12 authorizes release of the exact artifact revision to
  a named destination; CAPTURE c64 records the destination arrival. The
  `acknowledges` evidence kind points to the arrival entry and carries request
  and receipt identifiers. The evidence kind has no coordinate in this
  composition.
- **Required binding:** release, arrival and acknowledgement share the artifact
  hash, destination and request id; the acknowledgement points to the exact
  arrival record.
- **Guard:** the P1 harness in `traces/publish-delivery-001/` refuses a wrong
  destination, changed hash, changed request id and wrong acknowledgement
  target.
- **Source status:** this is a future composition, not current Publish behavior.
  The imported Publish contract says the product builds unpublished drafts and
  does not send, deploy or supply editorial approval; A-089 is proposed with
  no delivery contract. A-089 must define the observable effect and receipt
  fields. Stream main includes r3 (`acknowledges`, Round 14; commit
  `0a26d6c`). `r3_publish_ack_test.py` accepts the synthetic c64 arrival and
  c10 carrier, and refuses a duplicate with 611; this confirms reader behavior
  for that form. The c10 carrier is still a probe, not an owner-confirmed
  coordinate, and no delivery effect occurred.

## X1 — retry and reconcile an uncertain external effect

No coordinate composition was confirmed for X1. Keep it as a separate domain
contract rather than assigning a position by verb-name resemblance.

- A stable request key binds the destination and canonical payload hash.
- A retry with the same key and same hash returns the original outcome without
  applying the effect again.
- A retry with the same key and changed hash is refused and recorded as a
  conflict.
- After a lost acknowledgement, reconcile against the provider's durable
  receipt or lookup API before retrying the external effect.
- Persist the key, payload hash, provider reference and final outcome across
  restarts; define what happens when the provider offers no idempotency or
  reconciliation support.

The prior gateway sketch is single-writer and local. It does not establish
atomic check-and-append under concurrent requests or prove an external effect
was applied once. Those remain contract and implementation tests.

## Review boundary

The six compositions were owner-confirmed; these Pack interpretations and
guards are drafts derived from them. Review required evidence, authority,
rejection records and transition boundaries against current Assemble service
contracts before implementing a Pack. The B1 order/hash test matches the
source's full-document fingerprint and ordered member list. The S1 in-memory
model is only an illustration; Plan 29 already records pending-export recovery
and latest-only rollback on a rehearsal clone. P1 remains unimplemented; a
direct r3 run of the other selected coordinates and a defined effect/receipt
protocol are still needed before claiming it executes.

## Source basis

- MAKE Preparation Bundle contract: imported `reference/make/docs/preparation-bundles.md`.
- Read-only code check of `make/assembly/preparation.py` at MAKE commit `f670eb4`.
- Regional route and Join boundaries: imported `reference/make/docs/regional-routing.md`.
- Store Promote v1 design and rehearsal record: imported
  `reference/machine-plans/plans/29-store-promote-design.md`.
- Publish's current draft-only boundary: imported
  `reference/publish/README.md` and `reference/publish/docs/desk-edition-v1.md`.
- Imported Assemble documentation snapshot is Stream commit `0de5399`.
