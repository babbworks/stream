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
| [2026-12-11 · focus and position map](2026-12-11-focus-position-map.md) | Nine focus families × 128 positions, relation-slot candidate roles, mnemonic verb/stem index, and nine narrowly scoped kernel replay probes |
| [2026-12-11 · relation signature probes](2026-12-11-relation-signature-probes.md) | Accepted and refused `is`, `in`, `may`, and `to` traces under sole-owner and two-root GENESIS setups |
| [2026-12-11 · deep relation probes](2026-12-11-deep-relation-probes.md) | Reported-source requirement, targeted boundary authority, bounded delegation with `under`, and pending transfer settlement/reversal under sole-owner and two-root setups |
| [2026-12-11 · focus composer update](2026-12-11-focus-composer-update.md) | Reader options derived from the deep probes; reported `is` is writable, while `in`, `may`, and `to` requirements are exposed as guided paths pending reference-aware forms |
| [Python activation model](probes/seed_transition_probe.py) | Exploratory model of fixed-reader knowledge, delayed activation, and refusal behavior |
| [Finite seed enumerator](probes/finite_seed_enumerator.py) | Executable syntax and coordinate-count probe; semantic labels remain conventions |
| [Rust replay probe](probes/src/main.rs) | Executable check that the current reader accepts an ordinary entry without genesis |
