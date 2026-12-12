# ACT span and attached flow reconciliation

## Question

What do the legacy ACT begin/end examples establish about the candidate
IN/into/actual/begin and IN/into/actual/end cells, and what does their
attached resource use establish about TO effects?

## Reconstructed examples

`experiments/context_probe/act_span_membership_trace.csv` joins four exact
corpus records to the legacy fact lineage:

| Corpus row | Phase | Run key | Main candidate cell from legacy lookup | Attached TO facts |
|---:|---|---|---|---:|
| 13 | begin | `k83` | IN/into/actual/begin | 0 |
| 17 | begin | `k83.t1` | IN/into/actual/begin | 0 |
| 18 | end | `k83.t1` | IN/into/actual/end | 2 |
| 20 | end | `k83` | IN/into/actual/end | 4 |

Begin/end rows share the same `run` strings for each pair. The end records'
`use` maps separately expand into attached TO facts from `pool` to the main
entry target. The source paths and amounts remain in the raw row and lineage
inventory; this table does not recalculate or reinterpret them.

There are also two `your log` begin entries in corpus rows 68 and 71, but no
matching `your log` end entry in this corpus snapshot. They therefore cannot
complete an additional pair here.

## What this distinguishes

1. **Span identity candidate:** the repeated `run` value is a plausible
   correlation key for begin/end. It is a payload string in this legacy
   format, not a candidate canonical span identity. Uniqueness, reuse,
   correction, and missing/duplicate-end rules remain open.
2. **Activity versus resource effect:** the legacy encoder retains a main ACT
   fact and separately emits TO facts from `use` at end. This supports
   inspecting a compound activity as multiple facts. It does not prove that
   the candidate main fact is IN membership or that the old TO expansion is
   correct for the candidate grammar.
3. **Direction/phase conflict:** every main begin and end row has legacy
   direction bit 0 (`into`) and is mapped to candidate IN. Plan 12 §4 maps IN
   `into` to opening membership and `out` to closing a matching membership.
   If those meanings are applied literally, the end rows do not close the
   beginning occurrence. A phase-driven close or a phase-specific direction
   correction would be a new rule and must be stated explicitly.
4. **Owner decision history and current choice:** the 29 November note left
   ACT end undecided, retaining corpus D=0 against preset QToB4 D=1. The
   later decision register records D-023 as `decided` by the owner on
   2026-12-01, with option D-023a selected: ACT end is D=0, phase=end;
   QToB4's D=1 option is set aside. The v0.1b rationale says the phase
   carries the edge. This resolves the stored ACT-end choice for the v0.1b
   draft, which remains draft/not frozen.

## Competing readings retained

| Reading | Treatment of ACT begin/end main fact | Treatment of `use` at end | Added requirement / conflict |
|---|---|---|---|
| Preserve legacy v0.1b choice | ACT end remains D=0, phase=end; the chosen header reading assigns the edge to phase | Keep separate attached TO facts | Owner choice is scoped to v0.1b; it does not establish that ACT main facts are candidate IN membership intervals |
| Phase-driven candidate IN membership | Begin opens a membership interval; end closes the paired occurrence, regardless of D | Keep separate attached TO facts | Plausible bridge from v0.1b, but Plan 12's IN direction rule and exact pair target/refusal contract still need reconciliation |
| Direction-driven candidate operator | IN/into opens at each admitted fact; IN/out closes a named occurrence | Keep separate attached TO facts | Does not represent the observed ACT end as close without changing D or introducing another fact |
| Whole-entry flow reading | Treat ACT end as a TO flow or settlement | Could duplicate the same resource effect already emitted by `use` | Risks double counting; must define whether the main flow is separate from attached TO legs and reconcile the header preset |

The owner-selected raw reading for ACT end in v0.1b is D=0, phase=end. The
cross-version mapping from that reading to a candidate Plan 12 IN lifecycle
is still open. The strongest evidence for decomposition is the presence of
separate attached TO facts at the end.

## Next discriminating case

Use the paired `k83.t1` records as a minimal cross-version profile comparison.
Hold source bytes and attached TO facts constant. Compare the Plan 12
direction-led IN contract with v0.1b's owner-selected ACT-end D=0/phase=end
choice. Report exact projection differences, occurrence references, and
which semantics cannot be carried across versions without an explicit
mapping. Do not reopen the v0.1b D-023 choice without a new decision.

## Limits

This is a source reconstruction and alternative analysis. Legacy fact
expansion, payload `run` uniqueness, candidate canonical addresses, interval
semantics, Books settlement, and final direction remain unverified. No tests
or readers were run; no design files were changed.
