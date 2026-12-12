# A-060 — Typed reference constructors across the seed lifecycle

## Question

At each bootstrap/seed constructor, which typed identities are consumed or produced, when do they become externally resolvable, and what survives retirement or refusal?

## Source basis

- Note 15 §3 defines `Ref` as typed stable prior record/definition or committed entity/fact occurrence address; a fresh binder may be used within a transaction but becomes externally resolvable only on success. It proposes `(log_id, attempt_address, fresh_ordinal)` as one possible allocator and distinct address tags for emitted facts, while leaving canonical domain encoding separate.
- Note 15 §4 locates relation/rule/action proposals in definition records, activation in an administrative record, invocation in an action request, and fresh/emit/retire inside action bodies. Check and receipt are mandatory machine behavior, not user-freely asserted commands.
- Plan 12 §§3.1/3.3/6.2 requires stable log and entry/fact identities, first-only Genesis, prefix-effective activation, and position-based addresses. It does not define how Entry address and fact index compose for a multi-fact record or refusal outcome.
- Note 16 §4 uses record-and-slot definition references and tagged fact occurrences such as q9/q14. Its move retires exact named occurrences and emits a new one atomically.
- Note 18 §§2–5 proposes a tagged birth occurrence address as entity Ref, uses a grant occurrence itself as a one-use capability, and keeps fresh reservation local until commit. Retired claim liveness does not erase referent identity; refusal exposes no live entity.
- A-057–A-059 separate logical outcome position, request key, digest, content identity, address/occurrence identity, credential and receipt.

## Constructor crosswalk

The companion CSV maps the constructors at the level the sources allow. This note highlights the ordering and lifecycle constraints:

1. **Genesis:** establish a log identity, root/authority premise and initial profile state at the first working-log position. Root identity type and projection are still open (A-055). Genesis's position is a logical outcome/entry boundary; it must not be confused with a content hash or root Credential.
2. **Definition proposal:** assign a stable definition occurrence address before activation. The definition's content digest can prove exact bytes for a check/affirmation, but pending address existence is not active meaning. Note 16's record-and-slot is a candidate subaddress convention, not an encoding decision.
3. **Check and affirmation:** check result and governance affirmation refer to the exact proposal digest/address and effective prefix. The reader recomputes or validates a prefix-bound receipt. These results cannot be user-asserted success flags. Whether check receipts get a canonical position is open; affirmations are transcript records in the candidate lifecycle.
4. **Activation:** cite an exact bundle and admission evidence; accepted activation becomes effective from the following position. A refusal must not partially activate definitions. A stable definition reference may exist before it can be invoked.
5. **Invocation:** cite an active action-definition address, typed operand references, authenticated caller evidence and idempotency key. The submission key names the attempt/retry class, not the resulting fact occurrence. Accepted invocation produces one logical outcome position and a receipt; the position/fact mapping is open.
6. **Fresh output:** reserve a local typed binder to allow atomic outputs to refer to one another. External resolution happens only after commit. If refused, no fresh referent becomes live or addressable. Note 18 permits using a tagged birth occurrence as referent identity, but exact ordering/tag constraints are open.
7. **Emit:** create a fresh fact occurrence address on successful commit, even when its tuple equals another occurrence. The fact's active/liveness state is derived separately from its immutable historical identity.
8. **Retire:** name the exact live occurrence and an authorized write scope; retirement changes active status, not historical bytes or address identity. It does not automatically erase a referent whose birth occurrence is a separate protected identity.
9. **Refusal:** produce a logical outcome position and refusal record identity without publishing local fresh outputs or changing K/B/C. The receipt/key mapping may advance in audit history. This position is neither a fact occurrence nor an accepted semantic Entry unless the future record type explicitly composes them.

## Identity and lifecycle constraints

| Constraint | Status from sources | Consequence |
|---|---|---|
| Same key and digest retry returns prior receipt | Explicit candidate rule | No duplicate domain effects or new accepted occurrence; duplicate delivery audit remains optional |
| New key can create a distinct occurrence even with equal tuple content | Explicit candidate rule | Content equality is not occurrence identity |
| Same key with different digest is a conflict | Explicit candidate rule | Do not overwrite the prior key→receipt binding |
| Fresh local identity is not externally resolvable before commit | Explicit candidate rule | Atomic staging can refer to outputs without leaking them on refusal |
| Retirement preserves historical occurrence identity | Explicit candidate rule | Current liveness and stable identity require distinct fields/predicates |
| Pending definition address does not imply active definition | Explicit candidate lifecycle | References must carry or resolve prefix-effective status |
| Name/display string does not define identity | Plan 12 explicit | Rename and name collisions cannot rewrite canonical references |
| Kernel/seed digest is distinct from recorder authentication | Plan 12 integrity boundary and v1 identity page | Hash establishes bytes under a commitment, not authorship or claim truth |
| Entry, outcome, and child-fact positions have a fully specified address algebra | Not established | Requires constructor table and canonical address grammar before compact widths |

## Decision

Adopt the constructor crosswalk as a research constraint, not as a selected representation: every constructor must state consumed identities, output identities, prefix/liveness rule, and refusal behavior. Keep the identities typed even where note 18 offers address reuse. Specifically, a birth-fact address may also serve as a `Ref` only via its declared tag and commit-time publication rule; a grant may be identified by its occurrence in note 18's one-use case, but that simplification does not collapse request key, capability tuple, or receipt identity.

## Unresolved interface decisions

- Whether Genesis is an Entry, an outcome variant, or a special preamble-bound record; address `1:1` is established only in v1 evidence and should not silently dictate the candidate scheme.
- Whether the plan's `(log, segment, sequence, fact_index)` labels one entry and all its facts, or whether entry position and child fact ordinal use distinct types.
- Whether definition IDs are record/slot addresses, content hashes, or pairs of address plus digest. Note 16 uses record/slot; exact canonical identity is open.
- Whether rejected attempts reserve a logical outcome address before action-effect local IDs. Regardless of mechanism, refusal cannot publish local fresh outputs.
- How multiple output fact IDs are ordered and whether two equal output tuples in one atomic action remain distinct (note 15/18 occurrence semantics support distinct occurrences, but canonical order is open).
- How external/imported referents enter a space where entities normally use tagged birth-occurrence addresses.

## Limits

This is a source-derived constructor inventory; it does not choose any address algebra or alter the plan. The CSV status column distinguishes established source rule, candidate reduction, and unresolved contract. The full conformance counterexamples remain future work after the address/profile decisions are made.
