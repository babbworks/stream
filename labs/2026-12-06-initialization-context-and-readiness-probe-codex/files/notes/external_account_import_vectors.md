# A-063 — External account import vectors

## Scope

This is a concrete discriminator for A-062, using a provider-scoped external account identifier. The provider/account values below are symbolic; no real provider, credential, production identity, or account lifecycle is asserted. The source set motivates the boundary: note 16 §4 and note 15 §§5/8 distinguish authenticated caller credentials from domain `Ref`s and permit attributed `says` claims; note 16 §5's `attest_binding` explicitly relies on trusted evidence and does not derive real-world identity from arbitrary bytes; note 15 §§3/9 and the one-log/replay material require prefix-effective interpretation; note 15 §3 treats partial information as unknown/incomplete. None defines an external-account import constructor or a provider's identifier lifecycle.

## Candidate key and resolution contract

For discrimination only, represent the external key as
`(provider_namespace, provider_tenant_scope, account_id_type, normalized_account_id)`.
The normalization and key reuse rules are provider-specific and deliberately unspecified here. A successful import proposal creates a local `Ref` and journals a provenance-bearing alias assertion, including the authenticated importer, source/evidence reference, policy version, and the accepted outcome position. A view may resolve a key only from the local prefix's admitted assertions and policy. Exact-key equality locates claims; it does not establish real-world equivalence without the policy/evidence check.

This is a candidate interface, not an accepted grammar. An exclusive-key policy is assumed only in vectors marked conditional. Another deployment could explicitly allow multi-match resolution; that policy would change expected outcomes and must be versioned.

## Discriminating vectors

| ID | Input/history at queried prefix | Candidate outcome | Invariant exercised | Evidence class / remaining choice |
|---|---|---|---|---|
| AC-01 | Authorized importer presents evidence for previously unseen key K | Accept import; create local Ref R and alias assertion K→R | Foreign key does not itself become Ref; mapping is journaled | Candidate composition of note 16 attestation and note 15 local occurrences; evidence schema/authority open |
| AC-02 | Same admitted K→R is redelivered with the same request key and digest | Return prior outcome; create no second Ref or alias occurrence | Retry identity is distinct from external subject identity | Plan 12 retry/idempotency obligation; exact retry outcome representation open |
| AC-03 | K already resolves to R1, then a second import proposes K→R2 under exclusive-key policy | Refuse or return explicit conflict/ambiguity; do not silently overwrite R1 | Equal external key cannot collapse two local Refs by assignment | Conditional policy vector; refusal vs multi-match policy open |
| AC-04 | Provider retires K and later reassigns the same string to a different account | Keep historical K→R1 assertion; require a scoped validity epoch or an explicit close/correction before K→R2 | String reuse must not rewrite past resolution | Provider lifecycle evidence and temporal-key model open |
| AC-05 | Same account keeps K but changes its display name | Preserve R and K→R; append label change as separate claim if needed | Label mutation does not change referent identity | Plan 12 names-not-identity rule; label cardinality/view open |
| AC-06 | Provider rotates the account identifier from K1 to K2 | Record a new K2→R assertion with evidence; retain K1 history and its effective interval/status | Identifier change is a mapping transition, not Ref replacement | Correction/supersession semantics open |
| AC-07 | Authorized source revokes K or importer withdraws a mistaken assertion | Append a revocation/correction event; historical prefixes still resolve according to prior admitted state | Revocation changes current alias eligibility, not historical fact or local Ref identity | Source authority, retroactivity, and downstream handling open |
| AC-08 | Replica lacks one dependency or provider namespace completeness declaration | Return unknown/incomplete; do not infer that K is unused or create permission from absence | Absence requires complete scope; partial replica is not negative evidence | Note 15 §3 supports unknown/incomplete; cross-log completeness proof open |
| AC-09 | Replay occurs offline after provider deletes or changes the account record | Reproduce the same historical result from journaled assertions, evidence commitments and policy version | Live provider lookup cannot silently mutate replay | Replay model supports deterministic local fold; evidence retention/proof verification open |

## Findings and unresolved decisions

The vectors expose two distinct decisions often hidden by “import account”: (1) admission, where an authorized action assesses source evidence and establishes a local entity; (2) lookup, where a prefix-relative alias relation returns one, many, ambiguous, revoked, or unknown results. A successful import does not imply a globally unique account, and a current provider response cannot rewrite prior prefixes. The core invariant candidate is that all accepted mappings and their corrections are local journal facts tied to the policy/evidence version used at acceptance.

No provider-specific evidence source, namespace registry, normalization, key-reuse rule, validity model, merge/split operation, alias uniqueness policy, privacy scope, retention period, or cross-log reconciliation protocol is selected. These need domain/owner decisions before implementation or conformance vectors can be normative. In particular, the AC-03 conflict result is conditional on exclusivity and must not be generalized to all identifier domains.

## Audit trail

The vectors are symbolic review cases, not executable tests or claims about an actual provider. The table deliberately records conditional outcomes separately from source-backed invariants. A future concrete profile should attach its provider documentation and define one deterministic resolution algebra before turning these into expected conformance outcomes.
