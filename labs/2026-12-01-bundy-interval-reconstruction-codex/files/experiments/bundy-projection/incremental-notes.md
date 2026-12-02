# Incremental Bundy experiment

This is a candidate Python lab experiment, not an approved Bundy method or a production dashboard. It processes a single journal sequentially through the pinned v0.1b reader and updates an adapter's begin/end pairing state after each accepted entry. On request it clips intervals and computes totals from that state. It does **not** replay prior entries at every snapshot, but it still retains the full underlying reader state and recomputes unions and concurrency from the selected intervals. It is therefore not a bounded-memory or fully incremental aggregate implementation.

## Correctness check

`test_incremental.py` compares the four measures, interval and open-span lists, excluded items, and prefix digest to the separate full-replay path. It covers every position of the small hand case (also with a narrowed actor/window), the first 100 positions and five later positions in the mixed workload, and the first 50 and three later positions in the handoff workload. A further three mixed prefixes use an actor filter. A moving evaluation instant is checked at two hand-case prefixes. These checks share the same reader and aggregation primitives; they are not independent implementations or complete conformance evidence.

Snapshots are allowed only immediately after an accepted journal entry. The adapter detects and blocks atomic batches, refused entries and refusal framing, retirements, reported entries, evidence links, unsupported reversals and continuations, and any non-time framing including a second journal or segment. After a block it refuses all snapshots and further updates; rebuilding or choosing a supported full-reader path is the caller's responsibility. A fallback is not implemented. The explicitly scoped queue-membership withdrawal in the synthetic logs is permitted. A normal end must match actor and subject; mismatch blocks the adapter. Future work must prove these restrictions against the reader and spec, especially corrections, late evidence, clock basis, atomic boundaries and access changes.

## Cost comparison

`compare_incremental.py` checks five handoff prefixes and measures one same-process run of both strategies. Its evidence records elapsed time and `tracemalloc` peak Python allocation, separately from the correctness tests. Full replay reads the file for each query; the incremental path reads its lines once and consumes them through the last prefix. Thus it measures one specific repeated-query workload, not per-entry latency, cold storage, network, UI refresh or concurrent clients. It is not RSS and it does not establish scaling on other machines. The result must be read alongside the recorded run, not as a performance guarantee.

## Remaining design work

- Decide which selector and results are stable method contracts and how to identify the exact reader/spec and immutable input basis.
- Test and specify batch-atomic boundaries, refusal framing, corrections, late arrival and multi-journal order before claiming support.
- Develop truly incremental aggregate/index structures, memory budgets, expiry and safe cache invalidation; compare every optimized result against full replay at the same basis.
- Profile RSS, I/O and CPU, cold and warm; vary actor/open-set sizes, duration, window, result retention and reader counts. Shared caches need identity, access and freshness controls.
- Signals such as event rate are separate measurements. The synthetic progress labels are not validated intensity or productivity evidence.
