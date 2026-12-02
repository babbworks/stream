# Frick and Baldwin: Reader demand around state and versions

**Status:** preliminary lineage-to-Reader analysis. The STREAM lens register
describes Frick as transitions/state history and Baldwin as version comparison
and field deltas. Those are distinct families. The lineage material is design
evidence, not proof that every concept exists in the current v0.1b record
format. No Frick or Baldwin method is selected here.

## Different questions, related evidence

- **Frick** asks what state transitions occurred to an object, in what order,
  and possibly whether each transition was valid under that object's declared
  state machine. Its natural result is a transition history or graph.
- **Baldwin** asks how two versions differ, what base each mutation used, and
  whether concurrent changes conflict. Its natural result is a comparison
  between identified states or mutations.

They can share state replay and provenance, but one is a transition lens and
the other a version/delta lens. A transition can happen without a meaningful
concurrent version comparison; two versions can differ without the lens
claiming a valid state-machine path between them.

## What the current design evidence says—and does not say

The STREAM lens register records Operations evidence for Frick's before/after
state pairs and Baldwin's recursive field deltas. The historical lineage
analysis contains a more specific sequence: a shared-object mutation carries
its base version; the resulting version is base + 1; two accepted changes
from the same base are reported as a conflict; Frick can derive its “from”
state from that version. The lineage also describes snapshots as external
rebuildable caches keyed to a journal address, rather than records.

That proposal gives useful questions for Reader design; it is not automatically
the current v0.1b contract. The v0.1b spec defines replayed authoritative and
observed state and per-position state hashing, but the lens register does not
claim that v0.1b defines Baldwin version IDs, recursive delta semantics, a
general object-state history API, or Frick's state-machine rules. A current
Reader snapshot at the end of replay cannot answer an arbitrary earlier-state
query unless the Reader can replay from the source or has a verified
prefix-keyed checkpoint. The interpretation must name the spec and prefix.

Therefore:

1. Do not infer a base version from event order unless the selected method
   explicitly defines that inference and the record contains enough evidence.
2. Do not treat the final Register/state as a complete transition history.
3. Do not treat `AMEND`/supersession of evidence as equivalent to a Baldwin
   field delta or a Frick state transition; those meanings require their own
   declared relations and provenance.
4. Do not silently turn a deterministic replay order into a concurrency
   resolution rule. Order may make replay reproducible while both concurrent
   candidates still need to be reported as a conflict.

## Candidate Reader demand: Frick

### Query shape

For one object (or a selected object set), replay or retrieve transitions over
a prefix/range in the method's chosen order. A useful transition result would
retain source address, actor, object, transition label, replay position,
before-state and after-state (or an explicit reason either side is unknown),
and any state-machine definition/version used to assess it. If transitions
refer to prior states, preserve those references rather than flattening a
branch into one chain.

This is potentially a derived view over source records and replay state. The
Reader might expose a state-at-prefix snapshot primitive and event trace; the
Frick method decides which state changes count as transitions and whether to
validate a state machine. The state-machine definition may come from a
versioned vocabulary/pack, so its identity must travel with the result.

### History and cost

The cheapest query for “current state” is a state snapshot. A transition path
for an arbitrary old prefix requires replay or a suitable earlier checkpoint.
Scanning all state-changing records for one object suggests a generic
object/address index; materializing every object's before/after graph may be
expensive. If a shared checkpoint system is explored, it must be keyed by
exact journal prefix and interpretation identity, and rebuildable from source.

Potential pressure variables include object count, state size, mutations per
object, graph branching, number of requested prefixes and number of distinct
state-machine versions. A changed state-machine definition can change
validity classification without changing the log, so validity results have
an additional dependency beyond the source prefix.

## Candidate Reader demand: Baldwin

### Query shape

A comparison should name two state identities or two replay prefixes, an
object/field scope, and a delta method. It should return field paths, old/new
values or missing markers, contributing source references, and any base/version
links or conflict findings the method defines. It needs a stable comparison
basis: same object identity, compatible schema/meaning, known snapshot
coverage, and a stated treatment of absent versus null values.

Two snapshots can support a structural diff, but they do not necessarily
explain how the state was reached, which mutations shared a base, or whether
two edits conflict. Those claims need mutation/base evidence. If the current
STREAM format does not carry it, the method must say “not supported” or use an
explicit external/versioned input; Reader cannot reconstruct omitted intent
from a final state diff.

### Concurrency and cost

For two mutations based on version V, a candidate method could report both
mutations as competing changes to V even if replay order makes one appear
after the other. That is a useful distinguishing case, not an adopted
conflict rule. A later selected state may contain one result, both compatible
changes, or neither depending on the declared method; the reader should
expose replay facts and source links, while the lens owns the comparison.

Comparison cost depends on snapshot size, changed-field density, object graph
depth, branch count and number of pairs compared. Retaining two full snapshots
per dashboard can be expensive. Structural hashes or field indexes could
reduce work, but are only safe when their schema/method basis is known and
their output matches a direct comparison. Snapshot eviction is acceptable if
the exact prefix can be replayed to rebuild it.

## Shared support versus method-specific work

Potentially reusable Reader capabilities:

- replay to an exact per-log prefix and expose authoritative/observed state
  distinctly;
- source-address lookup and ordered state-changing event iteration;
- state snapshots/checkpoints with prefix and spec/Reader identities;
- field/quantity provenance back to contributing source positions;
- named external schemas or vocabulary identities, where methods require
  them;
- explicit partial/unavailable status when an old prefix or dependency is
  missing.

Method-specific work:

- Frick chooses what constitutes a transition and any state-machine checks;
- Baldwin chooses version identity, field-delta rules, conflict criteria and
  treatment of concurrent branches;
- both methods define whether to include observed versus authoritative state,
  how corrections affect the presented history, and what result qualifies as
  complete.

The general-purpose benefit is a trustworthy way to ask for state and its
history at identified prefixes. An eager universal graph of all object
transitions and version diffs is not yet justified.

## Distinguishing cases for future method work

| Case | Frick question | Baldwin question |
| --- | --- | --- |
| One mutation from V to V+1 | What transition and before/after states are visible? | What fields changed from the named base? |
| Two mutations cite the same base V | Is there one linear transition or a branch? | Are both retained and reported as a conflict? |
| Two disjoint field edits from V | How is the resulting state path represented? | Can the changes be combined or are all same-base edits conflicting? |
| No explicit base/version reference | Can before-state be replay-derived? | Is a version comparison unsupported or method-inferred? |
| Observed/reporting mutation differs from authoritative state | Which state history does the lens show? | Which values are compared and how are authority layers identified? |
| Corrected or superseded mutation | Is the old transition retained as historical evidence? | Does the delta compare recorded history, accepted state, or both? |
| Old prefix after a current snapshot exists | Can Reader reproduce the prior state? | Can both comparison endpoints be rebuilt exactly? |
| State-machine definition changes | Is validity re-evaluated under the old or new vocabulary? | Does structural delta remain comparable across schema versions? |

Next work should resolve the evidence contract before calculating deltas:
identify what v0.1b actually records for state changes and links; distinguish
that from historical lens methods; then create tiny expected-answer cases for
state-at-prefix, concurrent bases and missing-version evidence. Do not build
an all-history cache or declare compatibility based only on the final state.
