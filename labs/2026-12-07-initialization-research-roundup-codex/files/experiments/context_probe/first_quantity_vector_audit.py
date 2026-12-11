"""Calculate symbolic first-TO balance vectors under explicit route assumptions."""

import csv
from fractions import Fraction
from pathlib import Path

OUT = Path(__file__).resolve().parent / "first_quantity_vector_audit.csv"
FIELDS = (
    "route_id", "route", "unit_identity_at_genesis", "typed_pre_first_TO_vector",
    "first_to", "post_first_TO_vector", "system_total_before", "system_total_after",
    "internal_books_total_before", "internal_books_total_after", "per_unit_conservation",
    "nonnegative_accounts", "type_readiness", "source_grade", "pre_genesis_source_vector",
    "genesis_handoff", "genesis_handoff_result", "preceding_source_event", "source_event_delta",
    "minimum_extra_contract", "result_and_limit",
)

ROUTES = [
    {
        "route_id": "TO-ZERO", "route": "Ordinary internal TO attempted as mint from zero",
        "unit": "UnitRef U must already be active for a per-unit calculation",
        "pre": {"source_account": 0, "target_account": 0},
        "from": "source_account", "to": "target_account", "q": Fraction(1),
        "books": {"source_account", "target_account"},
        "unit_ready": "conditional on active UnitRef U",
        "grade": "contradicted as a net-mint claim under Plan 12 strict internal TO rule",
        "extra": "A nonzero prebalance, explicit boundary source, or authorized mint constructor; ordinary internal TO alone is insufficient",
        "limit": "The result is (-1,+1), total remains zero. If a profile requires nonnegative holdings it refuses; Plan 12's zero-sum equation alone does not state a nonnegative-balance rule. If negative holdings are allowed, the case models a liability/source, not creation of net quantity.",
    },
    {
        "route_id": "WS002-ROOT", "route": "Workshop 002 root book holds quantity at Genesis",
        "unit": "UnitRef U_cross must be valid at Genesis",
        "pre": {"root_book": 1, "work_book": 0},
        "from": "root_book", "to": "work_book", "q": Fraction(1),
        "books": {"root_book", "work_book"},
        "unit_ready": "not established by Plan 12 Genesis fields or workshop type rules",
        "grade": "explicitly not-adopted workshop interpretation; arithmetic conditional",
        "extra": "Typed Genesis balance (root_book,U_cross,1), stable root-book identity, U_cross identity/sort and activation rule",
        "limit": "The later internal transfer is balanced and nonnegative if the opening balance and UnitRef are valid. It does not derive the opening balance or make the listed Genesis constructor carry it.",
    },
    {
        "route_id": "WS001-SOURCE", "route": "Workshop 001 Genesis boundary is source for first TO",
        "unit": "Either active UnitRef U_cross or a stable pending-unit identity that first IS resolves",
        "pre": {"genesis_source": 1, "work_book": 0},
        "from": "genesis_source", "to": "work_book", "q": Fraction(1),
        "books": {"work_book"},
        "unit_ready": "unresolved before first IS unless Genesis/seed provides U identity or a deferred-typing rule",
        "grade": "workshop-author interpretation; not adopted",
        "extra": "Represent Genesis as a typed source account in the transfer domain, or specify a boundary-crossing issuance rule and its authorization/evidence; identify U before TO",
        "limit": "Across source+target, total remains 1; internal Books rise 0→1. If genesis_source is outside the Books conservation domain, TO must declare the boundary delta rather than imply ordinary internal conservation.",
    },
    {
        "route_id": "POST-IS-ISSUE", "route": "Authorized boundary issuance after UnitRef activation, then ordinary TO",
        "unit": "UnitRef U becomes active from first-IS prefix before the explicit issue event",
        "pre": {"root_book": 1, "work_book": 0},
        "from": "root_book", "to": "work_book", "q": Fraction(1),
        "books": {"root_book", "work_book"},
        "unit_ready": "conditionally ready after first IS; preceding issue event must use active U",
        "grade": "analytic acyclic path from dependency graph; not selected by source",
        "extra": "After first IS, an authorized boundary-issue constructor posts +1 U to root_book with source/evidence; it changes internal total 0→1 and is not an ordinary conserving TO",
        "limit": "The subsequent first ordinary TO is balanced and nonnegative. Global conservation depends on representing the source outside Books or specifying an explicit issuance exception and audit evidence.",
        "preceding_source_event": "post-IS boundary_issue U q=1 into root_book",
        "source_event_delta": "root_book: 0→1; internal total 0→1 by explicit source constructor",
    },
    {
        "route_id": "SEED-HANDOFF", "route": "Seed-native balance handed into Genesis then transferred",
        "unit": "Seed-defined UnitRef U and BookRef root exist before Genesis; Genesis commits continuity",
        "pre": {"seed_reserve": 0, "root_book": 1, "work_book": 0},
        "from": "root_book", "to": "work_book", "q": Fraction(1),
        "books": {"root_book", "work_book"},
        "unit_ready": "conditionally ready by explicit seed stipulation",
        "grade": "analytic alternative, not selected by sources",
        "extra": "Seed opening balance (seed_reserve=1) plus Genesis handoff/replay commitment proving it became root_book=1 exactly once",
        "limit": "The first TO is balanced; conservation across the seed-to-log handoff is maintained only if both states are in the declared accounting domain and the handoff is atomic/nonduplicating.",
        "handoff_before": {"seed_reserve": 1, "root_book": 0, "work_book": 0},
        "handoff_from": "seed_reserve", "handoff_to": "root_book", "handoff_q": Fraction(1),
    },
    {
        "route_id": "OWNER-004-SORT", "route": "Owner 004 separates Kind hierarchy from Unit cross",
        "unit": "Kind(kind) → Kind(unit) → UnitRef(cross); Genesis availability/effective definition point open",
        "pre": None, "first_to_text": "not specified by source", "from": "", "to": "", "q": None, "books": set(),
        "unit_ready": "Unit sort is distinguished, but no selected prefix-valid U_cross identity or first-TO behavior is supplied",
        "grade": "owner correction of Kind/Unit conflation; first quantity/TO route remains open",
        "extra": "State whether UnitRef(cross) is a seed identity or is created by first IS, then specify the balance source and first-TO endpoints",
        "limit": "The type hierarchy is clearer than direction 006's interpretive reading, but it does not itself provide an opening balance or executable first transfer.",
    },
    {
        "route_id": "MARK-PENDING-UNIT", "route": "Workshop 001 mark creates quantity before first IS names its unit",
        "unit": "Pending quantity 1 has no selected UnitRef until first IS defines unit cross",
        "pre": None, "from": "", "to": "", "q": None, "books": set(),
        "unit_ready": "not typed under a per-unit Books model",
        "grade": "workshop interpretation; unresolved typing bridge",
        "extra": "Either allocate U0 before Genesis and let first IS bind the name cross to U0, or define an explicit pending-unit/retagging rule that preserves identity and historical replay",
        "limit": "No per-unit conservation total or first TO can be calculated without a stable unit identity. A later label cannot silently retag a past balance.",
    },
    {
        "route_id": "OWNER-006-SORT", "route": "Owner direction 006 one-unit-of-kind reading",
        "unit": "Possible KindRef(kind) or KindRef(cross); no selected UnitRef mapping",
        "pre": None, "from": "", "to": "", "q": None, "books": set(), "first_to_text": "not specified by direction 006",
        "unit_ready": "unresolved; direction 004 distinguishes Kind from Unit; direction 006's interpretation is marked for owner confirmation",
        "grade": "owner direction with author-interpretation left open",
        "extra": "Specify whether the first quantity's measure is UnitRef, KindRef, a unified sort, or a primitive; separately type kind, unit, cross, root book and amount",
        "limit": "The amount 1 is not enough to type a Books balance. Without a selected measure sort/identity, first-TO per-unit conservation is not evaluable.",
    },
]


