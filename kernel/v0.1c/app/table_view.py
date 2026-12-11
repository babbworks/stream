"""Optional coordinate selection for a v0.1c log, derived from seed A1.

This is a Reader projection, not an adopted pack format or a domain classification.
"""
import sys
from pathlib import Path

SEED_DIR = Path(__file__).resolve().parents[2] / "v0.1c2" / "seed" / "a1"
sys.path.insert(0, str(SEED_DIR))
import seed  # noqa: E402

AXES = ("F", "S", "M", "O", "R", "D")


def selected_cells(filters):
    if not isinstance(filters, dict):
        raise ValueError("coordinate filters must be an object")
    if any(k not in AXES for k in filters):
        raise ValueError("unknown coordinate axis")
    for axis, value in filters.items():
        limit = 4 if axis == "R" else 2
        if type(value) is not int or not 0 <= value < limit:
            raise ValueError(f"invalid value for axis {axis}")
    return [c for c, values in enumerate(seed.POSITIONS)
            if all(values[seed.A[axis]] == value for axis, value in filters.items())]


def select(entries, filters):
    cells = selected_cells(filters)
    allowed = set(cells)
    facts = [{"position": entry["pos"], "fact": n, "path": fact["path"], "cell": fact["c"],
              "phase": fact["phase"]}
             for entry in entries for n, fact in enumerate(entry["facts"]) if fact["c"] in allowed]
    return {"schema": "stream/reader-table-selection/1", "status": "local preview; not bound",
            "seed": seed.SEED, "filters": filters, "cells": cells, "facts": facts}
