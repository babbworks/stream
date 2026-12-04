# Join and promotion when a batch stops partway

**Question:** What does the Stream composition need to preserve when an
approved Store promotion plan contains several Joins and one effect commits
before the batch stops?

**Source basis:** MAKE `f670eb4`, especially `assembly/promote.py`'s
`build_plan`, `apply_plan`, `record`, and transaction loop, plus
`assembly/store.py`'s authenticated promotion path through `identity.resolve`.
This is a
source-grounded synthetic target-contract probe; no Store, Join service,
Stream, or live data ran.

## Source boundary

MAKE builds a plan over a snapshot of the Store. The plan hash includes the
starting Store state and ordered Join proposals. Apply rebuilds and compares
that hash, requires a verified review and a rehearsal/live authority, then
locks the Store. It applies each Join inside its own `BEGIN IMMEDIATE` /
`COMMIT` transaction, checking that the actual Store state still equals that
Join's planned `base_state`. After each per-Join database commit, it exports
and commits the CSV/Git projection before continuing to the next Join.

Consequences:

- A Store change after review makes the plan stale and must refuse before
  effect. A further state check inside each Join transaction guards the
  preview/apply window.
- Promotion requires an enrolled local reviewer account. `identity.resolve`
  returns that account as verified; a different typed name is unverified and
  `apply_plan` refuses before effect. The candidate c12 actor therefore models
  the enrolled reviewer principal, not an assumed Store owner.
- A multi-Join plan is ordered, but not all-or-nothing. A crash can leave a
  committed prefix and an uncommitted suffix.
- The `_promotions` row is created inside the database transaction and its
  integer `promotion_id` comes from SQLite `lastrowid`. A permission granted
  before apply cannot bind that generated ID. A c12 can grant the promoter
  actions on the Store, but native v0.1b c12 fields do not directly carry the
  full plan hash and ordered proposal set. That exact binding needs a
  separately identity-bearing plan record/reference or a Pack/service guard;
  the generated promotion ID remains result evidence.
- Re-submitting the full batch after its first Join committed is refused as
  “already promoted.” Continuing the suffix requires a new plan against the
  new Store state. MAKE's current interface takes one authenticated review
  for the complete ordered plan. The Stream candidate represents that with one
  c12 for the permitted Store actions, with the exact plan identity checked by
  a Genero Pack/service rule; after a prefix commits, the remainder has a
  different plan hash and needs a fresh verified review and plan check. The
  native c12 scope encoding remains open.

## Candidate composition exercised

For each committed Join, the candidate sequence is c72 JOIN, c3 SUPERSEDE of
the previous current-promotion value, then c2 ASSERT of the new current-
promotion value. c3 removes the old value; it does not establish the replacement
value. c12 GRANT carries native Store-action authority; the Pack/service
rule separately binds the approved plan/proposal/baseline identities. Each
position preserves its full candidate nature:

- c12 GRANT: `frame · sign · fact · other · may · into`
- c72 JOIN: `world · sign · fact · other · in · into`
- c3 SUPERSEDE: `frame · sign · fact · self · is · out of`
- c2 PROMOTION_STANDING: `frame · sign · fact · self · is · into`

Phase remains a separate proposed field. The two-Join fixture checks a stale
baseline refusal with no c72/c3, commits Join A and crashes before its report,
repairs A from Store history without duplication, refuses replay of the full
batch, refuses the original c12 for a changed B-only plan, then resumes B with
a new exact remainder plan and c12. It also repairs a log prefix containing
c72 but missing c3 and c2, appending the withdrawal and replacement standing
in order. The c12 candidate is scoped to c72 production membership. The
adapter's separate record grant lets it record for Store; that delegation is
what permits Store-authored c3/c2 standing reports, not the promotion c12.

The fixture checks the v0.1b header relationship: F=world has `src`, F=frame
omits it; the subjects are record-class, so S=sign; and O follows
`owner(s) != actor`, where `actor = for, otherwise rec`. c72 treats the Join
record as the subject entering the production Store under the Store service
actor, which is also the c12 grantee; c3 withdraws the Store's prior
`current-promotion` value. MAKE source
supports the service roles and Store effect, but does not establish these
Stream object-owner assignments. They remain explicit Pack/domain assumptions
to validate. The proposed Stream adapter is the recorder and uses `for` to
preserve the accountable reviewer/Store actor. Its authority to write for
either actor is not tested here and requires its own record grant. These are
target role shapes, not conforming Stream lines or an active integration; the
fixture's `evidence` metadata is not a v0.1b body field.

The fixture models two c12 records: one for the initially reviewed batch, and
one for the newly previewed remainder after partial completion. It does not
grant each Join independently inside the initial batch. This preserves MAKE's
single verified review of the ordered plan while making the new plan boundary
explicit after state changes. The c12 body shape in the fixture is
`s=service:store`, `o=store:production`, `k=[72]`; the plan hash and
Join identities are separate synthetic Pack metadata, not generic c12 fields.
The Stream c12 mapping remains a Genero proposal, not an existing MAKE
behavior or owner-adopted contract. The synthetic plan fingerprint follows
MAKE's ordered-plan dependencies (initial state, ordered Join/proposal/base-
state entries, resolutions and unreviewed flag); it is not MAKE's production
hash implementation.

The focused reference-reader probe is in `join-promotion-header-001/`. It
builds canonical v0.1b role bodies for c12/c72/c3 in a minimal synthetic
symbol state, confirms derived F/S/O and header M/R/D/phase, and submits a c72
with only O flipped to confirm refusal 500. It proves role/header agreement
under the fixture's ownership assignments; it does not accept a valid c12
grant or test recorder authority. Runs: batch record-calculus
`20261204T043203580953Z`; reference-reader derivation
`20261204T043214683992Z`. The earlier role-shape assertion
`20261204T043144511609Z` failed because c12's s slot still named the former
promoter identity after the candidate actor changed to the Store service.

## Export synchronization is a separate concern

The Store transaction commits before CSV/Git export. A later `store sync`
changes export status without changing Store membership. c72/c3/c2 should report
the immutable membership/standing effect; they should not be rewritten or
duplicated when exports finish. The exact position or service projection for
export-sync status remains open.

The earlier single-Join lifecycle fixture included `export_state=pending` in
its c72 evidence. That value is valid only as commit-time context; current
Store metadata later changes it to `done`, and the source row does not retain
an immutable “at commit” field. The batch probe therefore omits mutable export
status from c72 and keeps export synchronization separate.

The single-Join fixture is aligned on the generated-ID boundary: the Store-
generated promotion ID appears only in post-commit c72/c3 evidence. Its earlier
stage-receipt scope was a stricter Genero candidate, not a MAKE requirement.
Later source review established that `store promote` consumes the accepted
Join proposal and Store plan directly. The exact plan/baseline/proposal binding
belongs to a separate Pack/service check or identity-bearing plan record, not
to native c12 slots. See
`promotion-stage-independence-001.md` and `stage-promotion-composition-001.md`.
Corrected lifecycle rerun: `20261204T033453051048Z`.

Evidence: initial pass `20261204T032906381219Z`; separate stale-plan and
in-transaction baseline checks rerun `20261204T033442211940Z`. The prior failed fixture attempts are
retained: `20261204T032821871756Z` (grant entries were included in a count of
effect rows) and `20261204T032848098429Z` (same filter mistake in the partial
prefix assertion). `20261204T033027213340Z` failed after making the earlier
single-Join fixture explicit about commit-time export state; its partial-row
fixture still used the old field name. Corrected rerun:
`20261204T033048416580Z`.
