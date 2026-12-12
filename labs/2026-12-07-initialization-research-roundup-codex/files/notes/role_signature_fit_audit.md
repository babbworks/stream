# Candidate four-role signature fit audit

## Question and scope

Does the proposed reusable role vocabulary (subject, object, kind, measure) provide a complete, minimal, lossless mapping to the Plan 12 relation signatures across the current legacy emission audit?

This audit compares the Plan 12 candidate signatures against `role_audit.csv`'s legacy emitted facts. It counts only field presence and one explicit, conditional inherited-subject rule. It does not claim that the legacy facts are the canonical candidate AST, that missing roles are semantically missing in the source domain, or that a proposed role alias has been selected.

## Results

| Relation | Candidate signature | Legacy records | Explicitly complete | Complete with conditional inheritance | Still incomplete |
|---|---|---:|---:|---:|---:|
| IN | subject + object | 75 | 6 | 6 | 69 |
| IS | subject + kind + measure | 207 | 1 | 131 | 76 |
| MAY | subject + object + kind | 84 | 2 | 2 | 82 |
| TO | subject + object + kind + measure | 35 | 13 | 13 | 22 |
| **Total** | | **401** | **22** | **152** | **249** |

The IS candidate inheritance rule applies to 175 attached key/set facts, but only 130 become complete: 45 still lack the candidate `measure`. Thus 152 is the total candidate-complete count (22 explicitly complete plus 130 conditional completions), not the number of inherited completions. The row-level patterns and representative provenance keys are in `experiments/context_probe/role_signature_fit_audit.csv`.

## Signature-by-signature counterexamples and limits

| Relation | What the tuple can represent | Evidence-level mismatch or counterexample | Conclusion |
|---|---|---|---|
| IN | member subject and boundary object | Of 75 emitted IN facts, 69 lack at least one required role; e.g., an attached legacy `IN` emitted from a key carries `object` from a payload path but no `subject`. Even complete member/boundary pairs do not themselves carry effective interval, recorder provenance, or topology policy, which Plan 12 treats as additional state/evidence. | The pair is a plausible operation signature, but current legacy expansion does not map every emitted fact to it and the pair is not the whole event contract. |
| IS | entity subject, property/kind, value/measure | The legacy candidate has 207 IS facts; only one is explicitly complete. A conditional enclosing-target subject binding raises this to 131, but 45 attached facts still have `kind+object`, with no measure field under the proposed signature. Some source values may be representable through generic values, but the current audit does not define or prove that conversion. | A three-slot tuple may fit the proposed abstract shape; the current corpus mapper has unresolved value-slot mismatches and inheritance assumptions. |
| MAY | principal subject, action/scope object, policy kind | 82/84 emitted MAY facts lack `object`; legacy provenance often has recorder and a policy constant but no explicit action/scope operand. Substituting recorder for object would conflate actor/provenance with action/scope absent a mapping rule. | Three positions fit the candidate sentence, but the current emitted facts do not establish complete action/scope mapping or delegation/expiry semantics. |
| TO | anchor account subject, counterpart object, unit kind, quantity measure | 22/35 emitted TO facts lack one or more slots; the failures include missing subject, missing kind/measure, and missing measure/object combinations. The candidate pair of endpoints and unit/quantity is also insufficient by itself to identify book, transaction, boundary, recorder, and external source/sink or conversion policy. | Four positions match the selected paired-posting profile but are not a complete universal transition envelope, and the legacy source expansion is not total against it. |

## Structural check of the “four” claim

The union of the four candidate signatures uses all four names; `TO` uses all four simultaneously. This establishes only that this tuple family can name the slots in these four proposed signatures. It does not establish that the roles are mathematically forced, uniquely minimal, semantically non-overlapping, or sufficient for event identity and provenance. The sources themselves say the four roles are proposed rather than uniquely derived. Additional qualifiers in the operator descriptions (time/interval, authority path, evidence, book/boundary, transaction identity) demonstrate that the four operand slots are not the entire fact/event schema.

The current role audit gives one concrete negative result for direct legacy-to-candidate mapping: many emitted records do not contain the proposed required slots; the conditional IS repair supplies only one slot and depends on an unselected inheritance policy. It is not valid to reinterpret these counts as proof that source facts are invalid, because canonical expansion, aliases, and inheritance have not been selected.

## Decision and next discriminating work

Retain the four names as a candidate reusable operand vocabulary, with operator-specific signatures as explicit conventions. Do not claim minimality, uniqueness, losslessness, or full corpus fit. Before creating a canonical source-to-AST mapper, decide whether the legacy `object` and `measure` distinctions are representational only or semantic, define any allowed aliases per relation, and specify inheritance and occurrence identity. Preserve negative examples where those rules cannot produce a unique mapping; do not fill missing fields by positional intuition.

## Validation and limits

Parsed the full 401-row role audit and recomputed all counts by relation, explicit completeness, conditional completeness, and missing-role pattern. No tests were run. This remains a candidate-schema compatibility audit, not an approved STREAM contract or corpus-semantic judgement.
