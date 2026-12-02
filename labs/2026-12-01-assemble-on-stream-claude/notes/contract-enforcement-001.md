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
- The P1 r3 probe establishes one-time acknowledgement behavior, including a
  duplicate refusal with 611. It does not test wrong-party rejection, exact
  release scope or a real Publish effect.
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
