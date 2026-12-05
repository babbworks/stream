# Bundy reader contract, prefix evidence and composition

Working design, not an adopted specification. Applies to the Python v0.1b experiment and the included fictional fixtures only.

## Prefix trace

For the hand case, positions 4, 6 and 8 begin human, agent and tool activity. At prefix 9, evaluated at second 55, the three are open; their ages are 45, 15 and 5 seconds. At prefix 11, evaluated at second 70, the human and tool intervals are closed by positions 11 and 10, while the agent remains open; completed totals are 70 run-seconds, 70 actor-seconds, 60 wall-seconds and peak 2. At prefix 15, evaluated at second 120, the agent is closed at position 13 and the machine is open from position 12; completed totals are 130, 130, 90 and peak 3.

The test confirms an earlier prefix is unchanged by appending a later framing line: its prefix digest and results remain the same even though the full-file digest changes. The digest is SHA-256 of the prefix's reconstructed UTF-8 lines with LF endings; it is an experiment identity, not a standardized log address or proof of completeness.

Only ordinary single-journal prefixes without batch entries or refusal framing are handled. This conservative restriction avoids inventing observable states inside atomic batches; it does not mean batches or refusals are illegal STREAM. Prefixes stop immediately after the selected position, before any later framing. An evaluation preceding any accepted timestamp in the chosen prefix is rejected. Late knowledge, concurrent journals, clock basis, accepted corrections, and all framing boundaries need further work.

## Proposed separation of responsibilities

- **Reader adapter:** identify exact spec and reader build, input log and prefix, validate/replay with authority and correction rules, preserve accepted record positions, expose eligible begin/end relations and trustworthy time/actor basis. Tell a consumer about refusals or unsupported cases. Do not assume every begin means work.
- **Bundy computation:** use an explicit selector and scope, pair only eligible boundaries, determine closed/open/excluded states, clip after pairing, calculate run time, actor time, wall coverage and concurrency with declared units and arithmetic, and retain evidence addresses. Describe a prefix and evaluation instant separately.
- **View configuration:** choose actors, subjects, window, grouping, status and presentation. Save method identity, parameters and fixed or moving cutoff policy; a saved view or cache is not itself an attributed publication.
- **Consumer/composition:** request an explicit Bundy method and input basis; do not treat a span as proof of ongoing health, productivity or effort. Distinguish complete, open, missing and excluded evidence.

The current experiment implements only the `is`/`activity` selector, actor filter and window, with integer seconds and a single journal. Its interface and unversioned method label are exploratory and its Python internals are not a proposed public API.

## Signal and intensity example

Suppose a separately defined signal lens reports completed tool calls per 60-second bucket, with event selection, prefix, bucket origin and timezone/clock stated. Bundy could provide selected intervals, and a consumer could associate bucket values with their overlap. Questions remain: should count be allocated proportionally, counted by event timestamps, or shown as an unallocated bucket? What does missing instrumentation mean? Which actor owns a shared signal? Those alternatives can yield different results and need explicit formulas and fixtures. Even a well-defined event rate is not automatically human effort, output quality or productivity. The current synthetic progress labels and credits are not validated measurements, and cannot establish intensity.

For reproducibility, a combined result should cite the exact signal and interval methods and versions, both input bases and cutoffs, alignment/window parameters, units, missing-data policy and source references. Shared inputs do not give independent confirmation.

## Caching and incremental candidates

A future cache identity must include at least immutable input/prefix identity and reader/spec revision; exact method and any upstream versions; selector, actor/scope/window, clock and resolution; and evaluation instant for open-age outputs. A moving “now” must not reuse a stale open-age result. Published results and caches are separate concepts.

