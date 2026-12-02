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
