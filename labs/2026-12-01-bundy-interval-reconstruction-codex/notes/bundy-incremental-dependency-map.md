# Bundy incremental-update dependency map (BQ-20)

**Status:** semantic dependency analysis, not an incremental algorithm, cache
design, Bundy method decision, or implementation proposal.

The existing adapter accepts a narrow stream of entries but its snapshot
recomputes actor unions, wall coverage and peak concurrency from retained
intervals. This note asks which outputs depend only on the newest accepted
entry and which depend on a wider history or query basis.

## Candidate dependency map

Let `N` be source positions, `K` accepted selected closed intervals, `O`
selected open begins, `A` actors and `R` refusal/exclusion rows.

| Output or state | Compatible append-only close, fixed window/filter/prefix interpretation | Moving evaluation instant or report window | Correction, refusal, retirement or changed visibility |
|---|---|---|---|
| Pair state / open set | A cited accepted end can move one begin from open to closed; a new eligible begin adds an open candidate. Pairing still needs the relevant begin state and exact cite resolution. | Prefix does not change merely because evaluation time advances. | Changed earlier begin/end, authority, retirement or replay disposition can alter the pair and later state; the present adapter blocks many such events rather than repairing state. |
| Run-time sum | For a fixed basis and accepted nonnegative interval, its clipped duration is additive when that pair closes. | Window movement can change many clipped durations; a cache of only the prior total is insufficient. | Recompute affected intervals or replay from a point that reconstructs dependencies; exact invalidation reach is unspecified. |
| Actor-time union | New support may be disjoint, extend a range, bridge ranges, or overlap many ranges for that actor. The delta depends on neighboring/overlapping support, not only the new duration. | Actor and window changes can alter membership and clipping across many intervals. | Attribution or boundary edits can change which actor's union is affected. |
| Global wall coverage | New support may add zero, some, or all of its duration to the existing union; it can bridge separated ranges. | Window movement can change clipped endpoints and selected support globally. | An affected interval may merge or split union components. |
| Peak simultaneous intervals | Adding an interval can raise the peak, leave it unchanged, or affect many sweep segments. Exact update depends on ordered endpoints and tie semantics. | A shifted window or alternate endpoint policy can change the maximum. | Removing/moving an interval can lower an old maximum; aggregate-only state may not identify the replacement maximum. |
| Open-span ages | A new begin adds an age-bearing span; a close removes it from open output and may add a completed interval. | Advancing evaluation changes the age of every still-open span; changing the window changes overlap eligibility. | A late close, retirement or revised time changes status/age; refusal-time ambiguity may affect subsequent occurrence times under round 14. |
| Actor/object filtering | With a fixed filter and attribution rule, an index could retrieve one partition. The current adapter still scans starts before filtering. | A changed filter may require reselection and recomputation of all four measures. | Changed attribution or access scope invalidates affected partitions and may make formerly visible counts incomplete. |
| Coverage counts | With a complete scanned prefix and stable selector, appended source/replay/eligibility/pair dispositions can be counted as new entries. | Evaluation changes time-dependent state, not source positions; a new prefix is a new source basis. | Refusals, corrections, retirement, changed authority or access can revise prior dispositions; access narrowing may make old global counts unsafe to expose. |

These are dependency observations, not claims that every update requires a
full replay. An index may locate affected records, but results must still
match replay at the same immutable prefix, Reader/spec interpretation, method
controls and visibility scope.

## Why “incremental” is not one cost

An append-only close can be structurally incremental while still requiring
nontrivial aggregate work:

1. Reader accepts the new record and resolves its cite and state.
2. The boundary adapter updates one pair/open disposition.
3. Run time can be added for that closed pair under a fixed window.
4. Actor and wall unions must account for overlap or bridging; peak must
   account for endpoint ordering over the relevant time range.
5. The returned interval list or dashboard may still include many historical
   rows, so output size remains proportional to requested detail even if the
   aggregate is maintained incrementally.

The present experiment retains Reader state and all begins/ends, then rebuilds
clipped interval lists and sweeps at each snapshot. Its five-prefix handoff
observation shows equivalence for a restricted case, not the cost or
correctness of a future maintained index.

## Invalidation boundaries to keep distinct

- **New prefix:** creates a new basis. An older pinned result must remain
  reproducible; extension does not mutate it.
- **Evaluation instant:** changes ages of open spans without changing source
  prefix or pair state.
- **Window/filter/control:** changes projection population or clipping; it is
  a different result basis even when the source prefix is unchanged.
- **Reader/spec/method interpretation:** may change accepted state, time,
  attribution, pairing or measure semantics; prior derived state is not
  reusable without a compatibility proof.
- **Correction, refusal, access change:** can change status or visibility of
  earlier evidence. A suffix-only update is not enough unless dependency
  reach and invalidation are known.

Round-14 occurrence time remains a prerequisite for meaningful duration
updates. Efficiently updating the wrong `Item.time` coordinate would still
produce wrong interval results.

## Open questions

- Which Reader transitions are guaranteed append-monotone, and which can
  revise earlier item status or authority?
- What occurrence-time and refusal rules allow an end event to update a
  duration without ambiguity?
- What data structure can maintain each union/peak under insertion and
  removal while preserving exact endpoint ties? This note selects none.
- What dependency index is needed to invalidate aggregates after correction
  or visibility changes?
- Which consumers need compact aggregates, current open-span lists, or full
  interval detail, and at what refresh rate?
- What correctness oracle and constrained-machine measurement must precede
  a resource or cache commitment?
