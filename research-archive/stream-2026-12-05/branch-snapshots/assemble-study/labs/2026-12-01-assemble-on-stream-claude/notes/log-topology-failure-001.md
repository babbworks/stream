# Log topologies under failure — 001

ASM-003. Draft, for owner review. Not a topology choice; not a production
deployment claim. It expands the paired trace (`log-topology-001`: the same
3 synthetic Dispatch → arrival events in one shared log and in two
owner-scoped logs) into the proposed lifecycle under failure, using the S1
promotion sequence and the P1 receipt contract as the two worked examples.
The record test is `experiments/assemble-map/traces/log_topology_failure_test.py`
(output `log-topology-failure-002/`; first run `log-topology-failure-001/`
kept, superseded — its `coordinator-crash` case recorded the
`indistinguishable` flag asymmetrically; the substance is unchanged).
Evidence run: `20261202T194406176590Z`, exit 0. All records are synthetic;
no live Stream log or Assemble service was run and no real effect occurred.

## 1. The two lifecycles

**L-P1 — Publish delivery** (composition owner-confirmed; record form from
`notes/publish-receipt-contract-001.md`, draft): release grant c12 →
arrival c64 → acknowledgement c10. Writers: release owner (grant),
destination (arrival, ack). The ack cites the exact arrival position via
`acknowledges`. The arrival carries NO log link to the grant — r3 refuses
a `records` link from c64 to c12 with 610, so the grant is the adapter's
check (guards G1–G5, before c64), not a log link.

**L-S1 — Store promotion** (composition owner-confirmed; failure order from
`notes/store-promotion-lifecycle-001.md`): promotion grant c12 → DB commit
(external effect, not a log entry) → JOIN report c72 → SUPERSEDE c3.
Writers: promotion owner (grant, c72, c3); the Store service (DB commit).
The database is the membership authority in the source design; c72 reports
the committed membership and does not perform the write. Recovery after a
crash is a reconciliation query by stable promotion ID, then c72 → c3
appended once.

## 2. The two topologies

**Shared — one log `assemble-shared`.** One global sequence; every writer
appends to it; a reference is an entry id in that log. A reader holding a
prefix of the log holds a causally closed view (a cut cannot include an
entry without the entries it cites, because they precede it in the same
sequence).

**Grouped / owner-scoped — one log per owner.** Release owner, destination,
promotion owner, Store promotion each hold their own log with local
sequences. A cross-log reference is a compound `(log_id, entry_id)`. There
is no global total order; a read index merges logs by following causal
links. A reader may hold some logs and not others.

## 3. Event counts: the same under either topology

From the formula model (`notes/log-boundaries-and-volume-001.md`), with Q
accepted question revisions reviewed, Mᵥ member snapshots admitted, R
substantive bundle revisions, A verified Dispatch arrivals, J accepted
Join proposals staged once, P production promotions, Kₚ member additions
per promotion, D artifact/destination deliveries:

```text
2Q + 1 + ΣMᵥ + R + A + 3J + 2P + ΣKₚ + 2D
```

Worked synthetic example — one question revision (Q=1), one bundle with
two members (1+2), one Dispatch arrival (A=1), one Join staged (J=1),
one promotion with one member (P=1, Kₚ=1), one delivery (D=1):

```text
2 + 1 + 2 + 0 + 1 + 3 + 2 + 1 + 2 = 14 positioned entries
```

(plus one acknowledgement record per delivery, which has no coordinate
assigned to the evidence kind — a conceptual count, not a positioned row.)
The count is identical under shared and scoped layouts: topology changes
where entries live and how they are referenced, not how many there are.
Event count alone cannot choose a topology — that is the paired trace's
conclusion, and it survives the failure expansion.

**No measured workflow sample exists yet.** The log-boundaries note's next
step — sample one representative workflow's actual immutable artifacts and
event counts — is still open. Everything counted here is synthetic; no real
event rates or byte volumes are established.

## 4. The ten failure cases

Coordination cost is counted in the model as lookups (reads of a log to
resolve a reference), retries (re-attempts of a step), reconciliation
queries (explicit recovery scans) and extra records (additional log entries
the fault forces). These are model counts, not measured latencies. "Detected"
says whether the fault is caught automatically by the log/reader or needs a
reconciliation pass or a reader holding more than one log.

