"""Viewer authorization boundary for raw Writer reads.

The transport token (STREAM_READER_TOKEN in the app server,
STREAM_WRITER_TOKEN falling back to STREAM_READER_TOKEN in the
standalone Writer service) proves only that the caller holds the
shared local token. It does not name a viewer. Private material
needs more: an authenticated viewer who is the board owner.

Rules (Morgen, 2026-12-19):
- Private text is hidden in rows; topic/service facets are hidden
  when sensitivity is private.
- Reveal is owner-only and authenticated: a Bonjour signed identity
  claim, verified against STREAM_BONJOUR_TRUSTED_KEYS, whose
  operator and principal are both the board owner. A named agent
  inside that operator's scope may present the claim (the operator
  key is the accountability root, as in bonjour_identity); the
  verified author of the stored act is never a substitute for an
  authenticated viewer.
- Missing sensitivity on material/text-bearing records is private.
  Structural acts carrying no text or material (genesis, admit,
  grant, define_kind) without a sensitivity facet stay internal:
  they are already behind the transport token and carry no private
  material to reveal. A facet-assertion act is as private as the
  act it cites, so topic/service values cannot leak around a
  private capture.
- Label-only and unverified-import viewers never reveal. A viewer
  label with no signed claim, a claim that fails verification, and
  a verified non-owner are three distinct refusals.
- Public/internal material keeps its existing token-gated
  behaviour; no viewer claim is required for it.

Viewer presentation: the request body carries ``viewer_envelope``,
an envelope-shaped object signed by Bonjour exactly like a
submission envelope (bonjour_identity.make_claim), whose bridge
bucket binds the reveal to one route and target:

    {"request_key": ..., "board": ..., "principal": <owner>,
     "recorder": ..., "operator_stance": ...,
     "scope_pin": {"board": ..., "service": "writer"},
     "bridge": {"id": "bridge/viewer-reveal/1"},
     "facets": {"service": "writer", "sensitivity": "private"},
     "act": {... "data": {"kernel": {},
              "bridge": {"reveal": {"route": "cas-read",
                                    "digest": "sha256:..."}},
              "provenance": {...}}},
     "identity": <signed claim>}

``make_viewer_envelope`` builds the unsigned form for a Bonjour
client to sign. The binding stops a claim signed for one target
being replayed against another route, board, digest, or receipt.

Refusals are honest and distinct, and carry no private text, topic,
service, or material digest beyond what the caller already sent:
401 viewer-unauthenticated (no viewer presented), 403
viewer-label-only, 403 viewer-unverified, 403
viewer-binding-mismatch, 403 viewer-not-owner, 403
private-owner-unresolved (private material whose board owner
cannot be established, e.g. an unreferenced CAS object: missing
sensitivity is private and there is no owner to reveal to).
"""
from __future__ import annotations

import pathlib

try:
    import bonjour_identity
    import namefold
    import writer_boundary
except ImportError:  # package-style import in tests
    from . import bonjour_identity  # type: ignore
    from . import namefold  # type: ignore
    from . import writer_boundary  # type: ignore

RANK = {"public": 0, "internal": 1, "private": 2}
REVEAL_BRIDGE_ID = "bridge/viewer-reveal/1"
HIDDEN_WHEN_PRIVATE = ("topic", "service", "facets", "facet_history")


class ViewerRefusal(Exception):
    """A named viewer-authorization refusal: HTTP status + reason."""

    def __init__(self, status: int, reason: str):
        super().__init__(reason)
        self.status = status
        self.reason = reason

    def body(self) -> dict:
        return {"error": "private reveal refused", "reason": self.reason,
                "reveal": {"allowed": False, "reason": self.reason}}


def _fold(value, what):
    return namefold.try_fold(lambda v: namefold.fold_name(v, what), value)


def board_owner(records) -> str | None:
    """Genesis owner of a board, folded; None when unresolvable."""
    for rec in records:
        env = rec.get("envelope") or {}
        act = env.get("act") or {}
        if _fold(act.get("kind"), "kind") in ("genesis", "initiate"):
            kernel = (act.get("data") or {}).get("kernel") or {}
            owner = kernel.get("owner") or env.get("principal")
            folded = _fold(owner, "owner")
            return folded if isinstance(folded, str) and folded else None
    return None


def _authentication(rec) -> dict:
    env = rec.get("envelope") or {}
    return rec.get("identity_verification") or {
        "status": "unverified-import" if env.get("identity")
        else "label-only"}


def _capture(rec) -> dict | None:
    act = (rec.get("envelope") or {}).get("act") or {}
    bridge = (act.get("data") or {}).get("bridge") or {}
    for key in ("note", "question"):
        if isinstance(bridge.get(key), dict):
            return bridge[key]
    return None


def _facet_assertion(rec) -> dict | None:
    act = (rec.get("envelope") or {}).get("act") or {}
    kernel = (act.get("data") or {}).get("kernel") or {}
    fa = kernel.get("facet_assertion")
    return fa if isinstance(fa, dict) else None


