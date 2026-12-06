# Bundy boundary predicate and result basis sketch (BQ-54)

**Status:** reusable design sketch, not an adopted Bundy rule or API. It
consolidates the Reader/Lens separation from the operating model and the
Bundy-specific open questions in BQ-01–08, BQ-27, BQ-48, and BQ-50–53.

The central design principle is that a boundary record must not jump from
“accepted by Reader” directly to “counted by Bundy.” Each transition has its
own predicate and disposition. The exact selector, evidence population,
slot matching, attribution, and time rules remain open.

## Stage model

| Stage | Question answered | Inputs it may inspect | Candidate result state | Safe short circuit? |
| --- | --- | --- | --- | --- |
| Source access | May this query read this log/record under the current visibility policy? | Log identity, grants/policy, evidence scope | inaccessible / permitted, with visible coverage | Do not turn inaccessible into absent; shared caches require compatible visibility basis |
| Reader replay | What did this declared Reader/spec interpretation accept, refuse, retire, or leave live at prefix P? | Lossless record/framing, Reader and spec versions, selected prefix | accepted / refused / retired / unresolved, source address, decoded fields | A refused entry cannot become a Bundy boundary; preserve the refusal position and coverage |
| Bundy eligibility | Is this accepted record of a declared boundary kind for this method? | Relation, phase, property/object, evidence part/source policy, required slots, time basis | eligible / ineligible / unsupported, with rule id and reason | May use indexes only if they preserve the same population and evidence context |
| Citation pairing | Which eligible begin does an eligible or considered end cite? | Resolved exact target address, begin state, method's end-match predicate | paired / unmatched-open / end-target-ineligible / duplicate-or-invalid disposition | Do not replace cites with actor/object/time heuristics inside this method |
| Boundary consistency | Does the pair satisfy this method's cross-boundary rules? | Subject, actor, property, kind/value, source, evidence lineage, units/time comparability | pair-eligible / accepted-but-ineligible / unsupported, with field-level differences | A failed equality check must not erase Reader acceptance or turn the begin into Reader-open |
| Post-pair selection | Which reconstructed intervals belong to the requested result? | Attributed actor, subject, report window, status, minimum overlap | selected / not selected, with query controls | Pair first when filtering either endpoint could change pairing; pushdown only with proven equivalence |
| Measure calculation | What do selected intervals contribute to each named output? | Clipped endpoints, declared actor attribution, units, open policy | run rows / actor unions / wall union / peak result | Cache keys include all dependencies; partial/censored measures need separate labels |
| Presentation | How is the same result grouped, sorted, colored or rendered? | Result records and display controls | presentation only | Must not change membership or numeric measures unless declared as a method control |

The table separates *user selection* from *method eligibility*. For example,
an actor filter should not silently decide whether a begin and end form a
valid interval. A display grouping by recorder must not redefine Bundy's
derived actor. A report window should not suppress the pre-window begin needed
to close an interval inside the window.

## Decision-neutral predicate form

For an entry `e`, a future Bundy method could state the following functions
without conflating them:

```text
reader_state(e, spec, reader, prefix)
    -> accepted | refused(code) | retired | unresolved

eligible_begin(e, method_version, evidence_policy, selector, time_basis)
    -> yes | no(reason) | unsupported(reason)

eligible_end(e, begin, method_version, end_match_policy, evidence_policy)
    -> yes | no(reason) | unsupported(reason)

pair(begin, end)
    -> cite-linked pair | open-at-prefix | disposition(reason)

select(pair, actor_filter, subject_filter, window, status_filter)
    -> selected | not_selected(controls)

derive(selected_pairs, measure_definitions)
    -> result + basis + coverage + source references
```

This is pseudocode for the concepts, not a proposed callable interface. The
`end_match_policy` must explicitly say what to do with `s`, `o`, `k`, `m`,
actor, recorder, `src`, and other metadata. A method may permit a field to
differ, require equality, retain both values, or mark that dimension
unsupported. It must not leave the behavior to incidental adapter checks.

## Distinguishing states for one cited begin

