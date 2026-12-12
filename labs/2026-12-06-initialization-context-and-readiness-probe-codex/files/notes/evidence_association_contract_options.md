# Evidence association contract options

## Finding

The initialization AST proposal gives coordinates and context per Fact, an Entry-level `evidence_refs[]`, and stable addresses that include `fact_index`. The source does not say whether an Entry reference supports every attached Fact or only the entry as a whole. A-116 demonstrates why this matters: a single narrative can combine dispatch, forecast, response, asserted claim, and settlement, with different actors, times, modalities and supporting records.

This is a specification hole, not evidence that entry-level evidence is invalid. An explicit all-facts rule can be sound where each item supports every atom. The open issue is how the representation prevents unsupported attribution.

## Alternatives

See the [alternatives table](../experiments/context_probe/evidence_association_alternatives.csv).

1. **Entry scope applies to every fact.** Minimal syntax, but requires a strong universal-support validator. It does not work for mixed evidence unless every source supports all facts.
2. **Evidence references live on each fact.** This directly matches fact-level coordinates and permits different sources per atom. Common evidence can be repeated, or represented by a mechanically expanded bundle construct. Current research-favored because the existing model is already fact-addressed, not because it has been selected.
3. **Evidence is represented as typed occurrences.** This makes a document, observation, receipt, or attestation independently addressable and allows typed links. It offers the clearest audit trail but adds a new ontology and must explicitly avoid treating a citation as truth or causal proof.
4. **Combine per-fact refs with bundle refs.** Potentially ergonomic, but only if bundle scope and expansion are explicit. A union or fallback rule that silently broadens support is unsafe.

## Minimum invariants for any choice

- A support reference resolves to a stable fact or evidence address, never to an ambiguous narrative label.
- The addressed item exists in the declared prefix or is explicitly external, and its identity is stable under canonical serialization.
- The contract states whether a reference supports one fact, every fact in an entry, or a separately typed evidence assertion.
- Reference alone does not imply causal derivation, truth, authority, delivery, settlement, or fulfillment.
- Cross-fact links are typed and identify source and target roles. Missing, forward, external, duplicate, revoked, or unavailable targets have deterministic outcomes.
- Evidence sufficiency is relation/profile-specific where the operator law needs it; the parser must not treat syntactic reference presence as semantic proof.
- If canonical reordering changes `fact_index`, address assignment must occur after canonical order is fixed or use content-stable fact identifiers with collision and duplicate semantics specified.

## Research recommendation

Use per-fact evidence association as the base contract, with an optional bundle-evidence shorthand only when expansion to each fact is deterministic and auditable. Keep typed evidence occurrences as a later extension unless the first executable application requires an evidence item to have its own lifecycle (issuance, receipt, supersession, revocation). Regardless of representation, model causal or fulfillment links separately from evidence attachment.

This recommendation depends on exact semantics of Plan 12's existing `evidence_refs[]` and canonicalization rules. It does not amend the plan. Before selecting it, trace AST serialization/canonical ordering and validate at least one mixed-provenance query or invoice composition, including unsupported evidence, missing references and a later response/settlement.

## Limits

This is a contract-options analysis grounded in the initialization outline and A-116; it does not establish that the outline is the latest owner-approved spec, choose a policy, define evidence truth, or close any readiness gate. The exact source text was retained in the archived design inputs inspected for A-116; this lab snapshot's canonical `design/` directory does not include those initialization source documents.
