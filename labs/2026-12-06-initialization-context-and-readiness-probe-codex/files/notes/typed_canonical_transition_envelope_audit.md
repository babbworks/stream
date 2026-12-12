# A-057 — Typed canonical transition envelope and outcome boundary

## Question

What is the minimum typed boundary that can connect submitted input, prefix-effective `step`, accepted semantic facts, and durable refusal/retry history without placing system outcomes inside domain projections?

## Source constraints

- Plan 12 §2.2 proposes one semantic AST: `Entry(entry_time, recorder, facts[], evidence_refs[])` and `Fact(relation, direction, modality, phase, role_mask, role_values, qualifiers)`. Recorder, evidence and time are explicit; evidence/confidence are not inferred from the verb.
- Plan 12 §3.4 sketches decoding, address resolution, `step(knowledge_at(address), state, fact)` and recording the outcome. It says refusal does not change K or S and requires canonical bytes, addresses, chain integrity, recorder authority, retries and segment boundaries.
- Plan 12 §§1 and 5 say the log is an ordered trace of accepted operations and recorded refusals; `step` yields `Accepted(new_state, derived_delta)` or `Refused(reason_code, evidence_context)`, and the journal records submission outcomes. Retries use a fixed submission key; identical facts with distinct keys remain distinct occurrences.
- Plan 12 §§6.1–6.3 require canonical bytes, canonical-entry hashing, stable entry/fact addresses and separately specified integrity/signature identity binding. Hash integrity alone does not prove author identity or claim truth.
- Note 15 defines eight seed forms, says checks and receipts are mandatory machine behavior rather than a ninth user command, reserves some metadata, and requires atomic finite effects. Failed attempts advance audit/idempotency history only; knowledge K and base state B remain unchanged.
- Note 16 says an identical retry of the accepted move with the same authenticated submission key and digest returns the prior receipt without a new domain event. Reusing a key with different payload is a conflict. It also says fresh ordering, emitted fact ordering, request identity, receipt fields, and deterministic refusal precedence remain open.
- Plan 12 BKL-06 proposes durable refusal records carrying attempted fact digest, recorder, reason code and relevant rule/version address, preserving domain projections and returning the same outcome on retry.

## Candidate conceptual envelope

This is an interface decomposition, not a selected wire schema:

```text
Attempt = {
  submission_key,
  submitted_bytes,
  presented_identity_proof,
  transport_metadata?             # not semantic input unless policy says so
}

Outcome = Accepted | Refused

Accepted = {
  journal_position,
  authenticated_recorder,
  canonical_entry: Entry,
  input_digest,
  receipt
}

Refused = {
  logical_journal_position,
  submission_key?,
  submitted_digest,
  claimed_identity?,
  authenticated_recorder?,
  stage,
  reason_code,
  rule_or_profile_refs?,
  evidence_context?,
  receipt
}
```

Optional fields are deliberate: malformed bytes may not contain a parseable key or claim; unauthenticated input may have no authenticated recorder. The submitted-bytes digest can identify malformed attempts, while a canonical AST digest can be recorded only after successful canonical decoding. Whether both digests are needed is open. A Refused value here means a refusal outcome admitted to the journal; plan 12 requires such outcomes to join the ordered logical trace and therefore have a logical position. The way pre-admission errors become journal records is still unspecified.

### Source-derived logical journal constraint

Plan 12 §1 explicitly defines the log as an **ordered trace of accepted operations and recorded refusals**; §5 says the journal records submission outcomes including refusals. Therefore, whenever a refusal is recorded as an outcome, it must occupy a deterministic position in that same *logical* ordered trace. A refusal cannot be an unbound side note that replay, retry lookup, or integrity verification may observe in a different order. This conclusion does not force accepted entries and refusal records to share one physical file, segment payload, or record tag: a physically separate store is compatible only if its positions and commitments are atomically and deterministically integrated into the logical stream and its replay/integrity rules. 

Accordingly, `journal_position?` in the sketch means the field was initially left too open. For every journaled outcome, a logical position is required; what remains open is its exact type/namespace, the physical representation, and the behavior for duplicate retry deliveries. An unparseable attempt can still be represented by a refusal outcome keyed to the raw submitted-bytes digest without claiming it decoded to a valid `Entry`.

The accepted `canonical_entry` contains proposed semantic facts and explicit provenance. Action invocation and multi-effect expansion need a specified mapping: either the entry carries an invocation whose replay derives a finite effect bundle, or it carries the canonical effects under an accepted action reference. No source selects the mapping. A derived delta is an evaluator result, not automatically another user-authored semantic fact. Checks/affirmations/activations remain machine-governed records; they are not self-asserted by a check-success field.

## Candidate transition stages and invariants

