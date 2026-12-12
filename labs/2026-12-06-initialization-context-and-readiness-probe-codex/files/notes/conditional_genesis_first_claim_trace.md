# Conditional Genesis-to-first-claim trace

## Purpose and status

A-083 found no complete source-selected Genesis-to-claim authority route. This artifact makes one **conditional semantic witness** explicit so its supplied assumptions can be reviewed and falsified. It does not claim that the profile is intended, canonical, executable, or ready for implementation.

The trace uses a proposed G4-style extension: the seed profile authenticates Credential C0 and maps it to a distinct typed RootId R0; Genesis roots contain R0, not C0. A versioned adapter gives R0 bootstrap authority for definition proposal/activation. RootId is distinct from Credential and ordinary domain Ref. This extension does not silently reinterpret Plan 12: its root-principal sort and Genesis encoding must be explicitly reconciled with RootId. It uses the K-PROP1 first-kind candidate: a stable active predicate-definition Ref can serve as the claim's `kind` operand. A candidate `label(Ref,Bytes)` definition is explicitly allowlisted as claimable. Subject admissibility means a committed entity Ref in a complete local scope. `assert_claim` requires an authenticated caller and these two admissibility checks but no separate ordinary MAY grant. These are added profile decisions because the sources leave the Genesis RootId extension/adapter, K-PROP1, allowlist, and “admissible references” predicate open.

The ordered trace and negative/retry cases are in [`conditional_first_claim_trace.csv`](../experiments/context_probe/conditional_first_claim_trace.csv).

## Conditional positive path

1. Segment 0 supplies a bounded reader/profile, primitive Ref/Bytes/Credential types, and authenticated C0 evidence. The profile maps authenticated C0 to distinct RootId R0 and grants the candidate bootstrap role; this is the G4 extension from A-055, not source-selected.
2. L1 is Genesis, the first working-log entry. It binds the log/profile and records R0 as the typed bootstrap root after verifying the envelope credential maps to it under a single-root candidate policy. This trace has no initial Book quantity and does not claim readiness for TO.
3. L2 proposes the base `entity(Ref)`, candidate property `label(Ref,Bytes)`, attribution relation `says(Credential,Ref,Ref,Bytes)`, and creation/claim actions. L3 activates the checked bundle; `d_label` becomes usable at L4.
4. At L4 the authenticated steward creates P with `entity(P)` and `boundary(P)` under the candidate `make_node` action.
5. At L5 the profile's admissibility guard checks `entity(P)` in the complete prefix and that `d_label` is active, allowlisted, and has the declared `(Ref,Bytes)` signature. The machine appends `says(C0,P,d_label,value)`; this records an attributed claim and does not emit `label(P,value)` or prove its truth.

The path avoids a self-typing cycle because primitive Ref and the allowlisted definition reference are supplied at explicit prefixes. That is a selected analytic construction for this trace, not a proof that K-PROP1 is the intended first kind.

## Negative and retry discriminators

- Missing/invalid envelope proof: authentication fails even if the payload claims C0; semantic projections stay unchanged, while the candidate durable refusal path remains to be specified.
- Unknown subject: in a complete local entity scope, `entity(U)` is false and the candidate guard refuses. Under an incomplete replica, Note 15's absence rule requires Unknown/Incomplete rather than false/refusal.
- Pending/inactive kind definition: reject use before its effective activation prefix.
- Active but unlisted/wrong-signature kind: reject under the explicit allowlist/signature policy. Whether the intended admissibility rule should distinguish these is open.
- Same authenticated key and digest: return the L5 receipt without another domain event. Equal claim content with a distinct key is a distinct occurrence.

The CSV marks refusal addresses/codes, digest coverage, receipts, and stable occurrence addresses as open where the source lacks them. It is a symbolic semantic sequence, not canonical bytes or an executed reference-reader result.

## What this advances and what it does not

It demonstrates that the candidate documents can be composed into a *conditional* first attributed claim without requiring a prior domain `principal(Ref)` or a protected-move grant, once a direct bootstrap-authority adapter and explicit claim-kind/subject admissibility policy are supplied. It isolates claim readiness from the still-open initial Book/TO route. It also identifies the exact first-claim choices that prevent a source-derived positive transcript.

It does not resolve the owner-intended first kind, provide a universal `admissible(Ref,role)` predicate, establish root authentication cryptographically, freeze syntax/addresses/refusal records, or pass independent-reader replay. No general first application claim is claimed ready.

## Decision and limits

Keep the trace as an analytic K-PROP1/G4 review vector. Do not promote its allowlist, RootId extension/adapter, or “no explicit grant” behavior to the design. A selected profile must replace each assumption with a source/owner decision or a specified contract and then execute positive and negative vectors in independent readers. The CSV was parser-checked for row shape and unique step IDs, and its L1 root/C0 author fields were checked by step ID; no tests were run.
