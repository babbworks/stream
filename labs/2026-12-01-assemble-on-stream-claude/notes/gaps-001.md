# Working through the seven gaps

2026-12-02, by muse, at the owner's request. The seven gaps are the
crosswalk rows with no selected position
(`experiments/assemble-map/traces/assemble-128-crosswalk.csv`).

Method: for each gap, the source act (catalogue row), the constraint that
made it a gap, the positions and compositions considered, and a verdict.
**Composition** means a typed composition of existing positions plus a
domain rule (a Pack rule, not a kernel change). **Confirmed gap** means
no position or composition fits and the resolution is a domain contract,
not a Stream position. Nothing here is a selection: every candidate names
its coordinates and what must be demonstrated, and the compositions need
the owner's confirmation that the reading matches the Assemble act. The
reader in force is r3 (round 14: anchors-only clock, the `acknowledges`
evidence kind) — gap 6's answer depends on it.

## Gap 1 — Q2: approve exact question revision

Source act: A-065, MAKE "review a question revision (accept, reject,
supersede)". Actor owner or reviewer. Identity: Q id, revision,
reviewed-content hash. Authority: H008, owner controls wording;
rejection is revision-scoped. Implemented.

Why it was a gap: the preparation test already uses c10 ATTEST for
"accept-exact-question-revision", but ATTEST is a claim about a property,
not an approval. An approval needs three things: the exact revision
(content hash), the authority (owner controls wording), and the permitted
effect (what the approval authorizes).

Verdict: **composition** — ATTEST (c10) + GRANT (c12).

- ATTEST (c10, frame sign fact other is into): the reviewer asserts the
  property "revision R of question Q was reviewed and found acceptable",
  with the content hash in evidence. That is the claim.
- GRANT (c12, frame sign fact other may into): the owner grants a scoped
  permission — "revision R may be selected into a bundle" — with the
  grant's scope naming the exact revision hash and the permitted action.
  That is the approval's effect: it opens a permission interval for a
  named action on a named revision.

No single position carries both, because the claim (`is`) and the
permission (`may`) are different relations. Rejection is REJECT (c107)
for the property claim plus no grant; supersede is SUPERSEDE (c3) for
the revision's standing.

What it needs: a domain rule that the grant's scope names the revision
hash and the permitted action, and that a grant for revision R does not
authorize revision R+1. The kernel already enforces grants (uses,
validity, authority on the target); the revision binding is a domain
constraint on the grant's scope, not a kernel check. And the owner's
confirmation that "approval = claim + scoped grant" matches H008.

## Gap 2 — B1: bind exact inputs by content hash

Source act: A-067, MAKE "compose or revise a Preparation Bundle".
Identity: PB id, composition hash, snapshot hashes. Authority: "review
separate from Dispatch authorization". Implemented.

Why it was a gap: BIND at c6 is ACCEPT (frame sign fact self to into),
a quantity-taking reading. Using it for hash binding would silently
claim the bundle "takes" a quantity. Wrong.

Verdict: **composition** — CREATE (c2) + ADMIT (c8) per member +
SUPERSEDE (c3) on change.

- CREATE (c2, frame sign fact self is into): registers the bundle
  identity "with stated properties" — the composition hash is one of the
  stated properties, carried in evidence.
- ADMIT (c8, frame sign fact other in into): each selected member, with
  its snapshot hash in evidence — which the preparation test already
  does (member_hash, question_hash).
- SUPERSEDE (c3, frame sign fact self is out of): when the composition
  changes, the old composition stays, superseded, never erased.

The "bind" is not one act but the bundle's identity plus its members'
hashes. c6 is not used at all.

What it needs: a domain rule that the composition hash in evidence is
the hash of the full canonical bundle document — which includes the
member snapshot hashes and their order — not merely a hash of the member
hashes. (Correction 2026-12-02, from the Pack rules review: the
bundle-promotion harness hashes the complete canonical document and the
hash changes on member mutation or reorder.) The kernel cannot compute
it; the composer must, and a reader can verify it.

## Gap 3 — D1: transport Dispatch artifact

Source act: the frozen Dispatch must reach the worker. No catalogue row
names a "transport" act; the Dispatch is frozen (family 5) and the
worker executes under Mach's gate (dispatch test).

