# Typed transition decomposition across IN, IS, MAY and TO

## Purpose and status

This source-grounded decomposition follows note 18's next analysis: identify shared transition machinery and the laws that remain relation-specific. It compares the codeable plan's four signatures and effects with the occurrence-rewrite candidate, the existing lab prototypes, and the 64-cell Stage A matrix. It is a research crosswalk, not a ratified operator specification or implementation.

## Shared candidate transition shell

Plan 12's reference fold accepts one fact/operation under the active knowledge prefix and returns `Accepted(new_state, derived_delta)` or `Refused(reason_code, evidence_context)`. Note 16 refines actions into exact occurrence reads/consumes and fresh typed outputs:

```text
request = (definition_ref, typed_operands, authenticated_envelope, evidence)
K_n = definitions effective before address n
S_n = state reconstructed at prefix n

require active definition and valid typed operands
check guards against the complete declared pre-state scope
stage family-specific consumes C and outputs A
check authorized writes, types, and family/domain constraints on S_n + delta
atomically append the accepted event and commit the active-state delta

on refusal: append the declared refusal/audit outcome; do not commit domain delta
```

In the occurrence-rewrite view, the active base projection is a proposed `B_next = (B_current − C) ∪ A`, while history always appends and retains the accepted event and retired occurrences. Derived projections are recomputed or correctly maintained under prefix-effective definitions. A retry returns the original outcome under the declared idempotency key; a distinct equal occurrence remains distinct.

This shell is common mechanics, not a common meaning. Exact framing, canonical addresses, authenticated envelopes, append durability, and deterministic refusal ordering remain unimplemented/open.

## Family-specific typed crosswalk

| Family | Candidate type/signature (plan 12 §4) | Pre-state guard inputs | Typed effects | Family-specific postconditions / laws | Meaning of `out` | Lab evidence and boundary |
|---|---|---|---|---|---|---|
| **IN** | `(subject: member, object: boundary)` | Endpoint identities/types; current membership; complete containment path when checking cycles or scope; policy for multiple memberships/parenthood | `into`: append a named membership/parent occurrence. `out`: consume/close one exact live matching occurrence while retaining its history. | No unmatched close; cycle refusal only where declared; overlapping/multiple membership policy is explicit. Distinguish direct parenthood from transitive containment and temporal participation. | Close named membership. | Matrix lists candidate instant behavior; no standalone `IN` transition implementation. Note 16 exercises a `parent` forest example, not the general IN relation family, temporal intervals or multiple membership. |
| **IS** | `(subject: entity, kind: property, measure: value)` | Resolved subject/kind, active kind definition/version, value type, cardinality/conflict policy, prior active claims in relevant actual/possible projection | `into`: append attributed immutable claim occurrence. `out`: append a supersession/withdrawal relation to the named prior assertion; do not erase history. | Single-valued conflict is either refused or exposed by explicit policy; multi-valued is permitted only under the kind definition; unknown/ambiguous policy must not silently choose a winner. Corrections name their target. | Supersede/withdraw a named assertion. | `is_transition.py` covers only `IS/into/instant` with a string fixture and candidate cardinality policies. It does not implement `IS/out`, canonical role resolution, or external truth. |
| **MAY** | `(subject: principal, object: action-or-scope, kind: policy)` | Authenticated actor binding; root/issuer path; exact active action and target scope; live grants, delegation limits and temporal conditions; complete authority scope | `into`: append a named grant occurrence. `out`: consume/revoke a named grant occurrence; retain grant and revocation events. | No implicit transitivity. Delegation cannot exceed the source grant. Expiry, scope, root path, multi-root/threshold policy and descendant behavior after revoke must be declared. Proposed authority cannot authorize its own activation or guard in the same pre-state. | Revoke a named grant. | Note 16 exercises one-use grant issuance and consumption inside its protected move trace under a supplied C0 profile. There is no standalone `MAY` operator transition, general delegation/revocation, or authenticated Genesis-to-grant implementation. |
| **TO** | `(subject: anchor account, object: counterpart, kind: unit, measure: exact q)` | Resolved accounts/unit and book boundary; direction relative to subject; exact scale/quantity; source/sink/conversion policy; authority and temporal settlement conditions | `out`: paired postings subject `−q`, object `+q`. `into`: reverse those postings. Possible-mode effects go to a planning projection. | Exact nonnegative q, compatible unit/scale, checked arithmetic, explicit overdraft policy, and per-book/unit conservation for internal transfers. External flows, conversion and loss require explicit source/sink/transformation rules. | Direction of transfer relative to subject; it does not close an occurrence. | `to_transition.py` covers one `TO/out/instant` paired-leg shape with caller-supplied account/unit fixtures. It does not prove settlement, all TO payload semantics, external-boundary rules, or all directions/phases. |

