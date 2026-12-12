# A-054 — First-kind identity spaces and claim admissibility

## Question

What can the candidate `assert_claim(subject:Ref, kind:Ref, value:Bytes)` mean at the first-claim boundary, and which identity space must be initialized for `kind` and `subject` to be admissible?

## Evidence

- Note 15 §8.4 and note 16 §4 declare `says(Credential,Ref,Ref,Bytes)` and make `assert_claim` require admissible subject/kind references. They do not define the admissibility predicate or invoke the action in the addressed L:1–L:16 transcript.
- The master `First kind frontier` worksheet retains K-PROP1 (predicate/canonical operation identity as kind), K-PROP2 (property of a kind), and K-PROP3 (recognition/classification rule) as candidates. It separately marks predicate-to-IN bridge open, predicate-valued call typing open, and initial-one derivation open.
- Note 12 §3 distinguishes active interpretation knowledge `K` (grammar, affirmed operations, type map, kind rules, policies, packs) from interpreted state `S` (memberships, claims, permissions, flows and plans). Note 12 §3.5 permits later activation of kind definitions, labels, units and policies, subject to the seed's bounded evaluator and affirmation rules.
- Note 16 §4's foundation bundle includes the `says` predicate and action before it gives a domain-kind creation or classification construction. Its claim guard therefore names a precondition without instantiating it.
- The lab IS prototype uses a string kind key plus a versioned `KindPolicy` fixture reference. That is an explicit prototype assumption, not evidence that the canonical `Ref` is either a K-definition identity or a B-domain entity.

## Candidate identity-space comparison

| Candidate | Identity lives in | Meaning of claim's `kind` operand | What must exist first | Main unresolved risk |
|---|---|---|---|---|
| Predicate/operation identity (K-PROP1) | `K`, the active definition namespace | An immutable definition reference selecting a predicate/signature or canonical operation | Stable cross-reader definition addressing, signature/value typing, and activation at the claim prefix | Calling a predicate's identity a domain kind may conflate executable schema with the subject matter classified |
| Property of a kind (K-PROP2) | `S`, the domain-reference namespace | A domain reference naming a kind object whose metadata/policies describe admissible claims | A stable way to introduce the first kind object and a prior relation/policy capable of describing it | A property relation itself may require a kind definition, creating a regress unless grounded by seed convention or a distinct constructor |
| Recognition/classification rule (K-PROP3) | `K` for the rule; result applies over `S` | A rule/criterion that determines whether a referenced object is an admissible kind or which kind applies | Rule identity and activation, a declared carrier/domain, and non-circular criterion/evidence | Classification cannot bootstrap its own domain or criterion from an unanchored predicate |

These alternatives may be composable in a layered design (for example, a K predicate may classify B-domain kind objects), but the worksheet does not prove that composition or select its contracts. The identity of a claim predicate, the identity of a domain kind, and the identity of a policy/version are potentially three separate references.

## Decision

Do not assign a canonical identity space or first-kind construction. Keep `kind:Ref` and “admissible references” under-specified in the source contract; make the three candidates and their dependencies explicit. For any future executable claim trace, name separate handles for predicate definition, domain kind object, and policy version if the selected profile uses all three, and show which are present in `K` versus `S` at the accepted prefix. Do not treat the prototype's string kind as settling this issue.

## Required discriminator for a complete claim trace

The trace must show: (1) stable identity allocation for the candidate kind; (2) its type/signature and value domain; (3) the authority/evidence that admits its definition or domain object; (4) a prefix-effective `admissible_subject` and `admissible_kind` rule; (5) one accepted claim and refused cases for missing, wrong-sort, inactive, or unsupported references; and (6) replay-equivalent resolution in independent readers. It must say whether the operation being asserted is a K-level predicate, a B-level attribute, or both linked by an explicit relation.

## Limits

This is a source and type-space audit. It adds no type theory, identity constructor, admission policy, or selected candidate. See `experiments/context_probe/first_kind_identity_spaces.csv` for the machine-readable comparison. The required canonical identity and first-claim transcript remain open.
