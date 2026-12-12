# Prefix-effective type-map evidence already exists in the candidate replay

## Question

Has the research already implemented and tested versioned context-type lookup
at the entry's historical prefix, or is that still an unbuilt prerequisite?

## Evidence found in the current lab

- `activation.py::active_type_map` chooses the bootstrap map or latest map
  whose activation record is strictly before the fact's address (activation
  at `n` is effective from `n+1`). It rejects malformed and duplicate
  activation addresses and returns ambiguity when there is no active map.
- `replay.py::replay` records an ad hoc prefix history, selects the active map
  at each `FactAtPrefix.address`, finds that fact's `context_type_id`, and
  passes typed evidence plus the selected map version into `derive_context`.
- Tests cover next-address timing, a type-map change from bootstrap to
  activated version, preservation of an earlier fact's context in final
  replay, missing bootstrap knowledge before activation, and a type absent
  from the active map. `notes/activation-prefix-replay.md` records the exact
  six-record transcript and its limits.
- Full candidate suite including these cases passed 100 tests in
  `20261206T111920817766Z`; current runtime source points are the local probe
  files above, not the canonical Rust reader.

## Correction and decision

It is inaccurate to list prefix-effective type-map selection as wholly
unimplemented. A bounded candidate helper and transcript already demonstrate
it under supplied test fixtures. Carry this forward as evidence, then focus
remaining work on connecting the helper to stable candidate-Fact parsing,
canonical definition identity, and real historical reader state.

## Limits still open

- Bootstrap version and bindings are supplied directly to the harness rather
  than read from a specified, content-addressed seed or Segment 0.
- The context-map update is bundled with one attached-IS subject-binding rule
  for tractability; separate map adoption, composition, conflicts, revocation,
  and dependency closure are not defined.
- `FactAtPrefix` supplies one `context_type_id`. This does not yet demonstrate
  how every relation role/type contributes to F/S/O, how multiple typed
  operands combine, or how an entry's `log_frame` is resolved historically.
- Actors are supplied identities, not authenticated principals. The digest
  encoding is local canonical-JSON scaffolding, not a conformance hash.
- The probe is not the canonical STREAM reader and does not bind mappings to
  facts parsed from the 75-entry corpus. Stable child-fact addressing and
  object-key-order handling remain open.

## Next work

Use the existing prefix selection as a component, not a new design assumption.
First define the source-to-`Fact[]` parser and stable fact identity; then
connect each parsed fact's role values and frame to the active versioned
definition. Preserve ambiguous/invalid results and prove that final replay
does not re-evaluate past facts under later maps. Do not claim broader
readiness from the transcript alone.
