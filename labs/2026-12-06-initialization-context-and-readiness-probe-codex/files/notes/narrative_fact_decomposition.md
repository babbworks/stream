# Decompose named activities into typed facts

## Question

Can review 19's SEND, QUERY, INVOICE, QUOTE, PAY and DRAW examples be treated
as one fact each, or do their actual acts, possible outcomes and later
evidence require separate occurrences?

## Source constraints

- Review 19 §8 explicitly separates QUERY's actually sent question from
  possible incoming information; invoice/quote issuance from a possible
  future resource effect; and a possible effect from actual fulfillment.
  Section 9 describes anticipation, actuation, realization, recording and
  enactment as distinct transformations, and §10 warns that a reference to a
  prior event does not by itself establish causation.
- Plan 12 §2.2 makes context/type coordinates and modality/phase fact-level,
  while `Entry.evidence_refs[]` is entry-level. It separately gives every
  fact a stable address `(log, segment, sequence, fact_index)` in §6.2. It
  does not yet define whether or how an entry-level evidence ref associates
  with one fact when the entry bundles multiple facts.

An entry-level evidence list could intentionally apply to the whole bundle,
but that interpretation is safe only when the contract says so and each
reference supports every included fact. If evidence supports only one fact,
the association must be represented explicitly or the facts must be split
into separately attributable entries.
- Plan 12 §4/§4.1 gives TO a strict paired quantity signature and says
  possible-mode effects must not mutate actual Books. It requires every
  relation/direction/modality/phase cell to define evidence behavior.
- Draft v0.1b has narrower, versioned evidence-link contracts: `anticipates`
  requires model and horizon; `actuates` links a pending/begun intent to a
  reported outcome of the same relation; `realises` links an observation to
  a settlement; and the owner-selected `acknowledges` records a live
  counterparty confirmation that posts nothing. These are evidence for that
  draft, not a general Plan 12 cross-fact link vocabulary.

## Decomposition result

The 14-row [fact crosswalk](../experiments/context_probe/narrative_fact_decomposition.csv)
distinguishes the event from claims about its expected or observed outcome.
It identifies which atoms could fit strict TO only conditionally and which
do not inherently move a conserved quantity. It leaves relation assignment,
coordinates and link types open wherever the source supplies only a named
activity or coordinate label.

The essential distinctions are:

| Narrative | Must be kept separate | Why one coordinate can mislead |
|---|---|---|
| SEND | dispatch; delivery/receipt; recipient-side effect | Sending a message does not prove delivery or that the recipient acted |
| QUERY | request dispatch; expected response; response received | Review 19 assigns a possible incoming coordinate while saying the question itself was sent |
| INVOICE | document issue; asserted obligation; payment expectation; settlement | An invoice does not prove obligation validity or payment; a future due date is not itself possible modality |
| QUOTE | offer issue; acceptance; fulfillment | The offer document is actual even when acceptance/performance is only possible |
| PAY | initiation/instruction; actual settled posting | A request or authorization is not the paired Books effect |
| DRAW | measured resource consumption and its source/sink boundary | A physical/resource effect needs an explicit source, sink, unit and measurement policy to fit TO |

## Candidate composition shape (not a schema)

For a query, a minimally distinguishable semantic trace has these roles:

```text
dispatch: actual request occurrence with stable identity and recipient
expectation: optional possible answer/fulfillment, tied to a declared model
response: actual received answer, tied to the exact request and source
```

Invoice and quote can use the same event/result distinction: document or offer
issuance is an actual act; claimed obligation/offer terms are attributed
claims; payment or fulfillment is another occurrence with its own status and
evidence. If different principals act or event times differ, separate entries
are required unless the contract explicitly supports per-fact recorder,
time, and evidence attribution. A multi-fact entry also needs an unambiguous
mapping from each evidence item to the relevant fact address.

This shape identifies semantic roles only. It does not assert that the links
must be called `anticipates`, `fulfills`, `realises`, `records`, or anything
else. Those names have version-specific rules or remain undeclared in Plan 12.

## Implications for F/S/O and the 128 positions

Coordinates belong to each resulting fact, not to the business narrative as a
whole. A sent query and a possible answer may have different actual/possible
status, fact kind, evidence, target, operand role, and O-relevant principal.
One coordinate cannot be inherited from “QUERY” across all linked facts
without a derivation rule. Similarly, the invoice document's sign role and a
future resource movement's substance role do not establish the F/S of every
associated fact.

This gives a rigorous path to preserve breadth: first specify occurrence
identity and typed links; then derive context and operator effects per fact;
then construct matched O witnesses over the actual admitted fact types. It
also exposes an AST gap: `facts[]` is fact-level but the proposed evidence
refs are only shown as entry-level, so cross-fact evidence attribution must
be explicit before a multi-atom example can become conformance evidence.

## Limits and next obligations

These are source-derived decomposition requirements, not an adopted event
schema or relation mapping. The examples do not establish that all 128
positions are inhabited. Before generating executable cases, choose or
specify: (1) Entry versus Fact evidence-reference granularity; (2) typed
fact-address grammar for cross-fact references; (3) actual versus possible
status per atom; (4) per-fact F/S and O role derivation; (5) application
operation mapping to the four relation families; and (6) authority, refusal,
time, replay, duplicate-delivery and settlement rules. No implementation or
reader was run.
