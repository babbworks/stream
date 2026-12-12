# A-061 — Reference identity counterexamples

## Question

Which candidate identity conflations fail against source-shaped examples, and which address policies remain underdetermined even after the constructor crosswalk?

## Source-derived invariants

- Note 15 §3 says equal submissions with distinct keys are distinct attempts, identical key/digest retries return the old receipt, and local fresh references become public only after success.
- Note 15 §5 says equal predicate tuples from distinct base fact occurrences remain distinct in history. §8.4 permits the same content to be asserted twice with distinct occurrence IDs.
- Note 16 §4 uses exact definition record/slot references and tagged q9/q14 fact occurrences. §7 acknowledges canonical output ordering and exact refusal precedence remain open.
- Note 18 §§2–5 shows two equal one-use grant tuples can be separate authorization occurrences, uses a birth occurrence as a tagged entity Ref, and distinguishes referent identity from a classification claim's active liveness.
- Plan 12 §6.2 says names do not define identity and every entry/fact receives a stable position-based address. Content hash and recorder authentication are separate under §6.3.

## Counterexample vectors

| Vector | Input distinction | Candidate outcome/identity relation | Source grade | Remaining rule |
|---|---|---|---|---|
| ID-01 | Same claim tuple, two different submission keys | Two accepted fact occurrence IDs, despite equal payload/content | Explicit candidate semantics in note 15 | Exact address source and fact ordering |
| ID-02 | Same key and same digest redelivered | Return original receipt/outcome; no second domain fact occurrence | Explicit candidate semantics in notes 15/16 | Optional delivery audit position and retention |
| ID-03 | Same key reused with a different digest | Conflict refusal; prior key→digest/receipt binding is not replaced | Conflict is explicit; durable conflict record follows plan 12 refusal trace | Receipt encoding, conflict reason precedence and position |
| ID-04 | One action creates entity and boundary facts using a local fresh binder | Binder is local until commit; one designated birth occurrence may be tagged as Ref; sibling fact has its own occurrence address | Candidate composition from notes 15/18 | Which output is the birth identity, canonical order and tags |
| ID-05 | One action emits two equal tuples intentionally | Preserve multiplicity as two fact occurrences; tuple/digest equality does not collapse them | Distinct occurrence semantics explicit in note 15 §5 | How fact ordinals distinguish equal siblings deterministically |
| ID-06 | Retire a classification claim attached to an existing referent | Claim occurrence becomes inactive; referent identity remains stable | Explicit note 18 distinction | Which occurrence kinds are protected from retirement |
| ID-07 | Retire the birth occurrence that supplies an entity Ref | Must not leave references dangling; note 18 suggests a protected birth marker | Candidate protection proposal, not general law | Whether birth identity is immutable or may be tombstoned while Ref remains resolvable |
| ID-08 | Propose identical definition content at two record/slot locations | Proposal addresses remain separately referenceable; identical digest alone cannot select which proposal is affirmed/activated | Note 16 address scheme plus exact-proposal digest; dedup policy unresolved | Whether semantic definition content is deduplicated while occurrence addresses remain distinct |
| ID-09 | Use a pending definition address, then activate it | Address stays stable; invocation before effective-from position refuses, later invocation may use same address | Prefix-effective activation explicit | Canonical refusal stage/code and position |
| ID-10 | Rename an object or assert two labels for one object | Stable Ref remains; labels are versioned claims/views | Plan 12 names mutable, not identity | Label collision and historical resolution policy |
| ID-11 | Two credential proofs map to a single domain Ref, or one credential maps to multiple Refs | Do not infer equality or cardinality absent explicit binding facts/policy | Notes 15/16 distinguish Credential and Ref; binding is explicit | One-to-one, one-to-many, rotation and revocation rules |
| ID-12 | Import a referent whose birth is outside this log | Cannot assume a local birth occurrence address exists | No constructor in reviewed sources | External identity namespace, proof, scope and collision policy |

## Findings

1. **Content is not occurrence.** ID-01, ID-05 and ID-08 jointly rule out using a bare content digest as the universal identity for a fact or proposal occurrence. A digest remains useful for byte equality, but a separate address selects the exact historical occurrence/version.
2. **Request is not outcome.** ID-02/03 show the idempotency key indexes an attempt/result relation. It is neither the accepted fact identity nor the credential. A retry can reuse the old outcome while a conflicting key reuse creates a new refusal outcome.
3. **Referent identity is not classification liveness.** ID-06/07 show why an entity's birth/reference must survive ordinary attribute retirement; if its birth occurrence itself is retireable, an immutable referent identity still needs independent persistence.
4. **Address existence is not authority/effectiveness.** ID-08/09 distinguish a known definition reference from an affirmed, active definition at a particular prefix.
5. **Human names and credentials are views/actors, not Refs.** ID-10/11 require explicit binding and name-history rules rather than string equality.
6. **Local birth-address reuse is not a universal identity scheme.** ID-12 requires an external/import constructor or a more general referent identity rule before claiming full domain capability.

## Decision

Retain typed occurrence addresses plus typed Ref tags as the strongest current candidate family. Permit a birth occurrence to anchor a domain Ref in the note 18 transcript, but require an independent historical Ref identity if birth-occurrence liveness can change. Do not choose digest deduplication, definition-content deduplication, external identity, or credential-binding cardinality. These 12 vectors are discriminators for a later canonical address contract, not executable tests.

## Next work

The highest unresolved constructor for breadth is imported/external referents: the birth-only model handles locally created objects but does not explain a STREAM entry referring to an already-existing person, device, account or artifact. Compare candidate identity profiles (log-local opaque Ref, externally verifiable identifier, and scoped alias-to-Ref) against continuity, privacy, collision, authority and replay without making an external label canonical by itself.

## Limits

Source comparison only. No canonical IDs, cryptographic profile, entity import policy, implementation or owner approval is established.
