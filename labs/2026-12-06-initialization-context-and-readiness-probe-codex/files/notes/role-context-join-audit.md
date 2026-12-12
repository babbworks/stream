# Role provenance does not yet derive context

## Question

Does the checked-in corpus and its role provenance audit provide enough
evidence to derive the candidate frame/world (`F`), sign/substance (`S`), and
self/other (`O`) context coordinates instead of retaining them explicitly?

## Evidence

- `corpus_audit.csv` covers all 75 source lines. Its `F_lookup`, `S_lookup`,
  and `O_lookup` values come from the seven-bit verb/phase position table for
  65 lines, or the special sensing mapping for 10. All 75 rows say
  `lookup-only; role derivation not implemented`; no typed context fields are
  consumed. JSON-semantic round-trip is 75/75; byte-exact round-trip is 74/75
  because of the intentionally noncanonical fixture.
- `role_audit.csv` expands those lines into 401 model facts: 75 main and 326
  attached. Their relation counts are 75 `IN`, 207 `IS`, 84 `MAY`, and 35
  `TO`. Role origins are traced to payload paths, the entry object token,
  fixed `ROLE` constants, model expansion rules, the candidate-only attachment
  subject rule, or explicit absence. These are encoder provenance, not a
  trusted type map or a proof of the proposed relation signatures.
- Twenty-two facts have complete required roles with no candidate inheritance.
  The candidate rule adds a subject to 175 attached `IS` key/set facts, for
  152 complete signatures. Forty-five attached `IS` facts still have
  `kind+object`, not the candidate `kind+measure`: 42 use payload `kind`, and
  3 use payload `ref` (the model's `supersedes` constant). The candidate rule
  does not resolve those distinctions.
- The model obtains all 75 main directions from the verb/phase position. For
  313 of 326 attached facts, direction falls back to that main lookup; 13
  attached facts carry a model expansion literal. Neither path shows how the
  direction bit follows from typed operand evidence.
- The white paper's `F/S` inference requires stable, unambiguous operand types
  with target and operand-role fields. The checked-in corpus audit has no such
  input fields, type-map version, or activation trace. The self/other note
  still has four competing anchor/role readings and no selected relation-wide
  function for `O`.

## Alternatives considered

1. Treat the legacy position lookup as a derivation. This would be circular:
   the coordinate is read from the position table, not derived from type or
   role evidence.
2. Infer `F/S` from activated typed evidence and derive `O` from an explicit,
   historically valid agency boundary. Those inputs and semantics must first
   be specified; missing or conflicting evidence must stay unresolved.
3. Retain full context coordinates explicitly in the reference AST until a
   stable, versioned derivation is proved. This is currently the only option
   that does not invent a source for the missing evidence.

## Decision

Do not join the candidate `F/S/O` values to subject/object/kind/measure by
positional intuition, and do not mark Stage C complete. Keep the existing
75-row context lookup audit and 401-row role provenance audit distinct. The
candidate subject inheritance for attached `IS` key/set facts is still only a
scoped serialization hypothesis; it supplies one role but does not provide
type, agency-boundary, or `F/S/O` evidence.

## Next falsifiable work

1. The candidate AST specifies context per `Fact`; now define how each legacy
   source entry is parsed into the candidate `facts[]` AST. The v1 model's 401
   facts are useful encoder provenance, not yet a canonical v2 expansion map.
   The order audit shows their emission ordinal changes for 73/75 entries
   under semantically neutral JSON object-key reordering; see
   `source-entry-fact-order-audit.md`.
2. Specify the seed/type-map source, version, and effective-prefix lookup for
   typed target/operand-role evidence, including explicit, missing, conflict,
   and unknown cases.
3. Specify the `O` anchor and selected operand separately for each relation
   family; test delegated, internal transfer with external recorder,
   external-to-external, multiple-boundary, and unknown-historical-membership
   counterexamples already listed in `self-other-alternatives.md`.
4. Once parsing and type/anchor evidence are explicit, build the crosswalk at
   candidate-Fact granularity, retain source-entry identity, and record
   derivation inputs, trace, full coordinate, and unresolved outcome. Do not
   infer context from verb labels, the legacy coordinate, or current state
   when historical definitions are unavailable.

## Limits

This audit establishes what the current corpus and checked-in encoder record.
It cannot prove that no external type map exists, decide intended STREAM
semantics, or establish that explicit coordinates are the final wire format.
The correct claim is narrower: the existing evidence does not yet demonstrate
total, unambiguous context derivation or lossless omission of context bits.
