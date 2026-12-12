# Temporal membership conformance vector scaffolds

## Status and use

These vectors translate BKL-04's acceptance topics into reviewable cases after the A-047 source search. They are **not normative vectors** and were not executed against a general IN reader. A-098 now executes seven of these topics in a separate, conditional candidate model; that model is not a general IN reader and does not make the vectors normative. `Bundy candidate` means the separate interval lens has a source-backed candidate convention (identity assigned at begin; exact cites pairing; half-open span handling). It does not mean the general IN contract adopted that convention. `Underdetermined` means sources do not establish a unique general-IN result.

Notation: `open(i,b,t,id)` opens membership of member `i` in boundary `b` at effective time `t`, with occurrence/address `id`. `close(id,t)` names the opening occurrence. Queries `member?(i,b,t)` ask direct membership; `parent(i,t)` asks immediate parent; `within(i,b,t)` asks transitive containment. `rollup(b,t)` is deliberately left undefined until the topology/time rule is selected.

## Candidate vector set

| ID | Input/history | Candidate oracle and status | General-IN status / missing decision |
|---|---|---|---|
| TM-01 simple close | `open(a,b,1,o1); close(o1,3)`; query at `0,1,2,3,4` | Under a half-open interval convention, membership is false, true, true, false, false. **Bundy-style candidate only.** | Plan 12 BKL-04 writes `[t_open,t_close)` but the base IN row does not separately freeze endpoint rules or effective-time resolution. Confirm interval convention and timestamp ordering for the IN profile. |
| TM-02 overlapping opens | `open(a,b,1,o1); open(a,b,2,o2); close(o2,4)`; query at 3 and 5 | Exact-cites candidate leaves `o1` open after closing `o2`; a pairwise membership query can still be true at 5 because `o1` remains active. | Whether overlapping intervals are legal, whether direct membership is existential across active occurrences, and whether close targets an opening occurrence are policy/interface decisions. |
| TM-03 reopen same pair | `open(a,b,1,o1); close(o1,3); open(a,b,5,o2)`; query at 2, 4, 6 | Candidate occurrence model retains two distinct intervals and their history; direct membership is true only during each active interval under half-open semantics. | Whether topology identity is one persistent `(a,b)` edge, two edge occurrences, or an independently named edge plus intervals remains open. |
| TM-04 nested historical rollup | `open(a,b,1,o1); open(b,c,3,o2); close(o2,7)`; query `within(a,c,t)` at 2, 5, 8 | If containment composes only through edges effective at query time, `within(a,c,5)` is true and at 8 false. | Whether rollup traverses time-effective edges, and how inactive intermediate membership affects structural topology, is not explicitly selected. Thus the candidate truth values are conditional, not source-established. |
| TM-05 parent move | At `t=5`, close exact `a→b` parent occurrence and open `a→c`; query `parent(a,t)` at 4, 5, 6 and `within(a,b/c,t)` | Under exact close plus half-open intervals, direct parent changes at `t=5`; historical queries retain the earlier interval. | Note 16's forest move uses occurrence retirement/new occurrence at a log prefix, not an effective-time interval transition. Mapping the move into BKL-04's topology plus interval structures remains undefined. |
| TM-06 cycle policy | Open `a→b`, `b→c`, then propose `c→a`; repeat after closing one temporal membership interval | A kind explicitly declared acyclic should refuse whichever candidate cycle its defined topology test finds. | The source does not specify whether cycle checking ranges over persistent topology, currently effective edges, or both; no expected outcome for the post-close case until selected. A kind without acyclic policy must not inherit a universal cycle ban. |

## What this advances

The list separates cases with a plausible interval-reader oracle from cases whose exact result depends on unresolved STREAM semantics. It can guide a later owner decision or prototype: first freeze identity, close reference, time endpoints, and query composition; then implement and compare expected canonical projections at each prefix and effective time. Until then these are scaffolds, not conformance evidence.

## Sources

- Plan 12 §4 and BKL-04.
- Note 16 §§6–7.
- Note 18 §§6 and 8–9.
- Analysis note 05, Bundy interval identity.
- Bundy lab BQ-02/BQ-06 and round-2 interval pairing evidence.

## Decision record

No candidate semantics are promoted. In particular, the half-open interval and cites-pairing conventions remain lens-specific evidence pending an explicit mapping into general IN.
