# Contract and enforcement coverage

The generated view `experiments/assemble-map/view/contract-enforcement.html`
puts the seven seams from `gaps-001.md` beside their confirmed composition,
current r3 evidence, native enforcement rule, synthetic domain probe and next
evidence requirement. Its source table is
`experiments/assemble-map/traces/contract-enforcement-001.csv`; regenerate it
with `build_contract_enforcement.py`.

## What the comparison establishes

- The 128 positions and r3 reader supply generic record/state behavior. They do
  not compute Preparation hashes, prove revision or baseline scope, move
  Dispatch files, perform Publish effects, write the Store database, recover
  exports or reconcile uncertain provider results.
- B1 now has both a domain hash/review model and generic r3 tests for c2, c8,
  c12 and c3. The reader c3 leaves the property present with an undefined
  value; preserving the old bundle and deciding which revision is current are
  still service rules.
- Q2 and J1 now have direct r3 tests for their c10 claim + c12 grant pair.
  Matching and deliberately mismatched candidate revision/grant-boundary IDs
  are both accepted, so the Reader does not join those identifiers or verify
  their hash meaning. A c12 attempt to carry a hash in `m` was refused with
  710: c12 is S=sign and its `m` is a quantity. The exact hash binding therefore
  needs an explicit Pack/service representation and comparison rule. These
  tests do not run question review or Join commit. A direct c10/c12/c80
  under-grant probe accepts a pending c80 even when the cited live grant names
  another boundary and omits action 80; both membership projections remain
  unchanged. The Reader does not bind proposal subject/hash, baseline, grant
  action and boundary. Join must enforce those conditions before accepting the
  possible entry as a valid stage.
- The P1 r3 probe accepts the c64 arrival and c10 `acknowledges` carrier,
  refuses duplicates with 611, and refuses a non-party with log and
  receipt-property grants with 610. It also accepts a sourced c64 naming an
  unapproved destination and synthetic wrong-bytes record in observed state;
  r3 does not validate source authenticity, release scope, recipient or bytes.
  The Publish adapter must enforce those before recording arrival. No real
  Publish effect ran.
- D1 now has a direct r3 link-polarity test. The owner-confirmed c64 plus
  `records(Dispatch)` form is refused with 610: `records` requires a reported
  target and an enacted current entry of the same relation and class, whereas
  c64 is F=world. A synthetic c64 with `acknowledges(Dispatch)` is accepted
  under a party grant, but that records an acknowledgement and does not prove
  artifact provenance; it is not a semantic replacement. This exposes a
  compatibility gap in the confirmed composition, not a reason to rewrite it.
  The owner must review how D1 should express the provenance link before a
  Pack rule is claimed compatible with r3. The transfer-domain test remains
  synthetic and does not verify real bytes or the inbox/adopt lifecycle.
- The S1 c72 probe changes observed membership only. The in-memory promotion
  harness models commit/recovery order but does not execute the Store service.
  The c72 report's position relative to the authoritative database commit and
  pending CSV/Git exports remains an explicit protocol question.
- X1 remains a domain protocol gap. The gateway fixture proves sequential
  applied/replay/key-conflict outcomes, not atomicity under concurrent retries
  or reconciliation after an uncertain external effect.

## Evidence classes

“r3” means a synthetic record was appended through the Reader archived from
Stream main `0a26d6c`. “Domain test” means a synthetic harness checks behavior
drawn from the documented Assemble contract. Neither phrase means the live
Assemble service was invoked. The row-level distinctions are in the generated
CSV and HTML; the view makes unresolved checks concrete for ASM-002 closeout.

## Next validation

Continue with the two full lifecycle experiments: receive and act on a frozen
Dispatch across owner/log boundaries, then promote an isolated Join through
database commit, export recovery and rollback. Preserve failure injection and
causal ordering as explicit cases. Only after those results should ASM-003
compare shared and grouped log topologies under faults.

Before D1 lifecycle testing, resolve the owner-confirmed `records` composition
against current r3 link polarity. The acceptance of `acknowledges` is only a
reader syntax result and does not satisfy the provenance requirement.
