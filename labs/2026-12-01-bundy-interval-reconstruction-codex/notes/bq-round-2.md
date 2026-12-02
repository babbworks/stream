# Bundy questions, round 2 (worked 2026-12-02, by Muse)

A second pass over the lab's question register (BQ-01–BQ-22). Every answer
below is a **proposal with evidence**, not a decision: nothing here adopts a
method, changes a version, or sets a state. Where the register said Open,
the status moves to Exploring when the round produced evidence and a stated
proposal; Resolved still needs an evidenced answer **plus** the owner's
decision where it changes a version or a state.

Evidence key: `spec` = `spec/versions/v0.1b.md` at base 2e8acae;
`reader` = `reader/python/stream01b/kernel.py` (r2-era, same base);
`rust` = `crates/stream-books/src/lib.rs`, `spans`;
`ops` = Workwarrior `dev/schemas/lens-mathematics-v1.md` on branch
`master` (note: the lens register's `[ops]` link says `main` and 404s;
the file exists on `master` — fixed on the branch this round);
`probe` = a scratch run against the reader and the Bundy adapter in this
round (kept as tests where the finding is pinned, see below);
`test` = a recorded lab test run.

## Meaning and evidence

### BQ-01 — Which STREAM acts and subjects qualify as work for a Bundy query?
Status: Open → **Exploring**.

Evidence: the experiment selects `is` entries with body property
`activity` only (`bundy.py`, `project`). The spec gives begin/end phases
to all four relations (§5.7): an `in` begin opens a membership interval,
a `may` begin opens a pending grant, a `to` begin opens a pending
transfer. None of those is work by itself.

Proposal: the first method keeps `is`/activity. Extension is by
per-relation selectors registered in the method, not by widening the one
selector silently. `in`-membership intervals are a separate candidate
method (Board-adjacent: who is inside what, for how long), not Bundy.
What decides it: the owner picks the selector set; a second selector
(`in`) is tested as a variant before it is added.

### BQ-02 — How are begin and end paired and scoped for each supported spec?
Status: Exploring (proposal stated, not resolved).

Evidence: the kernel's end rule (spec §5.5, reader line ~680) — an end
cites an open in-progress begin with the same position `c`, else refusal
603. The adapter pairs by the reader-resolved `cites` target
(`bundy.py`, `ends[item.target]`). Probe: two begins on one subject are
both accepted; an end citing one pairs exactly that one (see BQ-06).

