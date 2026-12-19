"""Provision the shared babb-work board and grant basis.

Genesis owner is Morgen; named agents Claude, Codex and Muse are
admitted members with explicit board-pinned grants. Scope pin
grants nothing; these GRANT acts are the authority basis. Capture,
facet-assertion, dispatch, return, review and join kinds are
declared in the genesis opening unit table. Idempotent:
re-provisioning returns the same receipts, never a second genesis.
Provisioning onto a board owned by someone else refuses.
"""
from __future__ import annotations

try:
    import gen2_adapter
    import namefold
    import questions_service as qs
    import registry_service as rs
except ImportError:  # package-style import in tests
    from . import gen2_adapter  # type: ignore
    from . import namefold  # type: ignore
    from . import questions_service as qs  # type: ignore
    from . import registry_service as rs  # type: ignore

BOARD = "babb-work"
OWNER = "morgen"
AGENTS = ("claude", "codex", "muse")
BRIDGE_ID = "bridge/board-provision/1"
GRANT_ACTIONS = ["note", "journal", "declare", "post", "issue"]
DECLARED_KINDS = ("capture", "facet-assertion", "dispatch",
                  "return", "review", "join")
# Board templates (owner decision 2026-12-19): kernel built-in
# kinds (grant/admit/category-pair/close/clock) auto-declare in
# genesis by kernel law; service kinds are opt-in by template so
# simple boards are not populated with unused services.
TEMPLATES = {
    "plain": (),
    "work": DECLARED_KINDS,
    "factory": DECLARED_KINDS + ("route", "acceptance",
                                 "external-event", "publication",
                                 "filing"),
}


class ProvisionError(ValueError):
    pass


def _env(board, principal, key, act):
    return {"request_key": key, "board": board, "principal": principal,
            "recorder": principal, "operator_stance": "operator",
            "scope_pin": {"board": board, "service": "writer"},
            "bridge": {"id": BRIDGE_ID},
            "facets": {"topic": "stream", "service": "writer",
                       "sensitivity": "internal"},
            "act": act}


def _act(kind, c, kernel, bridge=None, **kw):
    return {"kind": kind, "c": c, "phase": "instant",
            "stratum": "enacted",
            "data": {"kernel": kernel, "bridge": bridge or {},
                     "provenance": {"source": "board-provision"}},
            **kw}


def provision(writer, board=BOARD, owner=OWNER, agents=AGENTS,
              template="work"):
    if template not in TEMPLATES:
        raise ProvisionError(
            f"unknown board template {template!r}; "
            f"choose one of {sorted(TEMPLATES)}")
    declared_kinds = TEMPLATES[template]
    try:
        board = namefold.fold_name(board, "board")
        owner = namefold.fold_name(owner, "owner")
        agents = tuple(namefold.fold_name(a, "agent") for a in agents)
    except namefold.NameFoldError as exc:
        raise ProvisionError(str(exc)) from exc
    existing = writer.board(board).acts()
    if existing:
        nature_owner = qs._board_owner(writer, board)
        if nature_owner != owner:
            raise ProvisionError(
                f"board {board} already exists owned by "
                f"{nature_owner!r}; refusing to reprovision")
    receipts = []
    sector_profile = {
        "id": f"sector_profile/{board}/1",
        "facet_vocabularies": rs.load()["facet_vocabularies"],
        "kind_tree": {"capture": ["question", "activity"],
                      "facet": ["topic", "service", "sensitivity"]},
        "authority": "board law adds refusals only",
    }
    sector_profile["hash"] = rs.declaration_hash(sector_profile)
    genesis = _act("genesis", 0, {
        "horizon": "standing-review", "reason_relation": "serves",
        "purpose": "work", "pace": "daily",
        "suspension_mode": "holding", "owner": owner,
        "horizon_deadline": "OPEN",
        "units": {k: "assertion" for k in declared_kinds},
        "owner_grant": {"actions": ["OPEN"], "placement": "OPEN",
                        "scope": {"counterparty": "OPEN",
                                  "kind": "OPEN", "boundary": board,
                                  "uses": "OPEN", "expiry": "OPEN"}}},
        bridge={"sector_profile": sector_profile})
    receipts.append(writer.submit(
        _env(board, owner, f"provision-{board}-genesis", genesis)))
    for agent in agents:
        receipts.append(writer.submit(_env(
            board, owner, f"provision-{board}-admit-{agent}",
            _act("admit", 8, {"member": agent,
                              "member_consent": True}))))
        receipts.append(writer.submit(_env(
            board, owner, f"provision-{board}-grant-{agent}",
            _act("grant", 12,
                 {"holder": agent, "actions": GRANT_ACTIONS,
                  "placement": "OPEN",
                  "scope": {"counterparty": "OPEN", "kind": "OPEN",
                            "boundary": board, "uses": "OPEN",
                            "expiry": "OPEN"}},
                 roles={"for": agent}))))
    for kind in declared_kinds:
        if kind not in qs._declared_kinds(writer, board):
            receipts.append(writer.submit(_env(
                board, owner, f"provision-{board}-define-{kind}",
                {"kind": "define_kind", "c": 18,
                 "data": {"kernel": {"name": kind,
                                     "unit": "assertion",
                                     "axes": None},
                          "bridge": {},
                          "provenance": {"source": "board-provision"}}})))
    status = ("accepted" if all(r["status"] == "accepted"
                                for r in receipts) else "partial")
    return {"status": status, "board": board, "owner": owner,
            "template": template,
            "declared_kinds": list(declared_kinds),
            "agents": list(agents), "grant_actions": GRANT_ACTIONS,
            "sector_profile": sector_profile, "receipts": receipts,
            "nature": gen2_adapter.board_nature(
                [{**rec["envelope"]["act"],
                  "actor": rec["envelope"].get("principal"),
                  "board": rec["envelope"].get("board")}
                 for rec in writer.board(board).acts()], board)}
