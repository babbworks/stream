# Lens data-access choices

Working framework for BQ-25. These choices are candidates for review, not a STREAM or lens standard.

## Preserve the evidence boundary

The immutable log is the source evidence. A reader validates and replays it under a named spec and reader build. The Register, Books, grants/authority state, in-progress items and indexes are results of that replay. A cache is an implementation aid whose contents may be discarded and rebuilt.

The Reader should make these available as distinct views of the same source, not replace a record with a normalized version. Keep raw entry bytes and source address alongside any derived actor, event time, authority time, accepted/refused status or state transition. Name the rule and basis for every derived field.

The current Rust alpha illustrates the distinction (it is a different log build from the v0.1b Python reader): `stream-log::Log::open_store` replays stored segments and rebuilds entries, an address index, grants and the Register in memory; `stream-books` computes balances and spans as pure folds over that `Log`. This is a useful source/projection split, but `Log` retains all entries and those folds do not establish a checkpoint or cache strategy. Its span pairing method also differs from Bundy's cites-based candidate.

## Select the access path by query

| Access path | Prefer it when | Main cost or risk |
| --- | --- | --- |
| Replay the log from a known start | Research, audit, a new lens method, uncommon queries, or verifying a fast path | Repeated CPU and I/O; loading all history can consume substantial memory |
| Reader replay state at an exact prefix | A lens needs established semantics such as accepted entries, live grants, current Register or Books state | A snapshot can hide history the lens needs; its prefix and reader/spec identity must travel with it |
| Shared derived projection or index | Many consumers repeatedly ask the same stable question, such as current balances or open items | Must update or invalidate correctly on append, correction, refusal, authority change or method change |
| Lens-specific index/cache | One lens has expensive repeated queries, such as intervals by actor and time window | More memory and invalidation logic; must be checked against full replay and safely evicted |

The fastest access path that preserves the requested semantics is a candidate. Simpler direct replay is the reference result until an optimized path demonstrates equivalence.

A practical choice sequence is: (1) identify the exact evidence and history the result needs; (2) check whether an existing replay projection preserves all of it and its provenance; (3) if yes, compare its freshness and update/invalidation cost with a direct replay; (4) choose a cache only when repeated use justifies its memory and invalidation burden; (5) keep full replay as the comparison oracle. If any premise is unknown, use the clearer direct path while recording the gap.

## Bundy example

Bundy needs the history of eligible begins and ends, their exact pairing, actor/subject, occurrence time, and the chosen prefix. A current Register or Books balance does not contain enough information to reconstruct those intervals. A full replay is the baseline. Once the reader exposes trustworthy occurrence time, it could maintain an interval projection that retains begin/end source addresses, open and excluded dispositions, and refusal information. Bundy could query that projection by actor or time window while the reader keeps the source and replay basis available.

An interval cache must not discard begins before the visible window: a begin before the window may pair with an end inside it. It must identify the input log or log set, per-log prefix digest, spec and reader build, selected evidence part, Bundy method version, and any selector/filter parameters. Moving evaluation time must invalidate open-age values. Append may extend a compatible prefix; corrections, changed authority, changed mapping, or a reader/spec update require recomputation wherever they can change the projection.

## Operational rules to test

- Never let a lens invent acceptance, actor attribution, time or correction semantics from raw bytes. It may request raw entries, but validation and interpretation remain explicitly identified.
- Keep eligibility, selection and presentation filters at declared stages. A window applied before interval pairing can remove a begin needed by Bundy.
- Distinguish a fresh exact result from partial, stale, unsupported or unavailable cache state. If a budget is exceeded, report the covered prefix and status; do not label truncation as exact.
- Cache identity includes all result-changing inputs, not just the filename: log identity and prefix, spec/reader, method, evidence part, time basis and evaluation, plus query parameters.
- Benchmark full replay, warm/cold projection lookup, cache update/invalidation, memory and I/O separately. Playback pacing is a display feature, not a performance measurement.

## Questions left open

Which projections are common Reader outputs, which belong to a lens, and which are merely disposable caches? What corrections can arrive after a checkpoint? Which outputs can be incrementally updated, and which require replay? What memory budgets and retention rules apply to one machine versus many logs and dashboards? BQ-25 tracks the first comparison using Bundy.
