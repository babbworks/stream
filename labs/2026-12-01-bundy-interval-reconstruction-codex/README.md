# Bundy interval reconstruction

## Question

How should Bundy pair interval boundaries and report run time, actor time, wall coverage, concurrency, and incomplete evidence reproducibly?

## Working documents

The [research paths index](files/notes/INDEX.md) groups the notes by design question and pairs evidence that should be read together. The local Lens Lab reading room loads its searchable catalog from `files/references/library.json`; it groups sources by topic and exposes paired-document links, comparison, and the Bundy results explorer.

### Start here

- [Question register](notes/question-register.md) — status, evidence, and next steps.
- [Candidate lens design template](notes/lens-design-template.md) — reusable questions about evidence, controls, operation, and verification.
- [Bundy owner-review worksheet](notes/bundy-owner-review-worksheet.md) — alternatives and consequences, with no choices selected.
- [Bundy synthesis checklist](notes/bundy-lab-synthesis-checklist.md) — findings, owner decisions, Reader dependencies, and possible follow-up.

### Reader and other lens demands

- [Reader–Lens operating model](notes/reader-lens-operating-model.md) and [Reader demand survey](notes/reader-demand-survey.md) — implementation-neutral serving concepts and demands across lens families.
- [Manifest sketch](notes/lens-demand-manifest-sketch.md) and [manifest evaluation](notes/lens-demand-manifest-evaluation.md) — candidate shared language for semantic requirements, serving preferences, filters, and method controls.
- Detailed lens comparisons: [Board and Sessions](notes/reader-demand-board-sessions.md), [Frick and Baldwin](notes/reader-demand-frick-baldwin.md), [time-series lenses](notes/reader-demand-time-series.md), [Burroughs and Hollerith](notes/reader-demand-burroughs-hollerith.md), [queue/plan/process/Regeneration](notes/reader-demand-queue-plan-process-regeneration.md), and [adjacent candidates](notes/reader-demand-adjacent-candidates.md).

### Bundy mechanics and operations

- [Projection experiment](files/experiments/bundy-projection/README.md), [rule coverage](notes/bundy-rule-coverage-matrix.md), and [round-14 Reader compatibility](notes/round14-reader-compatibility.md).
- Pairing and eligibility: [evidence pairing](notes/bundy-boundary-evidence-pairing.md), [slot matrix](notes/bundy-boundary-slot-matrix.md), [predicate sketch](notes/bundy-boundary-predicate-sketch.md), [walkthrough](notes/bundy-boundary-predicate-walkthrough.md), and [coverage denominators](notes/bundy-coverage-denominators.md).
- Time and actors: [occurrence-time trace](notes/occurrence-time-trace.md), [window/open-time semantics](notes/bundy-window-open-time-semantics.md), [actor attribution](notes/bundy-actor-attribution.md), and [cross-actor citation audit](notes/bundy-cross-actor-citation-audit.md).
- Results and cost: [status and freshness](notes/bundy-result-status-and-freshness.md), [incremental dependencies](notes/bundy-incremental-dependency-map.md), [resource cost](notes/bundy-resource-cost-map.md), [saved-view audit](notes/bundy-saved-view-audit.md), and [result-delivery tradeoff](notes/bundy-disposition-delivery-tradeoff.md).

### Source pack and provenance

- [Source-pack guide](files/references/README.md) explains which material is normative, implementation evidence, prior art, or an adjacent consumer example.
- [Pinned source manifest](files/references/source-pack/manifest.json) records repository revisions and SHA-256 hashes for each snapshot.
- The pack contains 78 curated snapshots: the v0.1b spec, lens register and draft, round-14 Reader files, synthetic-workload generators, fixtures and checks, Workwarrior prior art, Workwarrior Standard research, and one adjacent MAKE consumer example. The searchable catalog contains 135 items. Original repositories remain authoritative.

## What was done

Compared the candidate draft with the Workwarrior Operations method and the Rust span fold. See [initial comparison](notes/initial-comparison.md).

## What was learned

Open-span inclusion and duplicate-begin recovery differ across the sources. These differences require explicit method identities and distinguishing fixtures before a compatibility claim.

## Current direction

STREAM and its reader mappings guide the method. Workwarrior is optional prior art, not a compatibility target. The lab will examine underway work, lens controls, reproducibility, composition and resource costs alongside interval semantics.

## First reader experiment

