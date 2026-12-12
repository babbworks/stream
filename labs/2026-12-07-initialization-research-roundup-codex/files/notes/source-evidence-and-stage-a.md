# Source evidence and Stage A matrix

## Corpus role provenance

The current source set contains 75 lines in `docs/kernel-model/test/corpus.json`.
The legacy encoder in `docs/kernel-model/test/model.py` expands them into 401
facts: one main fact per line plus attached facts from payload keys, `set`,
`legs`, and `use`/`pool`. The updated `role_audit.csv` records source paths for
each role without copying operand values. It distinguishes the entry object
token, payload fields, fixed `ROLE` mappings, and model-generated attachment
rules. It also marks the proposed inherited subject as a candidate-only source.

This audit establishes how the checked-in encoder constructs its AST. It does
not establish the intended STREAM meaning of every field or make the legacy
AST canonical. For example, an attached property created from an ordinary
payload key gets its `kind` from that key name and its `measure` from the
payload value; its missing subject only becomes present under the narrow
candidate attachment rule. The 45 attached `IS` rows carrying `kind+object`
remain unmatched to the proposed `kind+measure` signature.

## Context evidence result

The initialization white paper defines `F` from the intended target
(record/frame or modeled work/world) and `S` from the operand's role
(representation/sign or thing/condition). It requires typed operand evidence
or explicit context and permits ambiguity where inputs do not decide the
answer. The codeable-kernel plan expresses the function in terms of a kind
definition, role values, and log frame, and forbids verb-label or wall-clock
lookup.

The checked-in legacy model does something different: it selects a full
position from a verb/phase table (with a special sensing mapping), then extracts
`F/S/O` from that position. `encode(line)` does not call a type-context
deriver. The `corpus_audit.csv` marks this source per row. Thus the corpus
contains role-construction evidence, but the model supplies no trace that
derives any row's `F/S/O` from those roles. The looked-up bits are evidence of
the old position assignment only. No candidate typed-context mapping is
promoted from these observations.

## Stage A candidate matrix

`operator_matrix.csv` is the complete 4 relation × 2 direction × 2 modality ×
4 phase cross-product. `build_operator_matrix.py` regenerates it. The rows
separate the proposed relation signatures and instant defaults from the
unresolved phase combinations:

- **16 `candidate-instant-default` cells:** the proposed relation/direction
  defaults are placed in either the actual-state or possible/planning
  projection. Possible entries do not mutate actual state or authority.
- **48 `unsupported-open` cells:** begin, end, and sample are not assigned
  relation effects in this probe. The table records the missing phase,
  direction, occurrence-pairing, and observation rules, and leaves state
  unchanged under a candidate `UNSUPPORTED_PHASE` outcome.

The plan says phase is temporal shape and that sample is a point observation,
while also requiring the phase/direction relationship and all operator cells
to be frozen. This matrix exposes the gap without inventing the missing rule.
The 16 rows are proposed defaults, not a frozen evaluator: their domain guards,
evidence and refusal details still need review against examples and source
workloads. Stage A is not complete because 48 cells remain open and even the
instant defaults have open domain policy.

## Source coverage and `TO/out`

`candidate_cell_coverage.csv` enumerates the 64 coordinate combinations and
reports corpus entry counts for the legacy main-position lookup. Thirteen
coordinates have at least one row. These are position lookups, not semantic
proof. Main-fact signature counts are kept separate from attached-fact role
coverage: in particular, the PAY entry's main fact has no complete candidate
signature, while its attached `legs` pair does.

The legacy encoder recognizes a two-leg pair only when there are exactly two
legs, both have the same unit, both use the expected `a/q/u` fields, and their
`Decimal` quantities are exact opposites. It normalizes the negative leg's
account to candidate subject, positive leg account to object, and positive
quantity to measure, and emits `TO` direction bit 1. The probe uses that
source-derived attached fact to test one candidate `TO/out/actual/instant`
transition. The candidate effect is two equal-and-opposite exact decimal
postings, with attribution and an append-only occurrence. A separate possible
projection prevents planned transfer from affecting actual postings.