def _carries_material(rec) -> bool:
    env = rec.get("envelope") or {}
    if env.get("material"):
        return True
    capture = _capture(rec)
    if capture is not None:
        return True
    act = env.get("act") or {}
    m = act.get("m")
    return isinstance(m, dict) and isinstance(m.get("value"), str) \
        and m["value"].startswith("sha256:")


def _explicit_sensitivity(rec) -> str | None:
    capture = _capture(rec)
    if capture is not None and capture.get("sensitivity") is not None:
        value = _fold(capture.get("sensitivity"), "sensitivity")
        return value if value in RANK else "private"
    facets = (rec.get("envelope") or {}).get("facets") or {}
    if facets.get("sensitivity") is not None:
        value = _fold(facets.get("sensitivity"), "sensitivity")
        return value if value in RANK else "private"
    return None


def record_sensitivity(records, rec, owner=None, _depth=0) -> str:
    """Effective sensitivity of one log record.

    Captured/explicit value first; facet assertions may raise it
    freely, but a lowering counts only from a verified assertion by
    the board owner or the capturing principal (branch act_views
    semantics), so an unverified-import or label-only assertion
    cannot declassify private material. The claimed envelope
    principal is not enough on its own: the verified Bonjour
    *operator* must match it too, or anyone holding any trusted key
    could declassify by simply naming the owner as the envelope's
    principal. Missing sensitivity on a material/text-bearing record
    is private; a facet act inherits its target's privacy.
    """
    if owner is None:
        owner = board_owner(records)
    level = _explicit_sensitivity(rec)
    if level is None:
        level = "private" if _carries_material(rec) else "internal"
    capturer = _fold((rec.get("envelope") or {}).get("principal"),
                     "principal")
    for other in records:
        fa = _facet_assertion(other)
        if not fa or fa.get("target_digest") != rec.get("act_digest"):
            continue
        if _fold(fa.get("facet"), "facet name") != "sensitivity":
            continue
        value = _fold(fa.get("value"), "sensitivity")
        if value not in RANK:
            continue
        assertor = _fold((other.get("envelope") or {}).get("principal"),
                         "principal")
        auth = _authentication(other)
        trusted = auth.get("status") == "verified" \
            and auth.get("operator") == assertor \
            and assertor in (owner, capturer)
        if RANK[value] > RANK[level] or (trusted
                                         and RANK[value] < RANK[level]):
            level = value
    fa = _facet_assertion(rec)
    if fa and _depth == 0:
        target = next((r for r in records
                       if r.get("act_digest") == fa.get("target_digest")),
                      None)
        if target is not None and record_sensitivity(
                records, target, owner, _depth=1) == "private":
            return "private"
    return level


def sensitivity_by_digest(records, owner=None) -> dict:
    if owner is None:
        owner = board_owner(records)
    return {rec.get("act_digest"): record_sensitivity(records, rec, owner)
            for rec in records}


def board_is_private(records, owner=None) -> bool:
    if owner is None:
        owner = board_owner(records)
    return any(record_sensitivity(records, rec, owner) == "private"
               for rec in records)


def redact_item(item: dict, sensitivity: str) -> dict:
    """Hidden-row form: no text, topic, service, facets, or material
    digest when private. Byte count and media type stay."""
    if sensitivity != "private":
        return item
    out = {k: v for k, v in item.items()
           if k not in HIDDEN_WHEN_PRIVATE and k != "captured_sensitivity"}
    out["sensitivity"] = "private"
    if "text" in out:
        out["text"] = None
    if out.get("material"):
        out["material"] = {k: v for k, v in out["material"].items()
                           if k in ("bytes", "media_type")}
    out["facets_hidden"] = True
    return out


def redact_rows(rows, records, owner=None) -> list:
    """Canvas rows with private slot lines withheld. Position, verb,
    verdict, and act digest (already exposed) stay; the slot line
    and roles, which carry material digests and facet values, do
    not."""
    if owner is None:
        owner = board_owner(records)
    by_position = {rec.get("position"): rec for rec in records}
    out = []
    for row in rows:
        rec = by_position.get(row.get("position"))
        if rec is not None and record_sensitivity(
                records, rec, owner) == "private":
            row = {**row, "slot_line": "private · withheld",
                   "roles": {}, "grant": None, "withheld": True}
        out.append(row)
    return out


def make_viewer_envelope(board, principal, route, target,
                         request_key="viewer-reveal", recorder=None,
                         operator_stance="operator") -> dict:
    """Unsigned viewer envelope for Bonjour to sign with
    bonjour_identity.make_claim (operator = board owner)."""
    board = namefold.fold_name(board, "board")
    principal = namefold.fold_name(principal, "principal")
    return {
        "request_key": namefold.fold_request_key(request_key),
        "board": board, "principal": principal,
        "recorder": namefold.fold_name(recorder or principal, "recorder"),
        "operator_stance": namefold.fold_name(operator_stance,
                                              "operator_stance"),
        "scope_pin": {"board": board, "service": "writer"},
        "bridge": {"id": REVEAL_BRIDGE_ID},
        "facets": {"service": "writer", "sensitivity": "private"},
        "act": {"kind": "act", "c": 74, "phase": "instant",
                "stratum": "reported", "s": principal, "o": board,
                "src": "viewer-reveal",
                "data": {"kernel": {},
                         "bridge": {"reveal": {"route": route, **target}},
                         "provenance": {"source": "viewer-auth"}}},
    }


