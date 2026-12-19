#!/usr/bin/env python3
"""Writer boundary prototype for the Stream Reader (Phase 2 lane).

Stdlib only. The Writer is the one submission boundary shared by the
Reader compose surface and Assemble services. It does NOT implement
gen-spec-2 law: the main lane supplies a `judge` callable.

Judge interface (main lane fills this):
    judge(act: dict, log_acts: list[dict]) -> Verdict
`act` is the kernel-checked bucket plus coordinate fields; `log_acts`
is every committed act in order. Return Verdict(True) to accept or
Verdict(False, code=<gen-spec-2 refusal code>, reason="...") to refuse.
The judge must be pure: same act + same log => same verdict. Preview
and confirm both call it; confirm re-judges against the log as it
stands under the board lock.

Semantics (Assemble Priority 0, Codex 9f78a19; Cards 1-12):
- Log is authority. Receipts index and refusal journal are rebuildable
  projections, except refusals/unknowns which are durable records of
  their own (a refused act never enters the log).
- Refusal journal (Writer hardening Card 1, 2026-12-19): durable
  forever, operator-only. Records bind the canonical request key and
  preserve code/clause/reason; no expiry, no digest-only reduction,
  never board-visible. Status surfaces expose only a count; the
  journal file is mode 0600 and receipt lookup sits behind the
  operator token gate in every transport.
- Request keys (Card 2): the client proposes the key before submit
  (Bonjour intent persisted first, exact envelope incl. key signed);
  the Writer validates its format and namespaces it under the
  authenticated caller (verified Bonjour operator, else the envelope
  principal label). Receipts return the canonical namespaced key;
  the stored envelope is never mutated. Idempotency is
  (caller, key, subkey) fingerprint-bound: retry with same key +
  same envelope returns same receipt, never a second act; same key +
  different envelope is an error. A proposed key that merely looks
  like another caller's canonical key namespaces under its own
  caller and cannot collide with or impersonate theirs.
- Uncertain write (append may or may not have landed) => receipt
  `unknown`, durable; retry resolves by scanning the log for the
  request key embedded in the committed act envelope.
- One writer per board: threading lock + advisory file lock.
- Batch frame expands to separate acts; partial outcomes honest by
  default (Card 9). Atomic all-or-nothing only when the operation is
  declared indivisible in its bridge record (Card 4): the submitter
  cannot self-declare atomicity — an `atomic` flag in the envelope,
  bridge object, or batch body refuses at census. The declaration is
  not a log act; it is bound in the envelope's bridge citation, the
  receipt, and the refusal journal. Board grants still govern
  board/bridge use.
- Material bytes live in a content-addressed store; acts carry
  `sha256:<hex>` tagged digest references only (Card 1).
- `data` three-way split enforced at bridge census: kernel / bridge /
  provenance buckets; undeclared fields refuse before judging (Card 3).
"""
from __future__ import annotations

import fcntl
import hashlib
import json
import os
import pathlib
import re
import tempfile
import threading
import time
from dataclasses import dataclass, field

try:
    import bonjour_identity
except ImportError:  # package-style import in tests
    from . import bonjour_identity  # type: ignore

DATA_BUCKETS = ("kernel", "bridge", "provenance")
FACET_VOCAB = {  # Card 7: declared vocabularies, extend by declaration
    "topic": None,        # open vocabulary, declared per board later
    "service": None,
    "sensitivity": {"public", "internal", "private"},
}
ENVELOPE_FIELDS = {"request_key", "board", "principal", "recorder",
                   "operator_stance", "scope_pin", "bridge", "act",
                   "facets", "material", "identity"}
ACT_FIELDS = {"c", "verb", "kind", "phase", "stratum", "s", "o", "k", "m",
              "for", "src", "grant", "cites", "data", "roles"}
# Client-proposed request key format (Card 2). Subkeys are proposed
# keys with a ":facet:<name>" style suffix, so ':' is allowed inside;
# namespacing under the caller is what makes the canonical key safe.
REQUEST_KEY_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:/-]{0,127}$")
# Bridge object in an envelope cites a bridge record by id only.
# Indivisibility lives in the record, never in the submission (Card 4).
BRIDGE_FIELDS = {"id"}
BRIDGE_DECLARATIONS = (pathlib.Path(__file__).resolve().parent
                       / "registry" / "declarations.json")


