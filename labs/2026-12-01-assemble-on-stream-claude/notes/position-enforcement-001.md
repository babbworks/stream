# Position and enforcement audit — ASM-002 input

This audit is about the full F/S/M/O/R/D combinations, not whether an English
verb label resembles an Assemble action. It covers every coordinate in the six
owner-confirmed compositions, with c80 called out separately because it
appears in the Join stage probe but not in the confirmed composition register.
The generated table is `experiments/assemble-map/view/position-enforcement.html`;
its source CSV is `experiments/assemble-map/traces/position-enforcement-001.csv`.

## Findings

- **c64 and c72 are world-side records.** The first records a sourced arrival
  or membership about the recorder-owned subject; the second records a
  sourced membership concerning another boundary. In r3, F=world requires a
  source and the result goes to observed state. c64 can record an arrival after
  a separate hash check; it does not move or hash-check the artifact. The direct
  r3 c72 probe was accepted at entry #8 and changed observed membership while
  leaving authoritative membership unchanged. That confirms c72 reports a
  result; it does not enact Store Promote's database transaction or CSV/Git
  exports.
- **c80 carries M=possible.** It matches the synthetic isolated-stage outcome
  where production membership stays unchanged. It is not part of the six
  confirmed coordinate compositions; the confirmed J1 composition is c10 +
  c12 with a commit-time baseline guard. The stage trace is adjacent evidence.
- **c12 is a generic permission relation.** The reader checks supported
  authority/action scope. Assemble still has to bind the permission to exact
  revision/proposal/baseline/artifact hashes and one domain transition.
- **c10 is a generic factual claim.** For P1, r3 adds a typed
  `acknowledges` evidence link carried on a c10 entry. The evidence kind has
  no coordinate; c10 is the tested carrier. The r3 reader checks a live
  target, a party relationship and one-time use. This does not define the
  external delivery effect or its receipt.
- **c2, c3 and c8 retain their generic property, out-of and membership
  behavior.** Their use for full-document fingerprints, ordered snapshots,
  supersession and duplicate-member policy still depends on Preparation or
  Store service contracts. The synthetic r3 B1 fixture now accepts c2
  question identity, c8 membership under a c12 boundary grant, and a cited c3
  property withdrawal. c12 also grants the contributor permission to append to
  the log; that is a distinct permission from admission to the bundle.

The S1 sequence remains the owner's confirmed GRANT c12 + JOIN c72 +
SUPERSEDE c3. This audit refines how to read its middle record: c72 reports the
world-side result after the owning Store service performs promotion. The
service effect and cross-store recovery remain governed by Store Promote.
This clarification should be carried into the Pack rule and reviewed with the
owner before an implementation claim; it does not change the approved
coordinate sequence.

## Conformance state

The direct current-r3 run covers P1's c64 arrival followed by c10
`acknowledges`; it passed at Stream main `0a26d6c` (27/27 vectors, 46 reader
tests, duplicate acknowledgement refused with 611). The separate B1 fixture
accepts generic c2, c12, c8 and c3 forms, with the member grant distinct from
the log-append grant. It confirms reader acceptance and the generic state
effects, not Preparation's complete bundle contract. The c72 fixture confirms
the observed/authoritative state split, but does not integrate Store Promote.
Exact question/proposal/baseline/artifact hash bindings, duplicate/order rules,
and real service effects remain open. The matrix page keeps phase separate
from the six header dimensions.

The generator initially expected c80 in the confirmed J1 composition. Its
failed run `20261202T164707869302Z` caught the difference between the
owner-confirmed approval composition and the separate stage outcome. The
corrected audit preserves c80 as an adjacent J1 trace position; successful
run `20261202T164751108596Z`.
