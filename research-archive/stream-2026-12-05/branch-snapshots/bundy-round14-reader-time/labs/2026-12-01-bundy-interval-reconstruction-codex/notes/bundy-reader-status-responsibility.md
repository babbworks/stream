# Reader versus Bundy status responsibility (BQ-57)

**Status:** source review of the current Python Reader and Bundy adapter. It
describes available evidence and gaps; it does not change the Reader contract
or define a public status API.

## What the current Reader can establish

For the supplied log and a full replay, the Python Reader maintains:

- `n`, the highest replayed position;
- `items` keyed by accepted position, including derived actor/recorder,
  relation classification, phase, body/slots, item state, cite/retire target
  and `Item.time`;
- `refusals` keyed by position, with code, reason/digest where available;
- the state effects of later accepted ends, retirements, undo and settlement;
- `Result` values for submitted lines (`pos`, accepted flag, refusal code and
  reason, derived classification and link result).

This supports exact replay dispositions for the supplied prefix under that
Reader/spec interpretation. A cited end can update the earlier begin's
`state` to `done`; a retire sets it to `retired`. Replaying a shorter prefix
can therefore show open state where replaying a longer prefix shows a close.

There are two limits. First, `Reader.open(lines)` returns an entry result list
and the Reader retains state; it is a full supplied-log replay path, not a
caller-aware query interface with a declared external visibility scope.
Second, `Item.time` stores the current authority clock from anchors. Round 14
does not advance this value with each entry delta. The Reader can state the
authority time it used, but this field cannot support Bundy occurrence-time
durations or age. That limitation is semantic, even if the whole log replay
is exact.

## What Bundy must establish

The Reader's accepted `Item` records do not by themselves establish a
Bundy result. The lens still needs to declare and apply:

1. which accepted relations/phases/properties/evidence parts are eligible;
2. which eligible begins and ends pair, and how to treat cited but
   method-ineligible records;
3. whether a pair passes Bundy boundary consistency (actor, subject, other
   slots, source/evidence and time checks);
4. which actor/object/window/status selection applies after reconstruction;
5. which intervals contribute to each measure, how clipping and endpoint
   ties work, and how open spans are represented;
6. whether a value is exact, partial or unsupported under the time and
   visibility basis used.

The current Bundy adapter performs some of these choices (`is/activity`,
exact resolved cite target, actor/subject equality, actor filter after pair,
clipping and four aggregates). These are adapter behavior; the Reader does
not certify them as a Bundy method.

## Responsibility/status map

| Question | Current Reader evidence | Bundy/result responsibility | Status on the existing experiment |
|---|---|---|---|
| Was the supplied prefix replayed? | `n`, items and refusal positions under its spec/Reader. | State which supplied input/cut the query asked for. | Exact for a complete supplied local file/prefix; external or omitted source scope unknown. |
| Was a position accepted, refused or retired? | Item/result/refusal state. | Preserve the disposition and avoid conflating retired with end-paired. | Exact for inspected replay state. |
| Was a record a Bundy boundary? | Phase, `c`, body, slots, derived actor and source fields where present. | Apply versioned eligibility/evidence predicate and provide reasons. | Exact only for the current adapter selector over all accepted supplied items; not a Reader status. |
| Did an end cite a begin? | Resolved `target`/`link` on accepted item. | Apply method eligibility and extra pair-consistency rules. | Structural cite pairing is countable; same cite does not settle all Bundy match rules. |
| Is the begin open at cutoff? | `state == live` within replayed prefix; accepted end/retire mutates target state. | Say whether it is an eligible Bundy open, and distinguish hidden/unexamined closure. | Exact only for the complete replay scope. With visibility filtering, unresolved outside scope is not confirmed open. |
| Does it intersect the report window? | `Item.time` is anchor time, not occurrence time under round 14. | Needs a supported time coordinate plus clipping rule. | Unsupported for round-14 r3 even when source/replay counts are complete. |
| What was this caller allowed to inspect? | No caller-scoped query visibility result is exposed by this experiment. | Carry permitted scope and avoid global counts or detail leakage. | Unavailable from local Reader output alone. |
| Is the returned result current? | Reader knows its replayed cut, not the dashboard's moving target. | Compare actual prefix/evaluation/scope with requested target and label the difference. | Lens/service responsibility; no such common currentness state is emitted. |

## Practical boundary

Reader can own lossless replay interpretation and its dispositions, but
“complete for the input I was given” must not become “complete for the
operator's world.” Bundy can own method eligibility/pairing/selection and
measure status, but it cannot make unsupported event time exact by labeling
the replay complete. Visibility and freshness depend on the consumer's
declared scope/target and should not be inferred from `Reader.items` alone.

This division is descriptive of current responsibilities. It does not
prescribe whether future APIs use a single common result object, a Reader
query interface, or a separate service wrapper.
