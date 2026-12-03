# Bundy coverage has several denominators (BQ-55)

**Status:** hand analysis and illustrative result basis for the existing
answer-key fixture. The names below are explanatory labels, not a schema or
selected coverage contract.

**Scope clarification:** the 15-position case is only the tiny hand-worked
arithmetic fixture. It is not the larger synthetic corpus and does not
replace it. The Bundy lab also contains the mixed workload (9,108 positions
including GENESIS, 1,200 jobs, 26 actors, 1,107 closed begins, 93 open
begins, 0 replay refusals) and the handoff workload (2,327 positions,
150 episodes, 600 closed activity intervals, 0 open begins). The current
Bundy experiment includes tests that replay both large fixtures. Those tests
check interval counts and basic inequalities; they do not independently
verify every duration against a hand-calculated oracle. Thus this note's
denominator ladder is scoped to the 15-position answer key, not a claim that
the overall test set is small or that the larger files were omitted.

The fixture inventory and limits are listed in
[`bundy-projection/README.md`](../files/experiments/bundy-projection/README.md)
and the source workload manifest/README in the synthetic-data lab.

Coverage should not be compressed into one percentage. The denominator
changes at each stage, and each count answers a different question:

| Stage | Hand-case denominator | Count/result | What the number means |
| --- | ---: | ---: | --- |
| Supplied source positions | 15 positions (GENESIS is position 1) | Prefix 1–15 | Entire local answer-key input; framing lines do not consume entry positions |
| Visible positions | 15 in this fixture | All 15 visible to the fixture query | Visibility of this supplied file only; says nothing about unrecorded or hidden work elsewhere |
| Reader replay | 15 entries including GENESIS | 15 accepted; 0 refused; 0 retired | The fixture's reader validation; not a statement about Bundy eligibility |
| Non-GENESIS entries | 14 | 7 boundary-selected records; 7 outside the selector | Selected records are four `is/activity` begins and three cited `is/activity` ends; remaining accepted records are queue begin/end, assignment, two parent links and two resource transfers |
| Eligible begins | 4 | 3 with accepted cited ends; 1 open at prefix 15 | The begins at positions 4, 6, 8, and 12 |
| Closed pairs considered for result | 3 | 3 pass the adapter's actor/subject check; 0 mismatch exclusions in this fixture | The pairs 4→11, 6→13, 8→10 |
| Post-pair query selection | 4 reconstructed spans | 4 in the declared `[0,120)` window with no actor filter | Three closed intervals and one open span; this count is not the completed-measure denominator |
| Completed-measure population | 3 closed intervals | run 130 s, actor 130 s, wall 90 s, peak interval count 3 | Open machine span is separate; not included in these candidate totals |

The ordinary-entry selector denominator is 14 because position 1 is GENESIS.
The fixture manifest's `entries: 15` includes GENESIS. Its accepted source
positions therefore must not be described as “15 activity records.” The
seven outside-selector records are not Reader-invalid: they simply do not
enter the current `is/activity` boundary calculation.

## Example coverage record (illustrative only)

```yaml
source_scope:
  log_id: log:answer-key
  file_digest: sha256:bd3418f9d492a9d39ff84ba303a05f36d2c8745f65cd2c75510a23878c96b46a
  first_position: 1
  last_position: 15
  entry_positions_including_genesis: 15
  framing_lines_in_entry_count: false
  prefix_digest_in_saved_view: missing
visibility:
  scope: all positions in this supplied local fixture
  external_or_hidden_activity: unknown / not claimed
reader_replay:
  accepted_including_genesis: 15
  refused: 0
  retired: 0
lens_eligibility:
  non_genesis_entries: 14
  eligible_boundaries: 7
  outside_is_activity_selector: 7
pairing:
  eligible_begins: 4
  closed: 3
  open_at_prefix_15: 1
  method_mismatch_exclusions: 0
query_selection:
  actor_filter: none
  report_window_seconds_after_anchor: [0, 120]
  evaluation_seconds_after_anchor: 120
  selected_spans: 4
measure_population:
  completed_intervals: 3
  open_spans_separate: 1
result_status:
  hand_answer_key: expected values under the historical experiment's time basis
  v0_1b_round_14_r3: occurrence-time compatibility unresolved; do not call these exact r3 results
```

The example deliberately reports more than one state axis. A result can have
complete replay coverage for a file prefix and still be unsupported for an
exact measure because its Reader time coordinate is wrong or unavailable.
Likewise, “all 15 positions visible” only means all positions in this
fixture were visible; it does not measure whether the fixture captures real
work. Counts should include their denominator and basis, not only a bare
numerator or a `100%` label.

## Denominator rules to test

1. **Source scope:** name logs, position ranges/cuts, framing treatment and
   whether GENESIS is counted. For multiple logs, carry one cut per log.
2. **Access:** say what the caller was authorized to see. If hidden positions
   cannot be counted safely, report scope-limited/unknown coverage instead of
   a global count.
3. **Reader replay:** report accepted, refused, retired and unresolved
   positions over the replay scope, with Reader/spec identity. Do not mix
   access denial with refusal or absence.
4. **Lens eligibility:** state which accepted source classes were examined
   and which were outside the selector. If the implementation pushed down a
   filter and never examined other records, do not claim a full-prefix
   eligibility count.
5. **Pairing:** use eligible starts as the denominator for closed/open and
   method-mismatch dispositions; account for ends that cite ineligible
   starts separately if the method needs that explanation.
6. **User selection:** count the reconstructed population before and after
   actor/object/window/status filters, or state that filtered rows are only
   retrievable by a pinned detail query.
7. **Measures:** identify the interval population per measure. In particular,
   open spans, censored support and excluded intervals must not silently
   disappear into a completed-duration denominator.
8. **Result validity:** pair coverage with exact/partial/unsupported/stale
   status. A full scan cannot repair an incompatible Reader interpretation.

These counts may be computed during a scan without storing a full ledger, but
then an exact per-position explanation requires replay or an indexed,
permission-checked detail query against the same immutable basis. This is the
resource/privacy tradeoff in BQ-55, not a reason to call unexamined records
ineligible.