def caller_of(env: dict) -> str:
    """Authenticated caller for request-key namespacing: the Bonjour
    operator named in the signed claim when present (verification at
    census binds it to a trusted key), else the principal label."""
    claim = env.get("identity") or {}
    if isinstance(claim, dict) and claim.get("operator"):
        return str(claim["operator"])
    return str(env.get("principal") or "")


def canonical_request_key(env: dict) -> str:
    """Writer-namespaced canonical form of the client-proposed key."""
    return f"{caller_of(env)}:{env['request_key']}"


def declared_bridge_records(path=BRIDGE_DECLARATIONS) -> dict:
    """Bridge records declared in registry/declarations.json:
    bridge id -> {"indivisible": bool}. Discovery grants nothing;
    this only reads the operation declarations the Writer enforces
    at census. Missing/unreadable file = no indivisible bridges."""
    try:
        data = json.loads(pathlib.Path(path).read_text())
    except (OSError, ValueError):
        return {}
    records = {}
    for decl in data.get("declarations", []):
        for op in decl.get("operations", []):
            if op.get("bridge"):
                records[op["bridge"]] = {
                    "indivisible": bool(op.get("indivisible"))}
    return records


def validate_board_name(name) -> str:
    """Board names are single path components under the workspace.
    Traversal, separators, empty, dot-names and control characters
    refuse at census, before any directory is created."""
    if not isinstance(name, str) or not name or name in (".", ".."):
        raise EnvelopeError(f"invalid board name: {name!r}")
    if any(c in name for c in "/\\") or any(ord(c) < 32 or ord(c) == 127
                                            for c in name):
        raise EnvelopeError(f"invalid board name: {name!r}")
    return name


class EnvelopeError(ValueError):
    pass


@dataclass
class Verdict:
    accepted: bool
    code: int | None = None
    reason: str = ""
    effects: dict = field(default_factory=dict)


def canonical(obj) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode()


def tagged_digest(data: bytes) -> str:
    return "sha256:" + hashlib.sha256(data).hexdigest()


def validate_envelope(env: dict, trusted_identity_keys: dict | None = None,
                      now: int | None = None,
                      verify_identity: bool = True) -> dict:
    """Bridge census: shape, buckets, facets, digest form, and Bonjour
    identity binding. No Stream law here. Returns the authentication
    record: verified for a signed Bonjour claim checked against a
    trusted operator key, label-only when no claim is present."""
    if not isinstance(env, dict):
        raise EnvelopeError("envelope must be an object")
    unknown = set(env) - ENVELOPE_FIELDS
    if unknown:
        raise EnvelopeError(f"undeclared envelope fields: {sorted(unknown)}")
    for req in ("request_key", "board", "principal", "recorder", "act"):
        if not env.get(req):
            raise EnvelopeError(f"missing {req}")
    if not isinstance(env["request_key"], str) or not REQUEST_KEY_RE.match(
            env["request_key"]):
        raise EnvelopeError(
            "request_key must be 1-128 chars of [A-Za-z0-9._:/-] "
            "starting alphanumeric")
    for label in ("principal", "recorder"):
        if not isinstance(env[label], str):
            raise EnvelopeError(f"{label} must be a string label")
    validate_board_name(env["board"])
    # Scope pin grants nothing by itself; it only names intended scope.
    pin = env.get("scope_pin") or {}
    if pin and pin.get("board") not in (None, env["board"]):
        raise EnvelopeError("scope_pin board does not match envelope board")
    bridge = env.get("bridge") or {}
    if bridge and not bridge.get("id"):
        raise EnvelopeError("bridge record requires an id")
    if not isinstance(bridge, dict) or set(bridge) - BRIDGE_FIELDS:
        raise EnvelopeError(
            "bridge citation carries only an id; indivisibility is "
            "declared in the bridge record, never by the submitter")
    act = env["act"]
    if not isinstance(act, dict):
        raise EnvelopeError("act must be an object")
    unknown = set(act) - ACT_FIELDS
    if unknown:
        raise EnvelopeError(f"undeclared act fields: {sorted(unknown)}")
    if act.get("kind") == "genesis":
        act.setdefault("c", 0)
    if not isinstance(act.get("c"), int) or not 0 <= act["c"] <= 127:
        raise EnvelopeError("act.c must be a coordinate 0..127")
    data = act.get("data") or {}
    unknown = set(data) - set(DATA_BUCKETS)
    if unknown:
        raise EnvelopeError(
            f"data buckets must be {DATA_BUCKETS}; got {sorted(unknown)}")
    for name, value in (env.get("facets") or {}).items():
        if name not in FACET_VOCAB:
            raise EnvelopeError(f"undeclared facet {name!r}")
        vocab = FACET_VOCAB[name]
        if vocab is not None and value not in vocab:
            raise EnvelopeError(f"facet {name}={value!r} not in vocabulary")
    for ref in env.get("material") or []:
        d = ref.get("digest", "")
        if not (d.startswith("sha256:") and len(d) == 71):
            raise EnvelopeError("material digest must be sha256:<64 hex>")
    if not verify_identity:
        return {"status": "unchecked"}
    try:
        return bonjour_identity.verify_claim(
            env, trusted_identity_keys or {},
            int(time.time()) if now is None else now)
    except bonjour_identity.IdentityError as exc:
        raise EnvelopeError(str(exc)) from exc


