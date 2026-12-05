# Bundy boundary evidence and citation pairing

**Status:** method investigation. This note separates what v0.1b Reader
replay establishes from the Bundy adapter's current selector and unresolved
method choices. No evidence part or relation set is adopted here.

## Three separate decisions

1. **Reader interpretation:** decode the entry, validate it, resolve the
   recorder/actor and cited target, determine acceptance/refusal and replay
   state, and retain source position/provenance.
2. **Bundy eligibility:** choose which interpreted entry classes can be
   interval boundaries (relation, phase, object/profile, evidence part).
3. **Bundy selection:** pair eligible boundaries and then apply requested
   actor/subject/window filters only at stages that preserve the method's
   result.

Reader acceptance does not mean “this is work.” A valid membership, transfer,
grant or observation can be accepted evidence yet ineligible for a work
interval method. Conversely, a lens filter cannot turn a refused entry into
an accepted boundary.

## What v0.1b and current tests establish

- v0.1b gives begin/end phases across the four relations. Its end rule
  requires an end to cite an open in-progress begin with matching position
  classification `c`; otherwise the Reader refuses the end. The Reader
  resolves the citation target and the adapter uses that target address.
- Two starts on one subject can both remain in progress. An end citing the
  second closes that exact start; the first remains open. Cites pairing removes
  identity ambiguity for this method and should not silently fall back to a
  `(verb, object, actor)` key. A no-cites legacy calculation would be a
  different method/compatibility profile.
- The current experiment selects begin items whose relation is `is` and body
  object is `activity`; it pairs end items whose resolved target is one of
  those selected starts. The existing hand fixture and duplicate-begin test
  pin this behavior.
- The kernel-derived actor is `for` when present, otherwise `rec`. A
  `for`-actor different from recorder requires authority. The adapter applies
  actor selection to the begin actor after it has paired the boundaries.
- The current selector does not check the source/reporting bit (`F`, set when
  source evidence is present in this build). A test pins that a reported pair
  is included today. That is an observation about the adapter, not a choice
  between authoritative and observed evidence.
- A retired begin is not a live interval; the adapter reports it as excluded.
  Refused positions are reported separately. A refused end leaves a valid
  begin open in the candidate result.

## Evidence-part choices to investigate

The method needs a declared answer to “which state is being measured?”
Possible approaches, none selected here:

| Candidate | Meaning | Risk/requirement |
| --- | --- | --- |
| Authoritative only | Boundaries that changed authoritative state under the Reader rules | May omit external reports that are useful operational evidence |
| Observed only | Reported/external observations kept in their own lane | Observation may be unverified, duplicated or later promoted |
| Combined, labeled | Show both lanes while preserving part/status and source links | Totals must not double count one observation and its later promotion |
| Promotion-aware | A `records` link makes an observed entry count under a declared promotion rule | Must say whether it counts from observation position or promotion position and how old prefixes behave |

The Round-2 lab proposal was authoritative by default with observed under a
separate method identity, and promotion counted from its recording position.
That proposal is not an owner decision. Until reviewed, the lens output should
identify the selected part and status rather than call all valid entries
equally authoritative work.

## Relation and object eligibility

The experiment's `is/activity` selector is narrow and clear for its current
fixture. The spec also permits begin/end in other relations, but their
intervals describe different domain relations: `in` membership, `to` transfer
and `may` grant are not automatically work. Widening the selector should name
the new question and likely deserves a distinct method identity. Similarly,
`activity` is a body value in this candidate, not a universal guarantee that
the record represents productive work.

Before filtering, the method should specify:

- whether both begin and end must pass the same relation/object selector;
- whether an explicitly selected object set can include non-activity
  intervals;
- what happens when the end is accepted but its target is ineligible under
  this lens (Reader acceptance is already settled; lens disposition is not);
- how missing/withheld/ambiguous fields affect eligibility;
- whether the method selects one evidence lane or emits separate lane totals.

## Pair result and anomalies

The current kernel already refuses ordinary invalid closes (wrong target,
target not open or incompatible position); those appear as refusal evidence,
not a successful interval. The adapter's refusal list preserves position,
code and digest, but the durable refusal does not preserve the original reason
or encoded delta. A live method could still need explicit dispositions for
eligible starts that remain open, retired starts, begins whose ends were
refused, excluded evidence parts and window clipping.

Unmatched ends are not normally accepted under the current cited end rule, so
there is no accepted orphan-end interval to recover. If older input or another
Reader version permits it, that compatibility must be named. Multiple
accepted ends for one begin are likewise rejected by Reader semantics or
raise in the adapter; they should not be silently resolved by “first” or
“last” in this method.

## Filter-stage consequences

Eligibility has to precede pairing: it defines the population. But common
visible filters such as a time window or actor selection may not be safe as
raw-input pushdown. A begin before the window can close inside it, and a
begin's actor is the attribute the current adapter uses to select the whole
pair. A Reader can optimize those queries only if it retains equivalent
context and returns the same result as pairing before selection.

The existing actor filter is not an exclusion reason: it is a requested
selection. `excluded` is used for states/anomalies in selected evidence. Keep
“not selected,” “ineligible,” “refused,” “retired,” and “selected but
unmatched/open” distinguishable in future result records.

## Decision-neutral examples to add when the owner chooses a method question

| Input distinction | Expected question |
| --- | --- |
| Same valid start/end fields, source/reporting bit off vs on | Does each evidence part contribute, and are totals separate? |
| Observed boundary followed by `records` promotion | Is its interval counted once and at which prefix/position? |
| `is/activity` versus `in/membership` pair | Is this still the same lens method or a distinct family/method? |
| Two starts on same subject, end cites one | Existing behavior: close exact target; preserve the other open |
| End cites a valid but selector-ineligible begin | How is the end surfaced in Bundy without changing Reader acceptance? |
| Begin before the reporting window, end inside | Pair first; clip result after reconstruction |
| Actor selector excludes begin actor but includes end recorder | Does selection use resolved attributed actor for the pair? |
| Refused end with valid begin | Keep refusal visible and do not claim a closed interval |

The exact citation behavior is relatively well evidenced. The largest open
choice at this layer is the evidence population: accepted by Reader, eligible
for Bundy, and selected by the user are three different predicates.