def _viewer_envelope(body) -> dict | None:
    if not isinstance(body, dict):
        return None
    env = body.get("viewer_envelope")
    if isinstance(env, dict):
        return env
    viewer = body.get("viewer")
    if isinstance(viewer, dict):
        # Label-only presentation: a named viewer with no signed
        # claim. Returned as an envelope without identity so the
        # refusal names it label-only, never authenticated.
        return {"principal": viewer.get("principal"),
                "board": viewer.get("board")}
    return None


def authorize_private(writer, body, owners, route, target) -> dict:
    """Require an authenticated owner viewer for private material.

    ``owners`` is the set of board owners whose private material is
    in scope; the viewer must be every one of them (a digest private
    on two boards with different owners reveals to neither). Returns
    the verified authentication record, or raises ViewerRefusal.
    """
    owners = set(owners)
    if not owners or None in owners:
        raise ViewerRefusal(403, "private-owner-unresolved")
    env = _viewer_envelope(body)
    if env is None:
        raise ViewerRefusal(401, "viewer-unauthenticated")
    if not env.get("identity"):
        raise ViewerRefusal(403, "viewer-label-only")
    try:
        authentication = writer_boundary.validate_envelope(
            env, writer.trusted_identity_keys, now=writer._now())
    except writer_boundary.EnvelopeError:
        raise ViewerRefusal(403, "viewer-unverified") from None
    if authentication.get("status") != "verified":
        raise ViewerRefusal(403, "viewer-unverified")
    act = env.get("act") or {}
    bridge = (act.get("data") or {}).get("bridge") or {}
    reveal = bridge.get("reveal") or {}
    expected = {"route": route, **target}
    if reveal != expected:
        raise ViewerRefusal(403, "viewer-binding-mismatch")
    if "board" in target and _fold(env.get("board"), "board") != \
            _fold(target["board"], "board"):
        raise ViewerRefusal(403, "viewer-binding-mismatch")
    operator = authentication.get("operator")
    principal = _fold(env.get("principal"), "principal")
    if owners != {operator} or principal != operator:
        raise ViewerRefusal(403, "viewer-not-owner")
    return authentication


def _references_digest(rec, digest) -> bool:
    env = rec.get("envelope") or {}
    for ref in env.get("material") or []:
        if isinstance(ref, dict) and ref.get("digest") == digest:
            return True
    capture = _capture(rec)
    if capture is not None:
        material = capture.get("material") or {}
        if material.get("digest") == digest:
            return True
    act = env.get("act") or {}
    m = act.get("m")
    return isinstance(m, dict) and m.get("value") == digest


def cas_private_owners(writer, digest) -> set | None:
    """Owners whose private material a CAS digest carries.

    Scans every board log in the Writer workspace. Returns None
    when no private reference exists (all references public or
    internal: existing token-gated behaviour preserved), a set of
    owners when private references exist, and {None} for an
    unreferenced object (missing sensitivity is private, owner
    unresolved). Digest knowledge grants no access.
    """
    workspace = pathlib.Path(writer.workspace)
    owners = set()
    referenced = False
    if workspace.is_dir():
        for child in sorted(workspace.iterdir()):
            if not child.is_dir() or child.name == "cas":
                continue
            if not (child / "log.jsonl").is_file():
                continue
            # one log may hold several boards, each with its own owner
            boards = {}
            for rec in writer_boundary.BoardLog(child).acts():
                boards.setdefault(
                    writer_boundary._board_of(rec["envelope"]), []).append(rec)
            for records in boards.values():
                owner = board_owner(records)
                for rec in records:
                    if _references_digest(rec, digest):
                        referenced = True
                        if record_sensitivity(records, rec,
                                              owner) == "private":
                            owners.add(owner)
    if owners:
        return owners
    return None if referenced else {None}


def receipt_private_owner(writer, board_name, receipt):
    """(is_private, owner) for a receipt. Public/internal receipts
    keep existing behaviour; a private receipt whose board owner
    cannot be established returns (True, None) and never reveals.

    A refusal/unknown receipt has no log act and records no
    sensitivity: missing is private, so it is owner-gated. Retry by
    resubmitting the envelope still returns the same receipt to the
    submitter; only the raw lookup is gated.
    """
    if receipt is None:
        return (False, None)
    records = writer.board(board_name).acts()
    owner = board_owner(records)
    for rec in records:
        env = rec.get("envelope") or {}
        if writer_boundary.canonical_request_key(env) == \
                receipt.get("request_key"):
            if record_sensitivity(records, rec, owner) == "private":
                return (True, owner)
            return (False, None)
    return (True, owner)
