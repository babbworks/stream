# Candidate entry/fact role binding

## Question

Can omitted fact roles be supplied from an enclosing entry without making
legacy serialization shape an invisible semantic rule?

## Evidence from the current model

The v1 model expands payload keys and `set` values into attached facts and
decodes them back under the enclosing line target. There are 401 emitted facts
in the corpus. Under the proposed signatures and explicit fields alone, 22
match every candidate required role. This is a presence count, not a semantic
validity result.

## Probe rule

For comparison only, inherit `entry.target` as the subject of attached `IS`
facts marked `_key` or `_set` when the fact has no subject. Carry the source,
rule identifier, and effective-from address with every candidate binding. A
binding rule is usable only at or after its effective address. Conflicting
effective rules are ambiguous; an explicit value that conflicts with an
effective rule is invalid. No candidate must be silently selected by order.

## Result

This candidate applies to 175 facts (174 `_key`, one `_set`). Applying it makes
130 additional facts satisfy the proposed `IS(subject, kind, measure)` role
signature, for 152/401 complete facts total. Forty-five attached `IS` facts
remain unmatched because they have `kind` plus `object`, rather than `kind`
plus `measure`: 42 use `kind`, three use `ref` as the legacy key. The model
maps these to class and supersedes concepts respectively. Coercing `object` to
`measure` would hide a semantic difference, so this remains a crosswalk
question.

## Limits and next evidence

The corpus/model establishes a serialization nesting pattern, not the intended
STREAM scope or inheritance semantics. This rule is not established for other
relations, arbitrary attachments, multiple targets, or subject-bearing facts.
The probe does not show that the legacy `kind`/`ref` interpretation is
representable by the proposed signatures. Next, test rule activation and
affirmation against an actual prefix replay, then compare the same source facts
before and after activation. Keep each binding provenance-bearing and preserve
missing, ambiguous, and invalid outcomes separately.