| Case | Shared: cost / view / detected | Scoped: cost / view / detected | Same? |
|---|---|---|---|
| Causal cut | 1 lookup, 0 retries, 0 reconciliations. View is prefix-closed: grant + arrival, ack not yet seen. Automatic. | 1 lookup, 0 retries, 0 reconciliations. View: destination log held, release log missing — arrival + ack visible, grant invisible; the ack is well-formed but its release cannot be checked. Needs a cross-log read to notice the gap. | No |
| Duplicate delivery | 2 lookups. One arrival recorded; the duplicate is refused (611 if identical, conflict if bytes differ) before any second c64. Automatic (local idempotency check + 611). | 2 lookups. Identical: one arrival recorded, duplicate refused the same way. Automatic. | **Yes** |
| Out-of-order delivery | 1 lookup, 1 retry. Ack held until its cited arrival is present, then recorded in arrival order; log order and causal order differ by one position. Automatic (link validation fails first). | 1 lookup, 1 retry. Ack present in the destination log before its arrival; a reader must buffer the ack until the arrival appears in the same log — the read index, not the log, restores causal order. Needs the read index to buffer and re-check. | No |
| Coordinator crash (S1, after DB commit) | 1 reconciliation. DB committed, c72/c3 appended once by recovery; no duplicate membership result. Needs the reconciliation pass (the log alone cannot tell a crash from a grant with no effect yet). | 1 lookup, 1 reconciliation. Same recovery, plus one lookup: recovery consulted the promotion log to locate the grant. Needs the reconciliation pass. | No |
| Unavailable service | 0 cost. Grant visible to every reader; no arrival, no ack; the stuck state (live grant, no effect) is observable in the one log. Automatic. | 0 cost. Grant visible only to readers of the release-owner log; a destination-log reader sees nothing pending; the stuck state is observable only to whoever reads the grant log. Needs a read of the grant log to notice. | No |
| Effect committed before acknowledgement | 0 cost. One log shows grant, no c72: every reader agrees the effect is unreported; store state and log state are read in one place. Automatic. | 0 cost. Grant-log reader sees grant, no report; a store-side reader sees the committed DB with no log report; the two views disagree until c72 is appended — the gap is visible only to a reader holding both logs. Needs a reader holding both logs. | No |
| Replay (X1) | 2 lookups. Replay returns the existing receipt (the ack entry); no second arrival, no second ack; the 611 refusal is in the same log as the original. Automatic. | 3 lookups. Replay returns the existing receipt only if the key check consults the destination log; a replay that lands in another log is not a duplicate there and needs the cross-log key lookup to be caught. Needs the cross-log idempotency lookup. | No |
| Revoked authority | 1 lookup. Grant → revoke → attempted arrival in one sequence; the revocation is ordered before the effect attempt, so G3 fails by a single sequence scan. Automatic. | 1 lookup, 1 reconciliation. Revoke in the release log, attempted arrival in the destination log; "effect after revocation" is decidable only after merging both logs and comparing causal links. Needs the cross-log merge. | No |
| Schema change | 1 lookup. v2 form appears at one sequence position; the change point is visible to all readers in the same order; old readers refuse 101 from there on. Automatic. | 2 lookups. v2 ack in the destination log, v1 grant in the release log; a reader must negotiate the form per log, and a cross-log reference can dangle on version, not just on presence. Needs a per-log version check. | No |
| Partial access | 1 lookup. All-or-nothing: a reader with access sees grant, arrival and ack together; a reader without access sees nothing; there is no per-owner privacy boundary. Automatic (one boundary). | 1 lookup. Destination-log reader sees arrival + ack, not the grant; the ack is verifiable (it cites an arrival in a held log) but the release cannot be checked; references into unheld logs dangle by access, not by absence. Needs the reader to report which logs it holds. | No |

## 5. Where they are indistinguishable, and where they differ

**Indistinguishable — one case: duplicate delivery.** The duplicate is
detected the same way in both layouts, at the same cost, because the
detection is local to the log that holds the original arrival (the
destination log in scoped, the one log in shared) and the reader's 611
exact-duplicate refusal applies within a log either way. A changed-bytes
second delivery is a conflict, not a duplicate, in both.

**Differ — nine cases, in three patterns:**

1. **The shared log makes a fault visible to every reader at once; the
   scoped logs make it visible only to a reader holding the right logs.**
   Causal cut, unavailable service, effect-before-acknowledgement and
   partial access are all this pattern. In shared, a stuck or unreported
   state is observable in the one log; in scoped, the same state is split
   across logs and a reader holding only one of them sees a partial,
   sometimes misleading, view. The scoped view is not wrong — it is
   incomplete, and the incompleteness is only detectable by a reader
   holding both logs (or by the read index saying which logs it holds).

2. **The scoped logs add one coordination step where the shared log has
   the ordering already.** Coordinator crash (+1 lookup to locate the
   grant), replay (+1 cross-log idempotency lookup), revoked authority
   (+1 reconciliation to merge the logs and order grant vs revoke),
   schema change (+1 per-log version check). The extra step is small —
   one lookup or one merge — but it is a real step the shared layout does
   not need, because the shared log's single sequence already orders the
   two entries the decision depends on.

3. **Out-of-order delivery moves the ordering work from the log to the
   read index.** In shared, the ack is held until its cited arrival is
   present (link validation fails first); in scoped, the ack can sit in
   the destination log before its arrival exists, and only the read index
   restores causal order by buffering and re-checking. The log itself
   never rejects the out-of-order entry in scoped; the index must.

