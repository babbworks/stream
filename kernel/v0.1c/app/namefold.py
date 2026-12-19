"""Name folding for the app/adapter surface (gen-spec-2 §2.4, CASE-01).

One fold site shared by the Writer census, services, registry and
adapter so the copies cannot drift: fold ASCII A-Z before any
canonicalisation, digest, directory or idempotency use; refuse
non-ASCII / outside-grammar values in name positions (711 clause 1
in kernel terms). Units, digests, generated ids, the header
alphabet and text are exact and never pass through here.

Grammar (owner cards 2026-12-19):
  core       [a-z][a-z0-9]*([-_][a-z0-9]+)*   1-32 chars
  boundary   core | "outside:" core
  path id    segment(/segment|/version)+     <=64, version [0-9]+|v[0-9]+
  request    core/hex segments joined by - or : , <=64 whole
`open` is reserved in core name positions (explicit-open is typed,
never a name string); the exact string "OPEN" is only the JSON
spelling of typed OPEN in explicit-open positions, handled by the
adapter, never folded into a name here.
"""
from __future__ import annotations

import copy
import re

_CORE = r"[a-z][a-z0-9]*(?:[-_][a-z0-9]+)*"
CORE_RE = re.compile(rf"^{_CORE}$")
_VERSION_RE = re.compile(r"^(?:[0-9]+|v[0-9]+)$")
_REQUEST_RE = re.compile(rf"^{_CORE}(?::{_CORE})*$")
_FOLD_TABLE = str.maketrans(
    "ABCDEFGHIJKLMNOPQRSTUVWXYZ", "abcdefghijklmnopqrstuvwxyz")

# Declared facet vocabularies (Card 7), single source for the Writer
# census, adapter facet law and services. registry/declarations.json
# carries the same values as a declaration; registry verify folds
# before comparing so the file copy cannot silently drift in case.
TOPICS = {
    "stream", "bonjour", "assemble", "genero", "reader", "writer",
    "questions", "logger", "registry", "identity", "authority",
    "accounting", "factory-math", "manufacturing", "machine-shop",
    "heavymap", "make", "dispatch", "returns", "digests", "review",
    "join", "publishing", "filing", "tracking", "site", "babb-home",
    "telecomms", "telux", "outstack", "security", "privacy", "legal",
    "finance", "operations", "research", "design", "product",
    "infrastructure", "agents", "claude", "codex", "muse", "niagara",
    "ontario", "new-york", "industrial-art", "training",
    "peer-education",
}
SENSITIVITIES = {"private", "internal", "public"}
FACET_VOCAB = {
    "topic": None,        # open vocabulary, declared per board later
    "service": None,
    "sensitivity": SENSITIVITIES,
}


class NameFoldError(ValueError):
    """Outside-grammar name: refuses 711 clause 1 (canonical form)."""
    code = 711


def ascii_fold(value, what="name") -> str:
    """Fold A-Z only. Non-ASCII refuses; it never Unicode-casefolds."""
    if not isinstance(value, str):
        raise NameFoldError(f"{what} must be a string name: {value!r}")
    if any(ord(c) > 127 for c in value):
        raise NameFoldError(
            f"{what} {value!r} is non-ASCII; names are closed "
            "lowercase ASCII (human names live in display annotation)")
    return value.translate(_FOLD_TABLE)


def fold_name(value, what="name") -> str:
    """Core-tier name: fold, then grammar-check."""
    folded = ascii_fold(value, what)
    if folded == "open":
        raise NameFoldError(
            f"{what} {value!r}: 'open' is reserved; explicit-open "
            "is a typed value, never a name string")
    if len(folded) > 32 or not CORE_RE.match(folded):
        raise NameFoldError(
            f"{what} {value!r} outside name grammar "
            "[a-z][a-z0-9]*([-_][a-z0-9]+)* (1-32 chars)")
    return folded


