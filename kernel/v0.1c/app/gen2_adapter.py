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
import re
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

try:
    import namefold
except ImportError:  # package-style import in tests
    from . import namefold  # type: ignore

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
    # Closed vocabulary folds (§2.4); non-ASCII refuses 711, an
    # unknown word keeps the existing KeyError form refusal.
    return K.Phase[namefold.ascii_fold(str(v), "phase").upper()]


def _stratum(v):
    if isinstance(v, K.Stratum):
        return v
    if isinstance(v, int):
        return K.Stratum(v)
    return K.Stratum[namefold.ascii_fold(str(v), "stratum").upper()]


def _fold(value, what, folder=namefold.fold_name):
    """Fold a name-position string; empty/non-string values pass
    through untouched so the kernel's own form refusals (missing
    actor/board, wrong types) keep their codes."""
    if isinstance(value, str) and value:
        return folder(value, what)
    return value


def _open_or_fold(value, what, folder=namefold.fold_name):
    """Explicit-open position: typed OPEN, or its exact JSON spelling
    "OPEN", stays typed; "open" in any other case is the reserved
    name and refuses 711 rather than folding into a name."""
    if value is K.OPEN or value == "OPEN":
        return K.OPEN
    if isinstance(value, str) and namefold.ascii_fold(value, what) == "open":
        raise namefold.NameFoldError(
            f"{what} {value!r}: explicit-open is typed OPEN, "
            "never the name 'open'")
    return _fold(value, what, folder)


def _fold_scope(sc):
    if isinstance(sc, K.Scope):
        sc = {k: getattr(sc, k) for k in
              ("counterparty", "kind", "boundary", "uses", "expiry",
               "amount_limit", "amount_unit", "amount_kind")}
    if not isinstance(sc, dict):
        return sc
    out = dict(sc)
    if "counterparty" in out:
        out["counterparty"] = _open_or_fold(
            out["counterparty"], "scope counterparty",
            namefold.fold_boundary)
    if "kind" in out:
        out["kind"] = _open_or_fold(out["kind"], "scope kind")
    if "boundary" in out:
        out["boundary"] = _open_or_fold(
            out["boundary"], "scope boundary", namefold.fold_boundary)
    if "amount_kind" in out:
        out["amount_kind"] = _open_or_fold(out["amount_kind"],
                                           "scope amount kind")
    for field in ("uses", "expiry", "amount_limit"):
        if out.get(field) == "OPEN":
            out[field] = K.OPEN
        elif isinstance(out.get(field), str):
            _open_or_fold(out[field], f"scope {field}")
    # amount_unit is a unit value: exact, never folded.
    keys = ("counterparty", "kind", "boundary", "uses", "expiry")
    extra = {k: out[k] for k in ("amount_limit", "amount_unit",
                                 "amount_kind") if k in out}
    return K.Scope(*[out.get(k) for k in keys], **extra)


def _fold_grant_spec(spec):
    """Grant/owner-grant/initial-grant declaration dict: holder,
    actions and scope fold; placement levels fold; OPEN stays typed."""
    if not isinstance(spec, dict):
        return spec
    out = dict(spec)
    if "holder" in out:
        out["holder"] = _fold(out["holder"], "grant holder")
    if isinstance(out.get("actions"), (list, tuple, set, frozenset)):
        out["actions"] = {_open_or_fold(a, "grant action")
                          for a in out["actions"]}
    if "scope" in out:
        out["scope"] = _fold_scope(out["scope"])
    placement = out.get("placement")
    if placement is not None:
        if placement is K.OPEN or placement == "OPEN":
            out["placement"] = K.OPEN
        elif isinstance(placement, (list, tuple, set, frozenset)):
            out["placement"] = {_open_or_fold(x, "placement level")
                                for x in placement}
        elif isinstance(placement, str):
            out["placement"] = _open_or_fold(placement, "placement level")
    return out


# Kernel-bucket data fields by name position. Anything not listed
# (purpose/note text, quantities, digests, grant ids, units) is
# exact or text and passes through untouched.
_DATA_CORE = ("owner", "holder", "member", "auto_accept_member",
              "kind", "name", "parent", "successor", "sender_board",
              "horizon", "reason_relation", "suspension_mode", "pace",
              "offer_id", "key")
_DATA_BOUNDARY = ("boundary", "from_boundary", "to_boundary")


