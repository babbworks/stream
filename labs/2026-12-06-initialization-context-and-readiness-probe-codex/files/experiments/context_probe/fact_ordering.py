"""Candidate legacy fact ordering experiment; not a canonical STREAM rule."""

from __future__ import annotations

import json
from typing import Any, Iterable


def canonical_fact_key(fact: dict[str, Any]) -> str:
    """Serialize one expanded fact with recursively sorted object keys.

    JSON arrays retain their original order. This key is only a comparison and
    ordering aid for the corpus experiment; it is not a STREAM hash format.
    """

    return json.dumps(
        fact,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    )


def order_expanded_facts(facts: Iterable[dict[str, Any]]) -> tuple[dict[str, Any], ...]:
    """Return all facts in candidate canonical-key order, without deduping.

    Repeated equal facts remain repeated. The caller must first establish that
    fact order has no independent semantics before using the resulting indexes
    as child-fact addresses.
    """

    return tuple(sorted(facts, key=canonical_fact_key))
