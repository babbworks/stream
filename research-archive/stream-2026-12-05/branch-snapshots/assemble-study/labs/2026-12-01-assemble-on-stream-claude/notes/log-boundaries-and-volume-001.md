# Log boundaries and record volume — 001

## Scope

This is a formula model from the six owner-confirmed compositions, the P1
record-form probe and the source-required bundle review. It counts proposed
Stream records per unit of Assemble work. It does not count current native
files, executions, payload bytes, retries, refusals or all events in a live
workflow. The table and HTML view are generated from
`experiments/assemble-map/traces/assemble-128-compositions.csv` plus explicit
counting rules in `build_log_volume.py`.

The earlier source scan remains useful background, with different units:
932 catalogue rows, 380 file-read entries and 85 near-duplicate catalogue
rows. The reader attributed volume classes (per item, per attempt, once,
continuous, per day) from Assemble's documents. Those figures are not counts of
distinct events or Stream records. The architecture inventory also reports 208
record kinds spread across SQLite, JSON, CSV, JSONL, documents and external
artifacts. No byte estimate is available because payload sizes and retention
rules were not measured.

The rendered table also counts rows in four saved synthetic probes. The B1/S1
fixture has 7 positioned rows (one bundle identity, two member admissions, two
supersedes, one promotion grant and one batch JOIN). The Dispatch transfer
fixture has 5 rows: 3 positioned records plus 2 unpositioned external
effect/adoption rows. The J1 and P1 fixtures each have 3 rows. In P1, c10 is a
test carrier for `acknowledges`; that does not assign the evidence kind a
coordinate. These are fixture sizes used to check the formulas, not observed
production counts or usage rates.

## Event formulas

Let:

- `Q` = accepted question revisions reviewed;
- `Mᵥ` = member snapshots admitted across bundle revisions `v`;
- `R` = substantive bundle revisions after the first;
- `B` = accepted bundle revisions, if the review mapping is selected;
- `A` = verified worker arrivals of frozen Dispatch artifacts;
- `J` = accepted Join proposals staged once;
- `P` = production promotions;
- `Kₚ` = member additions represented by JOIN in promotion `p`;
- `D` = artifact/destination deliveries.

Then the currently positioned entries are:

```text
2Q + 1 + ΣMᵥ + R + A + 3J + 2P + ΣKₚ + 2D
```

The first bundle-review mapping adds a provisional `2B` (ATTEST + GRANT) and
must stay outside the confirmed total until that mapping is reviewed. P1 adds
one acknowledgement record per delivery with no coordinate assigned to that
evidence kind. The simple three-record P1 count is therefore a conceptual
record count, not three positioned rows. For S1, JOIN is one record per
membership assertion or a batch-level record; the confirmed composition fixes
the relation but not its aggregation unit. One JOIN per promotion gives a
three-entry floor (GRANT, JOIN, SUPERSEDE).

Examples of the per-unit formulas:

| Work unit | Record count from the modeled compositions |
|---|---|
| Approve one question revision | 2: ATTEST c10 + GRANT c12 |
| Create one bundle with `n` selected member snapshots | `1+n`: CREATE c2 + `n` ADMIT c8 |
| Change a bundle composition | add member admissions for that revision and one SUPERSEDE c3; current question/bundle review must be refreshed separately |
| Receive one verified Dispatch artifact | 1: CAPTURE c64; movement and mismatch refusals are outside this count |
| Approve and stage one Join proposal | 3: ATTEST c10 + GRANT c12 + STAGE c80 |
| Promote one Join | at least 3 at one JOIN batch record; more if JOIN is per member row |
| Deliver one artifact to one destination | 3 conceptual entries: GRANT c12 + CAPTURE c64 + acknowledgement record |

Bundle review is a source-required act: current MAKE reviews the exact
composition hash separately from each question. The six confirmed
compositions did not select a Stream record form for that review, so `2B` is a
candidate, not part of the owner-confirmed count.

## Log boundaries

The source architecture already assigns records to writers and record owners.
The candidate service-owned grouping for the tested paths is:

| Boundary | Modeled work | Cross-boundary reference |
|---|---|---|
| MAKE Preparation | question review and bundle composition | revision/content hashes and member links |
| Worker / News Researcher | verified Dispatch arrival | `records` link to frozen Dispatch |
| MAKE Join and reviewer | proposal claim, grant and stage | exact proposal and baseline hashes |
| Store promotion owner | promotion grant, JOIN effect, prior standing | accepted Join, proposal/plan hash, stage receipt when supplied |
| Release owner | exact-artifact release grant | artifact hash, destination and request id |
| Publish destination | arrival and acknowledgement | capture entry and `acknowledges` evidence reference |

This points to owner-scoped logs with a combined read index as a candidate. It
preserves each service's writer boundary and avoids copying an authority event
into every consumer's log. It requires compound cross-log references such as
`(log_id, entry_id)` and makes causal order explicit in `records` and
`acknowledges` links. There is no global total order unless another service
provides one.

A single shared log would simplify global sequence reads and give references
one namespace. It would also make all services write through one coordination
and access boundary. It does not automatically unify SQLite stores, artifacts,
or Git exports; those remain separate effects with their existing recovery
protocols. The event-count formulas are the same under either topology.

No log topology is selected by this note. Existing synthetic traces are
scenario-specific logs and record forms; they do not establish production
partitioning, cross-log ordering, or append concurrency.

`view/log-topology.html` pairs the same three synthetic Dispatch → arrival
events in a single ordered log and in two owner-scoped logs. It preserves the
event bodies and count. The arrival points to `(assemble-shared, e0001)` in the
shared layout and `(make-preparation, dispatch-1)` in the scoped layout. The
scoped form needs the qualified reference and leaves global ordering to causal
links or a read projection. This is a reference-shape experiment, not a
recommendation.

## Limits and next tests

- This count excludes execution journals, checkpoints, work heartbeats, file
  manifests, native per-record reviews and Store Promote's row-level history.
- It does not distinguish every refusal as a record. Refusal/evidence records
  need an explicit policy before counting them.
- X1 has no position and cannot be counted until key/replay/conflict/provider
  reconciliation boundaries are specified.
- P1 remains future behavior: Publish currently builds unpublished drafts; it
  does not send, deploy or supply editorial approval.
- Next sample one representative workflow's actual immutable artifacts and
  event counts. The current trace inputs are synthetic and cannot establish
  real event rates or byte volumes.
- Extend the paired topology experiment across more than two owners and include
  retry, failed append, and read-index rebuild cases. Keep the shared and
  owner-scoped results side by side; event counts alone do not select a layout.
- The P1 c64 arrival plus c10 `acknowledges` carrier now passes against current
  Stream main reader r3 (see `view/publish-delivery-r3.html`). Run the remaining
  compositions through their exact current reader/kernel forms before drafting
  a Pack conformance claim.
