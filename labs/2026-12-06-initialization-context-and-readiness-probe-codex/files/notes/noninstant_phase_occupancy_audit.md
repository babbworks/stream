# Non-instant phase occupancy audit

## Question

How does the audited legacy corpus occupy the 48 candidate non-instant cells,
and does occupancy establish any new-kernel semantics?

## Result

`experiments/context_probe/noninstant_phase_cell_crosswalk.csv` joins all 48
`relation × direction × modality × {begin,end,sample}` rows from
`operator_matrix.csv` to `candidate_cell_coverage.csv`.

| Phase | Occupied cells | Source-entry count across occupied cells | Explicit main signatures complete / incomplete |
|---|---:|---:|---:|
| begin | 2 of 16 | 6 | 4 / 2 |
| end | 2 of 16 | 4 | 2 / 2 |
| sample | 1 of 16 | 10 | 0 / 10 |

The occupied cells are:

- `IN/into/actual/begin`: 4 legacy `ACT` entries, all with complete candidate
  main signatures.
- `IN/into/actual/end`: 2 legacy `ACT` entries, both with complete candidate
  main signatures.
- `TO/into/possible/begin`: 2 legacy `QUERY` entries, both incomplete.
- `TO/into/possible/end`: 2 legacy `QUERY` entries, both incomplete.
- `TO/into/actual/sample`: 10 legacy `MEASURE` entries, all incomplete.

All 48 cells remain `unsupported-open` in the candidate operator matrix. The
other 43 have no legacy entry hit in this 75-entry corpus audit.

## Interpretation boundary

The complete signatures on the four IN/ACT entries make them stronger
structural examples than the incomplete TO/QUERY/MEASURE records. They still
do not prove candidate IN meanings: the legacy model assigned relation,
direction, modality, and phase through its position/verb model, while the
candidate IN lifecycle, interval target, effective time, and phase pairing
remain separately specified obligations. Likewise, QUERY/TO and MEASURE/TO
are legacy placements; they do not define a candidate operator effect.

Plan 12 §4.1 provides shared phase descriptions and requires a complete
per-cell legality matrix. It does not state that a legacy entry at a position
is legal or that the position's legacy verb is the candidate cell's semantic
operator. Therefore the source count helps prioritize follow-up; it closes
zero cells.

## Next focused work

The strongest source examples for future review are the four complete
IN/actual/into begin/end signatures. A discriminating analysis should compare
at least two readings of their phase-to-membership lifecycle mapping while
holding the legacy source fact fixed, then identify what additional span or
occurrence reference each reading requires. Until that mapping is selected,
the examples remain input evidence, not an oracle.

This is a corpus occupancy audit only; no tests, readers, or canonical design
files were changed.
