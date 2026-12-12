# Fact-list ordering contract: source audit

## Question

Do the current design documents establish whether sibling facts in one `Entry.facts[]` are applied in order, or whether their order is semantically irrelevant?

## Evidence checked

- `docs/creation/review/12-codeable-unfolding-kernel-plan.md` §2.2 defines `Entry = (entry_time, recorder, facts[], evidence_refs[])` and says entry time is shared by its facts unless a fact supplies time. It does not state a permutation law or an application order for the list.
- The same document §3.1 requires the seed to fix “sequence order, and stable log/fact addresses”; §6.2 assigns a stable fact address using `(log, segment, sequence, fact_index)`. These make a fact's position address-relevant, but do not say whether `fact_index` follows source order, a canonical sort, or another rule, nor whether fold results are invariant to sibling permutations.
- `docs/creation/review/01-structured-reading.md` describes an entry as bundling a main fact and attached facts at one moment, and describes a “fact loop” that checks and dispatches each fact. It also says canonical facts and append order form the invariant record. It does not define whether the loop's order among facts in one entry changes state.
- `docs/creation/review/03-claims-evidence-questions.md` §3 explicitly asks for the exact hashed object and for fact-address granularity, including whether backward distance counts lines, entries, or facts. This confirms those address and canonicalization details are unresolved questions in the source itself.

## Finding

The source establishes that facts have sequence positions and stable fact addresses as design requirements. It does not establish a semantic law for sibling order, a canonicalization rule for assigning `fact_index`, or a requirement that replay be invariant to permutations within an entry. The distinction between entry/log order and sibling-fact order remains material.

## Consequence for the candidate normalizer

The tested JSON-key-based sorter is evidence that this corpus can be given a deterministic candidate order while preserving value multiplicity and nested-array order. It is not evidence that sorting preserves STREAM semantics. Canonical fact indexes, fact-address references, and replay equivalence remain unproven. Do not promote the sorter to the standard without a normative ordering/fold decision and permutation conformance cases.

## Status

Source-audited; design decision remains open. This note records evidence and does not choose a policy.
