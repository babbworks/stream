# Reconcile generic transition and resource-transfer TO

## Scope

This note compares the relation called `TO` in two candidate design layers.
It asks how the spec can support the breadth of SEND, QUERY, DRAW, PAY,
INVOICE and QUOTE examples without treating a transfer glyph as a complete
semantic contract. It does not decide an owner policy or change the operator
matrix.

## Source distinction

- **Generative matrix review 19 §3** gives `TO_tau(S,S')` as a guarded
  transition evaluation. It immediately qualifies paired conserved-resource
  transfer as a STREAM specialization of that broader idea. Review 19 also
  warns that relation families overlap and that each coordinate still needs
  operands, definitions, frame, evidence and an admissibility rule.
- **Codeable kernel plan 12 §4** gives `TO` a specific signature: subject
  account, counterpart, unit and exact quantity. Direction selects the
  posting orientation; internal postings balance per transaction, book and
  unit. External sources, sinks and conversions must be explicit.
- **Plan 12's execution shell** is already generic: `step` applies a selected
  typed operation under active knowledge, checks guards and commits a
  family-specific delta. The typed-transition audit explicitly says shared
  mechanics are not shared meaning.

The issue is therefore one of terminology and layer mapping. The broad
`TO_tau` schema cannot silently be read as the narrower Plan 12 relation
signature, while the narrow signature cannot silently inherit all of review
19's named examples.

## Compared paths

The machine-readable comparison is
`experiments/context_probe/to_scope_alternatives.csv`.

1. **Strict resource TO.** Keep Plan 12's account/unit/quantity law. DRAW can
   inhabit it if it is a typed conserved resource posting. SEND and QUERY
   require another declared operation/fact path or remain uninhabited at
   these coordinates. Books conservation stays precise; the burden shifts to
   mapping the broader codebook/application vocabulary.
2. **Generic transition TO.** Give TO a transition reference and typed state
   input/output. This can express message delivery and information requests,
   but requires a bounded deterministic transition language, exact operation
   identity/version, read/write scope, authority, evidence, projection,
   refusal, atomicity, and invariant-composition rules. Without those, TO
   becomes an unconstrained escape hatch and overlaps IN/IS/MAY.
3. **Transition as meta-level machinery, TO as a family-specific operation.**
   Keep a common `step`/transition evaluator; retain the Plan 12 TO resource
   law; declare additional application operations for communications or
   workflow outcomes with typed projection effects and explicit mappings.
   This fits the existing layer separation, but does not make review 19's
   SEND/QUERY coordinates valid Plan 12 TO cells. They remain coordinate
   hypotheses until a versioned crosswalk is chosen.

The third path is the cleanest current **research interpretation** of the
different source layers because it preserves the specific conservation law
and the broad need for state transitions. It remains a recommendation, not a
decision. If the intended design instead requires every review 19 cell to be
a direct instance of the four Plan 12 relation families, then a generic-TO
profile and stronger type/effect restrictions need explicit owner review.

## Actual event versus possible outcome

Several named cells bundle an act with what may follow:

- `SEND` is an actual dispatch; delivery, receipt and recipient-side
  incorporation may have separate evidence and times.
- `QUERY` is an actual request even when its response is only possible. A
  response later received is a new fact linked to the request.
- `INVOICE` and `QUOTE` are actual documents/acts; payment, obligation
  validity, acceptance or fulfillment may have different statuses.
- `PAY` may describe a directed movement, but accepted request, settlement
  evidence and ledger posting must not be conflated.

One `M` bit cannot safely collapse dispatch, outcome expectation and later
realization unless the entry contract explicitly represents these as linked
facts. Review 19 §8 calls out this decomposition; the current operator
cross-product has not supplied the linked-fact identity, evidence, or
settlement rules.

## Decision-ready discriminators

Before treating the named cells as usable positions, the owner/source needs
to select:

1. whether `TO` means any declared state transition or conserved resource
   movement in the normative kernel;
2. whether the 128 coordinate table promises inhabited operation types or
   only an address space plus a restricted admissibility profile;
3. how SEND/QUERY and document issuance/fulfillment split into typed
   occurrences and actual/possible/realized status;
4. whether application operations live in the same `R` matrix or in a
   profile layer mapped to family-specific kernel effects;
5. which identity, authority, evidence, refusal and replay rule proves each
   resulting transition.

Until selected, keep strict TO's candidate posting rule, generic transition
language, and application examples in distinct evidence rows. This prevents
an implementation shortcut from narrowing the documented goal and prevents
a coordinate label from being mistaken for an executable rule.

## Evidence limits

This is source reconciliation and an alternative comparison. The suggested
third path is a research recommendation, not an owner choice. No application
operation was implemented; no TO or Stage A cell was run; no canonical spec
or decision record changed.