def _fold_data(data):
    if not isinstance(data, dict):
        return data
    out = dict(data)
    for field in _DATA_CORE:
        if field in out:
            out[field] = _fold(out[field], f"data {field}")
    for field in _DATA_BOUNDARY:
        if field in out:
            out[field] = _fold(out[field], f"data {field}",
                               namefold.fold_boundary)
    if isinstance(out.get("units"), dict):
        # Kind names fold; unit values are exact (kg is not KG).
        out["units"] = {_fold(k, "declared kind"): v
                        for k, v in out["units"].items()}
    if isinstance(out.get("placement"), dict):
        out["placement"] = {_fold(k, "placement kind"):
                            _fold(v, "placement level")
                            for k, v in out["placement"].items()}
    if isinstance(out.get("genealogy"), (list, tuple)):
        out["genealogy"] = [_fold(g, "genealogy name")
                            for g in out["genealogy"]]
    if isinstance(out.get("legs"), (list, tuple)):
        legs = []
        for leg in out["legs"]:
            if isinstance(leg, (list, tuple)) and leg:
                legs.append([_fold(leg[0], "leg kind"), *leg[1:]])
            else:
                legs.append(leg)
        out["legs"] = legs
    for field in ("disposition", "pending_disposition"):
        if isinstance(out.get(field), dict):
            # Keys are digests (exact); the how is closed vocabulary.
            out[field] = {k: _fold(v, "disposition")
                          for k, v in out[field].items()}
    if isinstance(out.get("axes"), dict):
        out["axes"] = {_fold(k, "axis name"):
                       _fold(v, "axis value") if isinstance(v, str) else v
                       for k, v in out["axes"].items()}
    if isinstance(out.get("category"), str):
        # Derived category code (op_/contra_ forms): fold A-Z only,
        # the category layer judges the value itself.
        out["category"] = namefold.ascii_fold(out["category"], "category")
    if isinstance(out.get("params"), dict):
        params = {}
        for k, v in out["params"].items():
            if isinstance(v, dict):
                v = {kk: (_fold(vv, "param type") if kk == "type"
                          else vv)  # param unit stays exact
                     for kk, vv in v.items()}
            params[_fold(k, "param name")] = v
        out["params"] = params
    fa = out.get("facet_assertion")
    if isinstance(fa, dict):
        fa = dict(fa)
        if "facet" in fa:
            fa["facet"] = _fold(fa["facet"], "facet name")
        if "value" in fa:
            fa["value"] = _fold(fa["value"], "facet value")
        out["facet_assertion"] = fa  # target_digest exact
    for field in ("claimed_pair", "pair"):
        if isinstance(out.get(field), dict):
            out[field] = {k: (namefold.ascii_fold(v, f"{field} {k}")
                              if k in ("class", "mode")
                              and isinstance(v, str) else v)
                          for k, v in out[field].items()}
    if isinstance(out.get("mode"), str):
        out["mode"] = _fold(out["mode"], "data mode")
    if "scope" in out or "actions" in out or "placement" in out:
        out = _fold_grant_spec(out)
    if "owner_grant" in out:
        out["owner_grant"] = _fold_grant_spec(out["owner_grant"])
    if isinstance(out.get("initial_grants"), (list, tuple)):
        out["initial_grants"] = [_fold_grant_spec(g)
                                 for g in out["initial_grants"]]
    if out.get("horizon_deadline") == "OPEN":
        out["horizon_deadline"] = K.OPEN
    elif isinstance(out.get("horizon_deadline"), str):
        _open_or_fold(out["horizon_deadline"], "horizon_deadline")
    return out


_ROLE_BOUNDARY = ("s", "o")
_ROLE_CORE = ("k", "src", "for", "holder", "member", "beneficiary",
              "noted_owner", "destination_owner", "to_owner", "owner",
              "boundary_owner")