class CasStore:
    """Content-addressed material store; exact original bytes preserved.

    Log is authority for existence/provenance/digest; CAS is authority
    only for bytes matching that digest. Digest knowledge grants no
    access. Writes are temp-file, fsync, rename, fsync-dir; reads
    verify before returning bytes. States are substantiated only:
    present-verified, missing, corrupt."""

    def __init__(self, root: pathlib.Path):
        self.root = root
        root.mkdir(parents=True, exist_ok=True)

    def _path(self, digest: str) -> pathlib.Path:
        if not (isinstance(digest, str) and digest.startswith("sha256:")
                and len(digest) == 71
                and all(c in "0123456789abcdef" for c in digest[7:])):
            raise EnvelopeError("material digest must be sha256:<64 hex>")
        return self.root / digest[7:]

    def put(self, data: bytes) -> str:
        digest = tagged_digest(data)
        path = self._path(digest)
        if self.status(digest) == "present-verified":
            return digest
        fd, tmp_name = tempfile.mkstemp(dir=self.root, prefix=".tmp-")
        try:
            with os.fdopen(fd, "wb") as f:
                f.write(data)
                f.flush()
                os.fsync(f.fileno())
            os.chmod(tmp_name, 0o600)
            os.replace(tmp_name, path)
            dir_fd = os.open(self.root, os.O_DIRECTORY)
            try:
                os.fsync(dir_fd)
            finally:
                os.close(dir_fd)
        finally:
            if os.path.exists(tmp_name):
                os.unlink(tmp_name)
        return digest

    def status(self, digest: str) -> str:
        path = self._path(digest)
        if not path.exists():
            return "missing"
        return ("present-verified"
                if tagged_digest(path.read_bytes()) == digest
                else "corrupt")

    def get(self, digest: str) -> bytes:
        state = self.status(digest)
        if state != "present-verified":
            raise EnvelopeError(f"material {state}: {digest}")
        return self._path(digest).read_bytes()

    def has(self, digest: str) -> bool:
        return self.status(digest) == "present-verified"

    def orphans(self, referenced: set) -> list:
        """CAS objects no log record references: refusal leftovers,
        GC-able, never silently deleted here."""
        return sorted("sha256:" + p.name for p in self.root.iterdir()
                      if p.is_file() and len(p.name) == 64
                      and "sha256:" + p.name not in referenced)