| Stage | Candidate work | Determined invariant | Unresolved rule |
|---|---|---|---|
| 1. Receive | Preserve exact submitted bytes and any request key/proof envelope | Input is not yet an accepted fact | Whether an unparseable input can be assigned an idempotency key or canonical journal position |
| 2. Decode/canonicalize | Parse a versioned form and derive candidate AST/digest | Equal semantic encodings should converge to canonical bytes under the selected format | Grammar, canonicalization, raw-vs-AST digest coverage, limits and error precedence |
| 3. Authenticate | Bind authenticated recorder to request proof/profile | A label or stored Credential is not proof; author identity cannot be inferred from verb | Credential/key types, proof verification, binding evidence and auth-failure record shape |
| 4. Resolve prefix | Resolve entry/fact/action/definition references at a deterministic prefix | Later activations cannot authorize or reinterpret earlier operations | Whether a candidate gets a tentative position before validation; exact accepted/refused address model |
| 5. Evaluate | Check type, authority, pre-state guards and dependencies under prefix K/S | Guards use pre-state; action cannot self-authorize; incomplete closed-scope data is unknown, not false | Canonical check order, refusal precedence, evaluation metering and evidence-context contents |
| 6. Stage | Compute all finite effects together and validate post-state constraints | Failure leaves all domain projections unchanged; multi-effect action is atomic | Exact delta algebra, fact order/addressing, fresh-ID allocation and rollback boundary |
| 7. Journal outcome | Commit Accepted event or durable Refused outcome and retry identity | The logical trace orders accepted operations and recorded refusals; refusal applies no semantic fact; audit/idempotency may advance | Physical record/container format, position namespace, segment/hash representation and atomic storage protocol |
| 8. Retry | Lookup fixed key and prior digest/outcome | Same key+same digest returns same result; same key+different digest conflicts | Whether a retry conflict itself is journaled; retention scope and key uniqueness across segments/logs |

## State separation candidate

To prevent ambiguous “state unchanged” claims, the conceptual fold can be partitioned:

```text
K = prefix-effective interpretation knowledge
B = domain base facts and their active occurrence status
C = derived closure/views over B under K
A = durable attempt, refusal, receipt and idempotency history
```

An accepted transition may advance K or B as appropriate and recompute C; a refusal must preserve K, B and C while advancing only whatever A policy is selected. This partition reconciles the plan's “refusal does not change K or S” statement with note 15/BKL-06's explicit audit/idempotency advancement: `S` must be defined as domain projections, or the sources need to acknowledge that the total journal state advances even when domain state does not. This is a semantic clarification, not a proof that the sources have already selected this state partition.

## Design decisions retained as open

1. **Outcome address:** a journaled refusal needs a deterministic position in the logical outcome trace. The sources do not decide whether this is a tagged journal-record address, an entry-like address that is not a semantic Entry, or another ordered position type. A side store must be integrated with that order and its integrity commitments.
2. **Pre-admission failure:** malformed syntax, unknown code, and failed authentication may precede a canonical `Entry`; yet BKL-06 asks for a durable refusal. Define a raw-attempt digest and outcome grammar that can be verified without pretending the invalid payload is a valid semantic entry.
3. **Replay determinism:** accepted inputs must re-evaluate under the same effective prefix and check receipts; refusal records must reproduce the same reason/evidence outcome. Local timeout is not a canonical refusal unless reproducible metering policy says so.
4. **Atomicity and fact identity:** a single invocation can emit/retire multiple facts. The whole action delta must commit once; repeated equal facts with distinct submission keys remain distinct, and fact-list order/address must be fixed.
5. **Identity and truth:** authenticated recorder binding, evidence references, semantic acceptance, and external truth are separate. A valid signature proves a credential made a submission under the profile, not that the claim is true.
6. **Receipt identity:** note 16's retry behavior requires a stable digest/key/receipt relation, but receipt bytes, address reference and retention are not fixed.

## Decision

Use the attempt/outcome split as a candidate analysis model because it exposes otherwise hidden requirements. Plan 12's logical ordered trace requirement is resolved at the source level: recorded refusals and accepted operations belong to one logical sequence. Do not freeze field names, byte layout, address allocation, validation order, or the physical relation of refusal records to canonical semantic Entries. Candidate implementations may use an outcome-sum record or physically separate but atomically cross-bound records; an unordered or integrity-independent side channel is insufficient. Both must give one deterministic replay and integrity story and preserve domain projections on refusal.

## Next discriminator

Write a tiny table-driven trace with one accepted single-fact input, one atomic multi-effect invocation, one malformed byte sequence, one unauthorized attempt, one same-key/same-digest retry, and one same-key/different-digest conflict. For each, specify raw/canonical digests, claimed versus authenticated identity, logical positions, K/B/C/A deltas, receipt, hash coverage and replay output—once the owner/profile chooses the unresolved position encoding and physical record model. Until then, do not call a probe's local refusal behavior a durable first-class refusal implementation.

## Limits

This is a cross-source interface audit and candidate decomposition, not canonical grammar, implementation, policy selection or conformance. Its compact CSV distinguishes source support from open choices. The larger Stage A–H gate inventory remains controlling for breadth-level completion.
