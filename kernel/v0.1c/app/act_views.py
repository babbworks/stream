"""Reader-side views over a Writer board: act detail, refusal rows, private redaction.

Everything here is derived by replay from the board log and the refusal journal;
nothing is stored. Retry and reconcile state is NOT in the log: it lives in the
refusal journal (operator-only) and is read back through receipts.
"""
from __future__ import annotations

try:
    import gen2_adapter
except ImportError:  # package-style import in tests
    from . import gen2_adapter  # type: ignore

HIDDEN_WHEN_PRIVATE = ("topic", "service", "facets", "facet_history")


def board_owner(records):
    for rec in records:
        act = rec["envelope"]["act"]
        if act.get("kind") == "genesis":
            kernel = (act.get("data") or {}).get("kernel") or {}
            return kernel.get("owner") or rec["envelope"].get("principal")
    return None


RANK = {"public": 0, "internal": 1, "private": 2}


def effective_sensitivity(item, owner):
    """Most restrictive of the captured value and every assertion, so a later assertion
    cannot lower it. A lowering counts only when the board owner or the capturing
    principal made it AND it was verified."""
    level = item.get("captured_sensitivity") or item.get("sensitivity") or "private"
    for a in (item.get("facet_history") or {}).get("sensitivity", []):
        v = a.get("value")
        if v not in RANK:
            continue
        trusted = a.get("authentication") == "verified" and a.get("assertor") in (owner, item.get("principal"))
        if RANK[v] > RANK[level] or (trusted and RANK[v] < RANK[level]):
            level = v
    return level


def reveal_decision(item, owner):
    """Private text is revealed only for a verified entry by the board owner.

    This judges the entry's author, not the viewer: the app has one loopback session
    and no per-viewer identity yet. Viewer authentication is an open owner decision."""
    if effective_sensitivity(item, owner) != "private":
        return {"allowed": True, "reason": "not private"}
    status = (item.get("authentication") or {}).get("status")
    if status != "verified":
        return {"allowed": False, "reason": f"authentication is {status}; only verified entries reveal"}
    if item.get("principal") != owner:
        return {"allowed": False, "reason": "only the board owner may reveal private text"}
    return {"allowed": True, "reason": "verified owner"}


def redact_private(item, owner=None):
    """Sensitivity governs all facet text: a private row carries no topic, service,
    facet history, text or material digest. Byte count and type stay."""
    if effective_sensitivity(item, owner) != "private":
        return item
    out = {k: v for k, v in item.items() if k not in HIDDEN_WHEN_PRIVATE and k != "captured_sensitivity"}
    out["sensitivity"] = "private"
    out["text"] = None
    if out.get("material"):
        out["material"] = {k: v for k, v in out["material"].items() if k in ("bytes", "media_type")}
    out["facets_hidden"] = True
    return out


def gate_read(item, owner):
    """Apply the reveal rule to a read result; text and facets stay out unless allowed."""
    if item is None:
        return None
    decision = reveal_decision(item, owner)
    item = {**item, "reveal": decision}
    if decision["allowed"]:
        return item
    return {**redact_private(item, owner), "reveal": decision}


def _acts(records):
    return [r["envelope"]["act"] | {"actor": r["envelope"].get("principal"),
                                    "board": r["envelope"].get("board")} for r in records]


def _books(acts, board):
    return gen2_adapter.derived_state(acts)["boards"].get(board, {}).get("books", {}) if acts else {}