class BoardLog:
    """Append-only JSONL act log for one board. The log is authority."""

    def __init__(self, directory: pathlib.Path):
        self.dir = directory
        directory.mkdir(parents=True, exist_ok=True)
        self.log_path = directory / "log.jsonl"
        self.refusal_path = directory / "refusals.jsonl"
        self.lock_path = directory / ".writer.lock"
        self._thread_lock = threading.Lock()

    def acts(self) -> list[dict]:
        if not self.log_path.exists():
            return []
        return [json.loads(l) for l in
                self.log_path.read_text().splitlines() if l.strip()]

    def refusals(self) -> list[dict]:
        if not self.refusal_path.exists():
            return []
        return [json.loads(l) for l in
                self.refusal_path.read_text().splitlines() if l.strip()]

    def base_digest(self) -> str:
        data = self.log_path.read_bytes() if self.log_path.exists() else b""
        return tagged_digest(data)

    def _append(self, path: pathlib.Path, record: dict) -> None:
        with open(path, "a") as f:
            f.write(json.dumps(record, sort_keys=True) + "\n")
            f.flush()
            os.fsync(f.fileno())

    def append_act(self, record: dict) -> int:
        position = len(self.acts()) + 1
        self._append(self.log_path, {"position": position, **record})
        return position

    def verify(self) -> dict:
        """Recompute the canonical chain: seq order, prev linkage, and
        sha256 over each record's canonical act bytes. Legacy records
        without canonical bytes are counted, not silently passed."""
        prev = "sha256:" + "0" * 64
        legacy = 0
        for i, rec in enumerate(self.acts(), 1):
            if "canonical" not in rec:
                legacy += 1
                continue
            if rec.get("position") != i:
                return {"ok": False, "at": i, "why": "sequence gap"}
            if rec.get("prev") != prev:
                return {"ok": False, "at": i, "why": "prev linkage broken"}
            digest = tagged_digest(rec["canonical"].encode())
            if digest != rec.get("act_digest"):
                return {"ok": False, "at": i, "why": "act digest mismatch"}
            prev = digest
        return {"ok": True, "acts": len(self.acts()), "legacy": legacy,
                "head": prev}

    def append_refusal(self, record: dict) -> None:
        """Operator-only journal (Card 1): append-only, fsynced, kept
        forever, file mode 0600. Nothing here expires or reduces to a
        digest; nothing here is board-visible."""
        self._append(self.refusal_path, record)
        os.chmod(self.refusal_path, 0o600)

    def lock(self):
        """Context manager: one writer per board, thread + process."""
        board = self

        class _Lock:
            def __enter__(self):
                board._thread_lock.acquire()
                self.f = open(board.lock_path, "a+")
                fcntl.flock(self.f.fileno(), fcntl.LOCK_EX)
                return board

            def __exit__(self, *exc):
                fcntl.flock(self.f.fileno(), fcntl.LOCK_UN)
                self.f.close()
                board._thread_lock.release()
        return _Lock()