def _fold_roles(roles):
    out = dict(roles)
    for field in _ROLE_BOUNDARY:
        if field in out:
            # Digest subject (facet-assertion s) is exact tier.
            if not (isinstance(out[field], str) and re.fullmatch(
                    r"(sha256:)?[0-9a-f]{64}", out[field])):
                out[field] = _fold(out[field], f"role {field}",
                                   namefold.fold_boundary)
    for field in _ROLE_CORE:
        if field in out:
            value = out[field]
            if isinstance(value, (list, tuple, set, frozenset)):
                out[field] = [_fold(v, f"role {field}") for v in value]
            else:
                out[field] = _fold(value, f"role {field}")
    m = out.get("m")
    if isinstance(m, dict) and "type" in m:
        m = dict(m)
        m["type"] = _fold(m["type"], "typed value type")
        if m["type"] == "enum":
            # Enum values are vocabulary names; text/digest/quantity
            # values stay exact.
            if "value" in m:
                m["value"] = _fold(m["value"], "enum value")
            if isinstance(m.get("values"), (list, tuple)):
                m["values"] = [_fold(v, "enum value")
                               for v in m["values"]]
        out["m"] = m
    return out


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
    bucket reaches the kernel; bridge/provenance stay in the envelope.

    The one parse funnel (§2.4): every name position folds A-Z and
    grammar-checks here, before judging and before canonical_act
    digests, so case twins are the same act. Outside-grammar names
    raise namefold.NameFoldError (711 clause 1); judge turns that
    into a refusal verdict. Units, digests, grant ids and text are
    exact and pass through untouched."""
    data = _raise(d.get("data") or {})
    if isinstance(data, dict) and set(data) <= {"kernel", "bridge", "provenance"}:
        data = dict(data.get("kernel") or {})
    data = _fold_data(data)
    verb = d.get("verb", d.get("coordinate", d.get("c")))
    if isinstance(verb, str) and verb:
        # Verb names fold; canonical form is the uppercase table name
        # (coordinate is identity, the name never reaches the digest).
        folded = namefold.ascii_fold(verb, "verb")
        if not namefold.CORE_RE.match(folded):
            raise namefold.NameFoldError(
                f"verb {verb!r} outside name grammar")
        verb = folded.upper()  # OPEN the verb is not 'open' the name
    roles = dict(d.get("roles") or
                 {r: d[r] for r in ("s", "o", "k", "m", "for", "src")
                  if r in d})
    return K.Act(
        kind=_fold(d.get("kind", "act"), "purpose kind"),
        actor=_fold(d.get("actor") or d.get("principal") or "", "actor"),
        board=_fold(d.get("board", ""), "board"),
        verb=verb,
        phase=_phase(d.get("phase", "instant")),
        stratum=_stratum(d.get("stratum", "enacted")),
        roles=_fold_roles(roles),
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
        if a.kind in ("genesis", "initiate") and isinstance(a.data, dict):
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
    try:
        candidate = act_from_dict(act)
        declared = _declared_kinds(log_acts, candidate.board)
    except namefold.NameFoldError as exc:
        return WriterVerdict(False, 711,
                             f"clause 1 — name law: {exc}", (), False)
    # Kind-declaration law (staged proposal): referencing an undeclared
    # kind refuses 712 in every phase and stratum, reported included.
    # Absence of declaration is not a wildcard.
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
        # Canonical digest is the one identity (spec 10.1b): target
        # must name a recorded act by canonical digest, tagged.
        known = {"sha256:" + K.act_digest(
            raw if isinstance(raw, K.Act) else act_from_dict(raw))
            for raw in log_acts}
        if fa.get("target_digest") not in known:
            return WriterVerdict(False, 603,
                "facet law: target digest names no recorded act", (), False)
        candidate.cites = (fa["target_digest"].removeprefix("sha256:"),)
    # Citations name canonical digest, tagged or bare (spec 10.1b);
    # no translation: kernel history identity is canonical.
    if candidate.cites:
        candidate.cites = tuple(c.removeprefix("sha256:")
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
        try:
            a = raw if isinstance(raw, K.Act) else act_from_dict(raw)
        except namefold.NameFoldError as exc:
            rows.append({
                "position": i + 1, "coordinate": None, "verb": "REFUSED",
                "phase": "instant", "stratum": "enacted",
                "actor": "", "board": "", "slot_line": str(exc),
                "roles": {}, "grant": None, "verdict": "REFUSED 711",
                "accepted": False, "code": 711,
                "clause": "clause 1 — name law", "detail": str(exc),
                "digest": None, "law": LAW["law"]})
            continue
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
    board = namefold.fold_name(board, "board")
    owner = namefold.fold_name(owner, "owner")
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
    board = namefold.fold_name(board, "board")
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
    board_name = namefold.fold_name(board_name, "board")
    state = derived_state(log_acts)
    genesis = {}
    for raw in log_acts:
        a = raw if isinstance(raw, K.Act) else act_from_dict(raw)
        if a.kind in ("genesis", "initiate") and a.board == board_name:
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


FACET_VOCAB = namefold.FACET_VOCAB  # single source, see namefold
FACET_KIND = "facet-assertion"


def facet_assertion_act(board, actor, target_digest, facet, value):
    """Facet assertion act: NOTE citing a recorded act by digest,
    kind facet-assertion (must be declared on the board first).
    Assertion is a later act; the target act never changes.
    Subject s is the capture digest itself, cited by this act
    (facet/subject-citation binding; s=actor refuses 712)."""
    return {"kind": "act", "c": 74, "phase": "instant",
            "stratum": "reported", "actor": actor, "board": board,
            "s": target_digest, "o": board, "k": FACET_KIND,
            "m": {"type": "text", "value": f"{facet}={value}"},
            "src": "facet-assertion", "cites": [target_digest.removeprefix("sha256:")],
            "data": {"kernel": {"facet_assertion": {
                "target_digest": target_digest, "facet": facet,
                "value": value}},
                     "bridge": {}, "provenance": {"source": "facet"}}}


_facet_assertion_act_unfolded = facet_assertion_act


def facet_assertion_act(board, actor, target_digest, facet, value):
    """Case-folding wrapper (§2.4): names fold before the act is
    built; target_digest is exact tier, never folded."""
    return _facet_assertion_act_unfolded(
        namefold.fold_name(board, "board"),
        namefold.fold_name(actor, "actor"),
        target_digest,
        namefold.fold_name(facet, "facet name"),
        namefold.fold_name(value, "facet value"))
