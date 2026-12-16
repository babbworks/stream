# Notification / acceptance parameters proposal 2026-12-16

Proposal only, nothing adopted. In-rule C d-110 and auto-accept d-112 decided; parameters below need owner disposition or profile defaults.

## Request
Consent request is a log act citing pending act, missing authority side boundary/member, scope, expiry anchor time, rate class. Reader pending-consent badge names missing side, never implies approval.
Default expiry: earlier of grant validity, board horizon, profile request TTL. Expired request is typed gap, renewal is new act citing expired request.
Spam: per counterparty/kind/boundary token bucket in grant/profile; excess requests refused typed, not silently dropped. Auto-accept never unbounded; unspecified scope field refused or explicitly declared open, never silent wildcard.
Delegation: acceptance authority delegable only scoped counterparty/kind/boundary/uses/expiry, revocable; delegate cannot widen. Revocation kills pending consent, completed admissions stand.
Offline: request remains pending until expiry; no presumed consent. Standing auto-accept may complete offline if scope matches and grant live at act anchor time.
Horizon: suspend-consuming request clock runs; suspend-holding pauses only if declared at initiation. Closure offer/force: pending requests settle, expire, or typed gap in close record.
Provenance: Reader distinguishes manual, delegated, auto-accept grant id, forced closure authority. Kernel verdicts never depend on notification delivery channel; log is channel of record, external notification is Reader/profile service.
Open owner choices: default TTL values by profile, rate defaults, whether delegation allowed in base or profile only, external notification acknowledgement recorded or Reader-only.
