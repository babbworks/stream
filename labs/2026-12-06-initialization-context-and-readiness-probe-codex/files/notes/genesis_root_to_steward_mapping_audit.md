# A-055 — Genesis roots to candidate steward identity

## Question

How can plan 12's Genesis `roots` and initial administrative capability bind to note 16's trusted steward credential C0 without confusing it with a domain `Ref` or `principal(Ref)`?

## Evidence

- Plan 12 §3.3 requires one first working-log Genesis, root principal(s) under a stated single-root or threshold policy, clock provenance, initial administration, seed/policy versions, and a first recorder among the roots. Root trust is a seed-boundary convention. Genesis lowers into ordinary IN/IS/MAY projections.
- Note 15 §§2–3 makes initial stewardship a profile trust premise, distinguishes `Credential` from `Ref`, and requires authenticated caller identity to come from an envelope rather than from a stored credential value.
- Note 16 §§1/3 supplies trusted steward credential C0 as a profile input, separates it from domain `principal(Ref)`, and allows C0 to propose/activate and invoke designated bootstrap actions. §§4–5 later bind a domain Ref to a credential and derive principalhood. Its L:1–L:16 transcript starts with C0 and supplied log identity, not a Genesis entry.
- Note 16's `grant(Ref,Ref,Ref,Ref,Int)` and `principal(Ref)` are domain structures. Its steward-only `issue` action is a bootstrap-authorized path; this supports separation between bootstrap authority and the holder's domain principal status, but does not specify how Genesis stores that authority.
- Plan 12 §4 defines MAY's subject as a principal and its `into` as a grant; neither it nor note 16 explicitly gives a typed bridge from a seed-level Credential to this domain-level subject.
- The v1 Rust API uses strings for root and submitter labels. This demonstrates one older implementation's shape; it does not settle authentication or identity typing in the candidate model.

## Candidate mappings

| Model | Genesis root type | First-recorder check | Initial admin / MAY representation | Bootstrap dependencies and key risk |
|---|---|---|---|---|
| G1 credential roots | Authenticated `Credential` values | Authenticated envelope credential equals a listed root under a declared root policy | Seed-level root capability, plus a specified deterministic Genesis projection; ordinary domain grants continue to use `Ref` principals | Requires credential verifier/profile and a typed rule explaining how or whether bootstrap authority appears in ordinary MAY; must not pretend C0 is a domain Ref |
| G2 key-id roots | Stable public-key/key-id values with verified credential binding | Envelope proof validates against a listed key id | Same seed-level authority plus explicit link from key identity to the envelope credential; MAY bridge still required | Requires canonical key-id derivation, algorithm/version and rotation/revocation policy; labels cannot stand in for cryptographic proof |
| G3 domain-Ref roots | Stable `Ref` values already designated as domain principals | Authenticated credential must be bound to the referenced principal before first use | Genesis can potentially emit ordinary MAY facts for those principals | Requires trusted Ref creation and credential binding at or before Genesis; risks a bootstrap cycle if principal/binding rules need prior activated definitions or prior entries |
| G4 typed bootstrap principal | Dedicated seed-defined `RootId`/bootstrap-principal type, distinct from Credential and Ref | Profile verifies envelope credential maps to RootId; Genesis lists RootIds | Genesis creates typed initial admin authority; a versioned adapter may expose it to MAY without equating it to domain principalhood | Requires a new explicit type and adapter contract; semantically clean separation, but this is a proposed extension absent from sources |

These models are alternatives for analysis, not a claim that all are mutually exclusive: for example, a key id may resolve to a credential while a RootId provides the policy-facing identity. Such composition must be explicit in a selected profile.

## Decision

Do not select a Genesis root type or MAY projection. Preserve the requirement that the chosen model name distinct types for Genesis root, authenticated envelope credential, domain Ref, and `principal(Ref)` status unless a declared equality/adapter proves a specific identity. Treat “Genesis lowers to MAY” as an unimplemented semantic obligation, not a sufficient binding rule. The first-recorder predicate, root-set policy (single or threshold), and bootstrap-to-ordinary authority transition must share one prefix-effective rule.

## Discriminating cases for the eventual contract

1. Listed root with valid envelope proof succeeds at Genesis; same display name with no proof refuses.
2. Non-root authenticated credential is refused as first recorder.
3. Wrong-sort value in `roots` is a deterministic type error, not silently coerced.
4. A Genesis root can administer the allowed bootstrap definitions before any `principal(Ref)` exists, if the profile promises that behavior.
5. After a domain principal is established, an ordinary MAY grant names the intended domain Ref; bootstrap rights do not accidentally become unscoped domain capabilities.
6. For threshold profiles, insufficient, duplicate, or conflicting root assent has deterministic outcomes. A single-root-only profile must reject multi-root input instead of implying threshold semantics.
7. Every reader replays the same Genesis result and initial authority projection from canonical bytes, selected seed/profile versions, and authenticated evidence references.

## Limits and next artifact

This audit strengthens the semantic integration question but does not provide Genesis bytes, a C0 authentication proof, root consensus, or a complete Genesis-to-first-operation trace. Next, a selected profile must define the root type and the initial authority projection, then a canonical transcript can test Genesis, first activation, first claim, and first ordinary grant paths. No candidate mapping is selected here.
