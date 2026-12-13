# Auto-acceptance grant: either side, scoped, revocable

Owner decision, Morgen Peers, 2026-12-13 (d-112), following in-rule
C (d-110, both boundary and member authority for an `in` act) and its
notification/acceptance dependency
(`2026-12-13-in-rule-c-adopted.md`).

**Decision: auto-acceptance grant, either side, scoped, revocable.**
An owner may pre-consent to admission requests within a declared
scope, until revoked. Either side may hold one: the boundary owner
auto-admitting members of a kind or from a counterparty; the member
owner auto-consenting to placement in named boundaries. Asymmetry is
normal — one side auto, the other manual — and the partial-consent
state still applies until both consents are held.

## Terms

- **Scoped, never unbounded by default.** The grant names its scope:
  actions, counterparty, kind, boundary, limit, uses, validity.
  A scope field left open is a typed absence to be refused or
  explicitly declared open by the grantor, never a silent wildcard.
- **Revocable.** Revocation kills pending consent: admissions still
  waiting on the other side, or not yet acted on, lose the
  auto-consent and return to manual/pending. Completed admissions
  stand; revocation is not a reversal of history.
- **Reader distinguishes auto from manual.** An auto-accepted
  admission is shown distinctly from manual consent, with provenance
  naming the auto-accept grant (grantor, scope, uses remaining), so
  no admission appears consented-to by a person who never saw it.
- **Silent-absorption guardrail.** Broad scope turns auto-accept
  into a silent-absorption back door — the failure refusal
  totality (d-094) and typed absence (d-095) exist to prevent.
  Scope discipline is the guardrail: narrow scope, uses and validity
  bounds, and Reader visibility are what keep pre-consent from
  becoming ambient consent.

## Standing

Mechanism design adopted by owner decision; implementation and
settling tests pending (grant shape in Legal(), pending-consent
lifecycle under revocation, Reader rendering, scope-field absence
refusals). Gen-spec-1 standing remains proposal until adoption
criteria are met and the owner adopts. Recorded in Decisions log
d-112; finding FND-125.
