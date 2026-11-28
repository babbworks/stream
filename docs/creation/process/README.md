# STREAM process log

This folder records live investigation steps as they are performed: question,
source inspected, operation run, raw result, inference and next action. Entries
are chronological working records, not retrospective reviews or normative
specifications. Candidate conclusions must point back to observations and keep
stipulations visible.

Probes here are exploratory unless moved into `spec/conformance/` and adopted
through the project's normal design process. They must not silently change the
kernel descriptor or production crates.

| Record | Scope |
|---|---|
| [2026-11-26 · seed boundary](2026-11-26-seed-boundary.md) | Current reader/genesis implementation, minimum-state analysis, staged-activation model, and replay invariant probe |
| [2026-11-27 · finite seed model](2026-11-27-finite-seed-model.md) | Free-term rewrite probe, first 2×2 × crossing enumeration, operation-order gaps, and 128/512 cardinality check |
| [Python activation model](probes/seed_transition_probe.py) | Exploratory model of fixed-reader knowledge, delayed activation, and refusal behavior |
| [Finite seed enumerator](probes/finite_seed_enumerator.py) | Executable syntax and coordinate-count probe; semantic labels remain conventions |
| [Rust replay probe](probes/src/main.rs) | Executable check that the current reader accepts an ordinary entry without genesis |
