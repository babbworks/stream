# The minimum Publish receipt contract — P1

Draft, proposed for owner review. Not adopted; not a Pack rule yet. It
implements the owner-confirmed P1 composition — GRANT c12 (owner release) +
CAPTURE c64 (arrival) + `acknowledges` (the r3 evidence kind) — and answers
the question A-089 left open: "effect protocol needed". Source act: A-089,
Publish "send or deploy to a destination and record a delivery receipt"
(destination owner; identity request id, effect receipt; status proposed;
"no contract yet"). The imported Publish contract builds unpublished drafts
and does not send, deploy or supply editorial approval — P1 is a future
composition, not current Publish behaviour.

The record test is `experiments/assemble-map/traces/publish_receipt_test.py`
(output `publish-receipt-001/`): Part A checks the adapter guards and the
receipt binding as a domain harness; Part B runs the contract's record form
through the r3 reader from Stream main (`0a26d6c`). No delivery effect was
performed; no live Publish service was invoked.

## 1. What counts as delivery (the observable effect)

Delivery is the destination holding a verifiable copy of the released
artifact revision. All three conditions are required:

- (a) The artifact bytes are present at the destination, under the
  destination owner's control.
- (b) The destination verifies the received bytes hash to the artifact hash
  named in the release grant.
- (c) The destination records the arrival (CAPTURE c64) in the log.

A failed (b) is not a delivery and not an arrival: the adapter records a
refusal with evidence (the mismatch is named), not a c64. A copy is not a
conserved quantity — no `to` is used; the log records the arrival, never the
sending. "Sent" is not a Stream fact; "arrived and verified" is. This is the
same rule as the D1 dispatch test (a tampered envelope is rejected on
arrival, not captured), applied to a Publish artifact instead of a frozen
Dispatch.

## 2. Receipt fields

The receipt IS the acknowledgement entry. Its fields:

| Field | Meaning | Where it lives |
|---|---|---|
| `request_id` | The Publish request that authorized this delivery; must equal the grant's request id | Domain record evidence; bound to the log by the receipt (below) |
| `artifact_hash` | sha256 of the exact artifact revision released; must equal the grant's artifact hash | Domain record evidence |
| `destination` | The named destination; must equal the grant's destination | Domain record evidence; also the arrival's `o` |
| `receipt_id` | The receipt's own identity (`receipt:<site>-<n>`) | The ack entry's subject (`s`) |
| `outcome` | `delivered` (all guards passed and the arrival is recorded) or `refused` with a reason (a guard failed; no arrival recorded) | The ack entry's `outcome` body key (a valid r3 body key) |
| `source` | The releaser named in the grant (who sent it) | Domain record evidence; also the arrival's `src` |
| `arrival_pos` | The position of the c64 arrival entry the ack cites | The ack's `acknowledges` link; the receipt's time reference in log terms (the log's time comes from anchors, and the ack's position after the arrival orders it) |

The binding: release, arrival and acknowledgement share artifact hash,
destination and request id; the acknowledgement points to the exact arrival
record (its position). This is the Pack draft's required binding
(`notes/pack-rules-001.md`, C-P1), now stated as the contract.

Two encoding facts, both load-bearing:

- `request_id` and `artifact_hash` are NOT log-entry body keys. r3's body
  keys are a fixed set (`rec`, `for`, `s`, `o`, `k`, `m`, `src`, `cites`,
  `ev`, `valid`, `uses`, `adjust`, `reason`, `outcome`, `model`, `horizon`,
  `batch`, `retire`, `genesis`); an unknown key is refused 101. The hash and
  the request id therefore live in the domain record, and the Pack/adapter
  check binds them to the log positions. The hash does not go in `m`
  either — the ack is c10 (sign class) and `m` is a quantity slot, the same
  category error as the c12 hash-in-`m` attempt refused 710.
- The release grant's scope (artifact hash, destination, request id) is
  carried in the grant's evidence/identity representation and checked by the
  adapter. The grant's validity window and use count ARE log-level: `valid`
  and `uses` are valid r3 body keys, so an expired or spent grant is a
  reader-visible fact. Two r3 facts shape the grant's log form (verified in
  the record test): the grant as a log entry is c12 with s=destination,
  o=destination boundary, k=[64] — the artifact is NOT the grant's object,
  because naming it in the grant would make the owner its first-namer and
  flip the arrival's O bit (c64 → c72); and a validity window is only
  checkable once the log has time — without a time anchor the windowed
  grant is dead from birth (d-020) and the arrival is refused 705, so the
  accepted path anchors the log first. The hash representation question
  itself is the same open decision as Q2/J1's — where a content hash lives
  if not in `m` — and this contract does not settle it; it only states that
  the scope must be checkable by the adapter.

## 3. Adapter guards (before c64 is recorded)

The Publish adapter — running at the destination, before any arrival is
recorded — must verify all of:

- **G1 Source authenticity.** The artifact came from the releaser named in
  the grant. The arrival's `src` must be the grant's releaser; an unknown
  or different source is refused.
- **G2 Artifact hash.** The received bytes hash to the grant's artifact
  hash.
- **G3 Release grant.** A live c12 grant from the owner exists, scoped to
  this artifact revision + destination + request id, held by the releaser,
  and not expired or revoked. A revoked grant (`live` false) and an expired
  grant (`valid.until` passed) both fail.
- **G4 Destination correctness.** The destination named in the grant is
  this destination. The adapter runs at the destination; the arrival's `o`
  must be the destination's own boundary.
- **G5 Request id.** The arrival's request id matches the grant's.

On any failure: no c64 is recorded. A refusal with evidence is recorded
naming the failed guard. The failure is a record, not a silence.

