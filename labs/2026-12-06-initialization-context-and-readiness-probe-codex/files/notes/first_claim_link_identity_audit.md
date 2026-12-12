# First-claim trace audit against identity, evidence and link prerequisites

## Scope

This is a static reconciliation of the conditional G4/K-PROP1 Genesis-to-first-claim trace in `conditional_genesis_first_claim_trace.md` and its CSV against the source requirements and A-116–A-119. It does not change or invalidate the analytic witness. It grades what the witness actually supplies after the newer identity/evidence/link distinctions were made explicit.

## Findings

The trace correctly separates four concepts that must stay separate:

- Envelope proof authenticates the caller credential; it does not establish the truth of the claim payload.
- The `says(C0,P,d_label,value)` occurrence records attribution and explicitly does not emit `label(P,value)` or prove the claim.
- Profile authorization for bootstrap actions and for the no-MAY claim is a conditional rule assumption; it is not yet an addressed, typed `authorized_by` relation.
- Retry identity `(key,digest)` is an operational deduplication lookup, while a distinct key may create an equal-content new occurrence.

The trace does **not** define canonical fact identity/order, the evidence scope of an entry, typed links from activation to its proposal bundle, a stable address for the claim, or durable refusal/retry record encoding. Several rows say facts have stable fresh IDs while the note correctly says canonical allocation remains open. The audit narrows that wording: “ID” here is a trace placeholder, not a contract or proof of uniqueness.

See the [step crosswalk](../experiments/context_probe/first_claim_link_identity_audit.csv) for all eight positive/negative/retry steps. No row qualifies as an executable typed witness under A-116–A-119. The trace remains useful as a conditional semantic composition and as a checklist of missing contracts.

## Readiness impact

- **R05:** Still partial. Need canonical entry/fact representation, ordered facts, address assignment, and per-fact evidence scope.
- **R06:** Still partial. Need prefix-effective identity and role/context derivation for every referenced actor, subject, kind, action and evidence occurrence.
- **R08:** Still open. Caller authentication, root mapping, effective policy authorization, evidence evaluation and durable outcome remain separate unresolved contracts.
- **R11:** Still partial. First accepted and refused submissions need canonical addressed outcomes and retry behavior.
- **Stage A / R07:** Typed links may participate in guards/effects and therefore cannot be omitted from supported-cell contracts; the current trace selects none.

The trace does not need claim-support evidence merely to record an attributed claim whose truth is explicitly unasserted. It does need a separate contract for the envelope proof and for any premise or rule that authorizes acceptance. This avoids the opposite mistake of requiring every claim to cite truth evidence simply because an evidence-reference field exists.

## Decisions and limits

No new policy is selected. Keep the G4/K-PROP1 trace conditional; do not promote its no-MAY claim route, root adapter or allowlist. Future executable vectors must assign exact fact addresses, show explicit or rule-defined authorization dependencies, distinguish authentication from evidence, and give refusal/retry records. This reconciliation is review evidence only; it does not execute a reader or close a readiness gate.
