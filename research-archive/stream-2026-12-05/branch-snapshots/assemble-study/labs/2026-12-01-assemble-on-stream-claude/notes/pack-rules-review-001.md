# Pack rules review — 001

Review of the Assemble Pack rule drafts in `notes/pack-rules-001.md` (Lab 2026-12-01-assemble-on-stream-claude) against the r3 reader findings recorded in `notes/gaps-001.md` and `notes/contract-enforcement-001.md`, with the underlying probe results in `traces/r3-approval-stage-001/results.json` and `traces/r3-publish-ack-001/results.json`. The reader tested is r3 from Stream main commit `0a26d6c` — 27 of 27 conformance vectors, 46 unit tests.

The compositions themselves were confirmed by the owner on 2026-12-02. This review does not re-open them. It checks what the draft may claim about them now that they have been run against r3.

## Verdict at a glance

The draft holds as a draft. Its own status line is accurate: these are working drafts from the owner-confirmed compositions, not a selected or executable Pack, and they do not change the Stream standard. No rule in it can yet be described as running on r3.

| Rule | Holds | Needs correcting | Open for the owner |
|---|---|---|---|
| C-Q2 — approve exact question revision | Composition shape | Any wording that implies the reader binds claim to grant | Hash representation and comparison rule |
| C-B1 — bind bundle members | Yes, most fully of the six | Note on what SUPERSEDE c3 leaves behind | Which revision counts as current |
| C-D1 — receive frozen Dispatch | Draft's handling of the conflict | Cannot be presented as r3-compatible | How provenance is expressed in r3 |
| C-J1 — approve proposal vs baseline | Composition shape | Reader acceptance is not staging acceptance | Same hash question as Q2 |
| C-S1 — promote staged change | Shape, with its named limit | c72 is an observed report, not the promotion | Where c72 sits relative to the database commit |
| C-P1 — release and acknowledge | Shape as a future composition | Reader acceptance is not delivery proof | A-089 effect and receipt protocol; the c10 carrier |
| X1 — retry and reconcile | Yes, as a non-rule | None | The domain contract itself |

## What holds

C-B1 holds most fully. The CREATE c2 + ADMIT c8 per member + SUPERSEDE c3 sequence matches the imported Preparation Bundle contract, and the harness tests the points that matter: hashing the complete canonical bundle document rather than a hash of member hashes, sensitivity to member order, refusal of duplicate question IDs, and the rule that ACCEPT c6 is never used for binding because it is quantity-specific. The r3 probe adds generic support — c2, c8, c12 and c3 all behave as the draft expects.

The Q2 and J1 composition shape holds. In both cases an approval is a claim plus a scoped permission — ATTEST c10 for the reviewer's claim, GRANT c12 for the permission — because `is` and `may` are different relations and no single position carries both. The draft is also right to keep the guards where they belong: in Q2, that a grant for revision R does not authorise R+1; in J1, that Join compares the current baseline at commit and refuses on a mismatch, and that the reviewer cannot approve their own proposal. Both are service guards, and the draft says so.

C-S1 holds with the limit it already names. GRANT c12 + JOIN c72 + SUPERSEDE c3, run through the documented Store Promote protocol — exclusive lock and database transaction, promotion recorded with exports pending, then CSV exports and Git, with `store sync` completing a crash-interrupted export idempotently and rollback limited to the latest promotion — is recoverable multi-store publication. It is not simultaneous atomic visibility across database, CSV and Git, and the draft does not claim it is. The source plan records this as built and rehearsed on a clone, not run on the live store.

X1 holds precisely because the draft assigns it no position. A stable request key bound to destination and canonical payload hash, replay on an identical retry, refusal on a changed hash under the same key, and reconciliation against the provider's durable receipt before re-applying an uncertain effect — that is a domain contract, and the draft keeps it as one.

## What needs correcting

The corrections are to claims, not to compositions. In each case the draft's detailed r3 sections already state the limit correctly — the correction is to make sure no shorter summary, harness label or later restatement upgrades reader acceptance into enforcement.

