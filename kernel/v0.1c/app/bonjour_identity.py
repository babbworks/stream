"""Bonjour identity binding for Writer envelopes.

Bonjour is the front door: it knows the accountable operator, the
named agent (if any) acting inside that operator's scope, the
operator stance, and the pinned scope. The Writer is the submission
boundary: it must not take those as labels. This module lets Bonjour
sign an identity claim bound to one exact envelope, and lets the
Writer verify that signature against a trusted operator key before
the act is judged.

What this proves, and what it does not:
- A verified claim proves the holder of the trusted operator key
  signed this operator/agent/stance/scope/principal/recorder claim
  for this exact envelope (request key, board, bridge, facets,
  material and act included in the envelope digest).
- It does not grant authority. The scope pin still grants nothing;
  board membership and grants are Stream law, judged by the kernel.
- It does not authenticate the agent independently. Named agents
  (claude/codex/muse) operate inside the operator's scope; the
  operator key signing the claim is the accountability root in v1.
- An envelope with no identity claim is label-only. The Writer says
  so on the receipt instead of implying authentication.

Stdlib only, including Ed25519 sign/verify (RFC 8032), so the Reader
app keeps its no-dependency property. Signing lives here as the
reference Bonjour-side helper; the Writer only verifies.
"""
from __future__ import annotations

import hashlib
import json

try:
    import namefold
except ImportError:  # package-style import in tests
    from . import namefold  # type: ignore

FORMAT = "bonjour-identity/v1"
AUTHENTICATION = "bonjour-signed-session"
AGENTS = {"claude", "codex", "muse"}
MAX_SESSION_SECONDS = 3600
CLOCK_SKEW_SECONDS = 60

IDENTITY_FIELDS = {
    "format", "operator", "agent", "principal", "recorder",
    "operator_stance", "scope_pin", "session_id", "issued_at",
    "expires_at", "os_uid", "authentication", "public_key",
    "signature",
}


class IdentityError(ValueError):
    pass


def canonical(obj) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False).encode()


def envelope_digest(envelope: dict) -> str:
    """Digest of the envelope the identity claim binds to: everything
    except the identity claim itself."""
    body = {k: v for k, v in envelope.items() if k != "identity"}
    return "sha256:" + hashlib.sha256(canonical(body)).hexdigest()


def _signed_payload(claim: dict, envelope: dict) -> bytes:
    unsigned = {k: v for k, v in claim.items() if k != "signature"}
    return canonical({
        "format": FORMAT,
        "identity": unsigned,
        "envelope_digest": envelope_digest(envelope),
    })


