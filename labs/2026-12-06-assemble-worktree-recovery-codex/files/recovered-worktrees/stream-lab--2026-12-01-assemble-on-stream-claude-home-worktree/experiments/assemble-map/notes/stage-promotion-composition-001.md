# One accepted Join, two source-supported paths

**Question:** How should Genero represent J1 staging and S1 promotion when the
implementation permits either to happen without the other?

**Source basis:** MAKE `pipeline.release`, `regional_route.stage`,
`services.join.integration.stage`, and `assembly.promote.build_plan/apply_plan`
at local source snapshot `f670eb4`. This is a synthetic composition; no live
Join or Store ran.

## The two paths

**Direct S1:** an accepted, exact Join proposal is included in a Store
promotion plan. A scoped c12 GRANT authorizes that plan; c72 JOIN records its
per-Join database effect; c3 SUPERSEDE records the resulting standing change.
No c80 bay receipt is an input or prerequisite in MAKE's promotion plan.

**Optional J1 stage, then S1:** c10 ATTEST accepts the exact Join proposal;
one c12 GRANT authorizes an isolated bay; c80 STAGE records the possible
staged result. If promotion follows, a second c12 GRANT authorizes the exact
Store promotion plan, followed by the same c72/c3 effect sequence as the
direct path. Staging does not change production membership and does not
replace S1 authority.

The S1 slice is identical in both traces: same proposal hash, plan hash,
starting Store state, ordered Join set and post-commit promotion ID. The stage
receipt is a parallel fact about the review bay, not part of that S1 plan
identity. A future Genero Pack could deliberately require a stage-first
contract, but this would change the service contract rather than follow from
the current MAKE implementation.

## Position meanings

| Coordinate | Candidate | Full F/S/M/O/R/D nature | Role in the composition |
|---|---|---|---|
| c10 | ATTEST | frame · sign · fact · other · is · into | exact proposal review |
| c12 | GRANT | frame · sign · fact · other · may · into | scoped permission; separate grants for stage and promotion |
| c80 | STAGE | world · sign · possible · self · in · into | isolated bay, not production membership |
| c72 | JOIN | world · sign · fact · other · in · into | per-Join Store membership effect |
| c3 | SUPERSEDE | frame · sign · fact · self · is · out of | post-commit standing change |

These names are proposed labels. Each row's nature comes from its coordinate;
phase remains a separate proposed `instant` field.

## Evidence and limits

The dual-path synthetic trace is `stage-promotion-composition-001`; passing
evidence is `20261204T034906345032Z`. It verifies that the full coordinates
match the 128-position table, stage and promotion grants have different
grantees/scopes, c80 does not claim production membership, and both paths
share the same S1 plan and effect identities. The earlier failed run
`20261204T034830323460Z` caught two harness mistakes: the comparison included
path-local sequence labels, and the grant-distinction assertion checked the
wrong operand. Correcting those comparisons leaves the composition unchanged.

The trace mirrors source boundaries; it does not invoke MAKE, prove actual
operator practice, or choose whether Genero should make staging mandatory.
Next, carry a multi-Join ordered plan through a source-grounded failure after
the first database commit and before its log report, showing the fresh
remainder authorization and per-Join c72/c3 repair beside the two J1 paths.
