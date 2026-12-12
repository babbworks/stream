# Candidate seed to canonical record interface audit

## Question

Can the candidate eight-form seed transcript be encoded as the entry/fact AST proposed by the codeable kernel plan, with stable addresses and deterministic replay?

## Sources and observations

1. `docs/creation/review/15-candidate-seed-language-and-activation.md` §§2–4 separates fixed machine state (`H_n`, `K_n`, `B_n`, `C_n`) and names eight forms: `relation`, `rule`, `action`, `activate`, `invoke`, `fresh`, `emit`, and `retire`. It specifies some valid locations and lifecycle behavior. §8's eight examples use readable pseudocode. §13 explicitly leaves the smallest canonical bootstrap byte grammar as an open decision and lists a hand-worked canonical transcript as the next design artifact.
2. `docs/creation/review/12-codeable-unfolding-kernel-plan.md` §2.2 separately proposes `Entry = (entry_time, recorder, facts[], evidence_refs[])` and `Fact = (relation, direction, modality, phase, role_mask, role_values, qualifiers)`. Sections 3 and 6 require canonical bootstrap framing, stable log/fact addresses, and addresses of `(log, segment, sequence, fact_index)`; §6.1 says encodings must decode to the same canonical entries.
3. `docs/creation/review/17-conversation-coverage-and-open-obligations.md` lists both a normative bootstrap grammar and a complete canonical bootstrap transcript as missing deliverables. It says the grammar needs tokens/bytes, reference syntax, types, errors, limits and canonicalization; the transcript needs every record, definition address, check, activation, derived state, refusal and seal.
4. The checked-in Rust v1 format is a distinct implementation generation with its own entry grammar and conformance cases. It does not implement the candidate eight-form language and cannot serve as evidence that the new seed's transcript is encodable or replayable.

## Finding

The sources provide two compatible-looking but unjoined abstractions: a semantic entry/fact record shape, and a candidate seed expression language with a proposal/check/affirm/activation lifecycle. They do not specify which forms become entries, which become facts or definition payloads, how multiple effects form one atomic record, how a record references prior definitions and emitted fact occurrences, or how check/refusal/activation outcomes are addressed and hashed. Thus no canonical bootstrap transcript can yet be mechanically encoded and independently replayed from these documents alone.

This is narrower than saying the concepts cannot be mapped. The sources permit a future mapping, but do not choose or establish one. The current v1 reader remains separate and is not a substitute for this contract.

## Required contract surface

Before a candidate transcript can be a conformance artifact, define at minimum:

- the canonical record envelope and relationship between one entry and one or more seed operations;
- the typed payload schema for all eight forms, including reserved machine metadata;
- immutable definition identity, proposal/check/affirmation/activation references, and effective-address rules;
- atomicity boundary for staged effects and what becomes addressable after refusal;
- occurrence identity for equal emitted facts and retirement targets;
- order and address assignment for entries and sibling facts;
- canonical bytes, limits, errors, hash coverage, and prefix replay semantics;
- vectors showing accepted, refused, retried, and activated histories produce the same results in independent readers.

This list is a decomposition of the existing source obligations, not a selected wire format or normative policy.

## Status

Source-audited; interface and grammar remain open. No seed design or implementation choice is made here.

## Later-source qualification: note 16 records

Note 16 supplies one addressed semantic transcript and explicit definition/fact occurrence references, so it partially fills the earlier gap between the eight language forms and a sequence of records. It does not define their mapping into plan 12's canonical `Entry`/`Fact` AST or their exact bytes: note 16 explicitly calls the transcript noncanonical, does not encode a Genesis record, and leaves address/fresh-output/refusal-order and other canonical rules open (§7). It strengthens the semantic record model but does not close the canonical record-interface or conformance gap.
