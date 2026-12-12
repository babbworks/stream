# Stage C — corpus and role acceptance audit

## Scope and decision

Plan 12 Stage C calls for per-fact source, semantic AST, six bits, three derived bits, derivation trace, full-position mapping, and round-trip result for all 75 corpus facts. It separately asks to test the four-role mapping against every relation signature and add counterexamples. The checked corpus audit contains 75 source rows; the legacy role audit contains 401 emitted facts. These counts describe different layers and are not evidence of a canonical candidate AST containing either count of facts.

Decision for this research snapshot: mark the reported 74/75 byte-exact versus 75/75 parsed-JSON discrepancy resolved, but keep Stage C partial. Row 41 is the intentional noncanonical fixture: its input equals `spec/conformance/04-not-canonical/seg-000001.log`, and its expected result is rejection for noncanonical form. The parsed-JSON comparison sorts object keys, so it records semantic JSON equality rather than byte identity. This does not close the remaining per-fact semantic, context, role, or round-trip gate.

## Requirement-by-requirement evidence

| Requirement | Present evidence | Status and remaining work |
|---|---|---|
| Inventory source records | `experiments/context_probe/corpus_audit.csv` has 75 rows | Complete as a source inventory only |
| Reconcile byte and parsed-JSON outcomes | 74 rows have `roundtrip_exact=1`; all 75 have `roundtrip_json_semantic=1`; row 41 is the single byte-exact exception and expected rejection | Resolved explanation; preserve as a negative conformance vector |
| Semantic AST per candidate fact | Legacy construction and role audit provide a useful emitted-fact view (401 records), but no selected canonical AST schema/source-to-AST mapping | Open; define canonical node and occurrence identity, then map every source record and emitted fact explicitly |
| Six stored bits and full position | Corpus audit records lookup coordinates and a seven-bit position for the source-row audit | Partial; not bound to each canonical AST fact or justified by a frozen mapping |
| Three derived bits and derivation trace | F/S/O columns are position lookups; `typed_context_fields_consumed` records none | Open; provide typed inputs, deterministic function, trace, and per-fact expected outputs, or retain explicit context fields/revise compact claim |
| Four-role mapping against relation signatures | `role_audit.csv` and `role_signature_fit_audit.csv` compare all 401 legacy emissions with each candidate signature; `notes/role_signature_fit_audit.md` records counterexamples and scope limits | Partial: direct field completeness is 22/401; one conditional IS subject rule yields 152/401 total (130 new completions) while 249 remain incomplete. This is encoder compatibility evidence, not semantic invalidity or a selected alias/inheritance contract |
| Round-trip result per fact | Corpus audit evaluates the 75 source rows; no canonical AST/fact-level round trip exists | Open at candidate-format scope; generate AST-based vectors and compare semantic identity, full position, and canonical bytes |

## Considerations retained

- “75 corpus facts” in the plan and “75 corpus rows” in the audit are treated as source-record scope, not assumed to mean the 401 legacy emitted facts.
- JSON-semantic equality cannot substitute for canonical byte equality; sorting keys can erase ordering differences.
- The intentional rejection must remain a negative test vector. Calling it unresolved would misstate the evidence; treating it as a pass for the other 74 or for candidate AST round trips would also overstate coverage.
- Context derivation, role assignment, and serialization are separate claims. A successful parse or positional lookup cannot establish any of the other two.
- No semantic format, relation signature, context function, or owner decision is selected by this audit.

## Validation performed

Parsed `corpus_audit.csv`: 75 rows, 401 total `semantic_fact_count`, 74 exact-byte results, 75 parsed-JSON semantic results, and one exact-byte exception at corpus row 41. Confirmed all 75 context derivation statuses remain lookup-only and consume no typed context fields. Updated the Stage C gate crosswalk so it no longer lists the explained discrepancy as outstanding. No tests were run.
