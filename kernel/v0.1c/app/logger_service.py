"""Logger service on the Writer boundary.

One log note is one capture act: JOURNAL c66 when the principal
owns the board, NOTE c74 otherwise, reported stratum. Inline
threshold is sensitivity-dependent (Writer hardening Card 3):
private text always CAS regardless of length, internal/public
inline up to 1,024 bytes (bytes, not characters), CAS beyond; the
act references the digest whenever material is in CAS. Topic, service=logger
and sensitivity are later facet-assertion acts citing the capture
by canonical digest. List/read/search are Reader folds over the
board log; no stored state, no second authority.
"""
from __future__ import annotations

import uuid

try:
    import gen2_adapter
    import namefold
    import questions_service as qs
    import viewer_auth
except ImportError:  # package-style import in tests
    from . import gen2_adapter  # type: ignore
    from . import namefold  # type: ignore
    from . import questions_service as qs  # type: ignore
    from . import viewer_auth  # type: ignore

BRIDGE_ID = "bridge/logger-capture/1"
FACET_BRIDGE_ID = "bridge/logger-facet/1"


class LoggerError(ValueError):
    pass


def capture(writer, *, board="babb-work", principal="root", recorder=None,
            operator_stance="operator", text, topic="stream",
            sensitivity="private", request_key=None, identity=None,
            identity_factory=None):
    if not isinstance(text, str) or not text.strip():
        raise LoggerError("log note text must be non-empty")
    try:
        board = namefold.fold_name(board, "board")
        principal = namefold.fold_name(principal, "principal")
        recorder = (namefold.fold_name(recorder, "recorder")
                    if recorder else None)
        operator_stance = namefold.fold_name(operator_stance,
                                             "operator_stance")
        topic = namefold.fold_name(topic, "topic")
        sensitivity = namefold.fold_name(sensitivity, "sensitivity")
        request_key = namefold.fold_request_key(
            request_key or f"log-note-{uuid.uuid4().hex}")
    except namefold.NameFoldError as exc:
        raise LoggerError(str(exc)) from exc
    if topic not in qs.TOPICS:
        raise LoggerError(f"undeclared topic {topic!r}")
    if sensitivity not in qs.SENSITIVITIES:
        raise LoggerError(f"undeclared sensitivity {sensitivity!r}")
    facets = {"topic": topic, "service": "logger",
              "sensitivity": sensitivity}
    raw = text.encode()
    material = None
    if sensitivity == "private" or len(raw) > qs.MAX_INLINE_BYTES:
        material = {"digest": writer.cas.put(raw),
                    "media_type": "text/plain;charset=utf-8",
                    "bytes": len(raw)}
    declare_receipt = qs._ensure_facet_kind(
        writer, board, principal, recorder, operator_stance)
    owner = qs._board_owner(writer, board)
    act = {"kind": "act", "c": 66 if principal == owner else 74,
           "phase": "instant", "stratum": "reported",
           "s": principal, "o": board,
           "m": {"type": "text",
                 "value": material["digest"] if material else text},
           "src": "logger-capture",
           "data": {"kernel": {},
                    "bridge": {"note": {
                        "text": None if material else text,
                        "material": material, "topic": topic,
                        "service": "logger",
                        "sensitivity": sensitivity}},
                    "provenance": {"source": "logger"}}}
    env = qs._envelope(board, principal, recorder, operator_stance,
                       request_key, BRIDGE_ID, facets, act, identity)
    env["scope_pin"] = {"board": board, "service": "logger"}
    if material:
        env["material"] = [material]
    if identity_factory is not None:
        env["identity"] = identity_factory(env)
    receipt = writer.submit(env)
    result = {"status": receipt["status"], "board": board,
              "request_key": receipt["request_key"],
              "proposed_request_key": request_key, "capture": receipt,
              "declare_facet_kind": declare_receipt, "facets": []}
    if receipt["status"] != "accepted":
        return result
    digest = receipt.get("act_digest")
    for facet, value in facets.items():
        fact = gen2_adapter.facet_assertion_act(
            board, principal, digest, facet, value)
        fact.pop("actor", None)
        fact.pop("board", None)
        fenv = qs._envelope(board, principal, recorder, operator_stance,
                            f"{request_key}:facet:{facet}",
                            FACET_BRIDGE_ID, facets, fact)
        fenv["scope_pin"] = {"board": board, "service": "logger"}
        if identity_factory is not None:
            fenv["identity"] = identity_factory(fenv)
        result["facets"].append(
            {"facet": facet, "value": value,
             "receipt": writer.submit(fenv)})
    if any(f["receipt"]["status"] != "accepted"
           for f in result["facets"]):
        result["status"] = "partial"
    result["note"] = read_note(writer, board, digest)
    return result


