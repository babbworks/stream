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

The Stream Python reader source adds a second cut to that protocol. At
`0a26d6c25a8579cb57e16969f0564df8c49bc1f6`, the archived source revision used
by the direct r3 probes, `Reader.submit_batch`
validates entries on a working copy and applies the batch to reader state only
if all entries pass. `LogFile.append` then calls `_append`, whose loop invokes
`f.write(line + "\\n")` once per line. The path contains no file transaction,
explicit flush, or `fsync`. Thus the reader's in-memory all-or-nothing rule
does not establish durable all-or-nothing storage. This is a code-path finding;
the lab did not observe an actual crash or filesystem-level partial write.

The revised failure model injects a cut after the c72 line is visible but
before c3. It verifies c72 against Store promotion history, appends the missing
c3 only, and then syncs exports. A mismatched existing member is a conflict.
The paired topology view applies this same cut to one shared log and to
owner-scoped Store/standing logs: recovery searches one namespace versus two,
while the promotion ID and verify-present/fill-missing rule stay the same. This
does not establish that separate owner logs share a coordinator or that either
layout guarantees ordering, access or durability.

## Candidate adapter protocol

1. Record c12 authority for the Store promotion actions. A separate
   identity-bearing plan record or Pack/service check must bind the verified
   review to the exact promotion plan, starting Store baseline, ordered Join
   IDs and proposal hashes: those hashes are not native c12 body fields. A c80
   receipt may be retained as optional context but is not a `store promote`
   input; the Store-generated promotion ID is result evidence, never a grant
   operand.
2. Let the Store service perform its transaction and create its promotion
   history. The database is the membership authority in this source design.
3. After commit, submit c72 then c3 as one Stream batch. c72 describes the
   committed membership and may carry commit-time export context; it does not
   perform the database write or report mutable current export status. The
   Python file writer does not establish that the batch is durable atomically.
4. After restart, query Store history by promotion ID, verify every present
   member against the same plan/result, and append only missing members. A
   changed plan or conflicting existing member under the same ID is a conflict.
5. Run Store sync to finish derived CSV/Git exports. A successful sync alone
   does not create another membership result.

The ordering model passes its synthetic checks for failure before commit,
commit-before-report recovery, c72-only prefix repair, pending exports after
report, repeated sync and repeated reconciliation. Runs
`20261203T021953616561Z` and `20261203T022031246063Z` passed for the Store
lifecycle trace; `20261203T022027045991Z` passed for the paired topology trace.
The source-aligned direct-S1 rerun, with no stage-receipt prerequisite and no
promotion-ID grant operand, passed `20261204T035903940611Z`.
It does not prove that the Store API exposes the required stable lookup, that a
production Stream store provides atomic or durable append, that concurrent
append is safe, or that a real adapter authenticates the approver.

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