Reader acceptance is not binding, in Q2 or J1. The r3 probe accepted the c10 + c12 pair when the claim subject and grant boundary aligned and when they deliberately did not — a claim about question revision v1 paired with a grant boundary for v2 was accepted exactly as the matching pair was. Any wording of the form "the grant names the hash, so the revision is bound" is wrong at reader level. The binding exists only if a Pack or service rule compares the two identities and proves they commit to the same content hash.

A hash never goes in c12 `m`. The probe that tried it was refused with 710: c12 is sign-class, and `m` is a quantity slot. Shorthand in the draft such as "the grant's scope naming the exact revision hash" is acceptable only as a description of intent. As an encoding it is undecided, and the draft's own candidate — c10 naming the immutable revision identity, c12 naming a revision-scoped selection boundary — still needs the explicit identity and evidence representation the draft calls for.

Reader acceptance is not staging acceptance, in J1. A c10/c12/c80 sequence citing `under` was accepted as a pending possible entry even when the cited live grant named another boundary and action 10 rather than 80. Membership, observed and authoritative, did not change. The reader checks that the cited grant is live and held by the actor; it does not bind proposal subject or hash, baseline, grant action or target boundary. Join must validate all of those before treating the possible entry as an accepted stage, and the Pack rule should say that in those terms rather than resting on the `under` link.

Reader acceptance is not delivery proof, in P1. This is covered in its own section below; the correction is that the draft's required binding — release, arrival and acknowledgement sharing artifact hash, destination and request id — is a harness and adapter rule, not something r3 checks.

One smaller note on B1: the r3 c3 behaviour leaves the superseded property present with an undefined value. Preserving the old bundle and deciding which revision is current are service rules, and the Pack rule should state them rather than implying SUPERSEDE settles currency on its own.

## D1 — the 610 refusal

This is the one direct conflict between a confirmed composition and the reader.

The owner-confirmed form — CAPTURE c64 at the worker boundary, with a `records` link citing the frozen Dispatch entry — was refused by r3 with 610. The reason is structural: `records` links a reported entry to an enacted entry with the same relation and class, and c64 is F=world, so it does not meet that polarity.

The reader-accepted alternative does not fix it. A c64 with `acknowledges` targeting the framed Dispatch was accepted under a party grant, but `acknowledges` records an acknowledgement, not provenance. Treating it as a substitute would silently change what D1 means.

The draft's handling is correct and should stay exactly as written: keep the confirmed mapping unchanged, do not present the draft as r3-compatible, and leave the conflict for owner review. What follows from that, and should be stated wherever D1 is summarised, is that no D1 Pack rule can be claimed to run on r3 today, and the D1 lifecycle test — receiving and acting on a frozen Dispatch across owner and log boundaries — cannot be completed until the provenance link has an r3 form. The domain-side rule is unaffected: capture only after the received artifact hash equals the frozen Dispatch composition hash, a mismatch is a refusal with evidence rather than an arrival record, and the physical copy stays outside the log and is never represented as a conserved `to` quantity.

## Q2 and J1 — hash scope

Q2 and J1 share one open mechanism, and the r3 findings define it precisely.

The reader stores the c10 and c12 positions but does not interpret or correlate the identifiers they carry. Matching and mismatched claim and grant-boundary labels are both accepted, in the question case and in the proposal case alike. The hash cannot be carried in c12 `m` (710, above). So the exact-revision binding that both rules depend on — revision hash in Q2, proposal hash and baseline hash in J1 — currently has no reader-level representation and no reader-level check.

What the Pack therefore has to supply, as the draft already anticipates, is two separate things:

- An explicit identity and evidence representation for the hash — where it lives, in what form, on the claim, on the grant, or on both — such that the two entries can be shown to commit to the same content.

- A Pack or service comparison rule that performs that check: in Q2, that the grant's revision is the revision the claim reviewed; in J1, that proposal, baseline, permitted staging action and boundary all match the grant, checked again against the current baseline at commit.

Until both exist, Q2 and J1 are correct readings with an unbuilt binding. Neither should be described as enforcing exact-revision or exact-baseline approval.

## P1 — boundaries

P1 is a future composition, not current Publish behaviour: the imported Publish contract builds unpublished drafts and does not send, deploy or supply editorial approval, and A-089 has no delivery contract yet. The r3 probe shows exactly which parts of the draft the reader carries and which it does not.

