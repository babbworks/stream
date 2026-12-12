"""Run BKL-04 review scenarios against an explicitly conditional candidate."""

from __future__ import annotations

import csv
from pathlib import Path

from temporal_membership_model import (
    KindPolicy,
    MembershipState,
    Status,
    close_membership,
    membership_at,
    open_membership,
    parent_at,
    structural_edges,
    within_at,
)

OUTPUT = Path(__file__).with_name("temporal_membership_candidate_results.csv")
FIELDS = (
    "vector_id", "profile_assumptions", "operation_outcomes",
    "historical_query_results", "topology_after_closure",
    "result_scope", "unresolved_general_in_rule",
)


def op_open(state, edge, interval, event, member, boundary, at, policy):
    return open_membership(
        state, edge_id=edge, interval_id=interval, event_id=event,
        member=member, boundary=boundary, effective_at=at,
        source_ref=f"src-{event}", recorder="recorder-R",
        policy=policy,
    )


def op_close(state, interval, event, at):
    return close_membership(
        state, interval_id=interval, event_id=event, effective_at=at,
        source_ref=f"src-{event}", recorder="recorder-R",
    )


def result_row(vector_id, profile, outcomes, queries, topology, unresolved):
    return {
        "vector_id": vector_id,
        "profile_assumptions": profile,
        "operation_outcomes": "; ".join(outcomes),
        "historical_query_results": "; ".join(queries),
        "topology_after_closure": topology,
        "result_scope": "candidate BKL-04 model output; not canonical STREAM behavior",
        "unresolved_general_in_rule": unresolved,
    }