| Reader evidence | Bundy boundary outcome | Result wording must avoid |
| --- | --- | --- |
| Begin refused | No accepted begin; report refusal/coverage | “No work occurred” |
| Accepted begin, method selector does not match | Ineligible under this method | “Reader rejected the entry” |
| Accepted eligible begin, no accepted end at P | Open in replay prefix, subject to method window/evaluation rule | “Currently live” |
| Accepted begin, end refused | Begin remains open at P; refused end is a separate source disposition | “Closed with an invalid timestamp” |
| Accepted begin and cited accepted end, fields satisfy method | Candidate closed interval | “Same actor/task” unless those predicates were checked |
| Accepted begin and cited accepted end, field mismatch rejected by method | Accepted-but-ineligible pair, with both source refs and mismatch | “Reader refused the end” or “begin is still open” |
| Accepted begin but cited end does not meet its method selector | Explicit method disposition needed; Reader may nevertheless have closed it | “Open” unless replay state actually remains open |
| Accepted begin retired at P | Retired/inactive under Reader, not completed work | “Finished successfully” |
| Evidence hidden by policy | Inaccessible/unknown coverage | “No matching interval exists” |

The accepted-but-ineligible and accepted-but-unselected states are especially
important. They distinguish a method's boundary interpretation from user
filters and from Reader truth.

## Minimum provenance to explain an interval result

The result basis should be sufficient to reproduce why a pair was included,
excluded, or left open. Candidate minimum fields:

1. **Interpretation identity:** STREAM spec version/digest, Reader identity
   and version, Bundy method id/version (or explicitly `unversioned draft`).
2. **Source cut:** log identity/digest and exact prefix position/digest;
   multi-log work later needs one cut per source.
3. **Boundary references:** begin and end positions/digests, or begin only
   for open records; retain exact `cites` target and Reader dispositions.
4. **Boundary facts needed by the method:** derived actor and recorder for
   each boundary, relation/phase, selected slots, evidence part and source
   reference; preserve original and normalized time values with units and
   clock/occurrence-time basis.
5. **Method predicates:** selector and evidence policy, cross-boundary match
   outcomes (including which fields matched/differed), actor attribution,
   pairing policy and open/retirement handling.
6. **Query controls:** prefix, report window, evaluation instant, filters,
   method dials and any parameters that affect membership or measurement.
7. **Disposition and coverage:** selected, ineligible, not selected,
   refused, retired, unsupported or inaccessible, with an explanation and
   counts that do not merge unlike reasons.
8. **Measure definitions:** output name, unit, clipping rule, union/grouping
   basis, open/censored policy, endpoint tie rule and any incomplete status.

Large logs do not require copying entire records into each result. Stable
source addresses plus digests and reader-resolvable provenance can keep
results compact, as long as consumers can retrieve the exact evidence under
the same visibility scope. A cache entry additionally needs the method,
selector, evidence policy, time interpretation, query controls and visibility
basis; a display-only sort need not invalidate numeric results.

## Applied to the current candidate

The present adapter implements a subset:

- Reader supplies accepted items and exact resolved end targets.
- Begin eligibility is `phase=begin`, relation code `is`, body `o=activity`;
  the evidence part is not filtered.
- The end map includes any accepted end citing an eligible begin; the end's
  selected property is not rechecked.
- Pair consistency rejects actor or subject mismatch, then uses the begin
  actor; `rec`, `o`, `k`, `m`, `src` and other metadata are not compared.
- Actor filtering is on begin actor after pairing; window clipping and four
  measures follow.
- Refused positions, open spans, excluded pairs and aggregate summaries are
  separate, but some mismatch detail and source fields are omitted.

These are implementation observations and are already constrained by the
round-14 time mismatch (`Item.time` does not supply the needed occurrence
series). The sketch does not promote them to a Bundy method. In particular,
the existing experiment's outputs should not be called fully compatible with
v0.1b round 14 until the occurrence-time basis and relevant boundary
eligibility contracts are addressed.

## Next experiments after method direction

1. Hand-author expected disposition tables for selector-ineligible end,
   subject/property/value/source mismatch, different actor, refusal, retire
   and late end; do not generate records until the owner chooses which cases
   need executable evidence.
2. Compare a “pair then filter” query with any proposed index/pushdown for
   actor and window, proving identical results for begins before a window
   and ends inside it.
3. Specify the minimal result basis and hidden-evidence coverage needed for
   a dashboard and a replay export to make the same claims.
4. Keep open/live age, closed-duration measures and any censored/estimated
   totals under distinguishable outputs and method identities.

No Reader API, cache contract, Bundy method or spec change is selected here.

## Cross-check against the reusable lens template

The candidate stages fill details that the general lens template currently
leaves implicit: its compatibility/evidence section asks what inputs are
supported but does not require a boundary eligibility predicate; its
selection section names pre/post reconstruction controls but does not require
a per-field begin/end comparison; its method/output section asks for
provenance but does not enumerate mutually distinct source dispositions. A
working addendum has been proposed in `notes/lens-design-template.md` to make
these prompts explicit while retaining them as optional questions under
review. Other lens families may need a different pairing/grouping section
rather than Bundy's cite-specific language.
