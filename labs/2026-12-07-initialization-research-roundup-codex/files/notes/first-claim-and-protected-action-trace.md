# First claim and protected-action dependency trace

## Scope

Source-based sequencing audit of candidate seed language 15, especially its eight worked examples, against kernel plan 12 Genesis and replay requirements and the missing-deliverables list in 17. This is not an executable transcript, since the canonical grammar and record mapping are open.

## Dependency trace

| Stage | Candidate operation or state | Source basis | Dependency established by source | Remaining contract gap |
|---|---|---|---|---|
| 0 | Seed/reader and governance profile | 12 §3.1; 15 §§2–3 | Fixed parser/evaluator, reference identity, admission/activation machinery, authenticated envelope and initial stewardship premise | Exact seed bytes/hash, authority evidence, crypto binding, grammar, limits, and conformance set |
| 1 | First working-log Genesis | 12 §3.3 | First entry establishes log boundary, roots, clock, initial admin capability, seed/policy versions; no replacement Genesis | Exact root/threshold authentication and mapping of initial admin capability to MAY; canonical encoding/replay |
| 2 | Propose/activate base predicates and a creator action | 15 §§4, 8.1 | `entity` and `boundary` are declared; creator action is steward-only; definitions exist by machine-level proposal before ordinary entity creation | Exact proposal/check/affirmation/activation records; how initial Genesis authority admits them; effect on K/B/C and record addresses |
| 3 | Invoke creator to create referents | 15 §8.1 | Each successful invocation creates fresh stable references and entity/boundary facts; refusal must not leave live entities (§3) | Canonical fresh-address allocation, authenticated steward binding, persistence/receipt, and example-specific referent labels/selection |
| 4 | Propose/activate attributed-claim relation and action | 15 §§4, 8.4 | `says(author:Credential, subject:Ref, kind:Ref, value:Bytes)` is proposed; author comes from authenticated `@caller`; subject/kind refs must be admissible | “Admissible” is not defined here; no exact type/kind registration or first-kind bootstrap procedure; no normative MAY-vs-steward check |
| 5 | Invoke first attributed claim | 15 §8.4 | The example does not specify an explicit prior grant guard; duplicate equal assertions may remain distinct occurrences | This omission does not establish unrestricted permission. Need complete guard, authority rule, evidence/provenance and refusal behavior, including subject/kind cases |
| 6 | Establish binding and principal interpretation | 15 §§8.5–8.6 | `principal(x)` may be derived from `entity(x)` and protected `binding_verified(x,c)` after activation; binding requires trusted attestation | Attestation action, external evidence validation, credential binding and lifecycle/revocation are not specified or executed |
| 7 | Issue bounded grant | 15 §8.7 | Steward-only action grants a principal one use of an exact active action within a boundary; nondelegable in this example | Requires active action and scope, principal, boundary and authenticated steward; grant record encoding, authority projection and expiry/revocation remain open |
| 8 | Invoke protected move | 15 §8.8 | Requires authenticated/bound actor, principal, live named grant, live membership fact, topology and scope checks; effects retire named occurrences and emit a new parent fact atomically | Complete scope rules, concurrency boundary, idempotency receipt, durable atomic append and cross-reader replay are not implemented |

## What this establishes

The worked example sequence distinguishes at least three authority mechanisms: trusted bootstrap stewardship for definition/creation, authenticated caller identity for attribution, and explicit scoped grants for the protected move. It does **not** make an explicit grant a prerequisite for every claim. Genesis is meant to establish initial administration, but the sources do not show the complete lowering from that trust premise to the seed's `@steward` guard and later MAY evaluation.

The first *ordinary domain action in the seed's worked example* is referent creation, not the first attributed claim. A claim depends on already admissible subject and kind references. The documents do not give enough rules to instantiate a concrete first claim from an empty domain state: “admissible” is an input condition, and the candidate bootstrap recipe for making a first kind admissible is absent. Thus the claim-without-grant observation in A-040 is a conditional reading of the example, not an end-to-end accepted trace.

## Initialization implications

- A readiness result must name its target language/profile and the boundary it means: first syntactic submission, first deterministic refusal, first accepted machine-level proposal, first accepted ordinary domain action, or first application-domain claim. These are not equivalent milestones.
- Genesis and authentication cannot be reduced to a display name or root label. The seed/profile must bind the initial trust premise to the authenticated caller mechanism.
- A mandatory first claim, an optional first grant, and a protected action belong in separate conformance paths. The latter cannot be inferred from the former.
- The ledger's H05–H07 are not covered by simply marking R01–R11 “ready”; the first-claim/grant paths need operation-specific tests after the representation contract exists.

## Evidence required for a real transcript

Once the record interface is specified, construct one complete positive trace and negative variants for: non-root first recorder; unauthenticated caller; unauthorized definition activation; creation refusal with no leaked fresh reference; unknown/inadmissible subject or kind; claim without an explicit grant under the declared claim policy; absent binding evidence; wrong-scope or spent grant; duplicate claim versus idempotent retry; and replay after each prefix. Record exact input bytes, addresses, states, receipts, hash coverage and deterministic outcomes. Compare at least two independent readers.

## Status

Dependency order narrowed from source examples. No complete first-claim transcript can yet be produced without choosing missing bootstrap, admissibility, authority, and serialization rules. No policy or implementation is selected.

## Later-source qualification: addressed semantic transcript (note 16)

The earlier sequencing audit used notes 12, 15 and 17. Note 16 adds an addressed semantic sequence, L:1–L:16, that substantially strengthens the candidate evidence for the *protected move path*: it starts from a supplied trusted credential C0, activates a foundation bundle, creates references and structure, records and activates a later binding/principal rule, issues a scoped grant, performs the move, and records a refusal on a later stale/spent retry. This is a hand-worked candidate state trace, not an executed reader test.

The trace still does not begin with a Genesis entry; C0 and log identity are supplied profile assumptions. The foundation bundle includes a `says` relation and `assert_claim` action, but L:1–L:16 never invokes `assert_claim`. Its guard still requires “admissible references,” and the transcript does not show the first kind/reference admissibility decision. It also uses semantic addresses and forms, not canonical bytes, a frozen `Entry.facts[]` mapping, or independent-reader conformance. Therefore the protected-action candidate is now semantically traced from the stated C0 premise, while the first-claim-from-Genesis and canonical initialization claims remain undemonstrated.

The `First kind frontier` sheet in the master initialization ledger further confirms the gap: it records three unselected first-kind candidates (predicate/operation identity, a property of kind, or a recognition predicate), plus open/conditional bridge, type and unit rows. It asks how the first identity becomes stable across readers and flags circularity risk. It does not define “admissible references.” See `first-kind-frontier-source-audit.md` for the row-level crosswalk.
