# Bundy interval reconstruction

## Question

How should Bundy pair interval boundaries and report run time, actor time, wall coverage, concurrency, and incomplete evidence reproducibly?

## Working documents

- [Projection experiment](files/experiments/bundy-projection/README.md) — a narrow v0.1b reader adapter and tested calculations.
- [Question register](notes/question-register.md) — status, evidence and next steps.
- [Candidate lens design template](notes/lens-design-template.md) — reusable questions tested through Bundy.
- [Initial comparison](notes/initial-comparison.md) — historical methods as optional design evidence.
- [Agent self-observation proposal](notes/agent-self-observation.md) — an opt-in, observable STREAM trace of lens-development work.
- [Lens data-access choices](notes/lens-data-access.md) — when to replay source logs or reuse reader projections and caches.
- [Reader–Lens operating model](notes/reader-lens-operating-model.md) — implementation-neutral source/projection boundaries, access modes, lens demand map, cache rules, operating modes, and prioritized experiments. It explicitly keeps detailed Bundy mechanics open.
- [Reader demand survey](notes/reader-demand-survey.md) — semithorough pass across all registered families, including query shapes, likely Reader pressure, evidence gaps, shared capabilities, and an order for deeper lens studies.
- [Continuation checkpoint](notes/continuation-checkpoint.md) — active goal state and the restart point for the ongoing lens-by-lens Reader demand review.
- [Board and Sessions comparison](notes/reader-demand-board-sessions.md) — detailed contrast between point-in-time open state, liveness evidence and gap-inferred sessions, with Reader query shapes and distinguishing cases.
- [Frick and Baldwin comparison](notes/reader-demand-frick-baldwin.md) — state-transition history versus version/field comparison, with current-spec caveats, prefix/snapshot demands and concurrency questions.
- [Time-series lens comparison](notes/reader-demand-time-series.md) — Pacioli, Felt, Dey, Cooper and Grant: units, buckets, signal features, time-zone projection, finite differences and cache dependencies.
- [Burroughs and Hollerith comparison](notes/reader-demand-burroughs-hollerith.md) — source-addressed listing, retry identity, ordering/pagination, sparse time/object grouping and provenance.
- [Queue, plan, process and Regeneration analysis](notes/reader-demand-queue-plan-process-regeneration.md) — proposed Erlang/Gantt/Shewhart joins and baselines, plus qualification requirements for the upstream Regeneration candidate.
- [Adjacent candidate classification](notes/reader-demand-adjacent-candidates.md) — separates possible lens families from Reader-wide provenance, coverage and authority capabilities or method primitives.
- [Lens-demand manifest sketch](notes/lens-demand-manifest-sketch.md) — a research-only declaration shape that separates semantic requirements, serving preferences, common filter vocabulary, method dials and presentation.
- [Manifest evaluation](notes/lens-demand-manifest-evaluation.md) — field-by-field comparison across Bundy, Board, Sessions and Shewhart, plus candidate common result basis and cache invalidation cases.
- [Occurrence-time trace](notes/occurrence-time-trace.md) — decoded round-14 fixture values, candidate event-time calculation, Reader output comparison and unresolved anchor/refusal edge cases.
- [Bundy rule coverage matrix](notes/bundy-rule-coverage-matrix.md) — what the existing experiment tests, what its code currently does, and which method decisions remain open.
- [Boundary evidence and citation pairing](notes/bundy-boundary-evidence-pairing.md) — separates Reader validity, Bundy eligibility and user selection; records cites evidence and unresolved evidence-part rules.
- [Bundy window and open-time semantics](notes/bundy-window-open-time-semantics.md) — separates replay cutoff, half-open report window and evaluation instant, with unresolved endpoint and open-span cases.
- [Bundy actor attribution and handoff filters](notes/bundy-actor-attribution.md) — distinguishes Reader actor from recorder, interval attribution from actor filtering, and overlap from real handoff evidence.
- [Cross-actor cited-end audit](notes/bundy-cross-actor-citation-audit.md) — compares v0.1b same-`c` end semantics with actor and slot equality; records the untested Reader/Bundy boundary.
- [Boundary identity and slot matrix](notes/bundy-boundary-slot-matrix.md) — maps what `cites` and same-`c` do and do not establish across boundary fields, Reader validation and Bundy filtering.
- [Boundary predicate and result basis sketch](notes/bundy-boundary-predicate-sketch.md) — separates Reader replay, Bundy eligibility, cite pairing, selection, measures and presentation, with candidate provenance and dispositions.
- [Boundary predicate walkthrough](notes/bundy-boundary-predicate-walkthrough.md) — hand-applies the stages to the 15-position answer key and audits result coverage and provenance gaps.
- [Disposition delivery tradeoff](notes/bundy-disposition-delivery-tradeoff.md) — compares a full per-position ledger with compact results, streamed pages and queryable provenance across Bundy and other lens families.
- [Coverage denominators](notes/bundy-coverage-denominators.md) — explains the source, Reader, eligibility, pairing, selection and measure denominators using the existing answer key.
- [Measured synthetic fixture shapes](notes/synthetic-fixture-measured-shapes.md) — describes duration and overlap results from the two larger fixtures, with the pre-round-14 time-basis limitation.
- [Coverage status against the current Reader contract](notes/bundy-coverage-contract-status.md) — separates exact structural counts from unsupported time measures and visibility-sensitive source totals.
- [Bundy resource-cost map](notes/bundy-resource-cost-map.md) — traces current memory/time growth and interprets previously recorded local observations without making a scale claim.
- [Bundy incremental dependency map](notes/bundy-incremental-dependency-map.md) — distinguishes append updates, moving windows and evaluation, and invalidation from corrections or visibility changes.
- [Bundy dashboard query-basis walkthrough](notes/bundy-dashboard-query-basis-walkthrough.md) — hand-calculates what changes with a new close, a moving evaluation instant, a wider window and an actor filter.
- [Bundy result status and freshness](notes/bundy-result-status-and-freshness.md) — separates target freshness, scope completeness, visibility, semantic support and per-record disposition.
- [Reader versus Bundy status responsibility](notes/bundy-reader-status-responsibility.md) — maps current Reader evidence to lens-owned eligibility, pairing, selection and measure claims.
- [Bundy saved-view audit](notes/bundy-saved-view-audit.md) — checks reproducibility, method/Reader/spec identity, visibility and the current time mismatch in the existing proposal.
- [Bundy lab synthesis checklist](notes/bundy-lab-synthesis-checklist.md) — groups evidence, owner decisions, Reader dependencies and possible later implementation/verification work.
- [Bundy owner-review worksheet](notes/bundy-owner-review-worksheet.md) — lists high-impact method questions, alternatives, consequences and dependencies with no choices selected.
- [Synthetic timing assumptions](notes/synthetic-timing-assumption-audit.md) — identifies why example times are rounded and which generator distributions are authored rather than empirically calibrated.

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
