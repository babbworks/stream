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
- Names fold at census for identity (§2.4, CASE-01): board directory,
  caller, request key, facets, pin and bridge id are the folded
  forms; the stored envelope is never mutated, because a Bonjour
  signature binds the exact submitted bytes. Seam: Bonjour signing
  the folded form is the bonjour-repo follow; until then a signed
  mixed-case envelope verifies as submitted and folds here for
  identity/receipt, and its case twin is the same submission.
"""
from __future__ import annotations

import contextlib
import fcntl
import hashlib
import json
import os
import pathlib
import tempfile
import threading
import time
from dataclasses import dataclass, field

try:
    import bonjour_identity
    import namefold
except ImportError:  # package-style import in tests
    from . import bonjour_identity  # type: ignore
    from . import namefold  # type: ignore

DATA_BUCKETS = ("kernel", "bridge", "provenance")
FACET_VOCAB = namefold.FACET_VOCAB  # Card 7, single source: namefold
ENVELOPE_FIELDS = {"request_key", "board", "principal", "recorder",
                   "operator_stance", "scope_pin", "bridge", "act",
                   "facets", "material", "identity", "log"}
OPENINGS = ("genesis", "initiate")
ACT_FIELDS = {"c", "verb", "kind", "phase", "stratum", "s", "o", "k", "m",
              "for", "src", "grant", "cites", "data", "roles"}
# Client-proposed request key format (Card 2 + §2.4): core/hex
# segments joined by - or :, <=64 chars, folded before idempotency.
# Subkeys are proposed keys with a ":facet:<name>" suffix;
# namespacing under the folded caller makes the canonical key safe.
# Bridge object in an envelope cites a bridge record by id only.
# Indivisibility lives in the record, never in the submission (Card 4).
BRIDGE_FIELDS = {"id"}
BRIDGE_DECLARATIONS = (pathlib.Path(__file__).resolve().parent
                       / "registry" / "declarations.json")


def caller_of(env: dict) -> str:
    """Authenticated caller for request-key namespacing: the Bonjour
    operator named in the signed claim when present (verification at
    census binds it to a trusted key), else the principal label.
    Folded (§2.4): case twins are one caller."""
    claim = env.get("identity") or {}
    if isinstance(claim, dict) and claim.get("operator"):
        raw = str(claim["operator"])
    else:
        raw = str(env.get("principal") or "")
    return namefold.try_fold(lambda v: namefold.fold_name(v, "caller"), raw)


def canonical_request_key(env: dict) -> str:
    """Writer-namespaced canonical form of the client-proposed key,
    both parts folded: a case-variant retry is the same key."""
    key = namefold.try_fold(namefold.fold_request_key,
                            str(env["request_key"]))
    return f"{caller_of(env)}:{key}"


def envelope_identity_digest(env: dict) -> str:
    """Digest of the folded envelope: the identity/receipt form.
    Name case twins share it; act internals fold in the adapter
    funnel and bind through the canonical act digest."""
    return tagged_digest(canonical(namefold.fold_envelope(env)))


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
                records[namefold.try_fold(
                    lambda v: namefold.fold_path_id(v, "bridge id"),
                    op["bridge"])] = {
                    "indivisible": bool(op.get("indivisible"))}
    return records


def validate_board_name(name) -> str:
    """Folded board name, or EnvelopeError. Boards are core-tier
    names (§2.4) and single path components under the workspace:
    the grammar itself refuses traversal, separators, dot-names,
    control and non-ASCII characters before any directory exists,
    and the directory is always the folded name."""
    try:
        return namefold.fold_name(name, "board")
    except namefold.NameFoldError as exc:
        raise EnvelopeError(str(exc)) from exc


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
    try:
        namefold.fold_request_key(env["request_key"])
        for label in ("principal", "recorder"):
            namefold.fold_name(env[label], label)
        if env.get("operator_stance") is not None:
            namefold.fold_name(env["operator_stance"], "operator_stance")
        board = validate_board_name(env["board"])
        # Scope pin grants nothing by itself; it only names scope.
        pin = env.get("scope_pin") or {}
        if not isinstance(pin, dict):
            raise EnvelopeError("scope_pin must be an object")
        if pin.get("board") is not None and \
                namefold.fold_name(pin["board"], "scope_pin board") != board:
            raise EnvelopeError(
                "scope_pin board does not match envelope board")
        if pin.get("service") is not None:
            namefold.fold_name(pin["service"], "scope_pin service")
        bridge = env.get("bridge") or {}
        if bridge and not bridge.get("id"):
            raise EnvelopeError("bridge record requires an id")
        if isinstance(bridge, dict) and bridge.get("id"):
            namefold.fold_path_id(bridge["id"], "bridge id")
    except namefold.NameFoldError as exc:
        raise EnvelopeError(str(exc)) from exc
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
    if isinstance(act.get("kind"), str):
        try:
            kind = namefold.fold_name(act["kind"], "purpose kind")
        except namefold.NameFoldError as exc:
            raise EnvelopeError(str(exc)) from exc
        if kind == "genesis":
            act.setdefault("c", 0)
    if not isinstance(act.get("c"), int) or not 0 <= act["c"] <= 127:
        raise EnvelopeError("act.c must be a coordinate 0..127")
    data = act.get("data") or {}
    unknown = set(data) - set(DATA_BUCKETS)
    if unknown:
        raise EnvelopeError(
            f"data buckets must be {DATA_BUCKETS}; got {sorted(unknown)}")
    for name, value in (env.get("facets") or {}).items():
        try:
            fname = namefold.fold_name(name, "facet name")
            fvalue = namefold.fold_name(value, "facet value")
        except namefold.NameFoldError as exc:
            raise EnvelopeError(str(exc)) from exc
        if fname not in FACET_VOCAB:
            raise EnvelopeError(f"undeclared facet {name!r}")
        vocab = FACET_VOCAB[fname]
        if vocab is not None and fvalue not in vocab:
            raise EnvelopeError(f"facet {name}={value!r} not in vocabulary")
    for ref in env.get("material") or []:
        d = ref.get("digest", "")
        if not (d.startswith("sha256:") and len(d) == 71):
            raise EnvelopeError("material digest must be sha256:<64 hex>")
    # "log" is only for opening a child that keeps its own log. Every
    # later entry names its board and the Writer finds the log.
    if env.get("log") is not None and (
            namefold.try_fold(lambda v: namefold.fold_name(v, "kind"),
                              act.get("kind")) != "initiate"
            or validate_board_name(env["log"]) != board):
        raise EnvelopeError(
            "log is only for opening a board with its own log, "
            "and must be that board's name")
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


def _board_of(env) -> str:
    return namefold.try_fold(lambda v: namefold.fold_name(v, "board"),
                             env.get("board"))


def foreign_record(board: str, records: list) -> int | None:
    """The number of the first imported record that is not this board's
    own, or None. An import must not write into, or open, another board."""
    for number, record in enumerate(records, 1):
        env = record.get("envelope") or {}
        try:
            act = json.loads(record["canonical"])
            names = {namefold.fold_name(v, "board")
                     for v in (env.get("board"), act.get("board"))}
        except (namefold.NameFoldError, ValueError, KeyError, TypeError,
                AttributeError):
            return number
        if names != {board} or env.get("log") is not None \
                or str(act.get("kind")).lower() == "initiate":
            return number
    return None


def _opening_parent(env) -> str | None:
    """The parent an initiate act names, or None."""
    act = env.get("act") or {}
    if namefold.try_fold(lambda v: namefold.fold_name(v, "kind"),
                         act.get("kind")) != "initiate":
        return None
    data = act.get("data")
    kernel = data.get("kernel") if isinstance(data, dict) else None
    parent = kernel.get("parent") if isinstance(kernel, dict) else None
    if not isinstance(parent, str):
        return None
    return namefold.try_fold(lambda v: namefold.fold_name(v, "board"),
                             parent)


class Board:
    """One board as readers see it: only its own records, wherever its
    log is. Writing, locking and the chain belong to the whole log."""

    def __init__(self, writer, name: str):
        self.writer, self.name = writer, name

    @property
    def log(self) -> BoardLog:
        return self.writer.log_of(self.name)

    def acts(self) -> list[dict]:
        """Numbered in the board's own order: screen rows, entry lookups,
        privacy and export all count this way. In a log with one board
        these are the log's own numbers."""
        mine = [r for r in self.log.acts()
                if _board_of(r["envelope"]) == self.name]
        return [{**r, "position": n} for n, r in enumerate(mine, 1)]

    def refusals(self) -> list[dict]:
        log = self.log
        return [r for r in log.refusals()
                if r.get("board", log.dir.name) == self.name]

    def __getattr__(self, attribute):
        return getattr(self.log, attribute)


