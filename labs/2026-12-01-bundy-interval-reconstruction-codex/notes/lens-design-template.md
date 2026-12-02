# Candidate lens design template

A reusable working checklist being tested in the Bundy lab. It is not an approved standard. A family name groups ideas; each result-changing computation needs an identifiable method and version. Each section should distinguish facts, proposals, unresolved questions, tests and owner decisions.

1. **Purpose and scope:** what can the lens reveal, to whom, and what can it not infer? What are representative historical and underway use cases?
2. **Compatibility and evidence:** supported STREAM version/revision, reader adapter, input profile, replay prefix, addresses, accepted evidence, corrections, refusals and missing information.
3. **Time and identity:** time coordinate, clock comparability, resolution, entity identity, actor versus recorder, ordering and boundaries.
4. **Selection and controls:** shared filters; lens-specific filters and dials; eligibility before reconstruction versus selection after it; presentation-only controls; defaults and invalid combinations.
5. **Method:** exact reconstruction and calculation, arithmetic, units, boundary behavior, anomalies, output schema and provenance. Identify upstream lenses by exact method and version.
6. **Saved and live views:** fixed versus moving cutoff/window, evaluation instant, refresh behavior, freshness, lifecycle and how a saved configuration reproduces its result. Do not equate open recorded work with proven liveness.
7. **Interpretation:** distinguish observed, derived, estimated, incomplete and unsupported results. Separate measurement from claims such as effort, quality or productivity.
8. **Resources and scale:** workload dimensions, expected time and memory complexity, bounded state, incremental updates, sharing, caching, invalidation, eviction, backpressure, limits and failure behavior. Establish correctness against full recomputation; measure on constrained and larger workloads.
9. **Verification and decisions:** fixtures including edge and evidence-gap cases, reference calculation, implementation evidence, benchmark methodology, known limitations, stable question IDs and owner decisions. Preserve prior designs.

## Initial application to Bundy

- **Purpose:** reconstruct and report selected work intervals, open recorded work, overlap and duration measures; do not infer productivity from time alone.
- **Common controls to investigate:** replay cutoff, window, actor, subject, time basis and scope. A dashboard may move some controls; a saved view must state which.
- **Bundy-specific controls to investigate:** completed/open/anomalous status, minimum overlap and grouping. Decide which alter the method result and which affect presentation.
- **Composition to investigate:** a separately defined intensity signal might be aligned with Bundy intervals; define its units, sampling, method identity, input evidence and missing-data behavior first.
- **Resource concerns:** long-running open sets, many actors/windows/viewers, late or corrected records and concurrent refreshes. No computational complexity or performance target has been established yet.
- **Tracked work:** [Bundy lab question register](question-register.md).
