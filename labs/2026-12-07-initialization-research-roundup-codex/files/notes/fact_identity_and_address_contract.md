# Fact identity and address contract

## Source requirements

Plan 12 §3.1 requires symbol equality, sequence order and stable log/fact addresses. Section 6.2 locates a Fact by `(log, segment, sequence, fact_index)`. Its §2.2 AST gives an ordered `facts[]` list but does not say whether list order affects semantic evaluation or only canonical representation. Review 19 §10 distinguishes stable occurrence identity from coordinate/address uniqueness and operational distinguishability.

The archived 75-entry legacy corpus audit (A-088) found that reversing JSON object member order changes attached-fact emission order in 73/75 entries, while preserving the fact multiset. Sorted structural keys match for all 75, but the audit does not establish semantic order irrelevance. The candidate structural sorter preserves duplicate multiplicity; identical occurrences still have the same content key and cannot be semantically selected by content alone.

## Contract paths

The [four options](../experiments/context_probe/fact_identity_contract_options.csv) answer different use cases:

- **Explicit ordered `facts[]`:** best direct fit for the AST and stable positional addresses. The spec must define whether order affects fold/evaluation, and how any legacy map is expanded deterministically.
- **Sort expanded facts:** useful only for a representation whose members are declared unordered. It is not safe as a general AST rule until order irrelevance is proven. Identical duplicates retain multiplicity but have no intrinsic identity beyond their assigned positions.
- **Stable child IDs:** needed if references must continue naming an occurrence across reordering, edits, or movement. This is distinct from the required positional address and adds identity lifecycle rules.
- **Legacy emission ordinal:** contradicted as a canonical rule by object-key order sensitivity in the archived corpus.

## Research recommendation

Keep positional addresses as the required location identity. Define the candidate AST `facts[]` as an explicitly ordered canonical sequence, preserving that order in serialization and replay. Specify deterministic, versioned expansion when a legacy source form does not provide a fact array. Do not sort general Facts by content. If use cases require a link to remain attached to one occurrence after reordering or rewriting, add a stable child ID with explicit uniqueness, scope, immutability, copy and amendment rules; otherwise use positional addresses only within an immutable prefix and explicitly accept that insertion can shift later indices.

This separates three contracts that can otherwise be conflated: record order, address/location, and occurrence identity. It is a provisional research recommendation, not Plan 12 adoption. A new spec decision is still required on whether `facts[]` order changes semantic outcomes, whether references target immutable historical addresses or logical occurrences, and how canonical fact ordering interacts with future insertions and edits.

## Consequence for evidence association

Per-Fact evidence references can safely target the Fact they are stored on once the entry's canonical order is fixed. Cross-fact causal/fulfillment links still need target scope and type. Positional addresses resolve exactly in an immutable prefix, but are not durable logical IDs across rewritten entries. Entry-wide evidence refs remain valid only under an explicit universal-support rule. Evidence association alone must not be used to infer child identity.

## Limits

No canonical wire bytes, identity rules, owner decisions, or source edits are made. This recommendation does not decide whether facts are commutative, whether references may point forward or externally, or how revisions preserve logical identity.