The role names in this table follow the candidate plan. They do not establish that every historical source fact maps losslessly to that signature; the corpus role audit found substantial omissions/attachments and candidate-only inheritance.

## Cross-cutting modality and phase

- `actual` and `possible` are separate projection modes in the candidate plan: possible claims/plans do not silently alter actual state or authority. This does not make an actual-mode claim external-world truth.
- `instant`, `begin`, `end`, and `sample` are temporal shapes, not evidence-quality labels. `sample` is described as a point observation in an ongoing series, but relation-specific target time, provenance, and projection effects remain open.
- The current matrix labels 16 `relation × direction × modality` instant cells as candidate defaults and 48 begin/end/sample cells as open/unsupported. Even the instant cases retain open guards/refusal details. Thus this table is not evidence that all 64 cells have operational semantics.

## Shared mechanism versus distinct laws

**Potentially shared:** typed occurrence addressing; prefix-effective definition lookup; authenticated request envelope; exact named read/consume sets; pre-state guards; staged effect bundles; post-state validation; atomic acceptance; append-only history; deterministic refusal receipts; retry/idempotency; replay and derived-view maintenance.

**Cannot be merged without preserving distinctions:** membership topology/intervals; claim cardinality and supersession; authority provenance, delegation and revocation; paired numeric postings and conservation boundaries. A generic consume/produce container does not supply these family laws. In particular, `MAY` is not just another `IS` claim, and `TO` is not generic retirement/creation: its paired arithmetic and boundary determine conservation.

## Exact gap relative to the prototypes

| Family | Standalone candidate transition | Matrix states | Strongest available example |
|---|---|---|---|
| IN | absent | candidate instant cells only; non-instant open | note 16's constrained parent forest move |
| IS | one `into/instant` transition | candidate instant cells only; non-instant open | corpus-backed attached dimension claim with fixture kind policy |
| MAY | absent | candidate instant cells only; non-instant open | note 16's bounded one-use grant and protected move under C0 |
| TO | one `out/instant` transition | candidate instant cells only; non-instant open | exact cancelling two-leg PAY shape with supplied account/unit catalogs |

No common executable `step` combines these four transitions. Tests of the two narrow prototypes do not establish the shared shell or family-wide semantics. No Stage A freeze or owner decision is inferred.

## Next evidence to close the design gap

To move from this decomposition to a sound common evaluator, define one conformance case per family/direction/modality/phase that is intended to be supported, with: exact typed operands; prefix definition and identity; guard witness occurrences; staged consume/output sets; post-state constraints; refusal code and precedence; actual/possible projection; evidence and time semantics; and expected replay state. Keep the 48 non-instant cells marked unsupported until a source or owner decision gives them meaning. Exercise MAY revocation/delegation and IN close/multiple-membership cases before claiming the shared mechanism covers the full operator set. Require exact TO unit/boundary cases and IS conflict/correction cases. Then compare two readers on canonical vectors.

## Sources

- `docs/creation/review/12-codeable-unfolding-kernel-plan.md` §§4–6, Stage A and Stage D/E acceptance criteria.
- `docs/creation/review/15-candidate-seed-language-and-activation.md` §§5–10.
- `docs/creation/review/16-seed-dependencies-and-bootstrap-transcript.md` §§4–7.
- `docs/creation/review/18-seed-reduction-against-the-transcript.md` §§5, 8–9.
- Lab `experiments/context_probe/operator_matrix.csv`, `is_transition.py`, `to_transition.py`, and `notes/source-evidence-and-stage-a.md`.

## Status

Typed family mechanics and gaps cross-audited. No family policy, full transition matrix, or common implementation is selected or completed.
