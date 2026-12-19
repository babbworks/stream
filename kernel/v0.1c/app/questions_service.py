"""Questions service on the Writer boundary.

One short question is one capture act in the board log: JOURNAL c66
when the principal owns the board, NOTE c74 otherwise, reported
stratum. Inline threshold is sensitivity-dependent (Writer hardening
Card 3): private text always goes to CAS first regardless of length,
internal/public text is inline up to 1,024 bytes (bytes, not
characters) and CAS beyond that; the capture act references the
digest whenever material is in CAS. Existing inline private text is
not retroactively migrated.
QUESTION c83 is secondary-only and never captures. Topic, service
and sensitivity are later facet-assertion acts citing the capture
by its canonical digest; the capture act never changes. Partial
outcomes are honest: if a facet assertion refuses, the capture
stands and the result says partial with the facet receipts.

List/read are Reader folds over the Writer board log. Nothing here
is stored state; delete every cache and the fold rebuilds it.
"""
from __future__ import annotations

import uuid

try:
    import gen2_adapter
except ImportError:  # package-style import in tests
    from . import gen2_adapter  # type: ignore

BRIDGE_ID = "bridge/questions-capture/1"
FACET_BRIDGE_ID = "bridge/questions-facet/1"
MAX_INLINE_BYTES = 1024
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


class QuestionsError(ValueError):
    pass


def _records(writer, board):
    return writer.board(board).acts()


def _board_owner(writer, board):
    for rec in _records(writer, board):
        act = rec["envelope"]["act"]
        if act.get("kind") == "genesis":
            kernel = (act.get("data") or {}).get("kernel") or {}
            return kernel.get("owner") or rec["envelope"].get("principal")
    return None


def _declared_kinds(writer, board):
    kinds = set()
    for rec in _records(writer, board):
        act = rec["envelope"]["act"]
        kernel = (act.get("data") or {}).get("kernel") or {}
        if act.get("kind") == "genesis":
            kinds |= set((kernel.get("units") or {}).keys())
        if act.get("kind") == "define_kind" and kernel.get("name"):
            kinds.add(kernel["name"])
    return kinds


def _envelope(board, principal, recorder, stance, request_key,
              bridge_id, facets, act, identity=None):
    env = {"request_key": request_key, "board": board,
           "principal": principal, "recorder": recorder or principal,
           "operator_stance": stance,
           "scope_pin": {"board": board, "service": "questions"},
           "bridge": {"id": bridge_id}, "facets": facets, "act": act}
    if identity is not None:
        env["identity"] = identity
    return env


def _ensure_facet_kind(writer, board, principal, recorder, stance):
    """Declare facet-assertion kind if absent and principal may.
    Returns receipt or None when already declared."""
    if gen2_adapter.FACET_KIND in _declared_kinds(writer, board):
        return None
    act = {"kind": "define_kind", "c": 18,  # DECLARE
           "data": {"kernel": {"name": gen2_adapter.FACET_KIND,
                               "unit": "assertion", "axes": None},
                    "bridge": {}, "provenance": {"source": "questions"}}}
    env = _envelope(board, principal, recorder, stance,
                    f"questions-declare-{gen2_adapter.FACET_KIND}",
                    FACET_BRIDGE_ID, {"service": "questions"}, act)
    return writer.submit(env)


def capture(writer, *, board="babb-work", principal="root", recorder=None,
            operator_stance="operator", text, topic="stream",
            sensitivity="private", request_key=None, identity=None,
            identity_factory=None):
    if not isinstance(text, str) or not text.strip():
        raise QuestionsError("question text must be non-empty")
    if topic not in TOPICS:
        raise QuestionsError(f"undeclared topic {topic!r}")
    if sensitivity not in SENSITIVITIES:
        raise QuestionsError(f"undeclared sensitivity {sensitivity!r}")
    raw = text.encode()
    material = None
    if sensitivity == "private" or len(raw) > MAX_INLINE_BYTES:
        digest = writer.cas.put(raw)  # exact bytes before the act
        material = {"digest": digest,
                    "media_type": "text/plain;charset=utf-8",
                    "bytes": len(raw)}
    request_key = request_key or f"question-{uuid.uuid4().hex}"
    facets = {"topic": topic, "service": "questions",
              "sensitivity": sensitivity}
    declare_receipt = _ensure_facet_kind(
        writer, board, principal, recorder, operator_stance)
    owner = _board_owner(writer, board)
    coordinate = 66 if principal == owner else 74  # JOURNAL / NOTE
    act = {"kind": "act", "c": coordinate, "phase": "instant",
           "stratum": "reported", "s": principal, "o": board,
           "m": {"type": "text",
                 "value": material["digest"] if material else text},
           "src": "questions-capture",
           "data": {"kernel": {},
                    "bridge": {"question": {
                        "text": None if material else text,
                        "material": material, "topic": topic,
                        "service": "questions",
                        "sensitivity": sensitivity}},
                    "provenance": {"source": "questions"}}}
    env = _envelope(board, principal, recorder, operator_stance,
                    request_key, BRIDGE_ID, facets, act, identity)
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
        fact.pop("actor", None)  # envelope principal/board carry these
        fact.pop("board", None)
        fenv = _envelope(board, principal, recorder, operator_stance,
                         f"{request_key}:facet:{facet}",
                         FACET_BRIDGE_ID, facets, fact)
        result["facets"].append(
            {"facet": facet, "value": value,
             "receipt": writer.submit(fenv)})
    if any(f["receipt"]["status"] != "accepted"
           for f in result["facets"]):
        result["status"] = "partial"
    result["question"] = read_question(writer, board, digest)
    return result


