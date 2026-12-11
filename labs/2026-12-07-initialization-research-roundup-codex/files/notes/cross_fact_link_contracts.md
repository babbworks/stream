# Cross-fact link contracts

## Source finding

Review 19 §10 names distinct relations: `depends_on`, `authorized_by`,
`observes`, `fulfills` and `asserted_cause_of`; it explicitly says a reference
to a prior event does not itself establish physical causation. Review 19 §9
also describes sensing, actuation, anticipation, realization, recording and
enactment as transformations, not coordinate toggles. Its named links are
conceptual requirements, not a Plan 12 schema.

The v0.1b draft and checked-in reader implement a separate, narrower vocabulary:
`records`, `actuates`, `anticipates`, `realises`, `under`, and `acknowledges`.
The reader applies distinct guards and some single-use restrictions; notably
`acknowledges` requires a live establishment and eligible party and posts no
Books effect. Those versioned semantics are evidence that generic links need
contracts, but are not automatically the Plan 12 contract.

The [taxonomy table](../experiments/context_probe/cross_fact_link_taxonomy.csv)
records source/target roles, asserted meaning, non-implications and minimum
guards. It separates at least four categories that a single `refs[]` array
would conflate: evidence support, operational continuation/reporting,
authority basis, and derivation/causation/fulfillment claims.

## Candidate contract shape

For each link type, specify:

1. source and target fact types, relation/mode/phase constraints, and cardinality;
2. address domain: earlier prefix, same Entry, same log, or explicitly external;
3. whether it consumes, settles, supersedes or merely cites its target;
4. required provenance, evidence quality and authority checks;
5. multiplicity, cycle, revocation, correction and duplicate-delivery behavior;
6. outcome for missing, wrong-type, stale, inaccessible or unavailable targets;
7. whether a link asserts a derivation within STREAM, an attributed claim about
   the external world, or only evidence association.

This avoids treating source order as causation and lets a reader distinguish a
claim that an event fulfills an expectation from proof that it did so. Link
semantics can participate in an operator cell's guards/effects, but evidence
attachment itself should not silently alter Books, authority, membership or
causal state.

## Research recommendation

Do not define one generic cross-fact reference relation. Retain a syntactic
reference primitive if useful, but require an explicit typed link label and
contract for every semantic use. Keep evidence attachment orthogonal to
causal, authority, observation, fulfillment and continuation links. Start with
only link types exercised by the selected first executable profile; mark other
link types unsupported until their contracts and independent discriminators
exist.

This recommendation is stronger than A-117's evidence-reference association
analysis: fact-level evidence refs solve attribution scope, but do not provide
the semantics of `depends_on`, `fulfills`, `authorized_by` or `realises`.

## Discriminating examples required

- A payment initiation cites authorization but no settlement exists: valid
  authority basis must not count as fulfillment.
- A forecast has a later matching payment without an explicit realization
  link: the reader must not infer fulfillment from similarity or sequence.
- A receipt observes a dispatch but reports delivery failure: `observes` and
  `fulfills` yield different results.
- Two equal dispatch facts have distinct addresses: a receipt must identify
  which occurrence it reports; content equality alone is insufficient.
- An attestation cites a measurement later revoked or corrected: provenance
  history and claim status must be visible without silently rewriting history.
- An effect cites a grant that was valid at authoring but revoked later:
  prefix-relative authority and historical replay need a declared rule.

These examples specify questions for future vectors, not answers or current
conformance cases.

## Limits

No link schema or names are adopted. The Plan 12 source outline has no link
contract, and v0.1b behavior remains version-specific. No test or reader was
run for this audit. It does not close Stage A, establish causal truth, or pick
which conceptual relations belong in the initial grammar.
