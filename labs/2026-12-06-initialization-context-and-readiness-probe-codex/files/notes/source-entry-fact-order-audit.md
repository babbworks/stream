# Legacy source-to-fact order is not stable under JSON object reordering

## Question

Can the legacy encoder's attached-fact enumeration ordinal identify a stable
child fact for the proposed `Entry.facts[]` AST?

## Reproducible evidence

The probe recursively reverses JSON object-member order in each of the 75
source corpus lines while preserving array order, then calls the checked-in
`docs/kernel-model/test/model.py::encode` on both forms. For all 75 inputs,
the position code, phase, and main fact stay the same. The multiset of
canonicalized attached-fact objects also stays the same. But the attached
fact array order changes in 73 of 75 entries. The 401-fact role audit
therefore reflects model-emission order, not a source-stable child-fact
identity. Recorded probe run: `20261206T111634160429Z`; its regression test
repeats the full corpus comparison. The data regeneration that renamed the
ordinal column is run `20261206T111713606789Z`.

The legacy encoder iterates JSON object members when it expands payload keys
and set/use maps. JSON object order is ignored by the repo's semantic JSON
comparison, and the corpus test confirms the emitted fact multiset is
unchanged. As a result, using the current array index directly as a canonical
fact address would make the address depend on semantically irrelevant member
order for most entries.

A regression also checks one possible normalization: serialize each expanded
fact with sorted object keys, then sort the resulting fact records. On this
corpus this produces the same ordered sequence for all 75 reordered inputs and
preserves multiset counts. This is only a viable candidate if child-fact order
has no independent semantic meaning. The test does not adopt that rule or
prove that sorting preserves meaning in arbitrary entries.

An additional row-level analysis (`audit_fact_key_stability.py` and
`fact_key_stability_audit.csv`) confirms 326 attached emissions across the 75
entries, zero repeated structural keys within any one entry, and identical
sorted structural-key sequences after recursive object-member reversal in all
75 entries. Only 2 entries preserve raw emission order; the other 73 reorder.
This narrows one concern for this corpus: content-key sorting produces unique
comparison positions here, with no tie-break needed. It does not create
semantic child identity or establish that order is irrelevant under the
candidate AST. The synthetic repeated-fact case remains necessary evidence
that future/equivalent source payloads can have indistinguishable occurrences.

The experiment is now implemented as `fact_ordering.py::order_expanded_facts`.
Its key recursively sorts object members while retaining nested array order;
it sorts the list without deduplicating. The focused regression covers all 75
entries plus a synthetic repeated fact and nested array. This establishes only
that the candidate transformation has the stated local properties. Two
identical fact records remain indistinguishable by content, so multiplicity is
preserved but unique occurrence identity still needs another rule if any later
reference must distinguish them.

## Design constraint

Kernel-plan §3.1 requires sequence order and stable log/fact addresses; §2.2
defines `facts[]` as a list. Those requirements need one of these explicit
contracts before candidate addresses can be assigned:

1. deterministically canonicalize expanded facts after expansion, preserving
   duplicate multiplicity and any array order that is semantically meaningful
   (a sorted-fact candidate works for the current corpus);
2. make source facts an explicitly ordered array with stable child IDs; or
3. specify that payload member order is meaningful and include it in the
   canonical wire format and semantic hash.

The existing source object format and encoder do not establish which contract
is intended. Sorting the emitted fact list is not automatically safe: the
candidate AST or transition fold may assign meaning to list order, and arrays
such as `legs` have a separate order-preservation path in the current encoder.
The local candidate preserves nested arrays, but that property does not prove
which arrays are semantically ordered. Occurrence identity versus structural
equality is still open even though this corpus comparison found no multiset
changes.

## Decision

Rename the audit column from `fact_ordinal` to
`legacy_emission_ordinal`. Do not call it a child-fact address. Keep context
and role provenance joined by this ordinal only as a reproducible legacy
comparison key, never as candidate canonical identity. Add the ordering
decision to the prerequisites for the 75-entry to candidate-AST crosswalk.

## Limits

This only tests the current 75-line corpus and legacy encoder under object-key
reordering. It does not prove that all JSON members are semantically
unordered under the intended STREAM contract, choose a canonicalization rule,
or define how repeated identical facts are addressed. The comparison key is
Python JSON serialization for the experiment, not a STREAM canonical byte or
hash definition.

The direct row-level analysis used the existing encoder and
`canonical_fact_key`; it was not a test-suite run. The first invocation failed
because the experiment module directory was absent from `sys.path`; the second
used the corpus tuple shape incorrectly when splitting a source line. Both
failed before producing output or changing files. The corrected invocation
added the module directory and treated the group label as the outer tuple field;
it produced the counts above, which were checked against the generated CSV.

## References

- `docs/creation/review/12-codeable-unfolding-kernel-plan.md` §§2.2 and 3.1
- `docs/kernel-model/test/model.py`, payload-key / set / use expansion
- `experiments/context_probe/test_audit_corpus.py`, order-invariance regression
- `experiments/context_probe/role_audit.csv`, `legacy_emission_ordinal`
