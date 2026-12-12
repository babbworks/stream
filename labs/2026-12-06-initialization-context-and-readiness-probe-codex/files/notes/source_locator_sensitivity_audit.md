# A-094 — Test whether source locators behave like fact identities

## Question and scope

Do the source locators added in A-093 remain useful when JSON members are reordered or facts are edited, and do they identify emitted occurrences rather than merely positions in the input? The audit measures bounded transformations of the checked-in legacy mapper and synthetic inputs. It does not choose canonical identity or ordering.

## Corpus result

`experiments/context_probe/source_locator_sensitivity.py` recomputes each fact's locator and structural emitted-fact fingerprint, then recursively reverses all JSON object members while preserving arrays. All 401 facts have unique locators within each of the 75 source entries. Every row preserves the same locator set and the same emitted fact at each locator after object-member reversal (75/75). Attached-fact order still changes for 73 entries; 282 of 401 fact emission ordinals change. This agrees with A-088's result that ordering is not a stable source identity signal for this corpus.

## Discriminating edits

The four review vectors in `experiments/context_probe/source_locator_identity_vectors.csv` establish bounded distinctions:

| Vector | Observation | Consequence |
|---|---|---|
| SL-01: reverse object member order | Locator-to-fact mapping stays invariant in all 75 entries while legacy ordinals move in 73. | A source path can be a reproducible corpus join key under this transformation; emission ordinal cannot.
| SL-02: change a value at the same payload key | `/payload/x` remains, but the emitted fact content changes. | A path is a location, not immutable occurrence identity across edits.
| SL-03: reverse an array with two equal emitted leg facts | Distinct ignored source markers exchange array slots; the legacy mapper emits equal facts and drops those markers. | An array-index locator follows a slot, not a source member through permutation. Equal output occurrences remain indistinguishable by emitted content.
| SL-04: add a separate payload key | Existing locator-to-fact mappings remain, and the new member adds a locator. | Some key-based paths survive additive edits, but this does not define general address allocation.

## Considerations and decision

1. Object-key reordering and array-element reordering are different transformations. The corpus evidence supports a narrow object-order invariance for current source paths; it says nothing about semantic array-order invariance.
2. A locator can be unique inside one input snapshot and still fail to identify the same occurrence across edits. The value-edit and array-permutation probes demonstrate both limits.
3. The SL-03 source markers are intentionally ignored by the legacy encoder. Their loss is evidence about that mapper's source coverage, not proof that the markers would be semantically meaningful in a future language.
4. Structural fact content also cannot distinguish equal occurrences. A-061's candidate occurrence identity requirements remain in force.

**Decision:** Keep source locators as provenance keys scoped to one source snapshot and transformation class. Do not promote them, emission ordinals, or bare content fingerprints to canonical fact identity. Stable occurrence addresses still require an explicit candidate AST, edit/version scope, ordering contract, and duplicate-output rule.

## Validation and limits

The analysis generator checks that locators are unique within each corpus entry, that the locator-to-fact map survives object-member reversal for every entry, that the value-edit changes content at the same path, that the array permutation emits two equal facts while exchanging distinct ignored markers, and that an additive key leaves the prior locator mappings intact. Results: 75 entries, 401 facts, 75/75 map invariance, 73 entries with changed attached order, 282 changed fact ordinals, and four synthetic vectors. No tests or readers were run.

This does not establish general source-path stability, edit lineage, candidate-AST semantics, or canonical addressing. Stage C remains partial.
