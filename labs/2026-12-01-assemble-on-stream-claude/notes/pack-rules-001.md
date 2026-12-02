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
  content hash. The grant names the permitted action and validity.
- **Guard:** a grant for revision R does not authorize R+1. Rejection records
  the claim outcome and creates no selection grant.
- **Still needed:** define reviewer eligibility and the root/granter boundary
  in Assemble's own roles and permissions.

## C-B1 — bind Preparation Bundle members

- **Sequence:** CREATE c2 registers the bundle identity and composition hash;
  ADMIT c8 records each selected member and its snapshot hash; SUPERSEDE c3
  records replacement when membership changes.
- **Required binding:** the composition hash must be reproducible from the
  exact member snapshot hashes and ordering rules. Each member entry cites its
  bundle and immutable snapshot.
- **Guard:** any change to membership, ordering, or member revision changes the
  composition hash and requires a new bundle review. Do not use ACCEPT c6 for
  hash binding; it is quantity-specific.
- **Still needed:** settle canonical ordering, duplicate-member handling and
  the hash algorithm in the Pack.

## C-D1 — receive a frozen Dispatch artifact

- **Sequence:** CAPTURE c64 (world/sign/fact/self/in/into) records arrival at
  the worker boundary; `records` cites the frozen Dispatch entry.
- **Required binding:** the received artifact hash equals the frozen Dispatch
  composition hash; record source and arrival time.
- **Guard:** capture only after equality. A mismatch is a refusal with evidence,
  not an arrival record. The physical copy is outside the log; do not represent
  it as a conserved `to` quantity.
- **Still needed:** specify the mismatch record and how a worker obtains the
  trusted expected hash.

## C-J1 — approve an exact Join proposal against a baseline

- **Sequence:** ATTEST c10 records the reviewer claim; GRANT c12 grants
  permission to stage the exact proposal. Staging remains a separate STAGE c80
  event (world/sign/possible/self/in/into).
- **Required binding:** the claim cites the proposal hash. The grant scope cites
  both proposal hash and baseline hash, plus the permitted staging action.
- **Guard:** Join compares the current baseline at commit and refuses if it no
  longer matches the grant. This is a Join-service guard, not a coordinate or
  kernel guarantee.
- **Still needed:** define reviewer authority and the atomic boundary of the
  baseline check plus stage write.

## C-S1 — promote a staged change into production

- **Sequence:** GRANT c12 authorizes promotion; JOIN c72
  (world/sign/fact/other/in/into) records the production membership effect;
  SUPERSEDE c3 retains the prior production standing for recovery.
- **Required binding:** promotion grant and result cite the stage receipt,
  distinct promotion id, target store set and exact accepted changes.
- **Guard:** stage receipt id and promotion id are distinct. All named stores
  apply the promotion atomically or leave the prior standing in place. Preserve
  the draft-id to production-id mapping as evidence.
- **Still needed:** cross-store atomicity and rollback are domain protocol; the
  kernel's single-log batch does not establish them.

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
- **Still needed:** A-089 must define the externally observable delivery effect
  and receipt fields. The harness has not run the r3 reader; its c10
  acknowledgement carrier is a probe, not a confirmed coordinate.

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
guards are drafts derived from them. Review the required evidence, authority,
rejection records and transition boundaries before implementing a Pack. The
next concrete tests are a C-B1 member-order/hash case, a C-S1 multi-store
failure/recovery case, and r3 reader acceptance for the C-P1 acknowledgement.