def vector_text(values):
    if values is None:
        return "untyped/undetermined"
    return "; ".join(f"{key}={Fraction(value)}" for key, value in values.items())


def total(values, keys):
    return sum((Fraction(values[key]) for key in keys), Fraction(0))


def analyze(route):
    pre = route["pre"]
    if pre is None:
        return {
            "route_id": route["route_id"], "route": route["route"],
            "unit_identity_at_genesis": route["unit"],
            "typed_pre_first_TO_vector": "untyped/undetermined",
            "first_to": route.get("first_to_text", "not evaluable without UnitRef"),
            "post_first_TO_vector": "untyped/undetermined",
            "system_total_before": "undefined per unit", "system_total_after": "undefined per unit",
            "internal_books_total_before": "undefined per unit", "internal_books_total_after": "undefined per unit",
            "per_unit_conservation": "not evaluable", "nonnegative_accounts": "not evaluable",
            "type_readiness": route["unit_ready"], "source_grade": route["grade"],
            "pre_genesis_source_vector": "not applicable", "genesis_handoff": "not applicable",
            "genesis_handoff_result": "not applicable", "preceding_source_event": "not applicable",
            "source_event_delta": "not applicable", "minimum_extra_contract": route["extra"],
            "result_and_limit": route["limit"],
        }
    post = {key: Fraction(value) for key, value in pre.items()}
    q = route["q"]
    post[route["from"]] -= q
    post[route["to"]] += q
    before_total = total(pre, pre.keys())
    after_total = total(post, post.keys())
    books_before = total(pre, route["books"])
    books_after = total(post, route["books"])
    result = {
        "route_id": route["route_id"], "route": route["route"],
        "unit_identity_at_genesis": route["unit"],
        "typed_pre_first_TO_vector": vector_text(pre),
        "first_to": f"{route['from']}→{route['to']} q={q}",
        "post_first_TO_vector": vector_text(post),
        "system_total_before": str(before_total), "system_total_after": str(after_total),
        "internal_books_total_before": str(books_before), "internal_books_total_after": str(books_after),
        "per_unit_conservation": "preserved" if before_total == after_total else "violated",
        "nonnegative_accounts": "yes" if all(value >= 0 for value in post.values()) else "no",
        "type_readiness": route["unit_ready"], "source_grade": route["grade"],
        "pre_genesis_source_vector": "not applicable", "genesis_handoff": "not applicable",
        "genesis_handoff_result": "not applicable",
        "preceding_source_event": route.get("preceding_source_event", "not applicable"),
        "source_event_delta": route.get("source_event_delta", "not applicable"),
        "minimum_extra_contract": route["extra"], "result_and_limit": route["limit"],
    }
    if route.get("handoff_before"):
        before = {key: Fraction(value) for key, value in route["handoff_before"].items()}
        after = before.copy()
        handoff_q = route["handoff_q"]
        after[route["handoff_from"]] -= handoff_q
        after[route["handoff_to"]] += handoff_q
        result["pre_genesis_source_vector"] = vector_text(before)
        result["genesis_handoff"] = f"{route['handoff_from']}→{route['handoff_to']} q={handoff_q}"
        result["genesis_handoff_result"] = f"{vector_text(after)}; total {total(before, before.keys())}→{total(after, after.keys())}"
    return result


def main():
    rows = [analyze(route) for route in ROUTES]
    with OUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    if not (rows[0]["system_total_before"] == rows[0]["system_total_after"] == "0"):
        raise ValueError("zero-start transfer total changed")
    for index in (1, 2, 3, 4):
        if rows[index]["system_total_before"] != rows[index]["system_total_after"]:
            raise ValueError(f"per-unit total changed in {rows[index]['route_id']}")
    if rows[2]["internal_books_total_before"] != "0" or rows[2]["internal_books_total_after"] != "1":
        raise ValueError("boundary-source Books delta does not match route definition")
    if rows[3]["source_event_delta"].startswith("root_book: 0→1") is False:
        raise ValueError("post-IS issuance delta missing")
    if any(rows[index]["per_unit_conservation"] != "not evaluable" for index in (5, 6, 7)):
        raise ValueError("untyped/unspecified routes were assigned a conservation result")
    print(f"routes={len(rows)} typed_TO_vectors=5 unresolved_sort_or_shape_routes=3")
    for row in rows:
        print(row["route_id"], row["typed_pre_first_TO_vector"], "=>", row["post_first_TO_vector"], row["per_unit_conservation"])


if __name__ == "__main__":
    main()
