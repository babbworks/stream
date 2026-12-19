"""Registry describe: hybrid files first, discovery grants nothing.

Declarations live in registry/declarations.json beside this module:
ID, version, hash, staleness. Describe/list/verify only read them.
A declaration names operations, bridges, facet vocabularies and
honest status (available/partial/unmapped); it grants no authority,
evaluates no authorization, and is not a Stream act. Migration to
a Stream registry waits for an adopted bridge surface.
"""
from __future__ import annotations

import hashlib
import json
import pathlib

try:
    import logger_service
    import questions_service
except ImportError:  # package-style import in tests
    from . import logger_service  # type: ignore
    from . import questions_service  # type: ignore

DECLARATIONS = pathlib.Path(__file__).resolve().parent / "registry" / "declarations.json"


class RegistryError(ValueError):
    pass


def _canonical(value) -> bytes:
    return json.dumps(value, sort_keys=True,
                      separators=(",", ":")).encode()


def declaration_hash(declaration: dict) -> str:
    body = {k: v for k, v in declaration.items() if k != "hash"}
    return "sha256:" + hashlib.sha256(_canonical(body)).hexdigest()


def load(path=DECLARATIONS) -> dict:
    try:
        data = json.loads(pathlib.Path(path).read_text())
    except (OSError, ValueError) as exc:
        raise RegistryError(f"registry declarations unreadable: {exc}")
    if data.get("schema") != "registry/declarations/v1":
        raise RegistryError("registry declarations schema mismatch")
    return data


def verify(path=DECLARATIONS) -> dict:
    data = load(path)
    problems = []
    seen = set()
    for decl in data.get("declarations", []):
        ident = decl.get("id")
        if ident in seen:
            problems.append(f"duplicate id {ident}")
        seen.add(ident)
        if decl.get("hash") != declaration_hash(decl):
            problems.append(f"hash mismatch {ident}")
        if decl.get("authority") != "none":
            problems.append(f"authority not none {ident}")
        for op in decl.get("operations", []):
            if op.get("status") not in ("available", "partial",
                                        "unmapped"):
                problems.append(f"bad status {ident}.{op.get('name')}")
    # Staleness: declarations must name the bridges/vocabularies the
    # services actually run, or describe would lie.
    by_id = {d["id"]: d for d in data.get("declarations", [])}
    checks = {
        "service/questions": questions_service.BRIDGE_ID,
        "service/logger": logger_service.BRIDGE_ID,
    }
    for ident, bridge in checks.items():
        decl = by_id.get(ident)
        bridges = [op.get("bridge") for op in
                   (decl or {}).get("operations", [])]
        if bridge not in bridges:
            problems.append(f"stale bridge {ident}: {bridge} undeclared")
    facets = data.get("facet_vocabularies", {})
    if sorted(facets.get("topic", {}).get("values", [])) != \
            sorted(questions_service.TOPICS):
        problems.append("stale topic vocabulary")
    if sorted(facets.get("sensitivity", {}).get("values", [])) != \
            sorted(questions_service.SENSITIVITIES):
        problems.append("stale sensitivity vocabulary")
    return {"ok": not problems, "problems": problems,
            "declarations": len(data.get("declarations", [])),
            "authority": "none",
            "discovery_grants": "nothing"}


def list_declarations(path=DECLARATIONS) -> dict:
    data = load(path)
    return {"schema": data["schema"], "authority": "none",
            "discovery_grants": "nothing",
            "facet_vocabularies": data.get("facet_vocabularies", {}),
            "declarations": [
                {"id": d["id"], "version": d["version"],
                 "hash": d["hash"], "status": d["status"],
                 "operations": [op["name"] for op in d["operations"]]}
                for d in data["declarations"]]}


def describe(ident: str, path=DECLARATIONS) -> dict:
    data = load(path)
    for decl in data["declarations"]:
        if decl["id"] == ident:
            return {**decl, "authority": "none",
                    "discovery_grants": "nothing",
                    "hash_verified": decl.get("hash") ==
                    declaration_hash(decl)}
    raise RegistryError(f"undeclared registry id {ident!r}")
