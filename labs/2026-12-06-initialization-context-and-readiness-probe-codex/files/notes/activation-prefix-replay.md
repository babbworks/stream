# Candidate activation and historical replay probe

## Purpose

Test one necessary initialization property with an addressed transcript:
definition proposals stay inert; a checked and affirmed exact proposal may be
activated; activation is effective from the following address; and replay
interprets each fact with only the rules effective at that fact's prefix.

This advances the previous activation helper, which tested address arithmetic
but did not connect proposal, check, affirmation, activation, and role binding
in one history.

## Source constraints

- The candidate seed language treats definitions as immutable proposals and
  activation as a separate administrative record. The fixed machine must check
  definitions; any stored check artifact must be prefix-bound and cannot be
  trusted as a user-written success flag. Activation is effective at the next
  position.
- The bootstrap transcript requires activation under prefix-effective
  governance and says a new rule cannot use its own newly derived permissions
  to authorize admission.
- The foundational synthesis distinguishes proposal, example success,
  formal proof, authorized governance affirmation, and activation.
- The sources do not supply a frozen wire grammar or a complete governance
  protocol for these steps. This probe makes its additional assumptions
  explicit rather than treating them as settled.

## Executed transcript

The test transcript uses contiguous one-based addresses and this supplied
profile: one fixed reader identity performs a deterministic static check; a
supplied bootstrap steward performs affirmation and activation. A local SHA-256
digest binds these records to an ad hoc canonical JSON representation of the
candidate definition.

| Address | Record | Probe result |
|---:|---|---|
| 1 | Propose an attached-`IS` binding rule plus context type map `types@1` | Definition bundle is pending and inert |
| 2 | Reader checks exact definition digest | Narrow static constraints pass |
| 3 | Bootstrap steward affirms exact checked digest | Governance evidence is recorded separately |
| 4 | Attached `IS` key fact lacks subject and uses `kind:artifact` | `Missing`; F/S derives as frame/sign from bootstrap map `types@0` |
| 5 | Bootstrap steward activates exact definition bundle | Activation admitted; binding rule and type map become effective at address 6 |
| 6 | Same shape and type id | Subject is `Inherited`; F/S derives as world/substance from `types@1` |

The final replay retains the address-4 results: `Missing` subject and
frame/sign context. Later activation does not reinterpret them. The candidate
activation rule only binds attached `IS` facts marked `key` or `set`, and only
reads `entry.target` to fill a missing `subject`. The activated bundle also
changes the mapping for the same type identifier, demonstrating historical
type-map selection at the same next-address boundary.

## Negative cases tested

The tests reject activation without a prior affirmation, affirmation without a
prior successful check, stale digests, a non-steward affirmation/activation,
malformed or broader rule scope, and noncontiguous addresses. Missing bootstrap
type-map knowledge before activation and an identifier absent from the active
map remain ambiguous. Rejected
transcript items do not mutate proposal/check/affirm/activation state in the
probe. The interpreter continues through the sequence so later valid records
can be observed; this is a local test convention, not a refusal-log contract.

## Limits and unresolved decisions

- The reader identity and steward are supplied inputs, not cryptographically
  authenticated identities. The probe does not establish Genesis or root
  trust.
- The digest serialization is local test scaffolding, not STREAM canonical
  bytes or a portable content identity.
- The static checker recognizes only this finite candidate rule shape. It does
  not type-check arbitrary definitions, prove rule safety generally, resolve
  dependencies, calculate closure, check post-activation constraints, or
  establish a complete activation policy.
- A `Check` row models an optional stored check receipt, as allowed by the
  candidate plan; the reader recomputes the check. Its address and actor
  convention are probe choices.
- `Affirm` and `Activate` are explicit, separate governance records here. The
  exact relationship, permitted actors, thresholds, revocation, retries, and
  failure receipts remain unspecified by this probe.
- The role-binding rule and type-map update are activated as one candidate
  bundle for tractability. This does not establish that they must be governed
  or activated together in STREAM.
- The constructed mapping change from frame/sign to world/substance only
  distinguishes historical selection. It is not evidence that either mapping
  is intended for this type identifier.
- Prefix-correct role and type-map behavior alone is not complete context or
  first-entry readiness.

## Result

The connected lifecycle tests pass for this bounded transcript and its listed
negative cases. The evidence supports only the next-address and historical
prefix properties for these candidate definitions. It does not establish a
usable seed, Genesis, general activation semantics, or initialization
readiness.