# --- Ed25519 (RFC 8032), pure Python -------------------------------------
_Q = 2 ** 255 - 19
_L = 2 ** 252 + 27742317777372353535851937790883648493
_D = (-121665 * pow(121666, _Q - 2, _Q)) % _Q
_I = pow(2, (_Q - 1) // 4, _Q)


def _xrecover(y: int) -> int:
    xx = (y * y - 1) * pow(_D * y * y + 1, _Q - 2, _Q) % _Q
    x = pow(xx, (_Q + 3) // 8, _Q)
    if (x * x - xx) % _Q != 0:
        x = (x * _I) % _Q
    if x % 2 != 0:
        x = _Q - x
    return x


_BY = (4 * pow(5, _Q - 2, _Q)) % _Q
_BX = _xrecover(_BY)
_B = (_BX, _BY)


def _to_ext(p):
    x, y = p
    return x, y, 1, x * y % _Q


def _ext_add(p, q):
    # Extended coordinates (Hisil et al.), a = -1: no inversions in
    # the ladder, so pure-Python verification stays fast enough for
    # the Writer preview/confirm path.
    x1, y1, z1, t1 = p
    x2, y2, z2, t2 = q
    a = (y1 - x1) * (y2 - x2) % _Q
    b = (y1 + x1) * (y2 + x2) % _Q
    c = 2 * _D * t1 * t2 % _Q
    d = 2 * z1 * z2 % _Q
    e, f, g, h = b - a, d - c, d + c, b + a
    return e * f % _Q, g * h % _Q, f * g % _Q, e * h % _Q


def _ext_double(p):
    x, y, z, _t = p
    a = x * x % _Q
    b = y * y % _Q
    c = 2 * z * z % _Q
    d = -a % _Q
    e = ((x + y) * (x + y) - a - b) % _Q
    g = (d + b) % _Q
    f = (g - c) % _Q
    h = (d - b) % _Q
    return e * f % _Q, g * h % _Q, f * g % _Q, e * h % _Q


def _scalarmult(p, e: int):
    result = (0, 1, 1, 0)
    addend = _to_ext(p)
    while e:
        if e & 1:
            result = _ext_add(result, addend)
        addend = _ext_double(addend)
        e >>= 1
    x, y, z, _t = result
    zinv = pow(z, _Q - 2, _Q)
    return x * zinv % _Q, y * zinv % _Q


def _edwards(p, q):
    x, y, z, _t = _ext_add(_to_ext(p), _to_ext(q))
    zinv = pow(z, _Q - 2, _Q)
    return x * zinv % _Q, y * zinv % _Q


def _encode_point(p) -> bytes:
    x, y = p
    bits = [(y >> i) & 1 for i in range(255)] + [x & 1]
    return bytes(sum(bits[i * 8 + j] << j for j in range(8))
                 for i in range(32))


def _decode_point(data: bytes):
    if len(data) != 32:
        raise IdentityError("public key must be 32 bytes")
    y = int.from_bytes(data, "little") & ((1 << 255) - 1)
    sign = data[31] >> 7
    if y >= _Q:
        raise IdentityError("public key point out of range")
    x = _xrecover(y)
    if x & 1 != sign:
        x = _Q - x
    # On-curve check: -x^2 + y^2 = 1 + d x^2 y^2 (mod q).
    if (-x * x + y * y - 1 - _D * x * x * y * y) % _Q != 0:
        raise IdentityError("public key is not on the curve")
    return x, y


def _hint(data: bytes) -> int:
    return int.from_bytes(hashlib.sha512(data).digest(), "little")


def _secret_expand(seed: bytes):
    if len(seed) != 32:
        raise IdentityError("secret seed must be 32 bytes")
    h = hashlib.sha512(seed).digest()
    a = int.from_bytes(h[:32], "little")
    a &= (1 << 254) - 8
    a |= 1 << 254
    return a, h[32:]


def public_key_hex(seed: bytes) -> str:
    a, _ = _secret_expand(seed)
    return _encode_point(_scalarmult(_B, a)).hex()


def sign(seed: bytes, message: bytes) -> bytes:
    a, prefix = _secret_expand(seed)
    public = _encode_point(_scalarmult(_B, a))
    r = _hint(prefix + message) % _L
    r_point = _encode_point(_scalarmult(_B, r))
    s = (r + _hint(r_point + public + message) * a) % _L
    return r_point + s.to_bytes(32, "little")


def verify(public_key: bytes, message: bytes, signature: bytes) -> bool:
    if len(signature) != 64:
        return False
    try:
        a_point = _decode_point(public_key)
        r_point = _decode_point(signature[:32])
    except IdentityError:
        return False
    s = int.from_bytes(signature[32:], "little")
    if s >= _L:
        return False
    h = _hint(signature[:32] + public_key + message) % _L
    return _scalarmult(_B, s) == _edwards(r_point, _scalarmult(a_point, h))


# --- Claim construction and verification ----------------------------------
def make_claim(envelope: dict, *, operator: str, agent: str | None,
               operator_stance: str, scope_pin: dict, session_id: str,
               issued_at: int, expires_at: int, os_uid: int | None,
               secret_seed: bytes) -> dict:
    """Bonjour side: build and sign the identity claim for one envelope.
    Principal/recorder are taken from the envelope so the claim cannot
    name a different submitter than the act it travels with."""
    # Claim name fields are the folded forms (§2.4): the claim names
    # the same operator/agent/principal whatever case was typed.
    # The signature still binds the exact submitted envelope bytes;
    # Bonjour signing the folded envelope form is the bonjour-repo
    # follow (seam), not claimed here.
    claim = {
        "format": FORMAT,
        "operator": namefold.fold_name(operator, "operator"),
        "agent": (namefold.fold_name(agent, "agent")
                  if agent is not None else None),
        "principal": namefold.fold_name(envelope["principal"],
                                        "principal"),
        "recorder": namefold.fold_name(envelope["recorder"], "recorder"),
        "operator_stance": namefold.fold_name(operator_stance,
                                              "operator_stance"),
        "scope_pin": namefold.fold_scope_pin(scope_pin),
        "session_id": session_id,
        "issued_at": issued_at,
        "expires_at": expires_at,
        "os_uid": os_uid,
        "authentication": AUTHENTICATION,
        "public_key": public_key_hex(secret_seed),
    }
    claim["signature"] = sign(
        secret_seed, _signed_payload(claim, envelope)).hex()
    return claim


def _is_hex(value, length: int) -> bool:
    return (isinstance(value, str) and len(value) == length
            and all(c in "0123456789abcdef" for c in value))


def verify_claim(envelope: dict, trusted_keys: dict, now: int) -> dict:
    """Writer side: verify the envelope's identity claim.

    Returns the authentication record for the receipt. Raises
    IdentityError (a census error, never a kernel verdict) when a
    claim is present but malformed, inconsistent, expired, signed by
    an untrusted key, or bound to a different envelope. No claim at
    all is label-only, stated plainly."""
    claim = envelope.get("identity")
    if claim is None:
        return {"status": "label-only", "operator": None, "agent": None,
                "session_id": None}
    if not isinstance(claim, dict) or set(claim) != IDENTITY_FIELDS:
        raise IdentityError(
            f"identity claim fields must be exactly {sorted(IDENTITY_FIELDS)}")
    if claim["format"] != FORMAT:
        raise IdentityError("unknown identity claim format")
    if claim["authentication"] != AUTHENTICATION:
        raise IdentityError("unknown authentication kind")
    for name in ("operator", "principal", "recorder",
                 "operator_stance", "session_id"):
        if not isinstance(claim[name], str) or not claim[name]:
            raise IdentityError(f"identity {name} must be a non-empty label")
    try:
        operator = namefold.fold_name(claim["operator"], "operator")
        agent = (namefold.fold_name(claim["agent"], "agent")
                 if claim["agent"] is not None else None)
        principal = namefold.fold_name(claim["principal"], "principal")
        recorder = namefold.fold_name(claim["recorder"], "recorder")
        stance = namefold.fold_name(claim["operator_stance"],
                                    "operator_stance")
    except namefold.NameFoldError as exc:
        raise IdentityError(str(exc)) from exc
    if agent is not None and agent not in AGENTS:
        raise IdentityError(
            f"named agent must be one of {sorted(AGENTS)} or null")
    if not isinstance(claim["scope_pin"], dict):
        raise IdentityError("identity scope_pin must be an object")
    if claim["os_uid"] is not None and (
            not isinstance(claim["os_uid"], int)
            or isinstance(claim["os_uid"], bool) or claim["os_uid"] < 0):
        raise IdentityError("identity os_uid must be a non-negative integer or null")
    issued, expires = claim["issued_at"], claim["expires_at"]
    if not all(isinstance(v, int) and not isinstance(v, bool)
               for v in (issued, expires)):
        raise IdentityError("identity issued_at/expires_at must be integers")
    if expires <= issued or expires - issued > MAX_SESSION_SECONDS:
        raise IdentityError("identity session lifetime out of bounds")
    if now < issued - CLOCK_SKEW_SECONDS or now > expires:
        raise IdentityError("identity session expired or not yet valid")
    # Consistency: the claim must describe this envelope, not
    # another. Name fields compare folded (§2.4); the signature
    # below still binds the exact submitted claim+envelope bytes.
    def _folded(value, what):
        return namefold.try_fold(lambda v: namefold.fold_name(v, what),
                                 value)
    if principal != _folded(envelope.get("principal"), "principal"):
        raise IdentityError("identity principal does not match envelope")
    if recorder != _folded(envelope.get("recorder"), "recorder"):
        raise IdentityError("identity recorder does not match envelope")
    if stance != _folded(envelope.get("operator_stance"),
                         "operator_stance"):
        raise IdentityError("identity operator_stance does not match envelope")
    if namefold.fold_scope_pin(claim["scope_pin"]) != \
            namefold.fold_scope_pin(envelope.get("scope_pin") or {}):
        raise IdentityError("identity scope_pin does not match envelope")
    pin_board = claim["scope_pin"].get("board")
    if pin_board is not None and _folded(pin_board, "scope_pin board") != \
            _folded(envelope.get("board"), "board"):
        raise IdentityError("identity scope_pin board does not match envelope")
    if not _is_hex(claim["public_key"], 64):
        raise IdentityError("identity public_key must be 64 lowercase hex")
    if not _is_hex(claim["signature"], 128):
        raise IdentityError("identity signature must be 128 lowercase hex")
    trusted_by_operator = {
        namefold.try_fold(lambda v: namefold.fold_name(v, "operator"), k): v
        for k, v in (trusted_keys or {}).items()}
    trusted = trusted_by_operator.get(operator)
    if trusted is None:
        raise IdentityError(
            f"no trusted Bonjour key for operator {claim['operator']!r}")
    if claim["public_key"] != trusted:
        raise IdentityError("identity public key is not the trusted operator key")
    if not verify(bytes.fromhex(claim["public_key"]),
                  _signed_payload(claim, envelope),
                  bytes.fromhex(claim["signature"])):
        raise IdentityError(
            "identity signature does not bind claim to this envelope")
    return {"status": "verified", "kind": AUTHENTICATION,
            "operator": operator, "agent": agent,
            "session_id": claim["session_id"],
            "operator_stance": stance,
            "scope_pin": namefold.fold_scope_pin(claim["scope_pin"]),
            "verified_at": now}