Why it was a gap: SEND (c79, world sign fact other to out of) is
quantity-specific, and a Dispatch artifact is a copy, not a conserved
quantity — moving it does not deplete the sender.

Verdict: **composition** — CAPTURE (c64) + `records` link to the
Dispatch.

- CAPTURE (c64, world sign fact self in into): the artifact is taken
  into the worker's record boundary, with source and time named. Stream
  records arrivals, not sendings; the movement itself happens outside
  the log.
- `ev records` citing the Dispatch entry: the artifact's provenance.
  The captured artifact's hash must equal the Dispatch's frozen
  composition hash (gap 2's binding) — the worker verifies the hash on
  arrival; the kernel cannot.

This also answers the crosswalk's warning: no `to` is used, so no copied
artifact is treated as a conserved quantity without a justified unit.

What it needs: a domain rule that the worker verifies the hash on
arrival and records the capture only on a match (a mismatch is a
rejection, not a capture).

### r3 compatibility addendum (2026-12-02)

The owner-confirmed c64 + `records` relationship has now been tested directly
against Stream main's archived r3 reader (`0a26d6c25a8579cb57e16969f0564df8c49bc1f6`)
using synthetic entries. The reader refused it with 610: `records` links a
reported entry to an enacted entry with the same relation and class; the
current c64 arrival is F=world, so it does not meet that polarity. A c64 with
`acknowledges` targeting the framed Dispatch was accepted under a party grant,
but this records acknowledgement rather than provenance and is not an
equivalent fix. This finding does not alter the owner-confirmed composition;
it flags a real reader-compatibility question for owner review before D1 can
be represented as an r3-compatible Pack rule. Evidence run:
`20261202T172003587125Z`; result file:
`experiments/assemble-map/traces/r3-publish-ack-001/results.json`.

Owner decision 2026-12-02: keep c64 + `records` as the record form and note the reader gap. D1 is not r3-compatible; the D1 Pack rule is written as a record-form rule, not a reader rule.

### Q2/J1 reader-scope addendum (2026-12-02)

Direct r3 probes accepted both Q2/J1 c10 claim + c12 grant pairs when the
candidate revision and grant-boundary labels aligned and when they deliberately
did not. The reader stores the positions but does not interpret or correlate
those IDs. A hash in c12 `m` is refused with 710 because c12 has S=sign and
`m` is a quantity slot. A c10/c12/c80 synthetic under-grant sequence was
accepted as a pending possible entry even when `under` cited a live grant for
another boundary and action 10 rather than 80. Neither observed nor
authoritative membership changed. The Reader validates that the cited grant is
live and held by the actor, but does not bind proposal subject/hash, baseline,
grant action and target boundary; Join must apply that service guard. These are
reader/service-boundary findings, not changes to the owner-confirmed Q2/J1
compositions. Corrected reader run `20261202T174431677496Z`; the prior basic
probe is `20261202T173636229772Z`; the failed hash-in-`m` attempt is retained as
`20261202T172824272217Z`.

### P1 reader-boundary addendum (2026-12-02)

The current r3 probe accepted c64 followed by c10 `acknowledges`, refused a
duplicate with 611 and refused a non-party acknowledger with 610 even though
that actor had log-record and receipt-property grants. It also accepted a
sourced c64 naming an unapproved destination and a synthetic wrong-bytes
artifact; that entry changed only the observed membership projection. Thus the
Reader checks acknowledgement party and replay, but cannot establish source
authenticity, artifact hash, release grant or destination correctness. Those
guards belong to the Publish adapter before c64. No Publish effect occurred.
Evidence run `20261202T174840742290Z`.

## Gap 4 — J1: approve exact proposal against baseline

Source acts: A-081, Join "prepare an exact typed Join proposal and
validation report" (agent; "agent cannot approve its own proposal");
A-082, Join "review an exact Join proposal (accept, return, reject) per
item" (human reviewer; identity JN id, proposal hash, evidence ids;
authority H013; "baseline comparison needed at commit"). Implemented.

Why it was a gap: neither ACCEPT candidate is a generic approval (c6
and c110 are quantity-taking readings), and the atomic baseline guard
is also required.