Two further observations. First, **partial access is the sharpest
difference, and it cuts both ways**: scoped gives least-privilege access
(a destination reader need never see the release log) but references into
unheld logs dangle by access, not by absence — a reader cannot tell "the
grant does not exist" from "the grant is in a log I cannot read" without
the index saying which logs it holds. Shared gives every reader a complete
view but no per-owner privacy boundary at all. Second, **the S1
effect-before-acknowledgement case is the same fault as the coordinator
crash with a live coordinator**: the DB is committed and c72 is not yet
appended. In shared, every reader agrees on "effect done, report pending";
in scoped, the grant-log reader and the store-side reader disagree until
c72 lands. The disagreement is transient (c72 resolves it), but while it
lasts the two topologies present different truths to different readers.

## 6. What would decide between them

Nothing in this comparison chooses a topology. The following would decide
it, in the order they bite:

1. **Whether readers must see a causally closed view without holding
   every log.** If a reader of one scoped log must be able to tell "the
   release does not exist" from "the release is in a log I do not hold",
   scoped needs a read index that reports which logs it holds (or a
   cross-log presence proof). If that is not required — if every reader
   that matters holds every log — the scoped disadvantage in the four
   visibility cases largely disappears.
2. **Whether per-owner access boundaries are required.** If a destination
   reader must not see the release log (or a worker must not see Join's
   log), only scoped provides it; shared has one boundary for the whole
   log. If no such boundary is required, shared's complete view is
   strictly simpler.
3. **Whether the read index is a trusted component.** Scoped pushes
   causal ordering (out-of-order), duplicate detection across logs
   (replay), revocation ordering and version negotiation into the read
   index or the adapter. If the index is trusted and always available,
   those costs are small and paid once. If the index is itself a failure
   point, each becomes a separate failure mode the shared log does not
   have.
4. **Whether a global sequence is worth its coordination cost.** Shared
   gives total order directly, which is what makes revocation, crash
   recovery and schema change cheap. The price is one coordination and
   access boundary for all writers — every service writes through it, and
   its unavailability blocks every lifecycle. That price was not measured
   here (no append concurrency or availability was tested) and would need
   a live measurement to weigh against the scoped costs above.
5. **The ASM-004 authority question, which this note does not answer.**
   Whether the log is a rebuildable derived index, a coordination
   journal, or an authoritative consolidated ledger changes what a
   topology must guarantee: a derived index can be rebuilt from scoped
   logs and tolerates dangling references; an authoritative ledger cannot
   tolerate a reader seeing an effect without its grant. The topology
   choice follows the authority decision, not the other way round. The
   separate options brief is now `experiments/assemble-map/notes/authority-boundary-001.md`
   with a linked browser view at `experiments/assemble-map/view/authority-boundary.html`;
   it prepares the question but does not select an option.

## 7. Limits and what remains open

- All records are synthetic; no live Stream log, Assemble service, Store
  database or Publish effect was run. Coordination costs are model counts
  (lookups, retries, reconciliations), not measured latencies. No append
  concurrency, storage durability, retention or provider availability was
  tested.
- The r3 reader was not run for the topology comparison itself. The 611
  duplicate refusal and the 101 unknown-key refusal are cited from the
  recorded r3 evidence (P1 run `20261202T193023618326Z`; reader r3, Stream
  main `0a26d6c`, 27/27 vectors, 46 tests). Whether the reader's
  acknowledgement-party and replay behaviour differ across topologies was
  not tested — the reader operates on one log at a time, and a cross-log
  replay is an adapter question, not a reader question.
- The S1 c72-timing decision (report the DB commit as soon as it
  succeeds, or wait for CSV/Git exports to converge) is still open with
  the owner, and it changes what the effect-before-acknowledgement view
  means: under the early-report choice, c72 can exist while exports are
  pending; under the late-report choice, the unreported window is longer.
- The P1 receipt contract is a draft (not adopted); the c10 carrier and
  the destination-owner party tightening are proposed. If the owner does
  not adopt them, the P1 lifecycle's ack form changes and the
  out-of-order and replay cases must be re-run.
- No measured workflow sample exists. The next step for volume is the
  log-boundaries note's open item: sample one representative workflow's
  actual immutable artifacts and event counts.
- ASM-004 (the authority decision) comes after this evidence: rebuildable
  derived index vs coordination journal vs authoritative consolidated
  ledger, with failure, conflict, ordering, recovery and writer-ownership
  consequences. This note does not make it.

## Sources

- Paired trace expanded here: `experiments/assemble-map/traces/log-topology-001/`
  (results.json, shared-log.jsonl, owner-logs.jsonl) and
  `experiments/assemble-map/traces/log_topology_test.py`.
- S1 promotion sequence and failure order:
  `notes/store-promotion-lifecycle-001.md`.
- P1 receipt contract: `notes/publish-receipt-contract-001.md` (draft).
- Formula model and log boundaries:
  `notes/log-boundaries-and-volume-001.md`.
- What r3 checks vs what adapters check:
  `notes/contract-enforcement-001.md`; gaps and r3 addenda:
  `notes/gaps-001.md`.
- Reader: r3, Stream main `0a26d6c25a8579cb57e16969f0564df8c49bc1f6` — 27 of
  27 conformance vectors, 46 unit tests. All tests cited here used
  synthetic records; no live Assemble service was invoked and no delivery
  or promotion effect occurred.
