# A-059 — Canonical identity namespaces and links

## Question

Which identities must a candidate initialization/replay contract distinguish, and where do the sources allow one address or digest to serve as another identity?

## Evidence

- Plan 12 §3.1 requires symbol equality, sequence order and stable log/fact addresses; §6.2 says names are mutable `is` claims and do not define identity, and proposes stable entry/fact addresses based on log, segment, sequence and fact index. Backward-distance syntax resolves to an absolute address in the AST.
- Note 15 §3 distinguishes `Ref`, `Credential`, and fixed submission key. `Ref` includes record/definition and committed entity/fact occurrence addresses with kind checks; a finite fresh binder is visible outside only after success. Same submission key returns the original receipt; a new key denotes a separate attempt. Its candidate fresh tuple `(log_id, attempt_address, fresh_ordinal)` and tagged fact occurrence are expressly not canonical encoding.
- Note 16 §4 gives definition references as record-and-slot coordinates and q9/q14 as tagged fact-occurrence addresses. Its transcript uses stable log identity and distinguishes a domain node P from authenticated credentials CP/C0.
- Note 18 §§2–4 proposes replacing an independent entity-ID allocator with a tagged birth-occurrence address for a referent, while preserving fresh output reservation and exposing it only after commit. Equal grant tuples can still be distinct one-use occurrence IDs; occurrence identity is not tuple equality.
- Plan 12 §§6.1–6.3 separates canonical bytes/hash integrity from signature/identity binding and states hashes do not establish authorship or truth. `design/stream/kernel-identity.md` describes the existing v1 kernel fingerprint as SHA-256 of exact descriptor bytes and a separate log identity established at Genesis; that is a different version's concrete identity convention.
- A-057/A-058 distinguish logical outcome position from semantic Entry/fact identity and a submission attempt/retry key.

## Namespace crosswalk

| Identity class | Scope/purpose | Source-backed distinction | Possible relation to another class | Open contract |
|---|---|---|---|---|
| Kernel/seed identity | Selects fixed reader/evaluator/grammar version | v1 descriptor hash names exact descriptor; plan 12 requires seed identifier/hash and versioned rules | Hash may authenticate the descriptor bytes but is not a log or actor identity | Exact canonical seed bytes/hash and transition across seed versions |
| Log identity | Names one working history | Genesis establishes log boundary/identity; note 16 supplies symbolic L | Included in address scope; not the root credential | Type, uniqueness, generation and cross-log reference syntax |
| Logical outcome position | Orders accepted and recorded refused outcomes | Plan 12 requires an ordered trace of both; A-057/A-058 refined this | Entry/fact addresses may be nested under an outcome position | Position type, segment/sequence relation, refusals, retries and seals |
| Entry address | Locates one accepted semantic record | Plan 12 requires stable address and position-effective replay | May be the parent of fact occurrence addresses | Does refusal share this address class? Is entry-level fact index reserved? |
| Fact occurrence address | Locates one committed fact occurrence, including duplicate tuples | Plan 12 and notes 15/16 require stable occurrence refs and distinguish equal assertions | May carry a tag identifying occurrence subtype | Index assignment, multiple equal facts, retire target, ordering and address tags |
| Definition address | Locates a particular declared predicate/rule/action/version | Note 16 uses record-and-slot; note 15 uses immutable definition references | Could be content-addressed for equality checks, but proposal address and content identity may differ | Is same definition content proposed twice same definition identity or two addressed occurrences? |
| Referent/entity Ref | Names a domain object | Note 15 requires stable Ref; note 18 proposes tagged birth occurrence as entity identity | May be implemented by a tagged birth-occurrence address, with fresh reservation local to a transaction | Tag/sort checks, imports/externally identified referents, lifecycle and reuse prevention |
| Attempt/submission key | Deduplicates a request and resolves its receipt | Plan 12/note 15/note 16 specify stable key/digest retry behavior | Maps a request to an outcome position/receipt; never identifies a semantic fact by itself | Key generation/scope/retention and conflict records |
| Content digest | Commits to bytes/content for integrity or exact proposal matching | Plan 12 canonical hash; note 16 checks exact proposal digest; v1 seed fingerprint | Can establish byte equality under a named algorithm/domain, not semantic occurrence uniqueness or authorship | Raw vs canonical digest, domain separation, algorithm/version and hash-chain coverage |
| Credential/authenticated actor | Binds a request to a principal under an identity profile | Note 15 says Credential alone is not proof; note 16 supplies C0/CP as profile/authenticated inputs | May be mapped to a domain Ref by trusted `binding_verified`, not silently equal to it | Envelope format, verification, credential rotation and prefix-effective binding |
| Display name/label | Human-readable presentation | Plan 12 says names are mutable `is` claims, not identity | May resolve to a stable identity through a versioned view | Collision, rename and historical label resolution; never use as canonical key |
| Receipt identity | Allows retries to return the same outcome | Note 16 returns original receipt for same key/digest; plan 12 fixes idempotency concept | References the original outcome position; may be encoded as deterministic result | Receipt bytes, signing, retention and failed-attempt semantics |

## Required link constraints for any candidate schema

1. One logical outcome position identifies one journaled outcome; it does not by itself identify each child fact or make equal facts equal occurrences.
2. A request key plus digest resolves idempotency. Different keys can intentionally create equal semantic facts with distinct occurrence addresses. A reused key with a different digest is a conflict, not identity replacement.
3. A content digest commits to a declared byte domain and algorithm. It neither substitutes for an address nor authenticates the submitter. Canonical and raw malformed-input digests cannot be silently mixed.
4. Definition references are prefix-effective: the address may exist while the definition is pending, but invocation/admission requires the appropriate active version at the tested prefix.
5. A referent may reuse a birth occurrence address only with an explicit type/tag and commit rule; refusal exposes no live referent, and retirement of a claim does not erase the referent's historical identity.
6. Credentials and domain Refs remain distinct unless a trusted, versioned binding fact links them. A display name is not either one.
7. Segment addresses and kernel/seed identities jointly determine how a reader interprets a position, but do not prove claim truth.

## Decision

Keep identity as a typed namespace rather than a single generic “ID.” Allow deliberate implementation reuse of an address between classes only when a type tag, domain, effective-prefix rule, and non-collision invariant make the mapping explicit. Note 18's birth-occurrence proposal is a viable candidate for entity references in its transcript; it does not collapse entity identity, fact occurrence, attempt key, or content digest in general. Treat v1's descriptor hash/log label as generation-specific evidence, not the candidate seed's settled scheme.

## Next discriminator

Before canonical syntax is frozen, produce a typed reference/address table that states for every constructor which identity class it consumes and emits, its prefix/liveness rule, and how equality/hash/receipt checks work. Then use duplicate equal claims, multiple outputs in one action, retired/reborn referents, same-key retry, same-key digest conflict, duplicate definition content, and two labels for one referent as counterexamples. Compare the table against the 75 corpus facts before defining compact address widths.

## Limits

This is a cross-source type/identity audit. It selects neither note 18's referent-address reduction nor any canonical byte/address format; no identity implementation or conformance reader is added. A-057's logical outcome model remains the current envelope basis.
