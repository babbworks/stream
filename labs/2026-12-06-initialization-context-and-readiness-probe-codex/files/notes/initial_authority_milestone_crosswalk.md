# Initial authority by milestone: first claim, grant, and protected action

## Question

Does readiness require an explicit ordinary `MAY` grant before the first claim or first ordinary operation, or do the sources distinguish bootstrap authority, attribution, grants, and protected actions?

## Source reconciliation

The candidate sources distinguish four authority mechanisms:

1. **Genesis root trust:** Plan 12 §3.3 requires a first-entry Genesis that names root principal(s), makes initial administration available, and admits the first recorder as a root. It says root trust is a seed-boundary convention. The constructor and lowering are not fully defined.
2. **Bootstrap stewardship:** Note 16 supplies authenticated/profile-level steward Credential C0. It explicitly separates C0 from domain `Ref` and later `principal(Ref)`. C0 proposes/activates definitions, creates referents, attests a binding and issues grants in its addressed semantic sequence. That sequence assumes log identity and C0 from the profile; it does not contain Plan 12 Genesis.
3. **Claim attribution:** Note 15 §8.4 and Note 16 declare `says(Credential,Ref,Ref,Bytes)` and an `assert_claim` action taking the authenticated caller as author. Its listed guard is admissible subject/kind references; neither example specifies a prior ordinary MAY grant. Note 16 never invokes the claim action. A-084 supplies one conditional positive claim, but adds a Genesis G4 RootId extension, K-PROP1 predicate identity, an allowlisted `label(Ref,Bytes)` definition and a profile authorization rule.
4. **Scoped delegated action:** Note 16 L:14 issues a one-use grant to principal P for an exact active move action and boundary B. At L:15 the protected move requires authenticated/bound actor CP, principal(P), live grant occurrence q14, live membership occurrence q9 and scope checks. L:16 refuses a later attempt with spent/stale occurrences.

## Finding

An explicit ordinary grant is not shown as a prerequisite for bootstrap definition activation, referent creation, or the example's attributed claim. That does not establish that these actions are unrestricted or normatively grant-free: they rely on bootstrap stewardship/authenticated caller and additional guards, and the claim guard's “admissible references” rule is not defined. The protected move is different: its example explicitly requires a named live grant. Therefore “ready to process an input,” “ready to accept a first claim,” “ready to issue a first grant,” and “ready for a protected action” are separate readiness claims.

The A-090 composition now supplies one conditional Genesis-prefixed semantic trace: it maps authenticated C0 to a distinct RootId R0 under a G4 extension, uses a modified F* bundle and an explicit claim admissibility/authorization profile, then replays the shifted Note 16 authority milestones. It remains a hand-worked semantic composition, not a canonical or independently executed replay. It also excludes initial Book quantity and first-TO accounting. Thus the semantic milestone sequence is represented, while selected adapters, canonical identity/addressing, authenticated verification, quantity initialization and reader parity remain open.

## Consequences for initialization work

- Do not require an ordinary MAY grant for every possible first accepted input; deterministic refusal and seed-level activation are different capabilities from a domain operation.
- Do not infer that `assert_claim` is grant-free from an omitted guard. The chosen profile must state the guard and evidence policy explicitly.
- Do require an explicit, live, scoped grant for the Note 16 protected move example. Its use is occurrence-specific and single-use in that trace.
- Keep Credential, RootId, domain Ref, principalhood, grant occurrence, submission key, and receipt as separate identity roles unless a typed adapter is selected.
- Preserve the refusal and duplicate-retry distinction: the spent/stale attempt is a new refusal outcome; a same-key/same-digest retry of the accepted move returns the previous receipt without re-execution.

## Machine-readable crosswalk

`experiments/context_probe/initial_authority_milestone_crosswalk.csv` records actor type, grant requirement, source trace, guards, state effect, limitations, and Genesis integration gap for seven milestones. It is designed to prevent a broad “first-entry ready” label from hiding operation-specific prerequisites.

## Next discriminator

A-090 now covers the Genesis-prefixed semantic sequence through first claim, first grant, protected move, refusal and same-key retry under the stated additions. The remaining discriminator is to resolve or source the G4/root and claim-profile additions, compose a selected initial-quantity/first-TO route, encode the full trace under an owner-selected canonical record interface, and compare independent readers. Until those steps are evidenced, this remains a source-bounded readiness crosswalk, not a selected policy or conformance result.

## Validation and limits

Checked each milestone against Plan 12 §3.3, Note 15 §§8.1/8.4/8.7/8.8 and Note 16 §§1/3–7 and L:1–L:16, plus conditional traces A-084/A-085/A-090. Parsed the seven-row CSV for consistent fields and unique milestones. No tests were run. The crosswalk does not decide root type, grant policy for claims, initial quantity/first-TO route, or Genesis serialization.