This one shape does not establish that the source's PAY event settled, that
every `TO` payload uses this convention, or that the source and destination
lie inside a chosen closed book boundary. The probe receives account and unit
catalogs as explicit fixtures; it does not resolve them from authoritative
STREAM definitions. External source/sink, conversion, paired multi-unit
bundles, book identity, recorder authorization, temporal effective dates, and
all other directions/phases remain open. Existing `TO` attached facts from
`use`/`pool` are not treated as transfer pairs: they describe a different
shape whose sign and counterpart rules require separate decisions.

## First-entry readiness candidate

The 5 December initialization paper §8 says a future readiness predicate
must account for seed/rule versions, representable and delimited input,
interpretation, check state or references, results/refusals, durable retention,
and the relationship between construction, initial records, replay, and the
first arbitrary input. It explicitly does not require a kind registry, Books,
external descriptor, CLI, or separate files as abstract premises. Kernel-plan
§§3–6 add the proposed construction/replay/Genesis sequence, canonical AST,
operation rules, authority checks, refusal behavior, and integrity conditions.

`first_entry_readiness.csv` turns these source obligations into eleven
candidate gates with current status and evidence gaps. `readiness.py` checks
that all gate identifiers and assessments are present and applies the
conjunction: every required gate must be marked verified for the assessment to
report `candidate-ready-demonstrated`. It does not inspect the truth of those
statuses or validate evidence references. That limit is deliberate; the
artifact is an auditable assessment instrument, not an implementation
certificate.

The candidate distinguishes three boundaries: a fixed seed/reader, a
constructed and replay-verified knowledge state `K`, and a working log whose
first record is an accepted Genesis establishing state `S`. Only after those
boundaries can the reader be ready to process its first arbitrary entry in the
declared input language. Processing readiness means each submission produces
a deterministic accepted or refused result and the outcome is retained under
the declared retry/replay rules. It does not mean an arbitrary entry must be
accepted, that unknown syntax is meaningful, or that accepted model state is
external-world truth.

For this assessment, all eleven gates are `open` or `partial`; none is
`verified`. The derived result is therefore `not-demonstrated`. That result is
not a claim that the current v1 reader cannot process its own format; it says
this proposed initialization contract has not been demonstrated end to end.
The separate [Genesis audit](genesis-readiness-audit.md) finds that the Rust
v1 initializer's happy path is not matched by a replay-time first-only guard;
the candidate helper currently covers only the single-root lifecycle slice.

## Considerations recorded

- Keep the 4 relation signatures from the proposed kernel plan. They are
  design candidates, not historical facts forced by the current codec.
- Treat `into/out` according to each family, not as global positive/negative
  signs. In particular, `TO into` is object-to-subject and `TO out` is
  subject-to-object in the proposed plan.
- Keep modality separate from evidence quality: possible plans affect a
  planning projection; asserted/measured/estimated quality stays attached to
  evidence and does not follow from the modality bit.
- Treat `sample` as a potentially evidentiary observation, not as a synonym for
  truth, measurement, or a state-changing transfer. The precise relation
  semantics remain open.
- The matrix is generated and tested for coverage, field completeness, and
  explicit unsupported cases. Those checks validate the artifact structure,
  not the truth or approval of its candidate semantics.

## Sources

- [Initialization white paper, §9](../../2026-12-05-initialization-synthesis-and-session-robotics-codex/notes/STREAM-initialization-white-paper.md)
- [Codeable kernel plan, §§2–4 and Stage A](../../../docs/creation/review/12-codeable-unfolding-kernel-plan.md)
- [Legacy encoder](../../../docs/kernel-model/test/model.py)
- [75-row source corpus](../../../docs/kernel-model/test/corpus.json)
