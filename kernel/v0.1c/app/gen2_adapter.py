#!/usr/bin/env python3
"""Gen-spec-2 kernel adapter for the working Reader (kernel/v0.1c/app canvas)
and the Writer boundary (~/workspace/reader-writer-lane).

Two faces, one law:
- judge(act_dict, log_acts) -> WriterVerdict   (Writer lane contract)
- row_model(acts) -> [row, ...]                (canvas row contract:
  position / stamp fields / slot line / verdict / expansion payload)

Kernel source is pinned, not vendored: set STREAM_KERNEL_PATH to the
reference-pack kernel directory on current main once the working clone
lands; default is the staged holes-fix pack (same law, PR #147 lineage).
The adapter never invents verdicts: every acceptance/refusal is the
reference kernel's, replayed from the log acts each call (fold, no
stored state). Refusals are first-class rows.
"""
from __future__ import annotations

import copy
import hashlib
import dataclasses
import os
import sys
from pathlib import Path

_DEFAULT = (Path(__file__).resolve().parents[3] / "design"
            / "gen-spec-2-reference-pack/kernel")
KERNEL_PATH = Path(os.environ.get("STREAM_KERNEL_PATH", _DEFAULT))
sys.path.insert(0, str(KERNEL_PATH.parent))
sys.path.insert(0, str(KERNEL_PATH))

import kernel as K  # noqa: E402  (reference-pack kernel.py)

# Category layer: define_kind/post_pair compile via bridge and commit
# under grant instead of refusing 712 in the plain kernel. Loaded as a
# synthetic package so its relative imports resolve against kernel.py.
import importlib.util as _ilu  # noqa: E402
import types as _types  # noqa: E402
_pkg = _types.ModuleType("stream_kernel_pkg")
_pkg.__path__ = [str(KERNEL_PATH)]
sys.modules.setdefault("stream_kernel_pkg", _pkg)
sys.modules["stream_kernel_pkg.kernel"] = K
for _name in ("category", "category_kernel"):
    _spec = _ilu.spec_from_file_location(
        f"stream_kernel_pkg.{_name}", KERNEL_PATH / f"{_name}.py")
    _mod = _ilu.module_from_spec(_spec)
    sys.modules[f"stream_kernel_pkg.{_name}"] = _mod
    _spec.loader.exec_module(_mod)
CategoryKernel = sys.modules["stream_kernel_pkg.category_kernel"].CategoryKernel

LAW = {"law": "gen-spec-2", "kernel_path": str(KERNEL_PATH),
       "kernel_file": "kernel.py"}


@dataclasses.dataclass(frozen=True)
class WriterVerdict:
    accepted: bool
    code: int | None = None
    reason: str = ""
    effects: tuple = ()
    noop: bool = False


def _phase(v):
    if isinstance(v, K.Phase):
        return v
    if isinstance(v, int):
        return K.Phase(v)
    return K.Phase[str(v).upper()]


def _stratum(v):
    if isinstance(v, K.Stratum):
        return v
    if isinstance(v, int):
        return K.Stratum(v)
    return K.Stratum[str(v).upper()]