What the reader does enforce is narrow and real. The synthetic c64 arrival followed by a c10 entry carrying `acknowledges` was accepted, with the acknowledgement pointing at the arrival entry. A duplicate acknowledgement was refused with 611. An acknowledger who was not a party to the capture was refused with 610 — even though that actor held grants to record in the log and to write the receipt property. Party and replay are reader checks.

What the reader does not enforce is everything that would make the arrival a delivery. The same probe accepted a sourced c64 naming an unapproved destination and a wrong-bytes artifact; it changed only the observed membership projection, not the authoritative one. Source authenticity, artifact hash, release grant and destination correctness are not validated. Those guards therefore belong to the Publish adapter, before c64 is recorded — not after, and not in the acknowledgement.

Two status points in the draft must be preserved in any restatement. The c10 carrier for `acknowledges` is a probe form, not an owner-confirmed coordinate; the evidence kind itself has no coordinate in this composition. And no delivery effect occurred in any of these tests — they confirm reader behaviour for the form, nothing about delivery.

## What remains open for the owner

Six decisions, in the order they block other work.

1. **D1 provenance.** How should the Dispatch provenance link be expressed so r3 accepts it — a change to the composition, a change to the reader's `records` polarity, or a different link kind that genuinely carries provenance? `acknowledges` is not that link. This blocks any claim that D1 is r3-compatible and blocks the D1 lifecycle test.

2. **Hash representation.** Where do content hashes live in Q2, J1 — and by extension B1, S1 and P1 — if not in `m`? An explicit identity and evidence representation has to be chosen before either approval rule can be implemented.

3. **The comparison rule.** Who compares claim identity against grant scope, and where — Pack rule, named service, or both? Q2 needs the revision comparison; J1 needs proposal, baseline, action and boundary compared, with the baseline re-checked at commit.

4. **P1's effect protocol.** A-089 still has to define what counts as delivery and what the receipt must contain: the observable effect, the receipt fields, and the request and receipt identifiers the draft's binding assumes. Alongside it, whether the c10 carrier for `acknowledges` is adopted as the Pack form, and whether the acknowledgement party is tightened to the destination owner, as the gaps analysis already flags.

5. **S1's c72 timing.** The c72 probe changed observed membership only and left authoritative membership unchanged. Where the c72 report sits relative to the Store database commit and the pending CSV and Git exports is still an explicit protocol question in the promotion sequence.

6. **X1's contract.** The retry contract itself: persistence of key, payload hash, provider reference and final outcome across restarts; behaviour when the provider offers no idempotency or reconciliation support; and atomic check-and-append under concurrent retries, which the single-writer gateway sketch does not establish.

Nothing else in the draft is waiting on a decision. B1 can be written as a Pack rule on the evidence as it stands, subject to the currency note above. Q2, J1, S1 and P1 can each be written as drafts with their service guards stated explicitly, provided none of them claims reader enforcement it does not have. D1 should not be written as an r3 Pack rule until decision 1 is taken.

## Sources

- Pack rule drafts under review: Lab 2026-12-01-assemble-on-stream-claude, `notes/pack-rules-001.md`.
- Gap compositions and r3 addenda (D1 610, Q2/J1 scope, P1 boundaries): same lab, `notes/gaps-001.md`.
- Enforcement comparison and next validation: same lab, `notes/contract-enforcement-001.md`.
- Probe results: same lab, `files/experiments/assemble-map/traces/r3-approval-stage-001/results.json` (evidence run `20261202T174431677496Z`; hash-in-`m` attempt `20261202T172824272217Z`) and `files/experiments/assemble-map/traces/r3-publish-ack-001/results.json` (evidence run `20261202T174840742290Z`; D1 polarity run `20261202T172003587125Z`).
- Reader: r3, Stream main commit `0a26d6c25a8579cb57e16969f0564df8c49bc1f6` — 27 of 27 conformance vectors, 46 unit tests. All r3 and domain tests cited here used synthetic records; no live Assemble service was invoked and no Publish or Dispatch effect occurred.