class Writer:
    def __init__(self, workspace: pathlib.Path, judge, cas=None,
                 canonicalize=None, trusted_identity_keys=None,
                 now=None, bridge_records=None):
        # Bridge records (Card 4): declared indivisibility, read from
        # registry declarations and extendable by the operator wiring
        # the Writer — never by a submitter.
        self.bridge_records = {**declared_bridge_records(),
                               **(bridge_records or {})}
        self.workspace = workspace
        self.judge = judge
        # Bonjour identity: operator label -> trusted Ed25519 public
        # key hex. A signed claim from any other key refuses at census.
        self.trusted_identity_keys = trusted_identity_keys or {}
        self._now = now or (lambda: int(time.time()))
        # canonicalize(act_dict) -> (bytes, tagged digest); the kernel's
        # canonical form when wired. Without it, records stay legacy.
        self.canonicalize = canonicalize
        self.cas = cas or CasStore(workspace / "cas")
        self._boards: dict[str, BoardLog] = {}
        # Fault-injection hook for tests: called after append, may raise
        # to simulate a lost response / uncertain write.
        self.after_append_hook = None

    def board(self, name: str) -> BoardLog:
        validate_board_name(name)
        if name not in self._boards:
            self._boards[name] = BoardLog(self.workspace / name)
        return self._boards[name]

    # -- receipts -----------------------------------------------------
    def _receipt_index(self, board: BoardLog) -> dict[str, dict]:
        """Rebuilt from log + refusal journal; never stored as truth.
        Keyed by canonical namespaced request key (Card 2); the stored
        envelope keeps the client-proposed key exactly as signed."""
        index = {}
        for rec in board.acts():
            env = rec["envelope"]
            key = canonical_request_key(env)
            index[key] = {
                "status": "accepted", "request_key": key,
                "proposed_request_key": env["request_key"],
                "caller": caller_of(env),
                "board": env["board"], "position": rec["position"],
                "act_digest": rec.get("act_digest"),
                "authentication": rec.get("identity_verification") or {
                    "status": "unverified-import" if env.get("identity")
                    else "label-only"},
                "envelope_digest": tagged_digest(canonical(env))}
        for rec in board.refusals():
            # New records carry canonical + proposed + caller. Legacy
            # records predate namespacing and keep their bare key.
            index.setdefault(rec["request_key"], rec)
        return index

    def receipt(self, board_name: str, request_key: str) -> dict | None:
        """Lookup by canonical namespaced key. A bare proposed key
        resolves only when exactly one caller used it on this board;
        ambiguous proposed keys refuse rather than guess."""
        index = self._receipt_index(self.board(board_name))
        if request_key in index:
            return index[request_key]
        matches = [r for r in index.values()
                   if r.get("proposed_request_key") == request_key]
        if len(matches) > 1:
            raise EnvelopeError(
                "proposed request_key is ambiguous across callers; "
                "use the canonical namespaced key from the receipt")
        return matches[0] if matches else None

    # -- preview / confirm ---------------------------------------------
    def preview(self, env: dict) -> dict:
        authentication = validate_envelope(
            env, self.trusted_identity_keys, now=self._now())
        board = self.board(env["board"])
        verdict = self.judge({**env["act"], "actor": env["principal"], "board": env["board"]}, [{**r["envelope"]["act"],
                                           "actor": r["envelope"]["principal"],
                                           "board": r["envelope"]["board"]}
                                          for r in board.acts()])
        review_id = tagged_digest(canonical(
            {"base": board.base_digest(), "envelope": env}))
        return {"review_id": review_id, "accepted": verdict.accepted,
                "request_key": canonical_request_key(env),
                "proposed_request_key": env["request_key"],
                "caller": caller_of(env),
                "code": verdict.code, "reason": verdict.reason,
                "effects": verdict.effects, "base": board.base_digest(),
                "authentication": authentication}

    def confirm(self, env: dict, review_id: str) -> dict:
        # Shape first; identity expiry must not block receipt recovery
        # on an exact retry of an already-recorded envelope.
        validate_envelope(env, verify_identity=False)
        board = self.board(env["board"])
        with board.lock():
            prior = self._receipt_index(board).get(
                canonical_request_key(env))
            if prior is not None:
                if prior.get("envelope_digest") not in (
                        None, tagged_digest(canonical(env))):
                    raise EnvelopeError(
                        "request_key reused with a different envelope")
                if prior["status"] != "unknown":
                    return prior  # retry returns the same answer
                # unknown: resolve against the log (index already did);
                # not in log => it never landed, fall through to retry.
            authentication = validate_envelope(
                env, self.trusted_identity_keys, now=self._now())
            expected = tagged_digest(canonical(
                {"base": board.base_digest(), "envelope": env}))
            if review_id != expected:
                return {"status": "stale",
                        "request_key": canonical_request_key(env),
                        "proposed_request_key": env["request_key"],
                        "caller": caller_of(env),
                        "board": env["board"],
                        "reason": "log moved since preview; re-preview"}
            for ref in env.get("material") or []:
                if not self.cas.has(ref["digest"]):
                    return self._refuse(board, env, None,
                                        f"material {self.cas.status(ref['digest'])} in CAS",
                                        authentication)
            verdict = self.judge({**env["act"], "actor": env["principal"], "board": env["board"]}, [{**r["envelope"]["act"],
                                               "actor": r["envelope"]["principal"],
                                               "board": r["envelope"]["board"]}
                                              for r in board.acts()])
            if not verdict.accepted:
                return self._refuse(board, env, verdict.code, verdict.reason,
                                    authentication)
            record = {"envelope": env}
            if authentication["status"] == "verified":
                record["identity_verification"] = authentication
            if self.canonicalize is not None:
                data, digest = self.canonicalize(
                    {**env["act"], "actor": env["principal"],
                     "board": env["board"]})
                acts = board.acts()
                record.update({
                    "prev": acts[-1].get("act_digest") if acts else
                            "sha256:" + "0" * 64,
                    "act_digest": digest,
                    "canonical": data.decode()})
            try:
                position = board.append_act(record)
                if self.after_append_hook:
                    self.after_append_hook()
            except Exception:
                receipt = {"status": "unknown",
                           "request_key": canonical_request_key(env),
                           "proposed_request_key": env["request_key"],
                           "caller": caller_of(env),
                           "board": env["board"],
                           "authentication": authentication,
                           "envelope_digest": tagged_digest(canonical(env)),
                           "reason": "write outcome uncertain; retry with "
                                     "same request_key to resolve"}
                board.append_refusal(receipt)
                return receipt
            return {"status": "accepted",
                    "request_key": canonical_request_key(env),
                    "proposed_request_key": env["request_key"],
                    "caller": caller_of(env),
                    "board": env["board"], "position": position,
                    "act_digest": record.get("act_digest"),
                    "authentication": authentication,
                    "envelope_digest": tagged_digest(canonical(env))}

    def _refuse(self, board, env, code, reason,
                authentication=None, clause=None, atomic_bridge=None) -> dict:
        # Clause preserved verbatim when the judge names one; the
        # adapter's reason already carries "clause — detail", so the
        # journal never loses it either way (Card 1).
        receipt = {"status": "refused",
                   "request_key": canonical_request_key(env),
                   "proposed_request_key": env["request_key"],
                   "caller": caller_of(env),
                   "board": env["board"], "code": code,
                   "clause": clause or (reason.split(" — ")[0]
                                        if code is not None else None),
                   "reason": reason,
                   "bridge": (env.get("bridge") or {}).get("id"),
                   "authentication": authentication or {"status": "label-only"},
                   "envelope_digest": tagged_digest(canonical(env))}
        if atomic_bridge:
            # Declaration bound in the journal, never a log act (Card 4).
            receipt["atomic_bridge"] = atomic_bridge
        board.append_refusal(receipt)
        return receipt

    def submit(self, env: dict) -> dict:
        """Preview+confirm in one call (Assemble services path)."""
        return self.confirm(env, self.preview(env)["review_id"])

    def _indivisible_bridge(self, envelopes) -> str | None:
        """Atomic only when every envelope cites the same bridge and
        that bridge record declares the operation indivisible."""
        bridges = {(e.get("bridge") or {}).get("id") for e in envelopes}
        boards = {e.get("board") for e in envelopes}
        if len(bridges) != 1 or len(boards) != 1:
            return None
        bridge = bridges.pop()
        if bridge and self.bridge_records.get(
                bridge, {}).get("indivisible"):
            return bridge
        return None

    def submit_batch(self, envelopes: list[dict],
                     atomic: bool | None = None) -> list[dict]:
        """JSON batch frame expands to separate acts. Partial outcomes
        honest by default (Card 9); atomic all-or-nothing only when
        the bridge record declares the operation indivisible (Card 4).
        A submitter-supplied atomic flag refuses at census."""
        if atomic is not None:
            raise EnvelopeError(
                "submitter cannot declare atomicity; indivisibility "
                "is declared in the bridge record")
        bridge = self._indivisible_bridge(envelopes) if envelopes else None
        if bridge:
            board = self.board(envelopes[0]["board"])
            acts = [{**r["envelope"]["act"],
                     "actor": r["envelope"]["principal"],
                     "board": r["envelope"]["board"]}
                    for r in board.acts()]
            auths = [validate_envelope(e, self.trusted_identity_keys,
                                       now=self._now())
                     for e in envelopes]  # census the whole frame first
            for env in envelopes:  # then judge it as one operation
                v = self.judge({**env["act"], "actor": env["principal"],
                                "board": env["board"]}, acts)
                if not v.accepted:
                    # None append; every member's refusal is journalled
                    # with the declaration bound in (Cards 1 + 4).
                    return [self._refuse(
                        board, e, v.code,
                        "atomic batch refused: " + v.reason,
                        auth, atomic_bridge=bridge)
                        for e, auth in zip(envelopes, auths)]
                acts = acts + [{**env["act"], "actor": env["principal"],
                                "board": env["board"]}]
        return [self.submit(env) for env in envelopes]
