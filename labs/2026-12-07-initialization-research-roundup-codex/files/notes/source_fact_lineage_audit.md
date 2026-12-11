# A-093 — Trace legacy source paths into emitted facts

## Question and scope

Can the 75-entry corpus's current legacy expansion be traced from each emitted main or attached fact back to its source fields without treating emission order as candidate identity? This audit adds direct field-level lineage to the existing role-presence and fact-order evidence. It does not define the proposed AST parser or canonical child addresses.

## Method and result

`experiments/context_probe/source_fact_lineage.py` reuses the checked-in `model.py::encode` output and emits one privacy-minimized row per emitted fact. For each of the 75 source entries it records the legacy emission ordinal, relation, expansion rule, source locator, source paths or constructor origins for subject/object/kind/measure/direction, and an explicit noncanonical-identity label. It copies no source values.

The inventory contains 401 facts across 75 entries. It distinguishes the main-fact position/entry-field constructor, payload-member expansion through the model `ROLE` table or default IS rule, set-member expansion, use-map expansion, one-leg expansion, and the two-source-leg paired-TO collapse. Some origins are constructors or entry fields rather than direct payload JSON pointers; 393 role origins are direct payload pointers, and all 393 resolve against their source payloads. Every present role is traced and every omitted role is marked absent. Row, legacy ordinal, and relation reconcile with all 401 records in `role_audit.csv`.

## Considerations and decisions

1. The locator is provenance within this checked-in source format and encoder only. It is not stable under source edits, payload-member reordering where it changes legacy ordinals, or future expansion rules.
2. `legacy_emission_ordinal` remains a join key for reproducing this audit, not a fact address. A-088 found order changes in 73/75 entries under object-member reversal; A-093 does not override that result.
3. Payload key names and `ROLE` constants can construct a fact's `kind`; those are marked as constructor origins, not falsely represented as payload-value pointers.
4. A paired TO fact is derived from two legs, and its positive measure is selected/normalized by the legacy encoder. The inventory names both source legs and separately locates the measure input; it does not assert that this collapse is correct under Plan 12.
5. The source format's arrays and maps may have different ordering semantics. This trace preserves source locations but cannot decide whether candidate `facts[]` is ordered or whether identical emitted occurrences need distinct identities.

**Decision:** Use the inventory as a provenance crosswalk for future parser work. Keep canonical AST mapping, member/array-order contract, duplicate occurrence identity, and address assignment open. No owner decision or normative rule is inferred.

## Validation and limits

The generator's internal checks confirmed every emitted role has a recorded source/constructor origin and no absent role was assigned one. An independent reconciliation matched all 401 rows to `role_audit.csv` by entry, legacy ordinal, and relation; all 393 direct payload pointers resolved. The first pointer check exposed one malformed origin that combined a JSON Pointer and transformation text; the generator was corrected to keep the pointer syntactic and encode transformation in the expansion rule, then the reconciliation passed. No tests or readers were run.

This remains a lineage map of the existing encoder, not a canonical source-to-`Fact[]` mapping, role semantics decision, context derivation, or replay proof. Stage C remains partial.
