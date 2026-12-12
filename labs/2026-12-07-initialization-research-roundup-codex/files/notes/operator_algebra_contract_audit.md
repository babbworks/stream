# Operator algebra contract audit

## Finding

The source material supports four locally meaningful operator candidates, but
does not yet establish one fully typed and closed “common algebra.” Review 08
starts with Boolean forms over an explicit carrier `Ω`; it then adds distinct
structures for IN order, IS valuation, MAY capability, and TO quantity flow.
Plan 12 similarly requires an explicit carrier/equality and lists separate
laws/policies. The [obligation matrix](../experiments/context_probe/operator_algebra_obligations.csv)
records nine layers and their evidence gaps.

Three levels must stay separate:

1. **Term/derivation algebra:** expressions, equations, rewrites, equivalence,
   accessible leaves, derivation order and proof grade.
2. **Typed state operators:** `IN`, `IS`, `MAY`, and `TO` consume different
   operands and update different projections under relation-specific laws.
3. **Encoded coordinate table:** relation/direction/modality/phase chooses a
   candidate operation cell. Enumerating coordinates does not prove that each
   cell is typed, admissible or semantically distinct.

A Boolean distinction algebra can supply form operations and perhaps ground
IN. It does not by itself produce identities, temporal property history,
authority scopes, quantities, units, or cross-fact evidence. Review 08 adds
these structures explicitly; Plan 12 requires their signatures and laws.
The unifying research obligation is therefore typed composition over a shared
identity/address frame, not the assumption that every domain is Boolean.

## Consequences for a strong spec

- Declare the carrier and equality separately for names, entity references,
  forms, occurrences, units, and addresses. Extensional equality of forms must
  not silently collapse distinct event occurrences or stable addresses.
- Give each operator a typed signature, guard, effect/delta, refusal, evidence
  contract, replay consequence, and domain policy. State which laws are
  mathematical requirements and which are application choices.
- Define the state as a typed product (or another explicit construction) and
  specify how each fact changes it. Show whether cross-projection invariants
  are preserved and which operators do not commute.
- Treat “one common state algebra” as a compositionality claim to demonstrate:
  operators share identity and history while retaining distinct sorted state
  components. Do not infer that one primitive set operation explains all four.
- Keep typed cell signatures and operator laws upstream of any proof that all
  encoded positions have a unique, meaningful interpretation.

## Research recommendation

Proceed with the typed product-state reading as a working architecture: share
stable identities, canonical prefix order and provenance, and use specialized
state components for forms/topology, valuations, capabilities and conserved
quantities. This matches the source proposals and avoids a false common-sort
inference. A-123 gives a candidate component scaffold and conditional non-commutation
example, but it remains a hypothesis: no complete state-product type, operator
delta algebra, cross-projection invariant set or full-cell evaluator is
selected or implemented. Compare it with a genuinely unified carrier only if
an explicit typed embedding demonstrates the same laws and observables without
hidden coercions.

This does not select the ontological carrier, identity equality, relation
mapping, temporal model, MAY policy or TO boundary. It narrows what a proof of
“common algebra” must actually show and gives Stage B/D work a finite interface.