Incremental state is a candidate optimization, not current behavior. It might maintain open-begin identities, closed interval indexes and time-bucket aggregates. Late/corrected evidence, changed authority or filter rules, changed spec/method, or a different journal-prefix vector can invalidate or require recomputation. Define memory budgets and safe eviction or spill; never return an incomplete computation as exact. For every update, compare against a fresh full replay at the same prefix and parameters, including out-of-order, correction and batch cases when supported. Shared dashboard caches require matching bases and access constraints. No implementation or performance target is approved.

## Resource observation

See the recorded `baseline.py` run in the lab evidence. It measures three warm same-process replays and one Python `tracemalloc` peak for each synthetic file. These are local exploratory observations, not system-wide memory, cold I/O, a scale model, or a performance guarantee. Separate benchmarks should vary actor count, concurrent open sets, record mix, windows, updates and readers, measure RSS and I/O as well as Python allocations, and compare cold and warm runs on constrained machines.

## Reader access modes (candidate)

The interactive Reader is a useful place to inspect entries, state transitions and lens outputs together. It should consume the same reader contract as command-line and headless consumers, rather than becoming the only way a lens can run. A future reader service may expose both (a) a sequential stream of validated entry/refusal events with stable positions and (b) replayed snapshots at an explicit prefix. A lens can choose one-pass processing or snapshot queries while the reader owns the interpretation of headers, authority, corrections and clock basis.

Playback speed is presentation pacing over recorded events. It may make a replay easier to observe, but it does not change recorded occurrence times or measure compute load. A separate deterministic benchmark should vary record count, concurrency, update pattern and reader count without UI pacing. Common filters need stage contracts: a Bundy reporting window is applied after pairing, since a begin before the window can have an end inside it. Any early filter or index pushdown must preserve the same answer as full-prefix replay.

The round-14 probe found that the current reader output does not yet supply Bundy's needed occurrence-time coordinate; it supplies the anchor-based authority time. See the [compatibility finding](../../../../notes/round14-reader-compatibility.md). This is a service-interface requirement to bring back to the reader design, not a lens rule to guess timestamps independently.

## Round 2 (2026-12-02, Muse)

The open questions were worked in `notes/bq-round-2.md`. Two findings
changed the experiment. First, duplicate begins are not ambiguous under
cites pairing: the kernel accepts two begins on one subject, an end
cites one of them by position, and the other stays open — the two cite
orders give different totals (20 s vs 30 s) because they are different
histories. The draft's "exclude ambiguous pairs" rule belongs to
identity pairing (the Rust fold's Reopen), not to this method. Second,
the adapter silently dropped completed zero-length intervals and open
spans outside the window; both are now reported (zero-length as closed
with length 0; an open span outside the window as excluded with a
reason), and a closed interval entirely outside the window is excluded
with a reason. The overlap test for open spans changed from
`evaluation >= lo` to `evaluation > lo`, since at evaluation == lo the
overlap is empty. Output gains a `summary` of closed/open/excluded
counts. Disposition rule: every begin that passes the actor filter lands
in exactly one of `intervals`, `open_spans`, `excluded`. The Bundy actor
is the kernel-derived actor, authority-backed by the 706 grant check; a
begin/end recorded `for` someone else is attributed to them. Reported
(F=1) boundaries are currently included without distinction — pinned by
a test as a known limitation, not yet decided.

## Round 3: per-position refusal handling (2026-12-02, Muse)

A log with a refused entry used to fail the whole projection. Now a
refused entry is reported per position — `{position, code, reason,
digest}` in a new top-level `refused` list — and the rest of the log
still projects. A refused begin is not a selected begin, so it appears
in `refused`, not in `excluded`; a refused end leaves its begin open. A
failed batch refuses every entry with the first failing entry's code.
Prefix replay accepts refusal framing: the refusal line stands in for
the refused entry and advances the prefix counter to its recorded
position. Prefixes inside an atomic batch are still refused. One limit
found while building it: a journaled refusal carries code and digest
only — the reason exists only at submission time, because the refusal
line does not record it. See `notes/bq03-refusals.md`.
