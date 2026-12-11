# S-TO-01 contract-fit finding

## Result

S-TO-01 is a candidate discriminator under review 19's broader description of TO as a directed effect or typed exchange. It is **not** a valid pair under the strict TO operator in proposed kernel plan 12 as written.

Plan 12 §4 defines TO as `(subject anchor account, object counterpart, kind unit, measure q)` and applies paired signed postings to both accounts, requiring balance per transaction, book and unit. The PAY settlement case maps naturally to that shape. The SEND case is specifically a message-copy delivery with the source retained and no payment-Books delta; representing it as a paired transfer would introduce depletion that the fixture says does not occur.

Review 19 §§3–4 and 7–8 give TO a broader candidate scope and name copy/delivery policy versus quantity/resource laws as a possible sign/substance consequence. These are different candidate contracts, not a proved reconciliation. Review 19 also says the named labels are proposed interpretations, not meanings forced by their spelling, and that not every coordinate combination must be admitted.

## Consequence for the fixture

Keep the fixture as a contract discriminator, not an executable TO vector. A valid next version requires one of these explicit choices:

1. Extend the TO contract to include typed representation delivery while preserving its independent no-depletion effect and stating exact guards, state delta, evidence and refusal behavior.
2. Classify representation delivery under another relation, then accept that this SEND/PAY pair no longer holds R fixed and cannot prove the S split.
3. Find a different sign/substance pair that both satisfies the strict account-and-unit TO contract and produces distinct, independently observable consequences.

No option is selected. The first is a substantial semantic extension; it must not be smuggled in as a fixture convention. Until a candidate relation contract is selected, do not run the pair as a conformance case or use it to claim that S is earned.

## Evidence/status

- [Plan 12 §4](../docs/creation/review/12-codeable-unfolding-kernel-plan.md): proposed strict operator signatures and state effects.
- [Review 19 §§3–8](../docs/creation/review/19-generative-world-model-and-matrix.md): proposed broader relation/S interpretations and SEND/PAY coordinate examples.
- `experiments/context_probe/s_step9_to_witness_fixture.json`: synthetic assumptions, candidate kinds, and separate delivery/Books oracles; it now records this contract incompatibility explicitly.
- `experiments/context_probe/sign_substance_relation_crosswalk.csv`: relation-wise candidate role and strict-contract fit summary.

This is a source reconciliation, not an owner decision, proof of an inaccessible cell, or implementation test.
