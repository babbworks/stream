# Agent self-observation for lens development

Proposal captured as BQ-24. No recording is enabled by this note.

## Potential value

An explicitly started STREAM recording of lens-development work could supply a real event sequence for Bundy and future lenses: task/session boundaries, tool-call starts and results, file edits, test runs, waits and resumptions. Recording captures the timing and sequence of work we actually do, avoiding the effort of inventing that same activity as synthetic data. It complements synthetic fixtures, which remain valuable because their edge cases and expected answers can be controlled. A real trace is natural but noisy, private and not necessarily representative of other workloads. It could also make project state easier to resume if a later tool can query a concise, authorized history.

## Boundaries

- Record observable actions and declared results at the tool or host boundary. A model's private reasoning is not an available or faithful event stream and should not be inferred or reconstructed.
- Treat prompts, file contents, command output and identifiers as potentially sensitive. Prefer event type, reference, status, timing and content digest; capture full text only under a separate, explicit policy.
- Token counts and quota measurements are separate telemetry. Include them only if the host exposes an authoritative value and its meaning, time window and unit.
- Starting a log does not save tokens by itself. It may reduce repeated context gathering if an authorized summary or lens result replaces rereading, but logging, indexing and querying also consume resources.
- Keep three modes distinct: deterministic replay of recorded event times, paced playback for human observation, and unpaced resource benchmarks. Playback speed must not alter event time; visual pacing is not a load measurement.

## Candidate experiment

Use an explicit opt-in to record a sanitized STREAM development session. Compare Bundy results with a small hand-reviewed event list, then replay the same file in the interactive Reader at several display speeds. Separately run an unpaced workload benchmark that measures Reader and lens CPU, RSS, I/O and latency. Do not use the development trace as a representative factory or multi-machine workload without evidence about its coverage.
