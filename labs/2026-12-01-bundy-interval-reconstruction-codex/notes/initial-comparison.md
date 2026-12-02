# Initial comparison: three interval approaches

This is an initial analysis, not an approved method or a conformance result. The lab is based on STREAM main at `2e8acae`; the Bundy draft under review is in PR #20 and is not part of that base.

| Question | STREAM Bundy draft | Workwarrior Operations `attempt-actor-wall-unions/v2` | STREAM Rust span fold |
| --- | --- | --- | --- |
| Open run | Report separately with age; exclude from completed totals. | Clip at `as_of` and include in attempt, actor and wall totals. | Retain as a span without an end. |
| Duplicate begin | Report anomaly and exclude ambiguous pairs. | Requires method-specific native transition interpretation; investigate implementation. | Emit `Reopen`, then replace the stored open begin. |
| Pairing | Scoped run identity, defined by reader mapping. | Native attempt identity and validated transitions. | Verb and run when present; otherwise verb, object and actor. |
| Totals | Run, actor union, wall union, peak concurrency. | Attempt, actor union, wall union, peak concurrency. | Span reconstruction; the four Bundy totals are not established by this fold alone. |

## Distinguishing cases to develop

- **Open run:** begin at 10, evaluation at 60, window [0,60). The draft yields completed totals of 0 and an open age of 50; the Operations method can contribute 50 seconds to its totals. Verify each implementation's full inputs before claiming conformance.
- **Duplicate begin:** begins at 0 and 10 for one run, end at 30. The draft excludes the ambiguous pair; the Rust fold reports a reopen and pairs the second begin with the end. Confirm how a method should handle later boundaries after the ambiguity.
- **Prefix and clipping:** begin before the reporting window and end inside it. Selection must not discard the begin before pairing.
- **Equal endpoints:** adjacent intervals must have peak concurrency 1 under half-open semantics.
- **Actor identity and clock basis:** specify what happens if an actor is missing or changes between boundaries, or timestamps are not comparable. Do not infer a valid duration from missing evidence.

## Open decisions

Define the duplicate-begin recovery rule, clock comparability and resolution, actor assignment, behavior when evaluation precedes a begin, zero-length intervals, and whether open-time estimates merit a separate named method. Create address-level input and expected-output fixtures after the reader mapping is explicit.
