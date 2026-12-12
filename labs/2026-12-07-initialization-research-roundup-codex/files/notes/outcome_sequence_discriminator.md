# A-058 — Outcome sequence and retry discriminator

## Question

What behavior does the candidate attempt/outcome split imply for one mixed accepted/refused trace, and what must a physical journal design preserve?

## Source-backed constraints

- Plan 12 §1 says the logical log is an ordered trace of accepted operations and recorded refusals; §5 says the journal records submission outcomes, refusal applies no semantic fact, and fixed submission keys make retries idempotent.
- Plan 12 §§3.1/6.2 make accepted entry/fact addresses stable and position-based; later definitions cannot govern earlier prefixes (plan 12 §3.4; note 16 §7).
- Note 15 §7 says failed attempts advance audit/idempotency history only; K and B remain unchanged. Its action effects are staged atomically.
- Note 16 §5 says the same authenticated key and digest returns the prior receipt without a new domain event; same key with different payload is a conflict. It says an optional delivery audit must be separate.
- The sources establish logical ordering and state invariants, but not a position encoding, physical record format, or exact retry-audit policy.

## Conditional symbolic trace

Assumptions solely for this discriminator: one log starts at logical prefix `p0`; a transport envelope supplies a key independently of the semantic bytes; entries can be accepted under the already active profile; one atomic action emits/retire a finite bundle. `p1…p5` are logical positions, not proposed STREAM address syntax. `K` is active interpretation knowledge, `B` base domain state, `C` derived closure/views, and `A` outcome/idempotency history.

| Step | Attempt | Logical outcome position | K/B/C effect | A/receipt effect | Evidence grade |
|---:|---|---|---|---|---|
| 1 | Valid authenticated, single-fact submission, key `k1`, digest `d1` | Accepted at `p1` | K unchanged; append one distinct B occurrence; recompute C | Record accepted result and map `(k1,d1)` to receipt `r1` | Source-shaped, but exact receipt/address encoding open |
| 2 | Valid authenticated action invocation, key `k2`, digest `d2`, producing a multi-fact effect bundle | Accepted at `p2` | Evaluate guards on the pre-state; commit all effects or none; recompute C after commit | Record one accepted invocation/outcome and receipt `r2`; child-fact IDs/order are unresolved | Atomicity supported; Entry-versus-effect mapping open |
| 3 | Well-formed transport envelope/key `k3`, but malformed semantic bytes with raw digest `d3` | Refused at `p3` in the logical trace | No K/B/C change | Record refusal, reason/version context and retry identity; raw digest can identify bytes without inventing a canonical AST | Logical refusal order source-backed; raw-digest policy candidate |
| 4 | Parseable, authenticated submission `k4` that fails authority guard | Refused at `p4` | No K/B/C change | Record refusal and authenticated recorder/effective rule context | Refusal preservation source-backed; precedence/reason bytes open |
| 5 | Redelivery of `(k1,d1)` | No new domain event; return `r1` from `p1` | No K/B/C change | Resolve to prior outcome. A separate delivery audit is optional in note 16; whether it is itself ordered is not settled | Prior-receipt behavior source-backed; audit choice open |
| 6 | Reuse `k1` with a different digest `d5` | Candidate refusal at `p5` | No K/B/C change | Record key/digest conflict in A and bind it to `p5`; do not replace the `(k1,d1)` mapping | Conflict is source-backed; journaling exact conflict representation follows general refusal requirement |

The trace implies a distinction between **domain event count** and **logical outcome position count**: a duplicate accepted retry returns an old receipt and does not create another domain event, while a newly recorded refusal is ordered in the logical trace. This is the most direct reading of the sources, but does not settle whether retry delivery metadata gets an optional audit position.

## Physical representation comparison

| Candidate | Shape | Must preserve | Main risk | Status |
|---|---|---|---|---|
| Tagged logical journal | `OutcomeRecord = Accepted(Entry/Invocation) | Refused(RefusalRecord)` at each logical position | One total order, atomic outcome append, stable retry lookup, chain/seal coverage, projection fold ignores refusal domain effects | Conflating semantic Entry addresses with outcome-record addresses; raw malformed bytes need a distinct payload type | Candidate representation, not selected |
| Separate physical stores, one logical stream | Accepted semantic records and refusal records stored separately but each binds to common logical position and integrity commitment | Atomic sequence assignment/commit, no duplicate or missing positions, combined prefix replay, receipt/retry lookup and unified integrity verification | Crash/recovery or independent writers can create gaps, reorder events, or expose inconsistent prefix | Possible only with integration; physical mechanics open |
| Unbound refusal side channel | Refusals outside the accepted-log order/hash/replay model | Cannot preserve plan 12's accepted/refused ordered trace by itself | Prefix authority, retry result and forensic audit can diverge from canonical history | Insufficient under plan 12's stated logical contract |

This comparison narrows the architecture without choosing a physical format: the required object is a single logical ordered outcome history. Whether the wire-level `Entry` becomes an outcome sum, or a journal record wraps it, remains open.

## Open conformance questions

1. Is the submission key a transport-envelope field parsed before semantic bytes, and can every refusal be retried by the same key?
2. Does the log hash commit to raw bytes, canonical AST bytes, outcome bytes, or a versioned combination? For malformed input, canonical AST bytes do not exist.
3. What stable logical position is assigned to each journaled refusal, and how does it coexist with entry/fact addresses and segment seals?
4. Are rejected attempts durably appended before/after a concurrent accepted request? The serialization boundary must make the resulting order deterministic.
5. Does a repeated key/different digest create a refusal outcome in the same trace? Plan 12's general journal rule supports that reading, but a dedicated vector must establish the exact receipt and retained key state.
6. Does a same-key/same-digest delivery create an optional audit record, and if so is that record part of the logical outcome stream or external operational telemetry?
7. How are claimed identity and authenticated recorder represented when proof verification fails?
8. How are refusal codes ordered when multiple validations fail, and what evidence/rule references enter the committed record?

## Decision and limits

The discriminator confirms a source-backed common logical outcome order and a candidate state split: accepted semantic effects may change K/B and derived C; refusal preserves K/B/C while its durable logical record advances A. It does not decide field grammar, position type, segment/hash representation, validation order, authentication profile, or physical storage. The vector is a review scaffold, not executable conformance or an owner-approved policy.
