# S1 Store promotion failure order

`experiments/assemble-map/view/store-promotion-lifecycle.html` and
`experiments/assemble-map/traces/store-promotion-lifecycle-001/results.json`
show a synthetic failure-order model for the owner-confirmed c12 → c72 → c3
composition. All identifiers and hashes are invented. This is a proposed
adapter/recovery contract for review, not an approved Pack rule or deployment
recommendation. The fixture uses one illustrative log namespace to show
position order; it does not choose the shared or grouped topology.

## Native service source inspected

Read-only inspection of MAKE `assembly/promote.py` at repository revision
`f670eb493f848a8aa4b121b7f294b97a4cc2cc9c` confirms that `apply_plan` uses
`BEGIN IMMEDIATE`, writes promotion/history rows with pending export state, and
commits the SQLite transaction before it writes CSV exports and the Git commit.
`sync` completes promotions whose export state is still pending. `rollback`
also commits the database reversal before exporting it. These are source-code
findings; the service was not run in this lab.

The code has a recoverable Store-side promotion record, but Stream and the Store
are separate write systems. The synthetic trace exposes the case where the DB
commit succeeds and the process stops before c72/c3 are appended. It models a
reconciliation query by stable promotion ID, then appends the confirmed c72 →
c3 ordering once. It also models the case where those records exist while Store
exports remain pending.

## Candidate adapter protocol

1. Record c12 permission bound to stage receipt, distinct promotion ID, exact
   plan hash and baseline.
2. Let the Store service perform its transaction and create its promotion
   history. The database is the membership authority in this source design.
3. After commit, append c72 then c3 as one Stream batch. c72 describes the
   committed membership and includes Store export status; c72 does not perform
   the database write.
4. If the Stream batch is missing, query Store history by promotion ID and
   verify that the plan/result match before appending. A changed plan under the
   same ID is a conflict.
5. Run Store sync to finish derived CSV/Git exports. A successful sync alone
   does not create another membership result.

The ordering model passes its synthetic checks for failure before commit,
commit-before-report recovery, pending exports after report, repeated sync and
repeated reconciliation. It does not prove that the Store API exposes the
required stable lookup, that Stream batch append can deduplicate by the
promotion ID, or that a real adapter authenticates the approver.

## Unresolved owner decision

Should c72 report the authoritative database commit as soon as it succeeds,
while CSV/Git exports may still be pending, or should c72 wait for all
representations to converge? The answer determines what “joined into the
owning store” means to readers and which Store state must be carried in c72
evidence. Preserve both choices until the owner decides.

## Test boundary

The native acceptance harness uses the real Join proposals and reads the real
store seed to build disposable clones. MAKE's `AGENTS.md` says not to use real
company research for testing, so this lab did not run that harness. The model
here is synthetic and uses no personal or runtime data. A later service check
needs an invented disposable fixture or explicit owner-approved research-safe
test data.
