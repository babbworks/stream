# Bundy boundary identity and slot matrix (BQ-52, BQ-53)

This is a static comparison of v0.1b round-14 wording, the Python Reader
end path and the current Bundy adapter. It does not change Reader validity
or select a Bundy method. “No equality check found” below means no such
cross-entry comparison was found in the examined path; each end still has
to pass its own entry/schema/authority guards.

## `c` is not the whole boundary identity

The header contains the seven-bit `c` position and, separately, phase,
role-presence bits and time delta (§3.1). The Reader derives F/S/O bits as
part of `c` (§3.3, §5.2). Thus a same-`c` end agrees on that position code,
including relation and derived classifications, but this does not make its
other body values equal to the begin's values. The phase is expected to
differ (begin versus end); role-presence bits and values are separate from
`c`.

| Dimension | What v0.1b says or derives | Current Reader end path | Current Bundy adapter | Open lens question |
| --- | --- | --- | --- | --- |
| `cites` target | End cites a live in-progress begin with same `c` (§5.5) | Resolves exact target, requires live in-progress item and equal `c` | Pairs by exact resolved target; no fallback | Is the cited begin the complete boundary identity, or must semantic fields also match? |
| Relation / position | Relation and position classes are encoded in `c` | Same-`c` check ensures same code | Begin selector requires `is`; end is found by target | Does the selector require the end's relation/property to remain eligible? |
| Phase | Begin/end are distinct phase values | Checks end target is an in-progress begin | Uses begin/end phase to build pair | No open method choice here, but phase cannot serve as actor or event identity |
| Subject `s` | Affects `S` via subject kind and `O` via subject owner | No same-slot equality found in the end branch; authority checks the end's current subject | Requires begin/end `s` equality; mismatch is excluded | Is same subject a Reader rule, Bundy eligibility rule, or only a report disposition? |
| Actor | `actor = for, else rec`; contributes to `O`, but its name is not encoded in `c` | Different actors can pass same-`c` if classifications match and both pass authority | Requires begin/end actor equality; attributes output to begin actor | Opener, closer, recorder, shared role, or explicit cross-actor disposition? |
| Recorder `rec` | Required identity of writer; if `rec != actor`, 706 record grant is required | Validates each entry's writer/actor relationship | Not compared or returned | Should a lens expose recorder provenance separately from work attribution? |
| Property/object `o` | Slot value is in body, outside `c`; begin selector checks `o == activity` | No begin/end equality found in end path | End is not rechecked for `o == activity` | Can an activity begin close through a cited end that names another property? |
| Kind `k` and measure/value `m` | Body values; not encoded in `c` | No begin/end equality found in end path; each line is validated individually | Not compared | Which value changes are legitimate at closure, and which make the pair lens-ineligible? |
| Source `src` / evidence part | F records source presence, not source identity; F classification contributes to `c` | Same `c` aligns the F bit, but does not equate `src` values | Does not select F part and does not compare `src` | If reported boundaries are included, must source identity or promotion lineage match? |
| `outcome`, `ev`, other metadata | Body metadata outside `c`; some fields are specifically end-side (e.g. outcome) | Validates applicable metadata contracts, without a general equality rule to begin | Ignores for interval identity | Which metadata describes closure, and which should be preserved as provenance only? |
| Time | Occurrence-time interpretation is separate from position code | Round-14 compatibility concern: `Item.time` does not expose per-entry occurrence time | Uses begin/end `Item.time` for duration | Which time coordinate defines the interval, and can it be compared across boundaries? |

The key practical result is asymmetric: the Reader's exact citation links
which start is being closed, while the candidate adapter adds actor and
subject equality. The adapter does **not** add matching checks for the
selected property, kind/value, source identity or other metadata. This is
not necessarily wrong; it means the lens's semantic boundary predicate is
only partly explicit today.

## Consequence if a same-`c` end changes slots

Under the examined code path, an accepted end marks the cited begin as
`done` even when other end slots differ. The Bundy adapter then:

- excludes an actor- or subject-mismatched pair with a reason;
- otherwise includes the pair even if the end's property, kind/value or
  `src` differs from the begin, because those fields are not checked there;
- does not report the cited begin as open after the Reader has closed it.

Therefore an adapter exclusion is a lens result disposition, not evidence
that Reader left the begin open or refused the end. A result contract should
preserve begin/end addresses and any differing fields needed to explain why
the selected method accepted or excluded a pair. This consequence is
derived from static code reading and is not verified with a new record.

## Filters and output identity

The candidate actor filter runs before visiting each selected begin, but
after Reader replay and after the `ends[target]` map is built. It tests only
`begin.actor`. That avoids filtering away an end before citation pairing,
but does not make the actor's meaning universal. A recorder filter would be
a different query. A property selector is currently applied to begins only;
whether to apply it to both boundaries is unresolved. Evidence-part and
source filters also need explicit stage semantics, because they can alter
the eligible boundary population before pairing.

Candidate Bundy boundary identity should therefore be declared as a set of
independent predicates, for example: accepted in the Reader; selected
relation and activity property; selected evidence part/source policy;
exact cited target; subject rule; actor attribution rule; time rule; then
post-pair window/actor selection. This ordering is a design aid, not a
recommended finalized algorithm. A user-facing filter should not quietly
change pairing identity or turn a Reader-closed begin into an apparently
open one.

## Prioritized questions

1. Does v0.1b intend every end to repeat the begin's subject and relevant
   slots, or is same-`c` plus citation sufficient for Reader acceptance?
2. For Bundy, must the end still name the selected property and same kind or
   value? Which end-side fields are allowed to change (e.g. outcome)?
3. Should reported boundaries be filtered by source identity, or only by
   evidence part with source references retained?
4. Which actor does a saved actor filter name: derived actor, recorder, or
   either as a separately labeled control?
5. For every mismatch, should the result show Reader refusal, lens
   ineligibility, accepted-but-excluded, open, or unknown coverage distinctly?

These questions span Reader contract and Bundy method. No method selection
or Reader/kernel change follows from this matrix.