Proposal: pair by the reader-resolved cites target; scope is one journal
prefix. Identity pairing (verb, object, actor — the Rust fold's rule) is
for logs without cites links only, and is a different method, not a
fallback inside this one. Next: generalize the selector beyond
`is`/activity (BQ-01) using the same cites mechanism; test one
`in`-membership pair.

### BQ-03 — How do replay prefix, corrections, refusals and `retire` affect eligible boundaries?
Status: Exploring.

Evidence:
- `retire` works and the adapter already handles it: a retired begin is
  excluded with reason and state `retired` (test
  `test_retired_begin_is_excluded`, probe 3).
- Refusal framing poisons the whole projection: one refused entry
  anywhere makes the adapter refuse the log (`bundy.py`, `refused` check;
  probe 2/3 hit this when a 603/705 end was journaled). A delta-overflow
  refusal (302, probe 4) does the same.
- Reported entries are silently included: an F=1 (`src` present)
  begin/end pair yields an ordinary 20 s interval (test
  `test_reported_boundaries_are_included_today`, probe 5). The adapter
  does not distinguish the observed part from the authoritative part.
- Corrections: the spec has no correction primitive besides undo
  (D=1, cites), `retire`, and `adjust` on a `records` link (§4.1, §5.5).
  A `records` link (610/611) promotes an observed entry into the
  authoritative part, but the adapter never looks at it.

Proposal: (a) retire stays as handled. (b) Refusals move to per-position
handling: a refused begin/end is excluded with its reason and code, not
a whole-log failure — an adapter change with a 302-overflow fixture,
next round. (c) Basis part: the method reads the authoritative part by
default; observed entries need their own method identity; a `records`
link makes the promoted entry count from its recording position, not
from the observation. Next: implement (b); test the `records` promotion
path explicitly.

### BQ-04 — Which clock, resolution and comparability rules apply?
Status: Open → **Exploring**.

Evidence: the reader accepts time units matching `([0-9]+)(ms|s|min|h)`
(`time_unit_seconds`); GENESIS carries `time-unit` and `tz`, but the
reader does no local-time conversion. Probe 4: a `100ms` log replays
(begin +0.5 s, end +2.0 s) and the adapter refuses it — "this experiment
supports integer-second clocks only". A delta over the 14-bit cap is
refusal 302, journaled. A backwards anchor is a log error, 203 (spec
§2.1; reader ~281). Anchors-only time is now decided (F3, round 14), so
the clock moves only on anchors.

Proposal: the method declares its resolution as the GENESIS time-unit
and does exact Decimal arithmetic in that unit; results state the unit
and the tz basis. Incomparable clocks (two logs, different units/tz, no
anchor mapping) produce no exact duration — the pair is excluded with a
reason. Cooper (local-time projection) needs tz plus DST rules as
explicit inputs, not as reader defaults. Next: a Decimal-time adapter
variant on the 100 ms fixture; then a two-log incomparable-clock
fixture.

### BQ-05 — How is the actor chosen when `rec` and `for` differ, an actor is missing, or boundaries disagree?
Status: Open → **Exploring**.

Evidence: actor is `for`, else `rec` (spec §5.2). A recorder who writes
for someone else needs a `record` grant over that actor (706,
`_guard_rights`); a `may` grant births the actor as a known principal.
Probe 2: after the grant, a begin/end recorded `for=actor:two` is
accepted and the interval is attributed to `actor:two`, not the
recorder (test `test_actor_is_the_for_not_the_recorder`). A begin/end
actor mismatch is refused by the kernel twice over: 603, because the O
bit follows ownership and changes `c` (probe 2), and 705, because the
ending actor needs authority over the subject (probe 3). The one live
route to a mismatch is two actors both holding authority over a shared
subject (e.g. two roots) — not exhibited yet.

Proposal: the Bundy actor is the kernel-derived actor, and it is
authority-backed, not free text. A missing actor cannot occur for an
accepted entry (`rec` is required, 403); an unknown actor is a refused
entry, not a Bundy question. A begin/end mismatch stays excluded with a
reason in the adapter — defense in depth, near-unreachable in practice.
Next: a two-roots fixture exhibiting a live mismatch and its exclusion.

### BQ-06 — How do duplicate starts, orphan ends, negative and zero durations recover?
Status: Exploring (rule proposed, not decided).

Evidence: the kernel accepts duplicate begins — two begins on one
subject are two live in-progress items (probe 1). Under cites pairing
there is no ambiguity: an end citing the second begin closes [10,30)
(20 s) and leaves the first open (age 120); an end citing the first
closes [0,30) (30 s) and leaves the second open (age 110). Different
histories, different totals, both correct (test
`test_duplicate_begin_pairs_by_cites`). The Rust fold's Reopen anomaly
(replace the stored open begin) is a property of identity pairing, not
of the log. Orphan ends cannot occur in a valid v0.1b log: an end citing
nothing live is refused 603. Negative durations cannot occur either:
time never goes backwards in a replay (anchors 203, deltas
non-negative); the adapter's negative-duration exclusion is defense in
depth. Zero-length intervals were silently dropped — begin and end at
the same instant produced no interval, no open span, no exclusion
(probe 1). Fixed this round: a zero-length interval is closed with
length 0 (test `test_zero_length_interval_is_closed`); it contributes 0
to every total and cannot raise the peak, because the half-open sweep
sorts the end before the begin at one instant.

Proposal: cites pairing; duplicate begins are two in-progress items;
zero-length intervals are closed with length 0. The draft's "exclude
ambiguous pairs" rule is unnecessary under cites pairing and survives
only as the identity-pairing variant's rule, under its own method id.
What decides it: the owner confirms the zero-length rule (it changes
reported output for a real input).

### BQ-07 — How are open spans reported, including evaluation before begin and later arrival of an end?
Status: Exploring.

Evidence: evaluation before a begin is already excluded with a reason;
evaluation exactly at a begin reports an open span of age 0 (probe 5).
An open span whose `[begin, evaluation)` does not overlap the window
was silently dropped (probe 5: evaluation before the window, window
before the begin — both `open: [], excluded: []`). Fixed this round:
it is now excluded with a reason (test
`test_open_span_outside_window_is_excluded_not_dropped`), and the
overlap rule is `[begin, evaluation)` overlaps the window. A later end
converts open to closed on re-query (prefix 11 → 15; test
`test_late_end_changes_full_result_not_prefix`).

Proposal: an open span is reported iff `[begin, evaluation)` overlaps
the window and evaluation ≥ begin; otherwise it is excluded with a
reason. Next: the dashboard states (open vs stale) in BQ-09.

### BQ-08 — How are incomplete logs, missing boundaries and unknown time presented without implying certainty?
Status: Open → **Exploring**.

Evidence: exact arithmetic does not make recorded evidence complete
(design-notes). This round found silent drops in three places
(zero-length closed, open-outside-window, and the refusal-poisoned log)
and fixed two of them in the adapter. The output now carries a
`summary` of closed/open/excluded counts, and the disposition rule is:
every begin that passes the actor filter lands in exactly one of
`intervals`, `open_spans`, `excluded`.

Proposal — result-status vocabulary: every result carries its basis
(log sha, prefix sha, last position, method, time unit, evaluation) and
the per-begin disposition; a completeness statement reads "exact over
the replayed prefix; says nothing about unrecorded work". A prefix with
no anchor yet (all times unknown) is `unsupported` with a reason, never
a zero result. Next: implement the no-anchor case as an explicit error
with a test; the owner confirms the vocabulary.

## Live use, selection and composition

### BQ-09 — How can a dashboard show actors and agents with work underway at a chosen replay cutoff?
Status: Exploring.

Evidence: open spans already carry the begin address and the age at the
evaluation instant (hand case: machine, age 40 at 120). The Operations
Board method (`open-attempts/v2`) adds heartbeat age — as_of minus the
last recorded heartbeat — and states plainly that age is not proof of
liveness. No heartbeat event exists in the v0.1b fixtures.

Proposal: the dashboard result is the open-spans list plus the prefix
digest and the evaluation instant; staleness is shown, never hidden. A
heartbeat needs an event definition before Board can be built —
candidate: a sample-phase `is` entry with a heartbeat property, or any
accepted entry by the actor as weak liveness (explicitly weak). Open
work never establishes liveness, health, or productive work. Next:
define the heartbeat event in a fixture and sketch Board against it.

### BQ-10 — How should live refresh, historical prefixes, late evidence and explicit evaluation time interact?
Status: Exploring.

Evidence: the prefix digest pins a result — appending a framing line
leaves the prefix-11 result unchanged (existing test). A late end
changes the full result and not the pinned one (new test this round:
appending the machine end leaves prefix 15 at 130/130/90/3 with the
machine open, while the full log gains interval (12,16) at 166/166/106/3
— the appended end lands at T0+116 because time only moves forward).
Multi-journal cutoffs are untested.

Proposal: results cite the prefix digest and the evaluation instant;
refresh is a new query, never a mutation of a published result. Next:
multi-journal cutoffs (a vector of prefix digests, one per journal).

### BQ-11 — Which common filters and Bundy-specific controls belong to the query?
Status: Exploring.

Evidence: the adapter implements the actor filter after pairing and
window clipping after pairing (existing test). The control taxonomy the
lab now uses: eligibility controls act before reconstruction (selector,
prefix, time basis); selection controls act after pairing (actor,
subject, window, status); presentation controls change nothing in the
result (grouping, order). The actor filter is a selection control,
which is why actor-filtered begins are not in `excluded` — exclusion is
for eligibility failures, not for selection.

Proposal: record the taxonomy in the lens design template (§4) and keep
it. Bundy-specific candidates — a status filter and a minimum overlap —
are proposals, not implemented. Next: implement the status filter as
the first Bundy-specific control.

### BQ-12 — How can a user save a narrowed lens and reproduce it?
Status: Open → **Exploring**.

Evidence: no saved-view format existed; design-notes listed what one
needs. Worked example this round: `notes/saved-view-example.json`
describes the hand case at prefix 15 — method id, spec version and
reader, input (log sha + prefix digest), window, a fixed evaluation
instant, and the actor filter.

Proposal: a saved view is that descriptor, and it must state whether
its cutoff is fixed or moving. A moving "now" must never reuse a stale
open-age result — it re-queries. A saved view is not a publication;
publishing it is a separate recorded act. What decides it: the owner
confirms the descriptor fields; then a validator is the next build.

### BQ-13 — What would "intensity" measure, and does it require composition with another lens?
Status: Exploring.

Evidence — a worked composition on the hand case (reader items, this
round): bucket [T0,T0+60) holds 8 entries and Bundy run-overlap of 80 s
(human 50 + agent 20 + tool 10); bucket [T0+60,T0+120) holds 6 entries
and run-overlap of 50 s (human 10 + agent 40; the open machine run is
not in run totals). Count and time measure different things, and 3 of
the 8 bucket-1 entries are non-activity (boundary, parent ×2), so
eligibility changes the count before any rate is computed. The
Operations Dey method (`rate-type-entropy-features/v2`) defines the
signal side exactly: 300 s bins, n, rate n/300, richness, Shannon H,
evenness — descriptive features, not a validated model of work.

Proposal: intensity is a separately defined signal (Dey rate) aligned
with Bundy intervals, never a Bundy output on its own. The alignment
must name one of three options — proportional to overlap, by event
timestamp, or unallocated bucket — and event rate is not effort,
quality, or productivity. Next: build the Dey+Bundy worked example on
the mixed workload with one allocation named.

### BQ-14 — How should lens dependencies and combined results identify methods, evidence, gaps and incompatible time bases?
Status: Open → **Exploring**.

Evidence: the Operations document states it plainly — "their agreement
is not independent confirmation when they share inputs" — and the
design-notes composition section says the same for Bundy. The BQ-13
numbers are the first worked instance of two lenses over one basis.

Proposal — a composition record cites: the exact upstream method and
version for each lens, each input basis (prefix digest), the alignment
and window parameters, units, the missing-data policy, and source
references; shared inputs are labeled as shared. Next: write one such
record for Dey+Bundy on the hand case.

## Scaling and operations

### BQ-15 — What are the time, memory and I/O costs as records, open intervals, actors, machines, windows and dashboard viewers grow?
Status: Exploring.

Evidence — baseline refreshed this round (recorded run
20261202T071103931450Z, warm same-process, tracemalloc peak, Python
3.12.3): hand, 15 positions, 0.0023 s median, 77 KB; handoffs, 2,327
positions, 0.21 s, 10.6 MB; mixed, 9,108 positions, 0.86 s, 41 MB.
Full replay loads everything, so cost grows with the log; the mixed
numbers are Python allocations, not RSS, and say nothing about cold
I/O or concurrency.

Proposal: the next measurement varies actors (1 → 100), open-set size,
duration mix, and windows, and reports wall latency cold and warm, RSS
peak, and I/O bytes — machine count alone is not a workload model.
Next: a 100k-entry tier to see where the linear growth bends, if it does.

### BQ-16 — Which state can be updated incrementally and how do late data, corrections or a different prefix invalidate it?
Status: Exploring.

Evidence: the restricted adapter matches full replay at every small-case
position and sampled larger prefixes (existing tests); it blocks
batches, refusals, retirements, and more, and it retains the full
reader state — it is not bounded memory. Note the Rust fold is not an
oracle for cites pairing: it pairs by identity, so it cannot confirm a
cites-paired result. An oracle must implement the same cites rule
independently (a second language, or hand-worked fixtures).

Proposal — extension order: batch boundaries first, then corrections,
then late evidence, then an independent oracle. The batch case has a
principled answer already: a batch commits atomically (spec §2.4), so a
prefix inside a batch is not observable and the adapter is right to
refuse it; the extension is to allow prefixes exactly at batch
boundaries. Next: batch-boundary support.

### BQ-17 — What may be cached, shared, evicted or recomputed without changing the answer?
Status: Exploring.

Evidence: the cache-identity list already in design-notes (prefix
identity, reader/spec revision, method, selector, window, clock,
evaluation instant).

Proposal: the cache key is exactly that list; a moving evaluation never
reuses an open-age result; eviction is LRU with an explicit budget, and
an evicted result is recomputed, never served stale as exact. Shared
caches need matching bases and access boundaries (BQ-19). Next:
implement the key as a function with a stale-hit test.

### BQ-18 — How should constrained readers bound memory and handle resource exhaustion or partial results?
Status: Open → **Exploring**.

Evidence: no budgets exist anywhere in the experiment; the register
already rules that silent truncation is not an exact result.

Proposal: explicit budgets (max entries replayed, max open set, max
memory) plus a result status in {complete, partial, unsupported} with a
reason and the prefix actually covered. A partial result states the
boundary where work stopped; a truncated computation is never served as
exact. Next: implement a max-prefix budget in the adapter with a
partial-result test.

### BQ-19 — How should multiple dashboards reuse work, throttle refresh and avoid contention without hiding staleness?
Status: Open → **Exploring**.

Evidence: none in-lab; design-notes name shared intermediate state and
coalescing as candidates.

Proposal: shared intermediate state is keyed by the BQ-17 cache key;
refresh is coalesced with freshness timestamps; a dashboard may only
reuse state for a prefix it is authorized to read — access boundaries
are part of the key, not an afterthought; staleness is always shown
(evaluation instant and prefix digest on every result). Next: measure
concurrent refresh — two dashboards, one basis — which is still untested.

### BQ-20 — What benchmark and correctness evidence are needed for one device through hundreds of machines?
Status: Open → **Exploring**.

Evidence: two synthetic workloads exist (hand 15, handoff 2,327, mixed
9,108 entries) and the baseline measures warm latency plus tracemalloc
only.

Proposal — the benchmark suite: tiers (15 / 2,327 / 9,108 / 100k),
distributions (actors, open-set size, duration mix, failure rate),
metrics (wall latency cold and warm, RSS peak, I/O bytes, correctness
against full replay at every sampled prefix), and the oracle
requirement from BQ-16. Next: generate the 100k tier and run the suite
once for baseline numbers.

## Reusable lens design practice

### BQ-21 — Which design questions and controls generalize across lenses, and which are method-specific?
Status: Exploring.

Evidence: the template was applied to Bundy (filled instance:
`notes/bundy-method-record.md`, this round) and sketched against Board
(BQ-09). The sketch holds up except at template §2
(compatibility/evidence): Board fails there today because no heartbeat
event is defined in v0.1b.

Proposal: the template survives first contact with a second lens; the
Board test is the standing check, blocked on the heartbeat definition.
Next: define the heartbeat, then fill the Board template.

### BQ-22 — How should a reader record method versions, dependencies, parameters, evidence and conformance?
Status: Open → **Exploring**.

Evidence: the lens register proposes explicit compatibility and
versioned methods; no filled instance existed before this round.

Proposal: `notes/bundy-method-record.md` is the first filled instance —
the experimental method `experimental-bundy-is-activity (unversioned)`
plus the round-2 rules as candidate version 0.1, with its fixtures (hand
answer key, mixed/handoff counts), its reader (reader/python at base
2e8acae, 24-vector conformance), and its open decisions listed. The
method-versioning path itself (a `spec/lenses/bundy/` record vs lab
notes) is for the owner to confirm. Next: that confirmation, then the
first versioned method record.

## Round-2 changes to the experiment

- `bundy.py`: zero-length intervals are closed with length 0 (was:
  silently dropped); a closed interval entirely outside the window is
  excluded with a reason (was: silently dropped); an open span whose
  `[begin, evaluation)` does not overlap the window is excluded with a
  reason (was: silently dropped; the overlap test also changed from
  `evaluation >= lo` to `evaluation > lo`, since at evaluation == lo the
  overlap is empty); output gains a `summary` of closed/open/excluded
  counts. Disposition rule: every begin that passes the actor filter
  lands in exactly one of `intervals`, `open_spans`, `excluded`.
- Tests: 7 new tests in `test_bundy.py` (duplicate begins both cite
  orders, zero-length, `for`-actor attribution, retire, reported
  boundaries pinned as current behavior, open-outside-window, late end
  vs pinned prefix). Suite is 21 tests, all passing (recorded run
  20261202T071044586445Z).
- Baseline refreshed (BQ-15): recorded run 20261202T071103931450Z.
- Branch fix, not lab content: the lens register's `[ops]` link said
  `main` and 404s; Workwarrior's default branch is `master`. Fixed to
  `master` in `spec/lenses/README.md`.

## What is still the owner's

The zero-length rule (it changes reported output); the selector set
(BQ-01); the basis-part declaration (BQ-03c); the saved-view descriptor
fields (BQ-12); the method-versioning path (BQ-22); and every status
move from Exploring to Resolved. Nothing in this round decides any of
those.
