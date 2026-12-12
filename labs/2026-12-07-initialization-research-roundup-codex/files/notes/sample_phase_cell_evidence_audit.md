# Sample-phase cell evidence audit

## Question

Does the preserved corpus provide a semantic oracle for any of the 16
`relation × direction × modality × sample` cells in the candidate 64-cell
operator matrix?

## Result

The joined crosswalk in
`experiments/context_probe/phase_sample_cell_crosswalk.csv` has all 16 cells.
Only `to.into.actual.sample` has legacy source records: 10, each assigned the
`MEASURE` example label. All 10 are marked as having incomplete explicit main
signatures. Every row is still `unsupported-open` in `operator_matrix.csv`.

The legacy coverage source uses position/verb lookup; it does not provide a
candidate semantic AST or an independent oracle for the TO/sample effect.
Therefore the ten `MEASURE` records establish that the old model placed
records at that position. They do not establish that the new operator means
“sample a TO,” whether the sample changes Books, or which roles and time
references it needs. The other 15 sample cells have no legacy source hits in
this corpus snapshot.

## Source boundary

- Plan 12 §4.1 defines phase as temporal shape and says `sample` is an
  observation at a point in an ongoing series. It separately distinguishes
  evidence/quality and requires a legality rule for every relation,
  direction, modality, and phase combination.
- Plan 12 §4 defines TO direction relative to the subject anchor and its
  candidate instant effect as paired postings.
- The v1 `design/stream/verbs-and-phases.md` uses `MEASURE sample`, but that
  is a verb/phase model from a different design generation. It cannot by
  itself define the proposed TO/sample cell.
- Note 19 §4 separates future-effective actual obligations from hypothetical
  modality. A future time and a sample point also require an explicit
  relationship; the phase bit alone does not supply it.

## Next questions for TO/into/actual/sample

1. What identifies the ongoing series and the sampled point/effective time?
2. Which typed operands bind quantity, unit, subject anchor, and counterpart?
3. Is the entry an observation only, or does it change a TO projection or
   Books balance? What separate evidence/quality accompanies it?
4. How does an actual sample relate to a future-effective obligation and to
   possible/planning state?
5. What replay and correction rule handles late, duplicate, or superseding
   samples?

These are unanswered design questions, not proposed defaults. The other 15
sample cells need the same source-to-cell treatment before the cross-family
sample concept can be called a total operator contract.

## Scope correction and limits

During this audit I rechecked A-093's `393` figure. It counts direct payload
**role origins** among 401 emitted fact rows; it is not a count of 393 fully
traceable facts plus eight unexplained facts. The existing A-093 report states
this correctly. No lineage artifact change was warranted.

This is a corpus/evidence crosswalk, not an executable operator, test suite,
semantic selection, or Stage A completion. No tests or readers were run.
