# Round 14 reader compatibility check

Date: 2026-12-02. This is a lab finding, not a Bundy method decision or a reader acceptance decision.

## Target and checks

- STREAM v0.1b round 14, current main commit `200385c`.
- Python reader r3 at the same commit: 27/27 conformance vectors pass and 46/46 reader unit tests pass.
- The Bundy experiment has 25 tests. Against r3, 10 pass and 15 fail; the failures concern duration, interval selection, or open-span age. Batch/refusal handling and zero-length cases still pass.
- The experiment remains a candidate method with a single-journal, integer-second profile. These results do not establish support for multiple journals, corrections, observed-to-authoritative promotion, or local-time presentation.

The test run is recorded in `evidence/runs.jsonl` as `20261202T140353355956Z`; the reader vector and unit checks are `20261202T140548103330Z` and `20261202T140555215975Z`.

## Finding: two meanings of time

Round 14 makes the authority clock advance only at a time anchor. Entry deltas order entries and represent gaps, but do not advance that authority clock. The current r3 reader stores that anchor clock in `Item.time`; it decodes each header delta but does not expose a per-entry occurrence time. The previous reader path used by the Bundy experiment advanced `Item.time` with those deltas.

Bundy requires an occurrence-time coordinate to compute duration and evaluate open-span age. Under r3 the fixture's entries can have nonzero deltas while their `Item.time` values remain equal to the anchor. Durations then collapse to zero, and open ages are measured from the anchor. The failed Bundy assertions therefore identify a reader contract gap; they do not show that round-14 replay or authority checks failed. The latest reader passed its own conformance and unit suites.

## Candidate reader contract

Expose the two time values separately:

- **Authority time:** the most recent trusted time anchor, used for validity windows and authorization.
- **Occurrence time:** the entry's position in the log timeline, derived under the v0.1b delta and time-unit rules. This is the coordinate Bundy needs for interval arithmetic.

Keep the distinction in the per-entry reader output and in query basis metadata. Do not let a lens infer occurrence time from authority time. The rule for advancing occurrence time across a journaled refusal remains open because the refusal line stores position, digest and code but not the refused entry's delta. A reader should mark the occurrence time as unknown or otherwise apply an explicit spec rule across that gap; it must not silently treat the anchor as the entry time.

## Next experiment

First specify the occurrence-time state carried by reader events, including anchors, accepted entries, refused positions and batches. Add hand-worked expected timestamps and test the reader trace against them. Then rerun Bundy unchanged against that reader interface and require its 25 tests to pass. This separates the lens formula from the log-decoding and clock-trust rules.