class Writer:
    def __init__(self, workspace: pathlib.Path, judge, cas=None,
                 canonicalize=None, trusted_identity_keys=None,
                 now=None, bridge_records=None):
        # Bridge records (Card 4): declared indivisibility, read from
        # registry declarations and extendable by the operator wiring
        # the Writer — never by a submitter.
        self.bridge_records = {
            **declared_bridge_records(),
            **{namefold.try_fold(
                lambda v: namefold.fold_path_id(v, "bridge id"), k): v
               for k, v in (bridge_records or {}).items()}}
        self.workspace = workspace
        self.judge = judge
        # Bonjour identity: operator label -> trusted Ed25519 public
        # key hex. A signed claim from any other key refuses at census.
        self.trusted_identity_keys = {
            namefold.try_fold(lambda v: namefold.fold_name(v, "operator"),
                              k): v
            for k, v in (trusted_identity_keys or {}).items()}
        self._now = now or (lambda: int(time.time()))
        # canonicalize(act_dict) -> (bytes, tagged digest); the kernel's
        # canonical form when wired. Without it, records stay legacy.
        self.canonicalize = canonicalize
        self.cas = cas or CasStore(workspace / "cas")
        self._boards: dict[str, BoardLog] = {}
        self._scanned: dict = {}
        self._views: dict = {}
        # Fault-injection hook for tests: called after append, may raise
        # to simulate a lost response / uncertain write.
        self.after_append_hook = None

    def board(self, name: str) -> Board:
        folded = validate_board_name(name)
        if folded not in self._views:
            self._views[folded] = Board(self, folded)
        return self._views[folded]

    def _log(self, name: str) -> BoardLog:
        folded = validate_board_name(name)
        if folded not in self._boards:
            self._boards[folded] = BoardLog(self.workspace / folded)
        return self._boards[folded]

    # -- where boards are ---------------------------------------------
    def openings(self) -> dict:
        """board -> how it was opened, read from the logs. Nothing about
        the tree is stored beside them."""
        found = {}
        for path in sorted(self.workspace.glob("*/log.jsonl")):
            stamp = path.stat()
            key = (stamp.st_mtime_ns, stamp.st_size)
            cached = self._scanned.get(path)
            if cached is None or cached[0] != key:
                rows = []
                for rec in self._log(path.parent.name).acts():
                    env = rec["envelope"]
                    kind = str((env.get("act") or {}).get("kind")).lower()
                    if kind not in OPENINGS or "opening_of" in rec:
                        continue
                    parent = _opening_parent(env)
                    board = _board_of(env)
                    # a first opening belongs only in its own log
                    if kind == "genesis" and board != path.parent.name:
                        continue
                    if kind == "initiate" and parent is None:
                        continue
                    kernel = ((env["act"].get("data") or {})
                              .get("kernel") or {})
                    rows.append((board, {
                        "board": board, "parent": parent,
                        "owner": str(kernel.get("owner")
                                     or env.get("principal")).lower(),
                        "log": board if parent is None or env.get("log")
                        else path.parent.name,
                        "opened_in": path.parent.name,
                        "position": rec["position"]}))
                self._scanned[path] = cached = (key, rows)
            for board, row in cached[1]:
                found.setdefault(board, []).append(row)
        return self._settle(found)

    @staticmethod
    def _settle(claims: dict) -> dict:
        """One opening per name: a board's own first opening wins; a child
        must sit in the log that holds its parent. Anything else is stray."""
        # a child with its own log, as its parent recorded it, stands over
        # any first opening later written into that child's log
        apart = {name for name, rows in claims.items()
                 if any(r["parent"] and r["log"] == name
                        and r["opened_in"] != name for r in rows)}
        settled = {name: row for name, rows in claims.items()
                   for row in rows
                   if row["parent"] is None and name not in apart}
        waiting = True
        while waiting:
            waiting = False
            for name, rows in claims.items():
                if name in settled:
                    continue
                for row in rows:
                    above = settled.get(row["parent"])
                    if above and above["log"] == row["opened_in"]:
                        settled[name], waiting = row, True
                        break
        return settled

    def boards(self) -> list:
        return [{k: row[k] for k in ("board", "parent", "owner", "log")}
                for _, row in sorted(self.openings().items())]

    def log_of(self, name: str) -> BoardLog:
        folded = validate_board_name(name)
        row = self.openings().get(folded)
        return self._log(row["log"] if row else folded)

    def _log_for(self, env: dict) -> BoardLog:
        """An opening is ruled on, and recorded, where the parent is."""
        parent = _opening_parent(env)
        return self.log_of(parent) if parent else self.log_of(env["board"])

    def _history(self, name: str, upto: int | None = None) -> list:
        """What the kernel judges against: this log, after the parent's
        history as it stood when a separate child log was opened."""
        row = self.openings().get(name)
        inherited = []
        if row and row["parent"] and row["log"] == name \
                and row["opened_in"] != name:
            inherited = self._history(row["opened_in"], row["position"])
        return inherited + [
            self._judge_input(r["envelope"]) for r in self._log(name).acts()
            if "opening_of" not in r
            and (upto is None or r["position"] <= upto)]

    @contextlib.contextmanager
    def _naming(self, env: dict):
        """Openings take one workspace lock: each log locks only itself,
        and two parents must not give the same name at once."""
        if str(env["act"].get("kind")).lower() not in OPENINGS:
            yield
            return
        self.workspace.mkdir(parents=True, exist_ok=True)
        with open(self.workspace / ".openings.lock", "a+") as f:
            fcntl.flock(f.fileno(), fcntl.LOCK_EX)
            try:
                yield
            finally:
                fcntl.flock(f.fileno(), fcntl.LOCK_UN)

    def _name_taken(self, env: dict) -> bool:
        """A board name is one board across every log."""
        kind = str(env["act"].get("kind")).lower()
        if kind not in OPENINGS:
            return False
        name = _board_of(env)
        return name in self.openings() or bool(self._log(name).acts())

    def _record(self, env, log, authentication, extra=None) -> dict:
        record = {"envelope": env, **(extra or {})}
        if authentication["status"] == "verified":
            record["identity_verification"] = authentication
        if self.canonicalize is not None:
            data, digest = self.canonicalize(self._judge_input(env))
            acts = log.acts()
            record.update({
                "prev": acts[-1].get("act_digest") if acts else
                        "sha256:" + "0" * 64,
                "act_digest": digest,
                "canonical": data.decode()})
        return record

    def _mirror_opening(self, name: str, parent_log: BoardLog):
        """A separate child log starts with a copy of its opening, taken
        from the parent's record and never from what a caller resends.
        The parent's record stays the authority; a retry completes it."""
        stored = next((r for r in parent_log.acts()
                       if _board_of(r["envelope"]) == name
                       and r["envelope"].get("log") is not None
                       and _opening_parent(r["envelope"])), None)
        if stored is None:
            return
        child = self._log(name)
        with child.lock():
            if not child.acts():
                copy = {k: v for k, v in stored.items() if k != "position"}
                if "prev" in copy:
                    copy["prev"] = "sha256:" + "0" * 64
                child.append_act({**copy, "opening_of": {
                    "log": parent_log.dir.name,
                    "position": stored["position"]}})

    def _receipt_index(self, board: BoardLog,
                       name: str | None = None) -> dict[str, dict]:
        """Rebuilt from log + refusal journal; never stored as truth.
        Keyed by canonical namespaced request key (Card 2); the stored
        envelope keeps the client-proposed key exactly as signed."""
        index = {}
        name = name or board.dir.name  # keys belong to a board, not a log
        mine = [r for r in board.acts() if _board_of(r["envelope"]) == name]
        for position, rec in enumerate(mine, 1):
            env = rec["envelope"]
            key = canonical_request_key(env)
            index[key] = {
                "status": "accepted", "request_key": key,
                "proposed_request_key": namefold.try_fold(
                    namefold.fold_request_key, env["request_key"]),
                "caller": caller_of(env),
                "board": namefold.try_fold(
                    lambda v: namefold.fold_name(v, "board"), env["board"]),
                "position": position,
                "act_digest": rec.get("act_digest"),
                "authentication": rec.get("identity_verification") or {
                    "status": "unverified-import" if env.get("identity")
                    else "label-only"},
                "envelope_digest": envelope_identity_digest(env)}
        for rec in board.refusals():
            if rec.get("board", board.dir.name) != name:
                continue
            # New records carry canonical + proposed + caller. Legacy
            # records predate namespacing and keep their bare key.
            index.setdefault(rec["request_key"], rec)
        return index

    def receipt(self, board_name: str, request_key: str) -> dict | None:
        """Lookup by canonical namespaced key. A bare proposed key
        resolves only when exactly one caller used it on this board;
        ambiguous proposed keys refuse rather than guess."""
        folded = validate_board_name(board_name)
        log = self.log_of(folded)
        index = self._receipt_index(log, folded)
        try:
            folded_key = namefold.fold_request_key(request_key)
        except namefold.NameFoldError as exc:
            raise EnvelopeError(str(exc)) from exc
        if folded_key in index:
            return index[folded_key]
        matches = [r for r in index.values()
                   if r.get("proposed_request_key") == folded_key]
        if len(matches) > 1:
            raise EnvelopeError(
                "proposed request_key is ambiguous across callers; "
                "use the canonical namespaced key from the receipt")
        return matches[0] if matches else None

    def _judge_input(self, env: dict) -> dict:
        folded = namefold.fold_envelope(env)
        return {**env["act"], "actor": folded["principal"],
                "board": folded["board"]}

    def _log_inputs(self, log: BoardLog) -> list:
        return self._history(log.dir.name)

    def _receipt_fields(self, env: dict) -> dict:
        folded = namefold.fold_envelope(env)
        return {"request_key": canonical_request_key(env),
                "proposed_request_key": folded["request_key"],
                "caller": caller_of(env), "board": folded["board"]}

    # -- preview / confirm ---------------------------------------------
    def preview(self, env: dict) -> dict:
        authentication = validate_envelope(
            env, self.trusted_identity_keys, now=self._now())
        board = self._log_for(env)
        verdict = self.judge(self._judge_input(env),
                             self._log_inputs(board))
        review_id = tagged_digest(canonical(
            {"base": board.base_digest(),
             "envelope": namefold.fold_envelope(env)}))
        return {"review_id": review_id, "accepted": verdict.accepted,
                **{k: v for k, v in self._receipt_fields(env).items()
                   if k != "board"},
                "code": verdict.code, "reason": verdict.reason,
                "effects": verdict.effects, "base": board.base_digest(),
                "authentication": authentication}

    def confirm(self, env: dict, review_id: str) -> dict:
        # Shape first; identity expiry must not block receipt recovery
        # on an exact retry of an already-recorded envelope.
        validate_envelope(env, verify_identity=False)
        board = self._log_for(env)
        with self._naming(env), board.lock():
            prior = self._receipt_index(board, _board_of(env)).get(
                canonical_request_key(env))
            if prior is not None:
                if prior.get("envelope_digest") not in (
                        None, envelope_identity_digest(env)) and not \
                        self._same_act_identity(prior, env):
                    raise EnvelopeError(
                        "request_key reused with a different envelope")
                if prior["status"] == "accepted" \
                        and env.get("log") is not None:
                    # complete the child's copy if an earlier try did not
                    self._mirror_opening(_board_of(env), board)
                if prior["status"] != "unknown":
                    return prior  # retry returns the same answer
                # unknown: resolve against the log (index already did);
                # not in log => it never landed, fall through to retry.
            authentication = validate_envelope(
                env, self.trusted_identity_keys, now=self._now())
            expected = tagged_digest(canonical(
                {"base": board.base_digest(),
                 "envelope": namefold.fold_envelope(env)}))
            if review_id != expected:
                return {"status": "stale", **self._receipt_fields(env),
                        "reason": "log moved since preview; re-preview"}
            for ref in env.get("material") or []:
                if not self.cas.has(ref["digest"]):
                    return self._refuse(board, env, None,
                                        f"material {self.cas.status(ref['digest'])} in CAS",
                                        authentication)
            if self._name_taken(env):
                return self._refuse(board, env, 706, "board already exists",
                                    authentication)
            verdict = self.judge(self._judge_input(env),
                                 self._log_inputs(board))
            if not verdict.accepted:
                return self._refuse(board, env, verdict.code, verdict.reason,
                                    authentication)
            record = self._record(env, board, authentication)
            try:
                board.append_act(record)
                if self.after_append_hook:
                    self.after_append_hook()
            except Exception:
                receipt = {"status": "unknown",
                           **self._receipt_fields(env),
                           "authentication": authentication,
                           "envelope_digest": envelope_identity_digest(env),
                           "reason": "write outcome uncertain; retry with "
                                     "same request_key to resolve"}
                board.append_refusal(receipt)
                return receipt
            if env.get("log") is not None:
                self._mirror_opening(_board_of(env), board)
            return {"status": "accepted", **self._receipt_fields(env),
                    "position": sum(_board_of(r["envelope"]) == _board_of(env)
                                    for r in board.acts()),
                    "act_digest": record.get("act_digest"),
                    "authentication": authentication,
                    "envelope_digest": envelope_identity_digest(env)}

    def _same_act_identity(self, prior: dict, env: dict) -> bool:
        """Case-twin retry whose act internals differ only in name
        case: envelope identity digest covers envelope names, the
        canonical act digest covers act names. Both must match."""
        if not prior.get("act_digest") or self.canonicalize is None:
            return False
        try:
            _, digest = self.canonicalize(self._judge_input(env))
        except Exception:
            return False
        return digest == prior["act_digest"]

    def _refuse(self, board, env, code, reason,
                authentication=None, clause=None, atomic_bridge=None) -> dict:
        # Clause preserved verbatim when the judge names one; the
        # adapter's reason already carries "clause — detail", so the
        # journal never loses it either way (Card 1).
        receipt = {"status": "refused", **self._receipt_fields(env),
                   "code": code,
                   "clause": clause or (reason.split(" — ")[0]
                                        if code is not None else None),
                   "reason": reason,
                   "bridge": namefold.fold_envelope(env).get(
                       "bridge", {}).get("id") if isinstance(
                           env.get("bridge"), dict) else None,
                   "authentication": authentication or {"status": "label-only"},
                   "envelope_digest": envelope_identity_digest(env)}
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
        bridges = {namefold.try_fold(
            lambda v: namefold.fold_path_id(v, "bridge id"),
            (e.get("bridge") or {}).get("id")) for e in envelopes}
        boards = {namefold.try_fold(
            lambda v: namefold.fold_name(v, "board"), e.get("board"))
            for e in envelopes}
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
            board = self._log_for(envelopes[0])
            acts = self._log_inputs(board)
            auths = [validate_envelope(e, self.trusted_identity_keys,
                                       now=self._now())
                     for e in envelopes]  # census the whole frame first
            for env in envelopes:  # then judge it as one operation
                v = self.judge(self._judge_input(env), acts)
                if not v.accepted:
                    # None append; every member's refusal is journalled
                    # with the declaration bound in (Cards 1 + 4).
                    return [self._refuse(
                        board, e, v.code,
                        "atomic batch refused: " + v.reason,
                        auth, atomic_bridge=bridge)
                        for e, auth in zip(envelopes, auths)]
                acts = acts + [self._judge_input(env)]
        return [self.submit(env) for env in envelopes]