The lab now replays a hand-worked fixture and two synthetic logs, then projects explicit `is`/`activity` boundaries into candidate interval measures. The hand case matches its independent answer key. This is not an adopted method. A first test-discovery attempt ran from the wrong directory and is retained as failed evidence; the corrected recorded test passes.

## Prefix and composition investigation

The experiment now checks fixed single-journal prefixes and records a candidate reader/lens boundary, composition questions and resource observation in [design notes](files/experiments/bundy-projection/design-notes.md). Batches and refusal framing are deliberately unsupported for prefix queries. No owner decision or method version is implied.

## Incremental investigation

A restricted incremental adapter and full-replay comparisons are documented in [incremental notes](files/experiments/bundy-projection/incremental-notes.md). It blocks unsupported cases and retains full reader state; it is not an approved method or a bounded-memory implementation. A first measurement attempt targeted the wrong working directory and remains recorded as a failed run; the corrected run passed.

## Round 2: the open questions worked (2026-12-02, Muse)

All ten Open questions (BQ-01, 04, 05, 08, 12, 14, 18, 19, 20, 22) were
worked to Exploring with evidence and stated proposals; see
[round-2 notes](notes/bq-round-2.md). The headline findings: cites
pairing is exact, so duplicate begins are two in-progress items, not an
ambiguity; the Bundy actor is the kernel-derived actor, authority-backed
by the 706 grant check; reported (F=1) boundaries are silently included
today and the method has not yet declared which part it reads; and the
adapter silently dropped zero-length intervals and open spans outside
the window — both fixed, with a uniform disposition rule (every begin
past the actor filter lands in exactly one of intervals, open spans,
excluded) and a `summary` of counts. Seven new tests (suite now 21, all
passing); baseline refreshed. New notes: the round-2 write-up, the first
filled template instance ([method record](notes/bundy-method-record.md)),
and a worked saved-view descriptor
([example](notes/saved-view-example.json)). Nothing in the round decides
anything: the zero-length rule, the selector set, the basis-part
declaration, the descriptor fields, and the method-versioning path are
the owner's.

## Round 3: per-position refusal handling (2026-12-02, Muse)

BQ-03's proposed fix, implemented: `project()` no longer refuses a
whole log that contains a refused entry. Refused positions are listed in
a new top-level `refused` list — position, code, reason, digest — and
the rest of the log still projects; `summary` gains a `refused` count.
Prefix replay accepts refusal framing (a refusal line stands in for the
refused entry and advances the prefix counter to its position), while
still refusing prefixes inside an atomic batch. Four new tests (suite
now 25, all passing). One honest limit, found while building it: a
journaled refusal carries code and digest only — the reason exists only
at submission time, because the refusal line does not record it.
Details: [round-3 note](notes/bq03-refusals.md). Adopting the handling
as the method is still the owner's decision; the `records` promotion
path and the basis-part declaration are still open.

## Round 14 reader compatibility check (2026-12-02)

The latest v0.1b target is round 14 at `200385c`. The Python reader r3
passes 27/27 conformance vectors and 46/46 unit tests. The Bundy experiment
was run against that reader; 10/25 tests pass and 15 time-dependent tests
fail. Round 14 separates the authority clock from entry deltas, but r3
exposes only the anchor clock as `Item.time`. Bundy needs the per-entry
occurrence-time coordinate to calculate interval duration and open age.
See the [compatibility finding](notes/round14-reader-compatibility.md).

This is a reader-interface finding. The candidate reader contract should
expose occurrence time separately from authority time and state what happens
to occurrence time across journaled refusals, which carry no delta. The
Bundy formulas have not been adopted; the next check is to rerun the same
25 tests against an explicit reader occurrence-time field. The method record
from round 2 is historical; its reader version and test counts are superseded
by this compatibility check.

## Reader–Lens operating model and remaining Bundy mechanics

The lab now has an implementation-neutral model of source evidence, validated
Reader interpretations, snapshots, shared projections, disposable caches and
live access. It maps the current lens register to candidate data demands and
separates paced human playback from live service and unpaced benchmarks. The
model is exploratory; it does not define a Reader API or select lens methods.

This broader model does not close Bundy's detailed design. Pair identity and
eligibility, event-time continuity, corrections/refusals, endpoint and
clipping rules, actor-time attribution, filter stages and incremental update
conditions still need distinguishing cases and explicit expected answers.
These are tracked separately as BQ-27, with the occurrence-time trace first.
The next experiments can proceed without kernel or Reader code changes by
documenting traces and answer-key fixtures against existing logs and fixtures.
No agent activity recording has started, and playback is not benchmark
evidence.
