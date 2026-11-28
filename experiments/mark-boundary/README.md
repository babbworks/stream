# Mark and boundary construction experiment

This folder is the working experiment and its process record. The default v0 profile begins with an empty sequence, a mark constructor and an enclosure constructor. The explicit v1 profile adds a relocation transformation. The input cannot supply predicates, domain facts, permission rules, asserted containment, or a claimed signed delta. The reader inspects accepted structure and compares snapshots to calculate containment witnesses and changes.

The philosophical question is how identifiable forms and relationships can accumulate from a small declared beginning. This executable checkpoint tests one proposed construction; it does not establish that every supplied reader capability follows from a mark. See `premises.json` for the full premise inventory.

## Working files

- `src/checker.py`: constructor checker and structural observations.
- `examples/construction.json`: eight construction steps, each recorded with before/after state in the generated trace.
- `examples/reject-supplied-meaning.json`: attempted injection of an authority assertion; expected CLI exit 1 with unchanged state.
- `examples/entry-exit.json`: persistent mark enters and leaves a persistent boundary under the explicit v1 profile.
- `examples/reject-cycle.json` and `examples/reject-stale-source.json`: v1 failures with unchanged state; expected CLI exit 1.
- `tests/test_checker.py`: conformance and bounded exhaustive construction checks.
- `tests/test_relocation.py`: relocation, exact inverses, stable identities, derived signs and bounded exhaustive reattachments.
- `process/events.jsonl`: timestamped intentions, edits, commands, outcomes and observations, appended during work.
- `process/*.stdout` and `process/*.stderr`: complete raw output of each recorded command, linked from its event by run ID and digest.
- `process/*-source.json`: source content snapshots associated with process events.

The log begins after worktree setup. Its first event explicitly identifies earlier setup as retrospective context. Raw records are retained; an expected rejection remains a nonzero command result, rather than being rewritten as a success.

## Run from this folder

```bash
python3 -B process/run.py -- python3 -B -m unittest discover -s tests -v
python3 -B process/run.py -- python3 -B src/checker.py examples/construction.json
python3 -B process/run.py -- python3 -B src/checker.py examples/reject-supplied-meaning.json
python3 -B process/run.py -- python3 -B src/checker.py examples/entry-exit.json
python3 -B process/run.py -- python3 -B src/checker.py examples/reject-cycle.json
python3 -B process/run.py -- python3 -B src/checker.py examples/reject-stale-source.json
```

Tests, construction and entry-exit should exit 0. The three rejection examples should exit 1. The wrapper saves complete stdout/stderr and records exit status. Python standard library only. These commands deliberately add new process records each time they run.

## Construction contract

`mark` appends a new occurrence. `enclose` creates a new boundary around a contiguous ordered block of current top-level roots. Each occurrence has one identity allocated at its successful creation position. Selected roots become children; they cannot simultaneously remain roots or be shared by another enclosure. An empty enclosure is allowed.

This is one supplied constructor grammar. Ordering, contiguity and unique parenthood are choices. The resulting forest's laws follow from those choices. Organizational graphs with overlapping memberships are outside this first model.

Occurrence identity persists when an existing root is enclosed. The enclosure itself is new. A query concerning it before birth returns undefined, not outside. Thus enclosure alone does not establish crossing through an already-existing boundary.

`inside(x,b)` is strict: a boundary does not contain itself. Querying a mark as a boundary is undefined. A true answer contains its chain of references as a witness. The observer is supplied reader machinery; its computed answers are not loaded into the fixture as facts.

Rejected expressions stop the trace, showing identical before/after states. This is a derivation checker, not a production journal's policy for recording and continuing after refusals. JSON is an experimental transport, not STREAM's canonical sealed encoding.

## Additional relocation law

Set the document profile to `mark-boundary-v1` to permit:

```json
{"op":"relocate","item":1,"source":null,"target":2,"index":0}
```

Null is the outer root sequence, not a newly created entity or metaphysical outside. Source is an expected current immediate parent. Target must be an existing boundary or null. Index selects the insertion position, preserving deterministic sibling ordering. The operation moves the whole subtree and preserves every existing reference and kind. Same-container rearrangement is excluded. All validations precede constructing the new immutable state.

The operation is a newly supplied transformation law. The constructor-only profile cannot express it. Its structural admissibility checks are not authority or permission. They prevent invalid references, wrong container types, unexpected source, cycles and invalid insertion indices.

For queries defined in both states, the reader computes delta = int(after) - int(before). An unchanged outer containment remains zero even when direct parenthood changes. New boundaries or items produce newly-defined observations with null delta; their absent prebirth state is never treated as zero. Only nonzero defined changes are listed individually; unchanged defined pairs are counted, and complete before/after structures remain available.

The entry-exit fixture produces `*()` then `(*)` then `*()`. Restoring the original sibling order requires the original insertion index. The inverse is a distinct operation, not a claim that submitting the identical request twice reverses it. Expected-source checking catches the immediate repeated entry, but does not detect an ABA sequence that returns an item to its former source; versioned requests and retries remain outside this experiment.

The profile preserves the identity of a boundary while replacing its current child arrangement. Identity is therefore no longer equal to immutable shape. Birth order no longer proves acyclicity after movement; an explicit cycle check now carries that obligation. Both changes are part of the supplied relocation contract.

## Continue accretively

Record intentions before edits and observed results afterward. Use `process/run.py` for tests and executable traces, preserving unsuccessful runs. Snapshot sources before revising a passing checkpoint. Extend the premise inventory whenever a new capability is introduced. Do not add a domain assertion to make a desired derivation pass.

Next obligation: inspect whether this transformation can be expressed through a smaller generic structural edit language without hiding equivalent identity, ordering or cycle machinery. The current result supplies a candidate operational meaning for IN entry/exit under the declared model; it does not derive MAY, IS, TO, authority, phases, or the 128-cell map.