def _raise(obj):
    """Inverse of kernel canonical lowering: {"$open": true} -> OPEN,
    {"$absence": ...} -> Absence. Lets canonical act bytes re-enter
    the kernel (Assemble journal import)."""
    if isinstance(obj, dict):
        if obj == {"$open": True}:
            return K.OPEN
        if set(obj) == {"$absence", "filler", "expires"}:
            return K.Absence(obj["$absence"], obj["filler"], obj["expires"])
        return {k: _raise(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_raise(v) for v in obj]
    return obj


def act_from_dict(d: dict) -> K.Act:
    """Envelope act dict -> kernel Act. data buckets: only the kernel
    bucket reaches the kernel; bridge/provenance stay in the envelope."""
    data = _raise(d.get("data") or {})
    if isinstance(data, dict) and set(data) <= {"kernel", "bridge", "provenance"}:
        data = dict(data.get("kernel") or {})
    if isinstance(data, dict) and isinstance(data.get("scope"), dict):
        data = dict(data)
        sc = data["scope"]
        data["scope"] = K.Scope(*[K.OPEN if sc.get(k) in ("OPEN", K.OPEN) else sc.get(k)
                                  for k in ("counterparty", "kind", "boundary",
                                            "uses", "expiry")])
        if isinstance(data.get("actions"), list):
            data["actions"] = set(data["actions"])
        if data.get("placement") in ("OPEN", K.OPEN):
            data["placement"] = K.OPEN
    if d.get("kind") == "genesis" and isinstance(data, dict):
        data = dict(data)
        if data.get("horizon_deadline") in ("OPEN", K.OPEN):
            data["horizon_deadline"] = K.OPEN
        og = data.get("owner_grant")
        if isinstance(og, dict):
            og = dict(og)
            og["actions"] = {K.OPEN if a in ("OPEN", K.OPEN) else a
                             for a in og.get("actions", [])}
            sc = og.get("scope")
            if isinstance(sc, dict):
                og["scope"] = K.Scope(*[K.OPEN if sc.get(k) in ("OPEN", K.OPEN)
                                        else sc.get(k) for k in
                                        ("counterparty", "kind", "boundary",
                                         "uses", "expiry")])
            if og.get("placement") in ("OPEN", K.OPEN):
                og["placement"] = K.OPEN
            data["owner_grant"] = og
    return K.Act(
        kind=d.get("kind", "act"),
        actor=d.get("actor") or d.get("principal") or "",
        board=d.get("board", ""),
        verb=d.get("verb", d.get("coordinate", d.get("c"))),
        phase=_phase(d.get("phase", "instant")),
        stratum=_stratum(d.get("stratum", "enacted")),
        roles=dict(d.get("roles") or
                   {r: d[r] for r in ("s", "o", "k", "m", "for", "src")
                    if r in d}),
        grant_id=d.get("grant_id", d.get("grant")),
        cites=tuple(d.get("cites") or ()),
        declared_o=d.get("declared_o"),
        reason=d.get("reason"),
        data=copy.deepcopy(data),
    )


def _replay(log_acts):
    acts = [a if isinstance(a, K.Act) else act_from_dict(a) for a in log_acts]
    return CategoryKernel.replay(acts, mode="enforced")


def _declared_kinds(log_acts, board):
    """Kinds declared on a board: genesis units + define_kind acts.
    Declaration is log-bound; nothing is declared by implication."""
    declared = set()
    for raw in log_acts:
        a = raw if isinstance(raw, K.Act) else act_from_dict(raw)
        if a.board != board:
            continue
        if a.kind == "genesis" and isinstance(a.data, dict):
            declared |= set((a.data.get("units") or {}).keys())
        if a.kind == "define_kind" and isinstance(a.data, dict):
            if a.data.get("name"):
                declared.add(a.data["name"])
    return declared


def _kind_references(act):
    """Kind names an act references: roles.k, post/reserve data.kind,
    post_pair legs. define_kind declares, it does not reference."""
    refs = []
    if act.kind == "define_kind":
        return refs
    k = (act.roles or {}).get("k")
    if isinstance(k, str) and k:
        refs.append(k)
    if isinstance(act.data, dict):
        if isinstance(act.data.get("kind"), str) and act.data["kind"]:
            refs.append(act.data["kind"])
        for leg in act.data.get("legs") or []:
            if isinstance(leg, (list, tuple)) and leg:
                refs.append(leg[0])
    return refs


def judge(act: dict, log_acts: list) -> WriterVerdict:
    """Writer contract: pure, deterministic, called at preview and confirm.
    Replays the log, then judges the candidate on the folded state."""
    candidate = act_from_dict(act)
    # Kind-declaration law (staged proposal): referencing an undeclared
    # kind refuses 712 in every phase and stratum, reported included.
    # Absence of declaration is not a wildcard.
    declared = _declared_kinds(log_acts, candidate.board)
    for ref in _kind_references(candidate):
        if ref not in declared:
            return WriterVerdict(
                False, 712,
                f"category law: undeclared kind {ref!r} on board "
                f"{candidate.board!r}; declare it at genesis units or "
                f"by define_kind under grant", (), False)
    # Facet assertion law (staged): declared facet vocabulary, target
    # digest must name a recorded act in this log.
    fa = (candidate.data or {}).get("facet_assertion")         if isinstance(candidate.data, dict) else None
    if fa is not None:
        facet, value = fa.get("facet"), fa.get("value")
        if facet not in FACET_VOCAB:
            return WriterVerdict(False, 712,
                f"facet law: undeclared facet {facet!r}", (), False)
        vocab = FACET_VOCAB[facet]
        if vocab is not None and value not in vocab:
            return WriterVerdict(False, 712,
                f"facet law: {facet}={value!r} not in vocabulary", (), False)
        # Receipt identity is canonical digest; kernel citation
        # identity is history act_digest. Map between them by replay.
        replayed = _replay(log_acts)
        mapping = {}
        for raw, hist in zip(log_acts, replayed.history):
            a = raw if isinstance(raw, K.Act) else act_from_dict(raw)
            mapping["sha256:" + K.act_digest(a)] = K.act_digest(hist)
            mapping["sha256:" + K.act_digest(hist)] = K.act_digest(hist)
        if fa.get("target_digest") not in mapping:
            return WriterVerdict(False, 603,
                "facet law: target digest names no recorded act", (), False)
        candidate.cites = (mapping[fa["target_digest"]],)
    # Canonical digest wins (owner decision 2026-12-19): citations may
    # name acts by canonical/receipt digest, tagged or bare; translate
    # to kernel history identity for resolution only. Identity outside
    # the kernel is canonical everywhere.
    if candidate.cites:
        replayed = _replay(log_acts)
        mapping = {}
        for raw, hist in zip(log_acts, replayed.history):
            a = raw if isinstance(raw, K.Act) else act_from_dict(raw)
            mapping[K.act_digest(a)] = K.act_digest(hist)
            mapping[K.act_digest(hist)] = K.act_digest(hist)
        candidate.cites = tuple(
            mapping.get(c.removeprefix("sha256:"), c)
            for c in candidate.cites)
    k = _replay(log_acts)
    v = k.apply(candidate)
    effects = ()
    if v.accepted and not v.noop:
        effects = (f"history {len(k.history)} acts",
                   f"digest {k.history_digest()[:19]}…")
    return WriterVerdict(v.accepted, v.code,
                         (v.clause + (" — " + v.detail if v.detail else "")).strip(),
                         effects, v.noop)


def slot_line(a: K.Act) -> str:
    r = a.roles
    rel = None
    c = K.compiled_coordinate(a)
    if c is not None:
        rel = ("in", "is", "may", "to")[K.coord_of(c).r]
    if a.kind == "genesis":
        return f"board {a.board} · owner {a.data.get('owner', a.actor)}"
    s, o, kk, m = r.get("s"), r.get("o"), r.get("k"), r.get("m")
    if isinstance(m, dict):
        m = None if m.get("type") == "void" else m.get("value")
    if rel == "to":
        return f"{s} → {o} · {m} {kk or ''}".strip()
    if rel == "in":
        return f"{s} ∈ {o}"
    if rel == "may":
        return f"{r.get('for') or s or '?'} may act over {o or a.board}"
    if rel == "is":
        return f"{s} · {kk or o}" + (f" = {m}" if m is not None else "")
    return " · ".join(str(x) for x in (s, o, kk, m) if x is not None)


def row_model(log_acts: list) -> list[dict]:
    """Canvas rows by replay: each act judged in order on folded state.
    Refused acts remain rows with code+clause; nothing is dropped."""
    k = K.Kernel()
    rows = []
    for i, raw in enumerate(log_acts):
        a = raw if isinstance(raw, K.Act) else act_from_dict(raw)
        v = k.apply(copy.deepcopy(a))
        c = K.compiled_coordinate(a)
        rows.append({
            "position": i + 1,
            "coordinate": c,
            "verb": K.verb_at(c) if c is not None else a.kind.upper(),
            "phase": a.phase.name.lower(),
            "stratum": a.stratum.name.lower(),
            "actor": a.actor, "board": a.board,
            "slot_line": slot_line(a),
            "roles": a.roles, "grant": a.grant_id,
            "verdict": ("committed" if v.accepted and not v.noop else
                        "duplicate · noop" if v.noop else
                        f"REFUSED {v.code}"),
            "accepted": v.accepted, "code": v.code,
            "clause": v.clause, "detail": v.detail,
            "digest": K.act_digest(a),
            "law": LAW["law"],
        })
    return rows


def derived_state(log_acts: list) -> dict:
    """Fold-derived, disposable: books, grants, members per board."""
    k = _replay(log_acts)
    return {
        "law": LAW,
        "history_acts": len(k.history),
        "history_digest": k.history_digest(),
        "boards": {bid: {"owner": b.owner, "state": b.state,
                         "members": sorted(b.members),
                         "books": {f"{bd}|{kind}": bal
                                   for (bd, kind), bal in sorted(b.books.items())}}
                   for bid, b in sorted(k.boards.items())},
        "grants": {gid: {"holder": g.holder, "live": g.live,
                         "uses_left": getattr(g, "uses_left", None)}
                   for gid, g in sorted(k.grants.items())},
    }


def demo_acts() -> list:
    """Seven-act demonstration log for the canvas gen-spec-2 treatment:
    genesis, secondary QUESTION refused 600, missing-role GRANT refused
    704, sample CREATE accepted posting nothing. Judged live by row_model;
    nothing here is stored."""
    genesis = {"kind": "genesis", "actor": "root", "board": "plant",
               "data": {"kernel": {
                   "horizon": "standing-review", "reason_relation": "serves",
                   "purpose": "run brackets", "pace": "per-shift",
                   "suspension_mode": "holding", "owner": "root",
                   "horizon_deadline": K.OPEN,
                   "owner_grant": {"actions": {K.OPEN},
                                   "scope": K.Scope(K.OPEN, K.OPEN, "plant",
                                                    K.OPEN, K.OPEN),
                                   "placement": K.OPEN}}}}
    return [genesis,
            {"verb": "QUESTION", "actor": "root", "board": "plant",
             "stratum": "reported",
             "roles": {"s": "ada", "o": "plant", "src": "note",
                       "m": {"type": "void"}}},
            {"verb": "GRANT", "actor": "root", "board": "plant",
             "roles": {"s": "ada"}},
            {"verb": "CREATE", "actor": "root", "board": "plant",
             "phase": "sample",
             "roles": {"s": "steel-bar-4140", "o": "plant",
                       "m": {"type": "void"}}}]


def acts_from_view(records, board="plant", owner="root"):
    """Map decoded v0.1c view records to gen-spec-2 act dicts for rejudging.
    Lossy by declaration: register identities become names, quantities
    become numbers, F bit becomes reported stratum, genesis becomes a
    gen-spec-2 opening. The point is divergence made visible, not a
    claim the legacy log was written under gen-spec-2."""
    acts, legacy = [], []
    for r in records:
        if r.get("control"):
            continue
        legacy.append({"position": r["pos"], "verdict": r.get("verdict")})
        if r["pos"] == 1:
            g = demo_acts()[0]
            g["board"] = board
            g["actor"] = owner
            g["data"]["kernel"]["owner"] = owner
            g["data"]["kernel"]["owner_grant"]["scope"] = K.Scope(
                K.OPEN, K.OPEN, board, K.OPEN, K.OPEN)
            acts.append(g)
            continue
        roles = {}
        for key in ("s", "o", "k"):
            if r.get(key) is not None:
                roles[key] = str(r[key])
        if r.get("quantity"):
            roles["m"] = {"type": "quantity",
                          "value": int(r["quantity"]["steps"])}
        elif r.get("m") is not None:
            try:
                roles["m"] = {"type": "ordinal", "value": int(r["m"])}
            except (TypeError, ValueError):
                roles["m"] = {"type": "text", "value": str(r["m"])}
        acts.append({"c": r["c"], "phase": r.get("phase", "instant"),
                     "stratum": "reported" if r["c"] & 64 else "enacted",
                     "actor": str(r.get("rec") or owner), "board": board,
                     "roles": roles})
    return acts, legacy


def rejudge_view(records, board="plant", owner="root"):
    acts, legacy = acts_from_view(records, board, owner)
    rows = row_model(acts)
    for row, leg in zip(rows, legacy):
        row["legacy_position"] = leg["position"]
        row["legacy_verdict"] = leg["verdict"]
        row["diverges"] = bool(leg["verdict"] == "accepted") != row["accepted"]
    return rows


def grant_demo_envelopes(board="babb-work"):
    """Grant-carrying demo sequence as Writer envelopes: genesis (unit
    declared), admit ada, grant post+issue, post 24 kg, post 30 kg.
    Books fold to +54 / -54. Idempotent request keys: reseeding returns
    the same receipts."""
    def env(key, act, principal="root"):
        return {"request_key": key, "board": board, "principal": principal,
                "recorder": principal, "operator_stance": "operator",
                "scope_pin": {"board": board, "service": "reader-compose"},
                "bridge": {"id": "bridge/reader-compose/1"},
                "facets": {"topic": "steel", "sensitivity": "internal"},
                "act": act}
    def act(kind, kernel, **kw):
        return {"kind": kind,
                "c": {"genesis": 0, "admit": 8, "grant": 12, "post": 14}[kind], "data": {"kernel": kernel, "bridge": {},
                                       "provenance": {"source": "grant-demo"}},
                **kw}
    genesis = act("genesis", {
        "horizon": "standing-review", "reason_relation": "serves",
        "purpose": "work", "pace": "daily", "suspension_mode": "holding",
        "owner": "root", "horizon_deadline": "OPEN",
        "units": {"steel-bar-4140": "kg"},
        "owner_grant": {"actions": ["OPEN"], "placement": "OPEN",
                        "scope": {"counterparty": "OPEN", "kind": "OPEN",
                                  "boundary": board, "uses": "OPEN",
                                  "expiry": "OPEN"}}})
    admit = act("admit", {"member": "ada", "member_consent": True})
    grant = act("grant", {"holder": "ada", "actions": ["post", "issue"],
                          "placement": "OPEN",
                          "scope": {"counterparty": "OPEN", "kind": "OPEN",
                                    "boundary": board, "uses": 10,
                                    "expiry": "OPEN"}},
                roles={"for": "ada"})
    def post(qty):
        return act("post", {"from_boundary": "outside:steel",
                            "to_boundary": board, "kind": "steel-bar-4140",
                            "quantity": qty, "unit": "kg"})
    return [env("demo-genesis", genesis), env("demo-admit-ada", admit),
            env("demo-grant-ada", grant),
            env("demo-post-24", post(24), "ada"),
            env("demo-post-30", post(30), "ada")]


def canonical_act(act_dict: dict) -> tuple[bytes, str]:
    """Canonical act serialization, the one act identity everywhere
    (owner decision 2026-12-19: canonical digest wins). Kernel history
    digest is a replay artefact (derived fields, filled grant_id) and
    never act identity outside the kernel. The kernel's canonical form
    (sorted keys, tight separators, OPEN/Absence lowered, idempotent_retry
    excluded from identity), UTF-8 bytes, and its sha256:-tagged digest.
    This is the byte identity citations and the log chain bind to."""
    act = act_from_dict(act_dict)
    data = K.canonical_bytes(act.canonical())
    return data, "sha256:" + hashlib.sha256(data).hexdigest()


def board_nature(log_acts: list, board_name: str) -> dict:
    """Board nature/scope card, derived by replay: purpose, horizon,
    pace and units declared at genesis; owner, members, grants and
    books folded from the log. Disposable view, labelled derived."""
    state = derived_state(log_acts)
    genesis = {}
    for raw in log_acts:
        a = raw if isinstance(raw, K.Act) else act_from_dict(raw)
        if a.kind == "genesis" and a.board == board_name:
            genesis = a.data if isinstance(a.data, dict) else {}
            break
    board = state["boards"].get(board_name, {})
    return {
        "law": LAW, "derived": True, "board": board_name,
        "purpose": genesis.get("purpose"),
        "horizon": genesis.get("horizon"),
        "reason_relation": genesis.get("reason_relation"),
        "pace": genesis.get("pace"),
        "suspension_mode": genesis.get("suspension_mode"),
        "units": genesis.get("units", {}),
        "declared_kinds": sorted(_declared_kinds(log_acts, board_name)),
        "owner": board.get("owner"), "state": board.get("state"),
        "members": board.get("members", []),
        "books": board.get("books", {}),
        "grants": state["grants"],
        "history_acts": state["history_acts"],
        "history_digest": state["history_digest"],
    }


FACET_VOCAB = {
    "topic": None,      # open, declared per board later
    "service": None,
    "sensitivity": {"public", "internal", "private"},
}
FACET_KIND = "facet-assertion"


def facet_assertion_act(board, actor, target_digest, facet, value):
    """Facet assertion act: NOTE citing a recorded act by digest,
    kind facet-assertion (must be declared on the board first).
    Assertion is a later act; the target act never changes."""
    return {"kind": "act", "c": 74, "phase": "instant",
            "stratum": "reported", "actor": actor, "board": board,
            "s": actor, "o": board, "k": FACET_KIND,
            "m": {"type": "text", "value": f"{facet}={value}"},
            "src": "facet-assertion", "cites": [target_digest.removeprefix("sha256:")],
            "data": {"kernel": {"facet_assertion": {
                "target_digest": target_digest, "facet": facet,
                "value": value}},
                     "bridge": {}, "provenance": {"source": "facet"}}}
