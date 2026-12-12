# One Stage A transition: `IS.into.actual.instant`

## Source case

The legacy corpus pack group contains a `CREATE` declaration for `unit:s`
with a `dimension` property. The model expands it as attached fact 3 in corpus
row 48: relation `IS`, kind and measure roles present, subject absent in the
expanded fact. The proposed attachment rule binds that subject to the enclosing
entry object, `unit:s`. The provenance audit records this path without storing
the operand values in its CSV.

This is a concrete source-shaped case for the candidate `IS` signature. The
legacy encoder's verb position and payload expansion are not proof that the
proposed semantics are canonical. The current model does not supply `F/S/O`
context derivation for the claim. The probe selects the `into/actual/instant`
cell explicitly; it does not claim that the legacy `CREATE` position proves
the proposed direction or modality interpretation.

## Candidate transition contract

Apply only `IS/into/instant`, with either `actual` or `possible` modality:

1. Require a unique occurrence identity, source reference, recorder, resolved
   subject and kind, a string value under the probe's supported value type,
   and an explicit, versioned kind policy naming that exact kind.
2. Preserve the claim as an attributed occurrence. Never overwrite or delete
   earlier claims. Keep actual and possible claims in separate projections.
3. Use the kind policy's single/multiple cardinality. For single-valued kinds,
   the caller must explicitly choose to expose conflicts or refuse conflicting
   values. When cardinality is unknown, a first claim can be appended, but a
   later differing value returns `Ambiguous` without changing state.
4. Treat unsupported direction/phase/relation combinations as unsupported,
   with no state change. This probe does not implement `IS.out` supersession.

## Explicit assumptions

- The row's recorder and source reference are supplied to the transition; this
  code does not authenticate the recorder or verify source bytes.
- The `dimension` kind definition is a probe fixture versioned
  `probe-v1`, with string values. Corpus row 48 supplies one string shaped
  value but does not establish the complete type definition or cardinality.
- The source-shaped transition uses the candidate attached-`IS` subject
  inheritance rule. Without it, the input subject is unresolved and the
  transition returns `Ambiguous`.
- A possible claim changes only the planning projection. It cannot authorize
  action or alter actual claims.
- An accepted claim is an attributed model claim, not proof that the external
  world has that dimension.

## Verified behavior

The recorded tests cover source-attributed append, append-only preservation,
unknown-kind conflict ambiguity, explicit single-valued conflict policies,
actual/possible projection separation, duplicate occurrence refusal, missing
subject or kind-definition ambiguity, invalid policy, and unsupported phase
or direction. This is one provisional cell only; it does not make Stage A
complete.

## Sources

- [Kernel plan, proposed `IS` signature/effect and Stage A gate](../../../docs/creation/review/12-codeable-unfolding-kernel-plan.md)
- [Legacy encoder](../../../docs/kernel-model/test/model.py)
- [Legacy source corpus](../../../docs/kernel-model/test/corpus.json)