## 4. The c10 carrier and the acknowledgement party

- **c10 carrier: ADOPTED as the Pack form (proposed — owner adoption
  required).** It is the only carrier tested against r3 (accepted; a
  duplicate refused 611). c10 is ATTEST, relation `is` — the destination
  attests to the arrival, which is exactly what an acknowledgement is. No
  other carrier has been proposed. The evidence kind `acknowledges` itself
  has no coordinate; c10 is the carrier entry's coordinate, not the kind's
  coordinate.
- **Acknowledgement party: TIGHTENED to the destination owner (proposed —
  owner adoption required).** The acknowledgement party is the destination
  owner, and only the destination owner. r3's contract is loose: the cited
  entry's actor, or any holder of a grant over its s or o, qualifies as a
  party. The Pack rule is stricter: an ack whose `rec` is not the
  destination owner is not a valid receipt, even if r3 accepts it. Only the
  destination can attest to what the destination received, and A-089 names
  the destination owner as the authority. This is the d-021 tightening the
  gaps note already flagged as an implementation detail
  (`notes/gaps-001.md`, Gap 6).

## 5. What r3 checks vs what the adapter checks

**r3 checks:** the c64 arrival is a well-formed CAPTURE; the ack entry cites
a live entry via `acknowledges`; the acknowledger is a party to the cited
entry (its actor, or a holder of any grant over its s or o); a second
acknowledgement of the same entry is refused 611; the acknowledgement posts
nothing.

**r3 does NOT check:** source authenticity, artifact hash, release-grant
existence or scope, destination correctness, request-id binding, or that
the acknowledger is the destination owner.

**The adapter checks (before c64):** G1–G5.

**The Pack rule checks (after r3 acceptance, before the ack counts as a
receipt):** the ack's party is the destination owner; the ack's fields
(artifact hash, request id, receipt id, destination) match the arrival and
the grant; the ack cites the exact arrival position; the ack is the first
acknowledgement of that arrival.

Plainly: **r3 acceptance of a c64 + c10(`acknowledges`) pair proves only
that the log holds a well-formed arrival and a non-duplicate acknowledgement
by a party to the arrival. It does not prove a delivery happened, a release
was granted, the bytes are correct, or the destination is the right one. A
delivery is proved by the adapter's pre-arrival guards plus the receipt's
field binding. Any restatement that upgrades reader acceptance into delivery
proof is wrong.**

## 6. Correction to the C-P1 draft's arrival form

The draft (`notes/pack-rules-001.md`, C-P1; `publish-delivery-001`) has the
arrival cite its release grant with `records`. That form is refused by r3
with 610 — the same polarity class as D1's: `records` requires the cited
entry to be world (F=1) and the current entry to be frame (F=0), but the
grant is c12 (frame) and the arrival is c64 (world). The arrival therefore
does NOT cite the grant in the log; the grant is checked by the adapter
before recording, and the log carries the grant as its own c12 entry. The
record test asserts this directly (Part B: an arrival with `records`
citing the grant is refused 610). The draft's required binding is
unaffected — it is the adapter/Pack check, not a log link. The old
`publish-delivery-001` record form carries the same defect; it is left as
it is (a record of the draft form), and this contract supersedes it as the
statement of the arrival form.

## 7. Relations to the other gaps

- **D1:** the same arrival rule (verify, then capture; a failed hash is a
  refusal, not an arrival), and the same `records` polarity limit. D1's
  owner decision (keep c64 + `records` as the record form, note the reader
  gap) does not settle P1, because P1's arrival never needed a `records`
  link — the grant check is the adapter's, not the log's.
- **X1:** a lost acknowledgement is reconciled against the retained
  receipt — the ack entry is the durable record a retry reconciles
  against. A-089's catalogue note "Replay must not resend" is the rule:
  a retry of a delivered request returns the existing receipt; it does
  not re-deliver.
- **Q2/J1:** the hash representation question is shared. Until it is
  decided, the artifact hash and the request id live in the domain record
  and are bound to the log by position, not carried in the log entry.

## 8. What remains open for the owner

1. Adopt the c10 carrier as the Pack form? (Proposed: yes.)
2. Adopt the destination-owner party tightening? (Proposed: yes.)
3. The hash representation question (shared with Q2/J1): where a content
   hash lives if not in `m`.
4. Whether a refused delivery (guard failure) is recorded as a refusal
   entry in the log, and in what form. This contract requires a refusal
   with evidence to be recorded; the entry form is not specified here.
5. Whether the receipt should also carry a time anchor, or rely on the
   arrival position as its log-time reference. (Proposed: the arrival
   position; no separate anchor.)
6. A-089's status: this contract answers "effect protocol needed". A-089
   itself remains proposed until the owner adopts the contract.

## Sources

- Gap composition and r3 addendum: `notes/gaps-001.md`, Gap 6 and the P1
  reader-boundary addendum.
- Draft Pack rule: `notes/pack-rules-001.md`, C-P1.
- Review boundaries: `notes/pack-rules-review-001.md`, P1 section.
- Enforcement comparison: `notes/contract-enforcement-001.md`.
- Prior probes: `experiments/assemble-map/traces/publish-delivery-001/`
  (record form, no reader run) and
  `experiments/assemble-map/traces/r3-publish-ack-001/` (evidence run
  `20261202T174840742290Z`; reader r3 from Stream main `0a26d6c`).
- Reader: r3, Stream main `0a26d6c25a8579cb57e16969f0564df8c49bc1f6` — 27 of
  27 conformance vectors, 46 unit tests. All r3 and domain tests cited
  here used synthetic records; no live Publish service was invoked and no
  delivery effect occurred.
