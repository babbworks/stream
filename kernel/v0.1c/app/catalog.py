"""Reader's local catalog: available artifacts and explicitly proposed defaults.

Catalog entries do not bind or adopt anything. The generated table document is an
experimental Reader artifact, not the yet-to-be-decided common pack container.
"""
import hashlib
import json
from pathlib import Path
import seed
import labels

try:
    import namefold
except ImportError:  # package-style import in tests
    from . import namefold  # type: ignore


def table_document():
    return {"artifact": "stream/reader-coordinate-table", "version": 1,
            "status": "proposed local Reader artifact", "seed": seed.SEED,
            "axes": list(seed.AXES),
            "cells": [{"cell": c, "axes": dict(zip(seed.AXES, values))}
                      for c, values in enumerate(seed.POSITIONS)]}


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def catalog():
    table_hash = hashlib.sha256(canonical(table_document())).hexdigest()
    return [
        {"id": "PK01", "name": "Units and currencies", "status": "legacy unit reference available; v0.1c pack not built", "source": "packs/si-units@1.pack", "note": "Legacy unit declarations do not provide v0.1c steps for all units."},
        {"id": "PK02", "name": "Seed words", "status": "local preview available", "source": "kernel/v0.1c2/seed/a1/labels.py", "sha256": labels.HASH, "note": "Seed vocabulary; selection does not bind it."},
        {"id": "PK03", "name": "Book classes and pairs", "status": "proposed reference available; profile not built", "source": "design/registers/stream-accounting-pairs.ods", "note": "Money profile and balance convention remain open."},
        {"id": "PK04", "name": "Flow and system archetypes", "status": "proposed reference available; profile not built", "source": "Reader crosswalk edition 0.2", "note": "Independent of the Money Lens; mappings need profiles."},
        {"id": "PK05", "name": "Starter kinds", "status": "candidate kind reference available; v0.1c pack not built", "source": "design/registers/stream-spec-register.ods", "note": "Person, organisation, item, place and document are candidates."},
        {"id": "PK06", "name": "Calendar and time", "status": "GENESIS clock reference available; calendar pack not built", "source": "design/registers/stream-spec-register.ods", "note": "Calendar and timezone behavior requires a defined profile."},
        {"id": "PK07", "name": "Policy starter", "status": "GENESIS starter available", "source": "kernel/v0.1c/cli/stream.py", "note": "Policy is explicitly reviewed at GENESIS; it is not an optional post-GENESIS bind."},
        {"id": "coordinate-view", "name": "Coordinate table", "status": "local preview available; proposed", "source": "kernel/v0.1c/app/table_view.py", "sha256": table_hash, "note": "Generated from seed arithmetic; not an adopted pack container."},
    ]


def _fold_key(key):
    """Catalog ids fold (§2.4): pk01 is PK01, coordinate-view folds
    as a core name. Outside-grammar keys are unknown items."""
    try:
        return namefold.fold_name(key, "catalog id")
    except namefold.NameFoldError as exc:
        raise ValueError("unknown catalog item") from exc


def reference_document(key):
    key = _fold_key(key)
    if key == "pk01":
        path = Path(__file__).resolve().parents[3] / "packs" / "si-units@1.pack"
        raw = path.read_bytes()
        lines = raw.decode("utf-8").splitlines()
        if not lines or lines[0] != "PACK/1 name=si-units@1":
            raise ValueError("unexpected legacy unit source")
        units = []
        for line in lines[1:]:
            parts = line.split(" ", 3)
            if len(parts) != 4 or parts[0] != "0" or parts[1] != "CREATE" or not parts[2].startswith("unit:"):
                raise ValueError("unexpected legacy unit declaration")
            units.append({"name": parts[2], "declaration": json.loads(parts[3]),
                          "v01c_step": None, "note": "v0.1c step not supplied by this reference"})
        return {"schema": "stream/reader-legacy-units-reference/1", "status": "legacy reference; not a v0.1c unit pack",
                "source": "packs/si-units@1.pack", "source_sha256": hashlib.sha256(raw).hexdigest(), "units": units}
    if key == "pk05":
        return {"schema": "stream/reader-starter-kinds-reference/1", "status": "proposed names; no kind definitions or classes adopted",
                "source": "design/registers/stream-spec-register.ods#Packs:PK05",
                "names": ["person", "organisation", "item", "place", "document"]}
    if key == "pk06":
        return {"schema": "stream/reader-clock-reference/1", "status": "GENESIS starter fields; not a calendar pack",
                "source": "kernel/v0.1c/cli/stream.py",
                "clock": "ntp", "time_unit": "1s", "timezone": "UTC",
                "note": "These are current init options; they do not declare a calendar or timezone database."}
    if key == "pk07":
        import stream
        return {"policy": "stream/0.1c", "values": dict(stream.STARTER)}
    raise ValueError("no reference document for this item")


def inspect(key):
    key = _fold_key(key)
    if key in ("pk01", "pk05", "pk06", "pk07"):
        content = reference_document(key)
        return {"content": content, "sha256": hashlib.sha256(canonical(content)).hexdigest(),
                "status": "local reference; not an adopted pack" if key != "pk07" else "GENESIS starter policy"}
    if key == "pk02":
        return {"content": labels.PACK, "sha256": labels.HASH, "status": "available for local preview"}
    if key in ("pk03", "pk04"):
        filename = "accounting-pairs.json" if key == "pk03" else "flow-archetypes.json"
        raw = (Path(__file__).resolve().parent / "data" / filename).read_bytes()
        return {"content": json.loads(raw), "sha256": hashlib.sha256(raw).hexdigest(),
                "status": "proposed reference; no domain profile or log inference"}
    if key == "coordinate-view":
        content = table_document()
        return {"content": content, "sha256": hashlib.sha256(canonical(content)).hexdigest(), "status": "proposed local artifact"}
    item = next((entry for entry in catalog()
                 if namefold.ascii_fold(entry["id"]) == key), None)
    if item is None:
        raise ValueError("unknown catalog item")
    return {"content": None, "item": item, "status": "no complete preview artifact"}