Verdict: **composition** — ATTEST (c10) + GRANT (c12, scoped to
proposal hash + baseline hash) + the baseline check as a Join-service
commit rule.

- ATTEST (c10): the reviewer asserts the proposal claim, proposal hash
  in evidence. Same shape as gap 1.
- GRANT (c12): the reviewer/owner grants the scoped permission —
  "proposal JN may be staged" — with the scope naming the proposal hash
  AND the baseline hash.
- The baseline guard: the grant is only valid against the stated
  baseline. The seams-002 trace already shows the refusal side: a
  stale-baseline Join review is recorded, and the worker's enactment is
  refused 705. The atomicity ("baseline comparison needed at commit")
  is a Join-service check at commit time, not a kernel check — the
  kernel checks the grant's validity window and authority, not the
  baseline. The baseline hash in the grant's scope lets a reader verify
  the guard was applied.

Return/reject: REJECT (c107) for the property claim; no grant.

What it needs: the owner's confirmation that "approval = claim + scoped
grant" holds for Join as for question review (H013), and a Pack rule
stating the baseline hash must be in the grant scope and checked at
commit.

## Gap 5 — S1: promote staged changes into owning store

Source acts: A-083, Join "authorize and write an isolated stage of an
accepted Join" (authorized human, stage receipt, join-receipt.json,
H014 separate authorization; implemented) vs A-084, Join "promote a
staged Bay to production" (owner, promotion record, target service
store, stage receipt, "distinct promotion id, separate from staging";
proposed). The promotion is one atomic change over several stores
(database, exports, git), with rollback only of the latest and draft
ids rewritten to real ids afterwards (state-change-families strain #3);
branch-like state (strain #5).

Why it was a gap: STAGE (c80, world sign possible self in into) is
possible placement — the staging. No candidate cleanly expressed
authorized production promotion plus exact writes and recovery.

Verdict: **composition, with a named limit** — GRANT (c12) + JOIN
(c72) + SUPERSEDE (c3).

- GRANT (c12): the owner grants the promotion, scoped to the stage
  receipt and the distinct promotion id. That is the authorization,
  separate from staging (A-084's "separate from staging").
- JOIN (c72, world sign fact other in into): the staged changes are
  taken into the owning store as members. That is the promotion's
  effect.
- SUPERSEDE (c3): the old production standing is superseded, not
  erased — which gives rollback: the superseded record stays and can
  be restored. That is the recovery.

The limit: cross-store atomicity is a domain protocol, not a kernel
guarantee. The kernel's batches are all-or-nothing within one log, not
across stores. The promotion record must name every store and receipt,
and the stores apply it as one change or not at all.

What it needs: the owner's confirmation that promotion = grant + join +
supersede, and a Pack rule for the multi-store protocol, including the
draft-id to real-id mapping carried as a `records` link.

## Gap 6 — P1: deliver artifact + acknowledge receipt

Source act: A-089, Publish "send or deploy to a destination and record
a delivery receipt" (destination owner; identity request id, effect
receipt; authority "destination owner; effect protocol needed"; status
proposed; "no contract yet").

Why it was a gap: SEND/ACCEPT candidates are quantity-specific, and
delivery and acknowledgement required typed semantics and retained
receipts.

Verdict: **composition** — GRANT (c12) + CAPTURE (c64) +
`acknowledges` (reader r3).

- GRANT (c12): the owner release, scoped to this artifact/revision —
  the crosswalk already lists it as a candidate for "authorize owner
  release".
- CAPTURE (c64): the artifact arrives at the destination and is taken
  into its boundary, with source and time named.
- `acknowledges` (the r3 evidence kind, d-021, decided round 14): the
  destination acknowledges the delivery entry. It posts nothing and is
  recorded once — the delivery receipt is the acknowledgement entry
  itself, with the request id in evidence. This is the first gap whose
  answer depends on round 14: before it, the acknowledgement had no
  record form (the F4 problem); now it does.

What it needs: the effect protocol A-089 says is needed — what counts
as delivery, what the receipt must contain. A Pack rule, not a kernel
change. Note the acknowledgement contract as probed is loose (any grant
over s or o qualifies as a party); for delivery the party should be the
destination owner, and tightening that is the d-021 implementation
detail already on record.

## Gap 7 — X1: recognize identical retry / reconcile uncertain result

Source acts: A-054, Operations "hand off an Operations event to
Tasktivity through outbox and acknowledgment" (implemented; idempotency
key, object-id cursor, receipt; "explicit one-shot sweep"); A-055,
Operations "retry a handoff with the same key after a lost
acknowledgment" (designed; "none stated; changed identity is a
conflict").

Why it was a gap: no verb name alone supplies idempotency, remote
effect identity, lost-ack recovery, or changed-payload conflict
handling.

Verdict: **confirmed gap — needs a domain contract, not a position.**

The retry is not a Stream act; it is a domain protocol over Stream
records, and the gateway-001 experiment already sketches it: a stable
key, replay returns the original result, changed content under the same
key is a conflict.

- The request is recorded once with its idempotency key in evidence
  (CREATE c2, identity = the key).
- An identical retry is a replay: it returns the original result and
  posts nothing.
- Changed content under the same key is a conflict: recorded, not
  applied.
- Receipts are retained.

The kernel's contribution is the 611 already-recorded refusal for exact
duplicates (the report form's double-recording rule, and the idempotence
probe's exact-legs cap). It cannot compare content — it can only refuse
an exact duplicate by citation. So the kernel caps the damage; the
protocol supplies the meaning.

What it needs: the effect protocol (A-089's "effect protocol needed"
applies here too) and the owner's confirmation that "retry = replay,
not re-apply" is the rule. Until that contract exists, this gap stays
open.

## Owner confirmation

2026-12-02: the owner confirmed the six compositions as correct
("Looks correct"). They are confirmed readings, not selections of a
position and not an adopted Verb Pack — each still needs its Pack rule
written before it can be claimed to run. The X1 retry contract is still
open.

## Summary

| Gap | Seam | Verdict | Composition |
|---|---|---|---|
| 1 | Q2 approve exact revision | composition | ATTEST c10 + GRANT c12 (scoped to revision hash) |
| 2 | B1 bind inputs by hash | composition | CREATE c2 + ADMIT c8 per member + SUPERSEDE c3 |
| 3 | D1 transport Dispatch artifact | composition | CAPTURE c64 + `records` link to the Dispatch |
| 4 | J1 approve proposal vs baseline | composition | ATTEST c10 + GRANT c12 (proposal + baseline hash) + Join commit rule |
| 5 | S1 promote staged changes | composition, with a named limit | GRANT c12 + JOIN c72 + SUPERSEDE c3; cross-store atomicity is a domain protocol |
| 6 | P1 deliver + acknowledge | composition | GRANT c12 + CAPTURE c64 + `acknowledges` (r3) |
| 7 | X1 identical retry | confirmed gap | domain contract (stable key, replay, conflict); kernel supplies only the 611 exact-duplicate refusal |

Six of seven resolve as typed compositions of existing positions plus a
domain rule. One (X1) is a confirmed gap: it needs a contract, not a
position. None of the six is a selection — each needs the owner's
confirmation that the reading matches the Assemble act, and each needs
its Pack rule written before it can be claimed to run. The test
`experiments/assemble-map/traces/gaps_test.py` checks the compositions'
coordinate contrasts and record structure.

## S1 source reconciliation (2026-12-04)

The owner-confirmed c12 → c72 → c3 relationship remains. The earlier Gap 5
text scopes c12 to a stage receipt, reflecting A-084's proposed “promote a
staged Bay” act. Current MAKE `assembly.promote.build_plan` and `plan_join`,
however, promote accepted Join proposals directly against the Store snapshot;
they do not accept or validate a bay receipt. The stage-receipt scope is
therefore a stricter Genero/Pack option, not a requirement of the implemented
MAKE `store promote` path. For source compatibility, scope c12 to the exact
promotion plan, baseline and ordered Join/proposal hashes; keep the generated
promotion ID in post-commit evidence. If the owner intends staging to be
mandatory, that policy needs an explicit MAKE/Genero service gate. See the
later source-grounded reconciliation note in
`../files/experiments/assemble-map/notes/s1-stage-scope-reconciliation-001.md`.
