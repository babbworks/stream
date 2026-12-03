# Coverage status against the current Reader contract (BQ-55)

**Status:** implementation-neutral analysis of the Reader r3 contract and
Bundy experiment. This is not an API, a Bundy method decision, or a claim
that query access control is implemented by the local experiment.

## The status is stage-specific

“Coverage” should report what is known at each transition. An exact count of
replayed records does not make the derived time measure exact. Likewise, an
exact interval count does not prove that every source position was visible
to the caller.

| Stage / denominator | What can be counted exactly now? | Limit or status to expose |
|---|---|---|
| Supplied bytes and source positions | For a complete, readable local file: its digest, parsed position range and framing/entry distinction. | Scope is only the bytes supplied. Truncated, inaccessible or externally filtered logs cannot support a global source count. |
| Caller visibility | The experiment can say which supplied file it was given. | It has no independent caller authorization or hidden-record inventory. Report visible scope; total outside scope is unknown, never zero. |
| Reader replay | For that supplied prefix and named Reader/spec, accepted items, refusal positions, and resulting live/retired state can be counted under the replay interpretation. | This measures replay, not caller visibility or real-world work. Retired status is distinct from an accepted end. A missing or inaccessible source cannot be counted as a refusal. |
| Lens eligibility | Exact when the eligible selector is run over the complete accepted population in scope and the selector's required fields are supported. | If an index/filter short-circuits unseen records, the total eligible or ineligible population is partial/unknown. Unsupported fields or evidence rules make eligibility uncertain, not false. |
| Citation pairing | Exact cite targets/positions can be counted under the Reader's resolved references and a declared candidate predicate. Begins can be divided into paired, still-live, retired/unclosed and mismatched/excluded dispositions. | This does not by itself settle actor/subject equality or method eligibility. Cited ends outside the selected boundary population need a separate disposition if they matter to a method. |
| Post-pair selection | Actor/subject filtering can be exact for reconstructed pairs when those fields are available and stable. | The current time-window selection cannot be claimed exact against round-14 r3 because `Item.time` is authority-anchor time, not per-entry occurrence time. |
| Measure population | Counts of closed and open candidate spans can be exact for a full replay and declared selector. The current mixed fixture has 1,107 closed and 93 open; handoffs have 600 closed and 0 open. | Duration, clipping, open age, wall union and peak concurrency are unsupported with current r3 time values. Historical pre-round-14 results are a distinct time basis and must be labeled as such. |
| Presentation / detail | A returned summary can exactly describe its own computed basis and counts. | A compact summary cannot provide exact per-position explanations unless the same immutable basis can be queried later under compatible visibility. Revoked or narrowed access can make detail incomplete without changing old global totals safely. |

## Applying the stages to the large fixtures

Both large fixture files are locally complete and have pinned SHA-256
digests. Their generator manifests declare all jobs/episodes and expected
boundary counts. Under the local full-file experiment, the supplied
positions, replay outcomes, selected boundary counts and citation-pair
counts are reproducible for the pinned Reader/spec. They are exact facts
about these synthetic files when the same local files and interpretation are
used; they say nothing about records absent from those files.

For the mixed workload, the 1,200 begins divide into 1,107 accepted closed
pairs and 93 live begins at end-of-file. For handoffs, 600 begins divide into
600 accepted pairs. These are exact interval-population counts for the
experiment's boundary selector and supplied fixtures. The current Reader
still cannot supply correct per-entry occurrence time for interval arithmetic
under round 14. Consequently, duration totals and time-window membership
must be marked unsupported (or explicitly tied to the historical reader),
even while those structural counts are exact.

The local Bundy projection has no service-level authorization filter. If a
future Reader interface returns only permitted records, it must distinguish
“not in this caller's visible scope” from “examined and ineligible.” A count
of visible positions may be exact within a grant; a global denominator is
visibility-sensitive and may be unknowable. Shared cached results would also
need to retain the visibility basis used to compute them.

## Example result-status vector

```yaml
fixture: mixed-workshop
source:
  digest: sha256:af17098c01fbf2d7d5c9b0cf0525f51eb099fe7687cab761ac3d61699c84a6f6
  positions_including_genesis: 9108
  scope: complete supplied local fixture
  outside_scope: unknown
reader_replay:
  accepted: 9108
  refused: 0
  reader_spec: pinned local interpretation
eligibility_and_pairing:
  activity_begins: 1200
  closed: 1107
  live_open_at_prefix: 93
time_selection_and_measures:
  status: unsupported_on_round_14_r3
  reason: occurrence_time_not_exposed; Item.time_is_authority_anchor
visibility:
  status: exact_only_for_supplied_fixture
  global_activity_count: unknown
```

The example is intentionally not a proposed output schema. Its point is to
allow structural coverage to be exact while the time-derived values are
unsupported, and to avoid turning one status into a blanket “100% complete.”

## Visibility-limited delivery thought experiment

Suppose an operator can inspect a prefix containing a visible begin at
position 4 but cannot inspect the later position that closes it. The result
must not relabel the missing visible close as a confirmed open interval: the
operator may be seeing an access-limited projection of a longer prefix. The
safe statement is that the begin is visible and its closure is unresolved
within this query's permitted scope. This says nothing about whether a hidden
close exists.

| Delivery | What it can state | What it must avoid |
|---|---|---|
| Compact summary | Visible source scope, its pinned cut/interpretation, counts actually computed within that scope, visible contributing refs, and separate Reader-time unsupported status. | A whole-log accepted/eligible/closed count or “open at prefix” claim if the prefix/positions needed to establish that state are outside the caller's scope. Do not emit global totals that reveal hidden records unless policy allows it. |
| Paged detail | Explanations for rows the caller is currently allowed to read, tied to the same result basis; a visible begin can say closure is unresolved in this scope. | A cursor must not preserve access after revocation, disclose hidden position numbers via gaps/totals, or silently move page boundaries when the source grows. Recheck authorization when a page is requested. |

In either delivery, exactness is scoped: exact among the examined and
authorized records is different from exact for the entire log. The result can
therefore carry exact visible counts and an incomplete/global-unknown status
at once. The current local experiment does not implement this visibility
filter; this is a contract thought experiment, not an observed behavior or
security review.

## Remaining issue

The future common Reader result basis needs to say whether every stage was
fully scanned, which source prefix and visibility scope it covers, and which
interpretations support each output. Keep counts, semantic support and
visibility separate. No API shape or cache policy is selected here.
