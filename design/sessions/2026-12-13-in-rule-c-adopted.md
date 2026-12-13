# In-act authority: C adopted — design/communications implication

Owner decision, Morgen Peers, 2026-12-13: **C — authority over both
boundary and member** for an `in` act. Evidence: PR #107 matrix
(C 8 tighter, never looser vs v0.1c; refuses foreign-member admission
and foreign-boundary placement; no extra kernel check, retargeted
duplicated check FND-114; author cost 12 grants vs 6 across 9 owner
pairs, standing grants not per-act tolls). Declared-breaks register
row closes from OPEN to adopted-C in gen-spec/Decisions write-up.

## Design/communications implication (owner-flagged)

C introduces a **notification / acceptance dependency** that A/B do
not have. Cross-owner admission is no longer a unilateral act: it
requires consent from the other owner before the move is legal.

- Reader composer must show cross-owner `in` moves as pending-consent,
  naming which authority is missing (boundary owner, member owner,
  or both), not as errors.
- Consent-seeking is itself a log act (grant request / `may` shape),
  delivered through the contact surface: the other owner's Reader
  shows an incoming request; approval is a grant entry; only then
  does the pending move become legal.
- Partial consent is a first-class visible state: one consent held,
  one outstanding — a typed gap, not a failure.
- Standing scoped grants remove per-act friction; Reader shows
  provenance (grantor, scope, uses remaining) on the legal move.
- Refusal rendering must name the missing consent exactly.
- Open design questions this creates: request expiry, request spam /
  rate limits, delegated acceptance, offline counterparty (pending
  move waits; horizon interaction if suspended-while-consuming),
  notification channel beyond Reader (none assumed; log is channel).

Same-owner admission is unaffected: no prompt, no ceremony.

## Auto-acceptance grant (owner-raised, 2026-12-13)

C also opens a new grant kind: **auto-acceptance** — an owner
pre-consents to admission requests within a scope, until revoked.
Either side may want it: boundary owner auto-admitting members of a
kind/from a counterparty; member owner auto-consenting to placement
in named boundaries. Issues to design: scope shape (counterparty,
kind, boundary, uses, expiry — never unbounded by default);
asymmetry (one side auto, other manual is normal, partial-consent
state still applies); revocation effect on pending vs completed
admissions (completed stand, pending lose consent); visibility
(Reader must show auto-accepted admissions distinctly from manual
consent, provenance names the auto-accept grant); abuse (auto-accept
as silent-absorption back door if scope too broad — scope discipline
is the guardrail). Decided 2026-12-13 (d-112): either side, scoped,
revocable — see `2026-12-13-auto-accept-grant.md`. Mechanism design
adopted; implementation/test pending.