def _fold(writer, board):
    board = namefold.fold_name(board, "board")
    records = writer.board(board).acts()
    owner = qs._board_owner(writer, board)
    notes, assertions = {}, []
    for rec in records:
        env, act = rec["envelope"], rec["envelope"]["act"]
        bridge = (act.get("data") or {}).get("bridge") or {}
        kernel = (act.get("data") or {}).get("kernel") or {}
        if isinstance(bridge.get("note"), dict):
            n = bridge["note"]
            digest = rec.get("act_digest")
            captured = namefold.try_fold(
                lambda v: namefold.fold_name(v, "sensitivity"),
                n.get("sensitivity", "private"))
            notes[digest] = {
                "digest": digest,
                "position": rec.get("position"), "board": board,
                "text": n.get("text"), "material": n.get("material"),
                "material_state": (
                    writer.cas.status(n["material"]["digest"])
                    if n.get("material") else "inline"),
                "topic": namefold.try_fold(
                    lambda v: namefold.fold_name(v, "topic"), n.get("topic")),
                "service": namefold.try_fold(
                    lambda v: namefold.fold_name(v, "service"),
                    n.get("service", "logger")),
                # Fail-closed fold (branch act_views/viewer_auth
                # semantics, reused directly): captured value is the
                # baseline, raised freely, lowered only by a verified
                # board-owner or capturing-principal assertion. See
                # questions_service._fold for the full rationale.
                "captured_sensitivity": captured,
                "sensitivity": captured,
                "principal": namefold.try_fold(
                    lambda v: namefold.fold_name(v, "principal"),
                    env.get("principal")),
                "recorder": namefold.try_fold(
                    lambda v: namefold.fold_name(v, "recorder"),
                    env.get("recorder")),
                "operator_stance": namefold.try_fold(
                    lambda v: namefold.fold_name(v, "operator_stance"),
                    env.get("operator_stance")),
                "authentication": rec.get("identity_verification") or {
                    "status": "unverified-import" if env.get("identity")
                    else "label-only"},
                "facets": {},
                "facet_history": {"sensitivity":
                    qs._facet_history(records, digest, "sensitivity")}}
        fa = kernel.get("facet_assertion")
        if isinstance(fa, dict):
            assertions.append({**fa, "assertor": env.get("principal"), "at": rec.get("position"),
                               "auth": (rec.get("identity_verification") or {}).get("status", "unverified-import" if env.get("identity") else "label-only")})
    for fa in assertions:
        note = notes.get(fa.get("target_digest"))
        facet = namefold.try_fold(
            lambda v: namefold.fold_name(v, "facet name"), fa.get("facet"))
        value = namefold.try_fold(
            lambda v: namefold.fold_name(v, "facet value"), fa.get("value"))
        if note is not None:
            if facet != "sensitivity":
                note.setdefault("facet_history", {}).setdefault(facet, []).append(
                    {"value": value, "assertor": fa.get("assertor"), "position": fa.get("at"), "authentication": fa.get("auth")})
            note["facets"][facet] = value
            if facet in ("topic", "service"):
                note[facet] = value
    for note in notes.values():
        note["sensitivity"] = viewer_auth.record_sensitivity(
            records, next(r for r in records
                         if r.get("act_digest") == note["digest"]), owner)
        history = note["facet_history"]["sensitivity"]
        note["facets"]["sensitivity"] = history[-1]["value"] if history \
            else note["captured_sensitivity"]
    return sorted(notes.values(), key=lambda n: n["position"] or 0)


def list_notes(writer, board="babb-work", topic=None, sensitivity=None,
               search=None):
    board = namefold.fold_name(board, "board")
    rows = _fold(writer, board)
    if topic:
        topic = namefold.fold_name(topic, "topic")
        rows = [n for n in rows if n["topic"] == topic]
    if sensitivity:
        sensitivity = namefold.fold_name(sensitivity, "sensitivity")
        rows = [n for n in rows if n["sensitivity"] == sensitivity]
    if search:
        needle = search.lower()
        rows = [n for n in rows
                if needle in (n["text"] or "").lower()
                or needle in (n["topic"] or "").lower()]
    return {"board": board, "notes": rows, "count": len(rows)}


def read_note(writer, board, digest):
    for note in _fold(writer, board):
        if note["digest"] == digest:
            if note.get("material"):
                if note["material_state"] == "present-verified":
                    note = {**note, "text": writer.cas.get(
                        note["material"]["digest"]).decode()}
                else:
                    note = {**note, "text": None}
            return note
    return None