def run_probe() -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []

    # TM-01: simple close; query uses the BKL-04 half-open interval.
    state = MembershipState()
    r1 = op_open(state, "e1", "o1", "x1", "a", "b", 1, KindPolicy(False, True))
    r2 = op_close(r1.state, "o1", "x2", 3)
    rows.append(result_row(
        "TM-01", "overlap forbidden; persistent topology acyclic",
        [r1.status.value, r2.status.value],
        [f"member(a,b,{t})={membership_at(r2.state,'a','b',t)}" for t in (0, 1, 2, 3, 4)],
        f"{len(structural_edges(r2.state))} edge identity retained after close",
        "General IN endpoint/time interpretation and close target syntax",
    ))

    # TM-02: overlap allowed by an explicit candidate kind policy.
    state = MembershipState()
    r1 = op_open(state, "e1", "o1", "x1", "a", "b", 1, KindPolicy(True, True))
    r2 = op_open(r1.state, "e2", "o2", "x2", "a", "b", 2, KindPolicy(True, True))
    r3 = op_close(r2.state, "o2", "x3", 4)
    rows.append(result_row(
        "TM-02", "overlap allowed; persistent topology acyclic",
        [r1.status.value, r2.status.value, r3.status.value],
        [f"member(a,b,{t})={membership_at(r3.state,'a','b',t)}" for t in (3, 5)],
        f"{len(structural_edges(r3.state))} edge identities retained after closing o2",
        "Whether overlaps are permitted and whether pair membership is existential",
    ))

    # TM-03: reopen the same structural edge with a new interval identity.
    state = MembershipState()
    r1 = op_open(state, "e1", "o1", "x1", "a", "b", 1, KindPolicy(False, True))
    r2 = op_close(r1.state, "o1", "x2", 3)
    r3 = op_open(r2.state, "e1", "o2", "x3", "a", "b", 5, KindPolicy(False, True))
    rows.append(result_row(
        "TM-03", "same edge identity reused; nonoverlap; acyclic",
        [r1.status.value, r2.status.value, r3.status.value],
        [f"member(a,b,{t})={membership_at(r3.state,'a','b',t)}" for t in (2, 4, 6)],
        f"one edge identity; {len(r3.state.events)} append-only open/close events",
        "Whether reopening reuses one topology edge or creates a new edge occurrence",
    ))

    # TM-04: historical rollup is computed using membership active at query time.
    state = MembershipState()
    r1 = op_open(state, "e1", "o1", "x1", "a", "b", 1, KindPolicy(False, True))
    r2 = op_open(r1.state, "e2", "o2", "x2", "b", "c", 3, KindPolicy(False, True))
    r3 = op_close(r2.state, "o2", "x3", 7)
    rows.append(result_row(
        "TM-04", "persistent acyclic topology; time-filtered rollup",
        [r1.status.value, r2.status.value, r3.status.value],
        [f"within(a,c,{t})={within_at(r3.state,'a','c',t)}" for t in (2, 5, 8)],
        f"{len(structural_edges(r3.state))} structural edges persist",
        "Whether historical rollup traverses only time-effective edges",
    ))

    # TM-05: parent moves; old interval closes while both edge identities persist.
    state = MembershipState()
    r1 = op_open(state, "e-ab", "o1", "x1", "a", "b", 1, KindPolicy(False, True))
    r2 = op_close(r1.state, "o1", "x2", 5)
    r3 = op_open(r2.state, "e-ac", "o2", "x3", "a", "c", 5, KindPolicy(False, True))
    rows.append(result_row(
        "TM-05", "persistent acyclic topology; half-open temporal memberships",
        [r1.status.value, r2.status.value, r3.status.value],
        [f"parent(a,{t})={parent_at(r3.state,'a',t)}" for t in (4, 5, 6)],
        f"{len(structural_edges(r3.state))} edge identities retained across move",
        "Mapping Note 16 parent-move replacement to general IN intervals",
    ))

    # TM-06: declared structural acyclicity remains after a temporal close.
    state = MembershipState()
    policy = KindPolicy(False, True)
    r1 = op_open(state, "e-ab", "o1", "x1", "a", "b", 1, policy)
    r2 = op_open(r1.state, "e-bc", "o2", "x2", "b", "c", 2, policy)
    cycle_live = op_open(r2.state, "e-ca", "o3", "x3", "c", "a", 3, policy)
    r3 = op_close(r2.state, "o2", "x4", 4)
    cycle_after_close = op_open(r3.state, "e-ca", "o3", "x5", "c", "a", 5, policy)
    rows.append(result_row(
        "TM-06", "acyclic constraint applies to persistent structural graph",
        [r1.status.value, r2.status.value,
         f"cycle-with-live-interval={cycle_live.status.value}",
         f"cycle-after-close={cycle_after_close.status.value}"],
        ["cycle-after-close leaves topology unchanged="
         + str(cycle_after_close.state.topology == r3.state.topology)],
        f"{len(r3.state.topology)} structural edge identities remain after close",
        "Whether acyclicity is tested against persistent topology or only active intervals",
    ))

    # Exact close identity and deterministic refusal for missing/already closed targets.
    missing = close_membership(
        MembershipState(), interval_id="absent", event_id="x0",
        effective_at=1, source_ref="src-x0", recorder="recorder-R",
    )
    close_once = op_close(r2.state, "o2", "x5", 4)
    double_close = op_close(close_once.state, "o2", "x6", 5)
    rows.append(result_row(
        "TM-07", "exact interval target; missing and repeated closes refuse",
        [f"missing-target={missing.status.value}", f"first-close={close_once.status.value}",
         f"repeated-close={double_close.status.value}"],
        ["no mutation on either refusal="
         + str(missing.state == MembershipState() and double_close.state == close_once.state)],
        "topology and prior interval history preserved",
        "Whether general IN requires explicit occurrence addresses and how refusal is journaled",
    ))
    return rows


def main() -> int:
    rows = run_probe()
    with OUTPUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"candidate_vectors={len(rows)}")
    print("operation outcomes:")
    for row in rows:
        print(f"{row['vector_id']}: {row['operation_outcomes']}")
    print(f"output={OUTPUT.relative_to(Path(__file__).resolve().parents[2])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
