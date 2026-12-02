# Round-14 occurrence-time trace

**Status:** hand analysis of existing evidence. No Reader or kernel code changed;
no Bundy rule is adopted. The candidate occurrence values below apply the
v0.1b statements that a time anchor is absolute, its next entry's delta counts
from it, deltas use GENESIS `time-unit`, and delta records gaps between
entries. The lab's single-journal fixture uses seconds and UTC.

## Existing answer-key fixture

Source: `files/experiments/bundy-projection/fixtures/answer-key/case.stream`.
Its anchor is `1767225600` (2026-01-01 00:00:00 UTC). The entries decode to the
following deltas. The candidate occurrence column accumulates those deltas
from the anchor. Round-14 Python Reader r3 exposes the anchor as `Item.time`;
that value remains fixed across all these accepted entries.

| Entry position | Header | Delta (s) | `Item.time` authority time | Candidate occurrence time (UTC) | Phase |
| ---: | --- | ---: | ---: | --- | --- |
| 1 | `AGAAA` | 0 | none | none (GENESIS precedes the anchor) | instant |
| 2 | `AHgAA` | 0 | 1767225600 | 1767225600 · 00:00:00 | instant |
| 3 | `AXgAK` | 10 | 1767225600 | 1767225610 · 00:00:10 | instant |
| 4 | `Al4AA` | 0 | 1767225600 | 1767225610 · 00:00:10 | begin |
| 5 | `An4AK` | 10 | 1767225600 | 1767225620 · 00:00:20 | instant |
| 6 | `Al4AU` | 20 | 1767225600 | 1767225640 · 00:00:40 | begin |
| 7 | `An4AF` | 5 | 1767225600 | 1767225645 · 00:00:45 | instant |
| 8 | `Al4AF` | 5 | 1767225600 | 1767225650 · 00:00:50 | begin |
| 9 | `An4AF` | 5 | 1767225600 | 1767225655 · 00:00:55 | instant |
| 10 | `Aj4AF` | 5 | 1767225600 | 1767225660 · 00:01:00 | end |
| 11 | `Aj4AK` | 10 | 1767225600 | 1767225670 · 00:01:10 | end |
| 12 | `Al4AK` | 10 | 1767225600 | 1767225680 · 00:01:20 | begin |
| 13 | `Aj4AU` | 20 | 1767225600 | 1767225700 · 00:01:40 | end |
| 14 | `Bn4AP` | 15 | 1767225600 | 1767225715 · 00:01:55 | instant |
| 15 | `Bn4AB` | 1 | 1767225600 | 1767225716 · 00:01:56 | instant |

This confirms the round-14 compatibility observation concretely: a boundary
pair in this trace has nonzero candidate elapsed time, while subtracting the
two `Item.time` values would yield zero. The candidate column is a replay
coordinate to expose; it is not authority time and should not be copied into
`Item.time` in place of it.

## Existing multi-day fixture

The mixed workload fixture has 9,108 entries and periodic time anchors. A
read-only pass decoding each T1 delta found that each later anchor is greater
than the prior candidate occurrence at that point; this workload does not
exhibit a backward candidate-time jump. It shows ordinary anchor reset points
are present, but does not test refusals, overflow recovery, or adversarial
anchor placement. It is workload evidence, not proof of the general rule.

## What this evidence leaves open

1. **Genesis:** position 1 has no occurrence time before the first anchor. Is
   its value absent/unknown, or does a method allow a declared fallback?
2. **Anchor reset:** the spec requires a new anchor not to precede the prior
   anchor, but does not state in that rule that it must be at or after the
   previous entry's delta-derived occurrence time. A later anchor can
   therefore be monotone relative to the last anchor while potentially
   resetting below a derived event time. Is that valid, a new incomparable
   timeline, or a missing validation rule?
3. **Refused position:** the stored refusal has position, code and digest but
   no decoded delta. The actual candidate occurrence of that position cannot
   be reconstructed from the refusal line alone. Does the next accepted
   entry's delta count from the refused position or the last time-known
   position? Does occurrence become unknown until a new anchor? Another
   explicit rule is needed.
4. **Batch refusal:** if an atomic batch is refused, all entry positions may
   be journaled without their deltas. The whole event-time range may be
   unknowable from the durable refusal framing. Prefix and occurrence-time
   completeness must not be conflated.
5. **Delta overflow:** a gap beyond the 14-bit maximum needs an anchor before
   it can be encoded; a rejected overlarge attempted entry can also leave a
   refusal position without its delta. Recovery after that position is part
   of the same open question.
6. **Multiple logs:** each log has its own anchor/delta sequence and clock
   provenance. A merged display needs a declared comparison/uncertainty rule;
   sorting the resulting instants does not by itself establish causality.

These cases affect interval durations, ordering, window clipping, open-age
reports, gap grouping, rates and any cross-log comparison. Lenses should
receive a named time coordinate and a comparability/coverage status rather
than recomputing it from authority time.

## Reader demand, not Reader implementation

The design target to investigate is a per-entry record carrying at least:

| Value | Meaning | Availability |
| --- | --- | --- |
| Source position/address | Durable location and journal order | Present for decoded or refused positions |
| Authority time | Most recent trusted time anchor used by authority rules | Present after an anchor; not an event timestamp |
| Occurrence time | Entry position in the declared timeline, derived from deltas and anchors | Candidate values above; status unresolved across refusal/anchor edge cases |
| Time status | known, unknown, incomparable, or explicitly recovered under a named rule | Needed so lenses don't turn gaps into zero |
| Raw delta / time unit | Encoded gap and its unit, when available | Present for decoded headers; absent from stored refusal framing |
| Disposition | accepted/refused and reason/code basis | Reader interpretation, with journaled refusal reason limitations |

This is a proposed evidence contract for discussion. A lens may still choose
not to use occurrence time, or may require a specific method of handling
unknown/comparable values. No view gets to silently replace a missing time
with the anchor timestamp.

## Next distinguishing cases

Use small answer-key logs (without altering Reader code) for:

- two successive anchors where the later anchor is monotone by anchor value
  but less than the previous candidate occurrence time;
- an ordinary refusal between accepted entries and a delta-overflow refusal;
- an atomic batch refusal with multiple positions;
- a later anchor that restores a known absolute basis;
- two logs with overlapping or offset time ranges and different clock/tz
  declarations.

For each, write separately what v0.1b explicitly decides, what the current
reader exposes, and what remains method or spec work. Then the owner can
choose whether to adjust the spec, reader contract, or both. The 25 existing
Bundy assertions should be rerun unchanged only after an occurrence-time
interface and refusal rule have been selected.
