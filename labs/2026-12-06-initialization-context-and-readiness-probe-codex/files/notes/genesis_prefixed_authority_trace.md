# Genesis-prefixed authority and first-claim trace

## Purpose and evidence grade

This is an address-shifted semantic composition of Plan 12 Genesis, the Note 16 bootstrap/protected-move transcript, and the A-084 first-claim witness. It tests whether the source-level authority paths can coexist in one prefix order. It is a conditional review model, not a canonical transcript, runtime execution, owner decision, or full initialization proof.

The row-level trace is `experiments/context_probe/genesis_prefixed_authority_trace.csv`. It has 19 rows: Genesis, 17 newly positioned logical outcomes, and one same-key retry that creates no new logical position.

## Composition and address derivation

Start with a new Plan 12 style Genesis at L:1. Under an explicit G4 extension, the seed authenticates Credential C0 and maps it to distinct RootId R0; Genesis roots contain R0, and the first-recorder check maps authenticated C0 to R0. This is not a literal implementation of Plan 12's underspecified root-principal field. The profile must define the typed mapping and its authentication.

Shift Note 16's original sequence after Genesis:

| Note 16 position | Composed position | Event |
|---|---|---|
| L:1 | L:2 | Propose F* |
| L:2 | L:3 | Activate F*, effective L:4 |
| L:3–L:7 | L:4–L:8 | Create R, B, A, C, P |
| inserted | L:9 | First attributed claim, before any explicit ordinary grant occurrence |
| L:8–L:14 | L:10–L:16 | Attachments, D proposal/binding/activation, first scoped grant |
| L:15 | L:17 | Protected move using new occurrence references |
| L:16 | L:18 | Spent/stale refusal |

The two-position shift after old L:7 accounts for both the inserted Genesis and the inserted claim. The original q9 and q14 occurrences become newly allocated q11 and q16. They are not the original addresses. All fresh references, definition slots, digests, receipts and dependent references would have to be recomputed under any actual address scheme.

## Added assumptions needed to make the composition coherent

1. **G4 root extension:** a versioned profile maps authenticated C0 to RootId R0, admits R0 in Genesis, and lets C0 perform designated bootstrap actions through that mapping. Credential, RootId, Ref, and principalhood remain separate.
2. **Extended foundation bundle F*:** Note 16's F is modified to include `label(Ref,Bytes)`, its stable definition identity `d_label`, an explicit claim-kind allowlist, and the claim action. F* has a new identity and digest; it is not Note 16's original F.
3. **Claim admissibility:** at L:9, `entity(P_g)` is true; `d_label` is active from L:4, allowlisted and signature-compatible; the local scope is complete. The action takes the authenticated caller as author and appends `says(C0,P_g,d_label,value)`. It does not append `label(P_g,value)` or establish truth.
4. **Grant policy:** the assert action has no claim-specific ordinary MAY requirement in this candidate profile. This means no explicit domain grant occurrence is consulted at L:9; it does not assert that Genesis has no initial administrative capability or that Plan 12's Genesis-to-MAY projection is absent.
5. **No initial Book quantity:** this trace tests the authority/claim path only. It does not claim first-TO or accounting readiness.

## Result

Under those assumptions, one prefix order can place an attributed claim at L:9 before the first ordinary grant occurrence at L:16, then issue a scoped grant, execute the protected move, refuse a spent/stale retry, and preserve same-key retry idempotency. This shows there is no logical ordering contradiction between the candidate milestones once the added authority and claim rules are supplied.

It does **not** show that the candidate is intended or conforms. Note 16's source transcript starts with C0-supplied profile identity and has no Genesis. A-084's Genesis path uses a different, explicitly conditional G4/K-PROP1 profile. F* must be changed to support the claim. The first grant and protected move retain Note 16's semantic guards, while canonical event bytes and addresses are missing.

## Invariants checked in the table

- Genesis is L:1; no later Genesis is introduced.
- F* is usable only after its L:3 activation, from L:4 onward.
- P_g exists before the L:9 subject-admissibility check.
- No explicit claim-specific grant occurrence exists before L:9; the first grant q16 appears at L:16.
- D activated at L:15 is usable from L:16; P_g becomes principal only then.
- The move at L:17 reads q11 and q16 from its pre-state, retires both, and emits the new parent occurrence atomically.
- The L:18 refusal changes no domain state. Same-key/same-digest delivery of the accepted L:17 move returns its prior receipt without a new logical position.

## Next required work

To make this more than a semantic composition, choose or source the G4/Genesis and grant adapters, freeze claim admissibility and F* identity, define the canonical record/outcome interface and occurrence addressing, then execute every prefix in two independent readers. Separately resolve the initial quantity and first-TO route. Until then, R04/R08/R09/R10 and Stage D remain partial or open; this trace must not be used to claim initialization readiness.

## Validation and limits

The CSV was generated with Python's CSV writer and structurally checked for 19 consistent rows, Genesis L:1, claim L:9, first grant L:16, protected move L:17, refusal L:18, and retry with no new position. The address shift was checked directly against Note 16's L:1–L:16 table. No tests or reader were run. This is a hand-worked semantic trace, not canonical bytes, exact receipt data, authenticated crypto evidence, or independent replay.
