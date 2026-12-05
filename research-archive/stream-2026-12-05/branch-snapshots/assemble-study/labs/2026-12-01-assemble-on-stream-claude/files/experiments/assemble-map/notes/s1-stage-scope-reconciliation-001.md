# S1 stage-receipt scope: owner composition versus current source path

**Purpose:** Reconcile earlier S1 fixtures that bound the promotion grant to a
c80 stage receipt with the later inspection of MAKE's current promotion code.

## What remains confirmed

The owner-confirmed S1 position relationship remains c12 GRANT → c72 JOIN →
c3 SUPERSEDE. Each coordinate keeps its full F/S/M/O/R/D nature. c12 is a
separate production-promotion permission; the c12 grant that permits J1
isolated-bay staging cannot be reused for that action. The Store-generated
numeric promotion ID is post-commit evidence and cannot be a pre-effect grant
operand.

## What the source adds

MAKE's `store promote` takes accepted Join IDs and reads their bound proposal
records while building a plan over the current Store. The plan hash captures
the Store starting state, ordered Joins, proposal hashes and resolutions.
Neither the plan builder nor the apply interface takes a c80 stage receipt or
bay output hash. Thus the current implementation permits S1 planning without
J1 staging. If a c80 receipt is present, it can be carried as optional context;
it is not a current source precondition.

The earlier Gap 5 description and some synthetic tests used “promote staged
changes” and bound c12 to a stage receipt. Preserve that as a stricter Genero
contract option. It is not evidence that Assemble's implemented Store path
requires the bay. The code and the earlier process description expose a real
contract discrepancy to resolve before claiming Genero compatibility.

For a Genero S1 Pack that follows the implementation, c12 grants the Store
promoter the relevant Store actions. A separate identity-bearing plan record
or Pack/service guard must bind that verified review to the exact promotion
plan hash, starting Store state, ordered Join IDs, and proposal hashes; those
hashes are not native c12 body fields. If product policy requires
pre-promotion bay review, make c80 a declared prerequisite and verify the
referenced receipt's authorization/output hashes; that is a deliberate new
gate, not a coordinate property.

The latest batch trace also spells the v0.1b role shape: c12
`s=service:store`, `o=store:production`, `k=[72]`; c12 scopes the production
membership action only. The adapter's separate `record` grant lets it record
for Store's c3/c2 standing changes. c72 supplies
`src` because F=world and uses `in` slots for a Join record and Store boundary;
c3 uses `is` slots to withdraw the prior Store standing value. O is checked
from `owner(s) != actor`, with `actor = for, otherwise rec`. The subject-owner
assignments are still Genero assumptions, and the adapter's authority to
record for the reviewer/Store actors needs a separate Stream grant. See
`join-promotion-batch-001.md` and latest reference-reader role derivation
`20261204T043214683992Z` (the batch source-calculus pass is
`20261204T043203580953Z`).

## Earlier artifacts reconciled

- `join-promotion-batch-001.md`: its note now labels stage receipt scope as
  the stricter candidate and points to the exact plan/baseline/order binding.
- `store_promotion_lifecycle_test.py`: now models direct S1 c12/c72/c3 with
  no c80 prerequisite; effect/report recovery is unchanged.
- `genero_record_calculus_test.py`: the J1 c10/c12/c80 stage still checks its
  own proposal/baseline. S1 is separately scoped to plan/baseline/order and
  its result records the generated promotion ID.
- `digest_join_composition_test.py`: now checks that the J1 stage permission
  cannot authorize S1 while an independent plan-scoped S1 permission can.
- `build_compositions.py`, `gaps_test.py`, and `bundle_promotion_test.py`: S1
  now describes plan/baseline/order scope; c80 is not required by current MAKE.
- `stage-promotion-composition-001` remains the two-path comparison: direct
  S1 and optional J1 stage followed by separately authorized S1.

The earlier test outputs and generated HTML are evidence from their original
model state. The updated runs below replace the active presentation; no
historical failure or owner-confirmed position relationship is erased.

## Remaining question for Genero

Should the default S1 Pack mirror MAKE's direct accepted-Join promotion, or
should Genero intentionally impose a staged-bay review before production
promotion? Either choice still uses c12→c72→c3. It changes the Pack guard and
operational workflow, not the three coordinate natures. Keep Reader/View
architecture deferred until this service boundary and the larger composition
corpus are settled.