def _fold(writer, board):
    questions, assertions = {}, []
    for rec in _records(writer, board):
        env, act = rec["envelope"], rec["envelope"]["act"]
        bridge = (act.get("data") or {}).get("bridge") or {}
        kernel = (act.get("data") or {}).get("kernel") or {}
        if isinstance(bridge.get("question"), dict):
            q = bridge["question"]
            questions[rec.get("act_digest")] = {
                "digest": rec.get("act_digest"),
                "position": rec.get("position"), "board": board,
                "text": q.get("text"),
                "material": q.get("material"),
                "material_state": (
                    writer.cas.status(q["material"]["digest"])
                    if q.get("material") else "inline"),
                "topic": q.get("topic"),
                "service": q.get("service", "questions"),
                "sensitivity": q.get("sensitivity", "private"),
                "captured_sensitivity": q.get("sensitivity", "private"),
                "principal": env.get("principal"),
                "recorder": env.get("recorder"),
                "operator_stance": env.get("operator_stance"),
                "authentication": rec.get("identity_verification") or {
                    "status": "unverified-import" if env.get("identity")
                    else "label-only"},
                "status": "open", "facets": {}}
        fa = kernel.get("facet_assertion")
        if isinstance(fa, dict):
            assertions.append({**fa, "assertor": env.get("principal"), "at": rec.get("position"),
                               "auth": (rec.get("identity_verification") or {}).get("status", "unverified-import" if env.get("identity") else "label-only")})
    for fa in assertions:  # latest assertion predominates in the fold
        q = questions.get(fa.get("target_digest"))
        if q is not None:
            q.setdefault("facet_history", {}).setdefault(fa.get("facet"), []).append(
                {"value": fa.get("value"), "assertor": fa.get("assertor"), "position": fa.get("at"), "authentication": fa.get("auth")})
            q["facets"][fa.get("facet")] = fa.get("value")
            if fa.get("facet") in ("topic", "service", "sensitivity"):
                q[fa["facet"]] = fa.get("value")
    return sorted(questions.values(), key=lambda q: q["position"] or 0)


def list_questions(writer, board="babb-work", topic=None,
                   sensitivity=None):
    rows = _fold(writer, board)
    if topic:
        rows = [q for q in rows if q["topic"] == topic]
    if sensitivity:
        rows = [q for q in rows if q["sensitivity"] == sensitivity]
    return {"board": board, "questions": rows, "count": len(rows)}


def read_question(writer, board, digest):
    for q in _fold(writer, board):
        if q["digest"] == digest:
            if q.get("material"):
                if q["material_state"] == "present-verified":
                    q = {**q, "text": writer.cas.get(
                        q["material"]["digest"]).decode()}
                else:
                    q = {**q, "text": None}
            return q
    return None


def writer_status(writer, board="babb-work"):
    log = writer.board(board)
    records = log.acts()
    auth = {}
    for rec in records:
        status = (rec.get("identity_verification") or {}).get(
            "status", "unverified-import"
            if rec["envelope"].get("identity") else "label-only")
        auth[status] = auth.get(status, 0) + 1
    return {"board": board, "acts": len(records),
            "refusals": len(log.refusals()), "verify": log.verify(),
            "authentication": auth,
            "declared_kinds": sorted(_declared_kinds(writer, board)),
            "cas_orphans": writer.cas.orphans({
                ref["digest"] for rec in records
                for ref in rec["envelope"].get("material") or []}),
            "questions": len(_fold(writer, board)),
            "notes": sum(1 for rec in records if isinstance(
                ((rec["envelope"]["act"].get("data") or {})
                 .get("bridge") or {}).get("note"), dict))}