def fold_boundary(value, what="boundary") -> str:
    """Boundary/book key: core, or the one colon composition
    outside:<core>. Any other colon form refuses."""
    folded = ascii_fold(value, what)
    if folded.startswith("outside:"):
        return "outside:" + fold_name(folded[len("outside:"):], what)
    return fold_name(folded, what)


def fold_path_id(value, what="path id") -> str:
    """Registry/bridge/schema/profile id: segment(/segment|/version)+."""
    folded = ascii_fold(value, what)
    parts = folded.split("/")
    if len(folded) > 64 or len(parts) < 2:
        raise NameFoldError(
            f"{what} {value!r} outside path-id grammar "
            "segment(/segment|/version)+ (<=64 chars)")
    for i, part in enumerate(parts):
        if i and _VERSION_RE.match(part):
            continue
        if len(part) > 32 or not CORE_RE.match(part):
            raise NameFoldError(
                f"{what} {value!r}: segment {part!r} outside name grammar")
    return folded


def fold_request_key(value, what="request_key") -> str:
    """Client-proposed request key (incl. generated question-<hex>
    and :facet:<name> subkey forms), folded before idempotency."""
    folded = ascii_fold(value, what)
    if len(folded) > 64 or not _REQUEST_RE.match(folded):
        raise NameFoldError(
            f"{what} {value!r} outside request-key grammar "
            "(core/hex segments joined by - or :, <=64 chars)")
    return folded


def try_fold(folder, value):
    """Fold when the value is grammar-valid, else keep it exact.
    For reading stored legacy records (receipt index, replay of a
    pre-CASE-01 log): identity folds where it can, and an
    outside-grammar stored name stays itself rather than crashing
    recovery. New submissions always take the strict path."""
    try:
        return folder(value)
    except (NameFoldError, TypeError):
        return value


def fold_scope_pin(pin):
    if not isinstance(pin, dict):
        return pin
    out = dict(pin)
    if out.get("board") is not None:
        out["board"] = try_fold(lambda v: fold_name(v, "scope_pin board"),
                                out["board"])
    if out.get("service") is not None:
        out["service"] = try_fold(
            lambda v: fold_name(v, "scope_pin service"), out["service"])
    return out


def fold_envelope(env: dict) -> dict:
    """Envelope with every name surface folded, for identity/receipt
    use. The submitted envelope itself is never mutated (a Bonjour
    signature binds the exact submitted bytes; see writer_boundary);
    this folded copy is what board directory, request-key
    idempotency, envelope digest and receipts are computed over.
    Act internals fold in the adapter funnel, text/digests/material
    stay exact."""
    out = copy.deepcopy(env)
    if out.get("request_key") is not None:
        out["request_key"] = try_fold(fold_request_key, out["request_key"])
    for field in ("board", "principal", "recorder", "operator_stance"):
        if out.get(field) is not None:
            out[field] = try_fold(
                lambda v, f=field: fold_name(v, f), out[field])
    if isinstance(out.get("scope_pin"), dict):
        out["scope_pin"] = fold_scope_pin(out["scope_pin"])
    bridge = out.get("bridge")
    if isinstance(bridge, dict) and bridge.get("id") is not None:
        bridge["id"] = try_fold(
            lambda v: fold_path_id(v, "bridge id"), bridge["id"])
    facets = out.get("facets")
    if isinstance(facets, dict):
        out["facets"] = {
            try_fold(lambda v: fold_name(v, "facet name"), k):
            try_fold(lambda v: fold_name(v, "facet value"), v)
            for k, v in facets.items()}
    claim = out.get("identity")
    if isinstance(claim, dict):
        for field in ("operator", "agent", "principal", "recorder",
                      "operator_stance"):
            if claim.get(field) is not None:
                claim[field] = try_fold(
                    lambda v, f=field: fold_name(v, f"identity {f}"),
                    claim[field])
        if isinstance(claim.get("scope_pin"), dict):
            claim["scope_pin"] = fold_scope_pin(claim["scope_pin"])
    return out
