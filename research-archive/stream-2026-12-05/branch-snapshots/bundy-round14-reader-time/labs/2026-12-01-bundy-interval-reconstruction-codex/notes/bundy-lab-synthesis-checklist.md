# Bundy lab synthesis checklist

**Status:** preparation for a later owner review and implementation queue.
This is not a method adoption, a public draft update, or authorization to
implement the candidate rules.

The lab has enough evidence to separate descriptive findings from decisions
and prerequisites. A finding can be well evidenced without being ready to
become a normative method rule.

## A. Supported descriptive facts

These statements are tied to a named file, Reader/adapter or recorded run.
They describe current evidence; they do not prescribe Bundy.

| Finding | Evidence | Boundary of the claim |
|---|---|---|
| The small answer-key file has 15 positions including GENESIS; under historical Reader base `2e8aca…`, it produces 3 closed, 1 open, 130 run-s, 130 actor-s, 90 wall-s, peak 3, open age 40 s. | `bundy-saved-view-audit.md`; pinned fixture and computed prefix digest. | Historical experiment only. Current round-14 r3 preserves counts, but time outputs are 0/0/0/peak 0 and open age 120 s. |
| Larger data is present: mixed workload 9,108 positions / 1,200 jobs / 1,107 closed / 93 open; handoffs 2,327 positions / 600 closed. | Synthetic manifests, Bundy experiment and `synthetic-fixture-measured-shapes.md`. | Deterministic authored workloads, not real-world distributions. |
| Measured mixed durations range 10–7,230 s (median 903); handoffs are 300 spans of 10 s and 300 of 60 s (median 45). | Replay with historical pre-round-14 Reader. | Descriptive of these fixtures and this time interpretation; not an independent oracle. |
| Current Reader `Item.time` is authority-anchor time; round-14 entry deltas do not advance it. | `round14-reader-compatibility.md`, current Reader code and recorded checks. | A Reader capability/contract gap for Bundy time calculations, not a replay-conformance failure. |
| Current adapter reads/replays full files and retains Reader state plus interval collections; union and peak paths sort interval endpoints. | `bundy-resource-cost-map.md`. | Code-path complexity estimate, not a profiled asymptotic law. |
| A recorded 9,108-position run used about 41.4 MB Python `tracemalloc` peak for an 851 KB input. | `evidence/20261202T071103931450Z.stdout`. | One local warm run set, Python allocations rather than RSS; not a multi-machine forecast. |
| The saved-view prefix digest can be reproduced and equals the full-file digest because position 15 is the final position. | `bundy-saved-view-audit.md`. | Tied to the exact input bytes and historical prefix processing; the descriptor still has a placeholder. |

## B. Method or owner decisions still required

These change results or their meaning and should not be silently settled by
implementation convenience:

- Which acts, relation/property/value, evidence part/source, subjects and
  absent-field cases qualify as work? (BQ-01, BQ-03)
- Is pairing strictly the resolved cite, and what boundary fields must agree:
  actor, subject, property/value, source/evidence, or other slots? (BQ-02,
  BQ-05, BQ-51–53)
- How do duplicates, zero-length intervals, endpoint-only contact, negative
  duration and out-of-window intervals appear in counts and detail? (BQ-06,
  BQ-50)
- What is the open-span contract: display, age, window relevance, censored
  support, and whether any open interval enters a measure? (BQ-07, BQ-09,
  BQ-50)
- Does actor time mean sum of per-actor unions, and does peak count intervals
  or distinct actors? How does a cross-actor close affect attribution and
  filtering? (BQ-05, BQ-51, BQ-52)
- Which filters act before eligibility/pairing versus after reconstructed
  intervals, and what becomes part of a saved view's identity? (BQ-11, BQ-12)
- Which coverage/detail states should a user see, and which exact/partial/
  unsupported combinations permit numeric display? (BQ-45, BQ-54, BQ-55,
  BQ-57)

## C. Reader and system dependencies

These should be resolved or explicitly bounded before claiming general
compatibility or resource behavior:

- A per-entry occurrence-time coordinate distinct from authority time,
  including anchor behavior, refusals without stored deltas, batches,
  overflow and cross-log comparability. (BQ-04; `round14-reader-compatibility.md`)
- Reader output that names replay coverage and exact source cuts without
  implying caller-global visibility. Current local Reader exposes replay
  state, not a service-level caller visibility contract. (BQ-45, BQ-55,
  BQ-57)
- Corrections, retirements, refusal effects, late evidence and multi-journal
  ordering need known invalidation reach before an incremental cache can
  claim equivalence. (BQ-03, BQ-16, BQ-17)
- Time-window membership and all four time-derived measures require supported
  occurrence time; repeated refresh cannot make the current anchor coordinate
  valid. (BQ-04, BQ-50)
- Source scope, visibility, Reader replay, Bundy eligibility, pairing,
  selection and measure population are separate denominators. Hidden or
  unexamined records must not be counted as absent/ineligible. (BQ-45,
  BQ-54/55/57)

## D. Implementation and verification candidates (not yet authorized)

Possible queue entries after their prerequisites are clear:

1. **Reader time contract:** specify occurrence time on accepted entries and
   edge behavior for refusals/batches; add independent hand calculations and
   Reader conformance coverage. Re-run the existing Bundy suite unchanged.
2. **Method decision record:** resolve the BQ items in section B, recording
   chosen rules and rejected alternatives before assigning a method version.
3. **Independent Bundy oracle:** calculate expected pairing, clipping,
   actor/global union, peak and open-age results independently of the adapter,
   including irregular times and boundary equality cases.
4. **Saved-view repair:** replace the prefix digest placeholder and reconcile
   method/version/spec identity, support status and visibility basis only
   after relevant owner decisions.
5. **Resource study:** after semantics and an oracle, separate Reader replay,
   lens aggregation and response costs; measure RSS, I/O, cold/warm behavior,
   open-set/actor distributions and concurrent dashboard queries. Existing
   41.4 MB Python-allocation observation is not a capacity target.
6. **Public draft update:** promote selected findings from the lab through an
   explicit review/adoption pass; this checklist does not update the public
   Bundy draft.

## Suggested review order

1. Resolve or explicitly scope the occurrence-time prerequisite.
2. Review the method choices with the hand examples and coverage ladder.
3. Decide which behavior is normative and record its method version.
4. Build independent expected results and verify an implementation against
   them.
5. Measure resource behavior under declared synthetic profiles and later
   operational evidence.
6. Select findings for the public draft and queue implementation work.

This order is a review recommendation, not a release plan or owner
commitment. Open findings remain open until the owner decides them.