def act_detail(writer, board_name, position):
    log = writer.board(board_name)
    records = log.acts()
    rec = next((r for r in records if r.get("position") == position), None)
    if rec is None:
        return None
    env, act = rec["envelope"], rec["envelope"]["act"]
    digests = {r.get("act_digest"): r.get("position") for r in records}
    index = records.index(rec)
    before, after = _books(_acts(records[:index]), board_name), _books(_acts(records[:index + 1]), board_name)
    effect = {k: {"before": before.get(k, 0), "after": after.get(k, 0)}
              for k in sorted(set(before) | set(after)) if before.get(k, 0) != after.get(k, 0)}
    cites = [{"digest": "sha256:" + c.removeprefix("sha256:"),
              "position": digests.get("sha256:" + c.removeprefix("sha256:")) or digests.get(c)}
             for c in (act.get("cites") or [])]
    citing = []
    for other in records:
        fa = (((other["envelope"]["act"].get("data") or {}).get("kernel") or {}).get("facet_assertion"))
        if isinstance(fa, dict) and fa.get("target_digest") == rec.get("act_digest"):
            citing.append({"position": other.get("position"), "facet": fa.get("facet"), "value": fa.get("value"),
                           "assertor": other["envelope"].get("principal")})
    owner = board_owner(records)
    bridge = (act.get("data") or {}).get("bridge") or {}
    held = bridge.get("question") or bridge.get("note") or {}
    target = rec
    fa_self = ((act.get("data") or {}).get("kernel") or {}).get("facet_assertion")
    if isinstance(fa_self, dict):  # a facet act is as private as the act it cites
        target = next((r for r in records if r.get("act_digest") == fa_self.get("target_digest")), rec)
        t_bridge = (target["envelope"]["act"].get("data") or {}).get("bridge") or {}
        held = t_bridge.get("question") or t_bridge.get("note") or held
    sens_item = {"captured_sensitivity": held.get("sensitivity"), "sensitivity": held.get("sensitivity"),
                 "principal": target["envelope"].get("principal"),
                 "authentication": target.get("identity_verification")
                 or {"status": "unverified-import" if target["envelope"].get("identity") else "label-only"},
                 "facet_history": {"sensitivity": [
                     {"value": (((o["envelope"]["act"].get("data") or {}).get("kernel") or {}).get("facet_assertion") or {}).get("value"),
                      "assertor": o["envelope"].get("principal"),
                      "authentication": (o.get("identity_verification") or {}).get("status",
                          "unverified-import" if o["envelope"].get("identity") else "label-only")}
                     for o in records
                     if (((o["envelope"]["act"].get("data") or {}).get("kernel") or {}).get("facet_assertion") or {}).get("target_digest") == target.get("act_digest")
                     and (((o["envelope"]["act"].get("data") or {}).get("kernel") or {}).get("facet_assertion") or {}).get("facet") == "sensitivity"]}}
    sensitivity = effective_sensitivity(sens_item, owner) if held else None
    decision = reveal_decision(sens_item, owner) if held else {"allowed": True, "reason": "not private"}
    hidden = not decision["allowed"]
    if sensitivity == "private":  # sensitivity governs all facet text
        citing = [{"position": c["position"], "hidden": True} for c in citing]
    envelope = {k: env.get(k) for k in ("request_key", "principal", "recorder", "operator_stance",
                                        "scope_pin", "bridge", "facets")}
    if hidden:
        envelope["facets"] = None
    return {"withheld": hidden, "withheld_reason": decision["reason"] if hidden else None, "board": board_name, "position": position, "derived": True,
            "act_digest": rec.get("act_digest"), "prev": rec.get("prev"),
            "canonical": None if hidden else rec.get("canonical"),
            "envelope": envelope,
            "identity_claim": {"claimed": sorted((env.get("identity") or {}).keys()),
                               "verification": rec.get("identity_verification")
                               or {"status": "unverified-import" if env.get("identity") else "label-only"}},
            "grant": act.get("grant"), "citations": cites, "cited_by_facets": citing,
            "books_effect": effect, "sensitivity": sensitivity}


def refusal_rows(writer, board_name):
    """Refusal journal as rows. Operator-only: the journal is not part of the log."""
    log = writer.board(board_name)
    accepted = {}
    for rec in log.acts():
        accepted[gen2_adapter and rec["envelope"].get("request_key")] = rec.get("position")
    rows = []
    for i, rec in enumerate(log.refusals(), 1):
        status = rec.get("status", "refused")
        key = rec.get("request_key")
        proposed = rec.get("proposed_request_key") or key
        landed = accepted.get(proposed)
        if status == "unknown":
            state = f"reconciled: accepted at position {landed}" if landed else "unresolved: retry with the same request key"
        else:
            state = "refused: journal record, no log act"
        rows.append({"index": i, "status": status, "code": rec.get("code"), "clause": rec.get("clause"),
                     "reason": rec.get("reason"), "request_key": key, "proposed_request_key": proposed,
                     "caller": rec.get("caller"), "bridge": rec.get("bridge"),
                     "authentication": rec.get("authentication"), "envelope_digest": rec.get("envelope_digest"),
                     "state": state, "operator_only": True})
    return {"board": board_name, "operator_only": True, "rows": rows, "count": len(rows)}
