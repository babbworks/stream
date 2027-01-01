"""Stream app. Run: python3 -I kernel/v0.1c/app/server.py [WORKSPACE] [--port N] [--doctor]"""
import argparse
import hmac
import hashlib
import json
import os
import re
import secrets
import subprocess
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "cli"))
sys.path.insert(0, str(HERE))
import stream  # noqa: E402
import seed  # noqa: E402
import labels as seed_labels  # noqa: E402
import table_view  # noqa: E402
import catalog  # noqa: E402
import frame_bridge
import subapps
import gen2_adapter  # noqa: E402
import act_views  # noqa: E402
import board_index  # noqa: E402
import logger_service  # noqa: E402
import namefold  # noqa: E402
import questions_service  # noqa: E402
import provision_service  # noqa: E402
import registry_service  # noqa: E402
import viewer_auth  # noqa: E402
import writer_boundary  # noqa: E402


def resolve_app(name):
    """Return the index.html to serve: the working file, or a frozen variant by name.

    A variant is named, never pathed: only a single directory name under
    variants/ is accepted, and the resolved file must stay inside variants/.
    """
    if name in (None, ""):
        return HERE / "index.html"
    root = (HERE / "variants").resolve()
    if not re.fullmatch(r"[0-9A-Za-z][0-9A-Za-z._-]*", name) or ".." in name:
        raise ValueError(f"app variant must be a plain directory name under variants/, not {name!r}")
    page = (root / name / "index.html").resolve()
    if root not in page.parents or not page.is_file():
        raise ValueError(f"no frozen app variant {name!r} (looked for variants/{name}/index.html)")
    return page


VARIANT_NAME = re.compile(r"(\d{3})([a-z]?)-([0-9A-Za-z._-]+)")

# Injected into every served page, so frozen variants stay byte-identical on disk
# yet can still navigate. Colours fall back so it works on any variant's palette.
VARIANT_MENU = """<style>#variant-menu{position:fixed;left:clamp(1rem,3.5vw,3rem);top:.9rem;z-index:30;font:13px/1.5 ui-monospace,SFMono-Regular,Consolas,'Liberation Mono',monospace;color:var(--ink,#182d42)}#variant-menu summary{cursor:pointer;list-style:none;opacity:.7}#variant-menu summary::-webkit-details-marker{display:none}#variant-menu[open] summary,#variant-menu summary:hover,#variant-menu summary:focus-visible{opacity:1}#variant-menu summary:focus-visible{outline:2px solid currentColor;outline-offset:2px}#variant-menu .vm-body{margin-top:.4rem;min-width:16rem;max-height:70vh;overflow:auto;padding:.4rem 0;background:var(--paper,var(--bg,#fafbf9));border:1px solid var(--rule,#b6c5ca)}#variant-menu a{display:block;padding:.25rem .9rem;color:inherit;text-decoration:none;white-space:nowrap}#variant-menu a:hover,#variant-menu a:focus-visible{background:var(--wash,#edf2f3);text-decoration:underline}#variant-menu a.sub{padding-left:1.9rem}#variant-menu a[aria-current=page]{font-weight:700}#variant-menu a[aria-current=page]::before{content:'\\25cf ';}#variant-menu .vm-note{padding:.2rem .9rem;opacity:.65}</style>
<details id="variant-menu" data-current="__CURRENT__"><summary aria-label="Design variants" title="Design variants">variants</summary><div class="vm-body" role="navigation" aria-label="Design variants"><span class="vm-note">loading…</span></div></details>
<script>(async()=>{const m=document.getElementById('variant-menu'),body=m.querySelector('.vm-body'),cur=m.dataset.current;try{const r=await fetch('/api/variants',{headers:{'X-Stream-Token':'__STREAM_TOKEN__'}}),d=await r.json();body.replaceChildren();const add=(href,text,title,sub)=>{const a=document.createElement('a');a.href=href;a.textContent=text;if(title)a.title=title;if(sub)a.className='sub';if((cur===''&&href==='/')||href==='/v/'+cur+'/')a.setAttribute('aria-current','page');body.append(a)};add('/','working copy','The file being edited now');for(const v of d.variants)add('/v/'+v.name+'/',(v.sub?v.sub+' ':v.number+' ')+v.slug,v.what,v.sub)}catch(e){body.textContent='variants unavailable: '+e.message}document.addEventListener('keydown',e=>{if(e.key==='Escape')m.open=false})})()</script>"""


def list_variants():
    """Frozen variants found on disk, with 'what changed' read from variants/INDEX.md."""
    root = HERE / "variants"
    notes = {}
    try:
        for line in (root / "INDEX.md").read_text(encoding="utf-8").splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 5 and re.fullmatch(r"\d{3}[a-z]?", cells[0]):
                notes[f"{cells[0]}-{cells[1]}"] = cells[4]
    except OSError:
        pass
    out = []
    if root.is_dir():
        for d in sorted(root.iterdir()):
            m = VARIANT_NAME.fullmatch(d.name)
            if m and (d / "index.html").is_file():
                out.append({"name": d.name, "number": m[1], "sub": m[2], "slug": m[3], "what": notes.get(d.name, "")})
    return out


def render_page(path, token, current=""):
    html = path.read_text(encoding="utf-8")
    menu = VARIANT_MENU.replace("__CURRENT__", current)
    menu += subapps.SNIPPET
    html = html.replace("</body>", menu + "</body>", 1) if "</body>" in html else html + menu
    return html.replace("__STREAM_TOKEN__", token)


class App:
    page = None  # set by serve(); None serves the working index.html
    subapps = ()  # set by serve()

    def __init__(self, workspace):
        self.workspace = Path(workspace).expanduser().resolve(strict=True)
        if not self.workspace.is_dir():
            raise ValueError("workspace must be a directory")
        self.token = os.environ.get("STREAM_READER_TOKEN") or secrets.token_urlsafe(32)
        self.lock = threading.Lock()
        # Writer boundary: one serialized lane per board, law-blind,
        # judged by gen-spec-2. Storage under workspace/.writer,
        # created lazily on first Writer use.
        self._writer = None

    @property
    def writer(self):
        if self._writer is None:
            # Trusted Bonjour operator keys, operator=public-key-hex
            # pairs separated by commas. No key configured means a
            # signed identity claim refuses at census; label-only
            # local compose still works and says so on the receipt.
            trusted = {}
            for pair in os.environ.get(
                    "STREAM_BONJOUR_TRUSTED_KEYS", "").split(","):
                if "=" in pair:
                    name, key = pair.split("=", 1)
                    trusted[namefold.try_fold(
                        lambda v: namefold.fold_name(v, "operator"),
                        name.strip())] = key.strip()
            self._writer = writer_boundary.Writer(
                self.workspace / ".writer", gen2_adapter.judge,
                canonicalize=gen2_adapter.canonical_act,
                trusted_identity_keys=trusted)
        return self._writer
        self.port = None

    def child(self, name):
        if not isinstance(name, str) or not name or name in (".", "..") or Path(name).name != name:
            raise ValueError("use a single log directory name")
        path = self.workspace / name
        if path.is_symlink():
            raise ValueError("symlink log directories are not supported")
        return path

    def logs(self):
        return sorted(p.name for p in self.workspace.iterdir()
                      if p.is_dir() and not p.is_symlink() and (p / "log.stream").is_file())


def prepare_request(app, body):
    target = app.child(body.get("name"))
    if target.exists():
        raise ValueError("log directory already exists")
    log = body.get("log", "")
    root = body.get("root", "")
    if not isinstance(log, str) or not isinstance(root, str):
        raise ValueError("log and root labels must be text")
    log, root = log.strip(), root.strip()
    if not log or not any(part.strip() for part in root.split(",")):
        raise ValueError("log label and at least one root are required")
    args = argparse.Namespace(log=log, root=root, clock="ntp", time_unit="1s", tz="UTC", time=None,
                              policy_document=body.get("policy"))
    proposed = stream.prepare_genesis(args)
    digest = hashlib.sha256(stream.canonical({"directory": target.name, "log_sha256": hashlib.sha256(proposed["data"]).hexdigest()})).hexdigest()
    return target, args, proposed, digest


def anchor_request(body):
    timestamp = body.get("time")
    if not isinstance(timestamp, str) or not timestamp or not timestamp.lstrip("-").isdigit():
        raise ValueError("time must be an integer written as text")
    recorder = body.get("recorder", "")
    if not isinstance(recorder, str):
        raise ValueError("recorder must be a Register index")
    if recorder:
        if not recorder.startswith("r") or not recorder[1:].isdigit():
            raise ValueError("recorder must be a Register index such as r14")
        recorder = int(recorder[1:])
    else:
        recorder = None
    return int(timestamp), recorder


def run_reader_command(app, body):
    """Run a small, read-only set of real CLI commands without a shell."""
    name = body.get("name")
    command = body.get("command")
    position = body.get("position")
    if command not in ("genesis", "entries", "entry", "verify"):
        raise ValueError("unsupported Reader command")
    directory = app.child(name)
    if name not in app.logs():
        raise ValueError("open an available local log first")
    args = [sys.executable, "-I", str(HERE.parent / "cli" / "stream.py"), command, str(directory)]
    if command == "entry":
        if type(position) is not int or position < 1:
            raise ValueError("entry position must be a positive integer")
        args.append(str(position))
    elif position is not None:
        raise ValueError("this command does not take an entry position")
    if command != "verify":
        args.append("--json")
    try:
        result = subprocess.run(args, capture_output=True, text=True, timeout=30, check=False)
    except subprocess.TimeoutExpired as exc:
        raise ValueError("Reader command timed out") from exc
    output = result.stdout or result.stderr
    limit = 65536
    return {"command": command, "exit_code": result.returncode,
            "output": output[:limit], "truncated": len(output) > limit}


def _reveal_for_board(app, body, board_name, records):
    """(allowed, reason) for private material on one board. List/read
    surfaces hide private rows instead of refusing outright; the raw
    CAS/export/receipt routes refuse with the same named reasons."""
    owner = viewer_auth.board_owner(records)
    if not viewer_auth.board_is_private(records, owner):
        return True, "not private"
    try:
        viewer_auth.authorize_private(
            app.writer, body, {owner}, "board-read",
            {"board": namefold.fold_name(board_name, "board")})
        return True, "owner authenticated"
    except viewer_auth.ViewerRefusal as exc:
        return False, exc.reason


def _gate_items(app, body, board_name, items, filter_active=False):
    """Redact private list/read items unless the viewer is the
    authenticated board owner. A topic/search filter is an oracle
    for hidden facet/text, so private rows drop out of filtered
    lists entirely when not revealed."""
    records = app.writer.board(board_name).acts()
    owner = viewer_auth.board_owner(records)
    sens = viewer_auth.sensitivity_by_digest(records, owner)
    allowed, reason = _reveal_for_board(app, body, board_name, records)
    out = []
    for item in items:
        level = sens.get(item.get("digest"), "private")
        if level == "private" and not allowed:
            if filter_active:
                continue
            item = viewer_auth.redact_item(
                {**item, "sensitivity": "private"}, "private")
            item["reveal"] = {"allowed": False, "reason": reason}
        out.append(item)
    return out, {"allowed": allowed, "reason": reason}



ASSEMBLE_ROUTES = frozenset({
    "/api/dispatch/assign", "/api/dispatch/list", "/api/returns/submit",
    "/api/returns/list", "/api/review/accept", "/api/review/refuse",
    "/api/review/join", "/api/publishing/publish", "/api/publishing/retract",
    "/api/publishing/list", "/api/filing/file", "/api/filing/move",
    "/api/filing/list",
    # Tracking: decision act only (app tab). list/item/awaiting/export
    # trust a caller-asserted viewer_is_owner with no signed owner
    # viewer session to verify it yet, so they are forwarded for seam
    # completeness but the app never calls them.
    "/api/tracking/decide", "/api/tracking/list", "/api/tracking/item",
    "/api/tracking/awaiting", "/api/tracking/export",
    # Genero: reachable through this seam and verified by test; no app
    # tab. The Genero app tab and Bonjour commands remain paused under
    # Assemble issue #5 — do not unpause from here.
    "/api/genero/route", "/api/genero/list", "/api/genero/accept",
    "/api/genero/github_event", "/api/genero/return", "/api/genero/review",
    "/api/genero/join", "/api/genero/reconcile",
})


def assemble_provider(request, app):
    """One-shot provider contract. Never hold the app lock: its HTTP
    backend must be able to call this Writer while the provider runs."""
    path, body = request.get("path"), request.get("body")
    if path not in ASSEMBLE_ROUTES or not isinstance(body, dict):
        return {"status": "refused", "layer": "app", "reason": "unmapped provider route or invalid body"}
    provider = os.environ.get("STREAM_ASSEMBLE_PROVIDER", "")
    if not provider or not Path(provider).is_file():
        return {"status": "unmapped", "layer": "app", "reason": "Assemble provider is not configured"}
    env = {**os.environ, "ASSEMBLE_BACKEND_URL": f"http://127.0.0.1:{app.port}",
           "ASSEMBLE_BACKEND_TOKEN": app.token,
           "ASSEMBLE_WRITER_WORKSPACE": str(app.workspace)}
    try:
        result = subprocess.run([sys.executable, "-I", provider],
            input=json.dumps({"path": path, "body": body}), text=True,
            capture_output=True, timeout=60, env=env, check=False)
        if result.returncode:
            return {"status": "unknown", "layer": "transport", "reason": "provider failed; reconcile with the same request key"}
        response = json.loads(result.stdout)
        if not isinstance(response, (dict, list)):
            raise ValueError("invalid provider response")
        return response
    except (OSError, subprocess.TimeoutExpired, ValueError):
        return {"status": "unknown", "layer": "transport", "reason": "provider response unavailable; reconcile with the same request key"}


def handler(app):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def send_data(self, status, obj, content_type="application/json; charset=utf-8"):
            raw = obj if isinstance(obj, bytes) else json.dumps(obj, ensure_ascii=False).encode()
            self.send_response(status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(raw)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Content-Security-Policy", "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; frame-ancestors 'none'; base-uri 'none'" + subapps.frame_policy(app.subapps))
            self.end_headers()
            self.wfile.write(raw)

        def host_origin_ok(self):
            hosts = {f"127.0.0.1:{app.port}", f"localhost:{app.port}"}
            if self.headers.get("Host") not in hosts:
                return False
            origin = self.headers.get("Origin")
            return not origin or origin in {
                f"http://{host}" for host in hosts}

        def token_ok(self):
            return hmac.compare_digest(
                self.headers.get("X-Stream-Token", ""), app.token)

        def allowed(self, api):
            return self.host_origin_ok() and (not api or self.token_ok())

        def do_GET(self):
            path = urlsplit(self.path).path
            if not self.host_origin_ok():
                return self.send_data(403, {"error": "forbidden"})
            if path.startswith("/api/") and not self.token_ok():
                return self.send_data(401, {
                    "error": "unauthenticated",
                    "reason": "missing-or-invalid-stream-token"})
            if path == "/":
                return self.send_data(200, render_page(app.page or HERE / "index.html", app.token).encode(), "text/html; charset=utf-8")
            if path.startswith("/v/"):
                name = path[3:].rstrip("/")
                try:
                    page = resolve_app(name)
                except ValueError:
                    return self.send_data(404, {"error": "not found"})
                if path == f"/v/{name}":  # keep relative URLs stable
                    return self.send_data(404, {"error": "not found"})
                return self.send_data(200, render_page(page, app.token, name).encode(), "text/html; charset=utf-8")
            if path == "/api/subapps":
                return self.send_data(200, {"subapps": list(app.subapps)})
            if path == "/api/variants":
                return self.send_data(200, {"variants": list_variants()})
            if path == "/api/start":
                with app.lock:
                    return self.send_data(200, {"law": gen2_adapter.LAW,
                        "logs": app.logs(), "workspace": str(app.workspace),
                        "pending": [name for name in app.logs() if (app.child(name) / ".stream-anchor-pending.json").exists()],
                        "trace": seed.TRACE, "stipulations": seed.STIPULATIONS,
                        "seed_axes": seed.AXES, "seed_positions": seed.POSITIONS,
                        "seed_hash": seed.SEED, "policy": stream.STARTER,
                        "seed_words": {"name": "stream-labels-en", "sha256": seed_labels.HASH, "status": "available for local preview"},
                        "catalog": catalog.catalog(),
                        "packs": [p.name for p in sorted((stream.ROOT / "packs").glob("*.pack"))]})
            return self.send_data(404, {"error": "not found"})

        def do_POST(self):
            if not self.host_origin_ok():
                return self.send_data(403, {"error": "forbidden"})
            if not self.token_ok():
                return self.send_data(401, {
                    "error": "unauthenticated",
                    "reason": "missing-or-invalid-stream-token"})
            if not self.headers.get("Content-Type", "").startswith("application/json"):
                return self.send_data(403, {"error": "forbidden"})
            try:
                size = int(self.headers.get("Content-Length", "0"))
                if size < 0 or size > 1114112:  # room for CAS-bound long questions
                    raise ValueError("request too large")
                body = json.loads(self.rfile.read(size))
                if not isinstance(body, dict):
                    raise ValueError("request must be an object")
                path = urlsplit(self.path).path
                if path == "/api/assemble/status":
                    provider = os.environ.get("STREAM_ASSEMBLE_PROVIDER", "")
                    return self.send_data(200, {"configured": bool(provider and Path(provider).is_file()),
                        "standing": "partial", "discovery_grants": "nothing"})
                if path == "/api/assemble/call":
                    return self.send_data(200, assemble_provider(body, app))
                with app.lock:
                    if path in ("/api/writer/cas/put",
                                "/api/writer/cas/read"):
                        # Token gate in do_POST header, plus the
                        # viewer boundary on read below.
                        if path.endswith("/put"):
                            text = body.get("text")
                            if not isinstance(text, str):
                                raise ValueError("text must be a string")
                            data = text.encode("utf-8")
                            digest = app.writer.cas.put(data)
                            return self.send_data(200, {
                                "digest": digest, "bytes": len(data),
                                "state": "present-verified"})
                        digest = body.get("digest", "")
                        # Viewer boundary: private CAS material is
                        # owner-only authenticated reveal. The token
                        # gate above names no viewer; digest
                        # knowledge grants nothing. Public/internal
                        # references keep token-gated behaviour; an
                        # unreferenced object is private with no
                        # resolvable owner and never reveals here.
                        owners = viewer_auth.cas_private_owners(
                            app.writer, digest)
                        if owners is not None:
                            try:
                                viewer_auth.authorize_private(
                                    app.writer, body, owners, "cas-read",
                                    {"digest": digest})
                            except viewer_auth.ViewerRefusal as exc:
                                return self.send_data(
                                    exc.status, exc.body())
                        state = app.writer.cas.status(digest)
                        if state != "present-verified":
                            return self.send_data(200, {
                                "digest": digest, "state": state,
                                "text": None})
                        data = app.writer.cas.get(digest)
                        return self.send_data(200, {
                            "digest": digest, "state": state,
                            "bytes": len(data),
                            "text": data.decode("utf-8")})
                    if path == "/api/writer/provision":
                        try:
                            return self.send_data(200, provision_service.provision(
                                app.writer,
                                board=body.get("board", "babb-work"),
                                owner=body.get("owner", "morgen"),
                                template=body.get("template", "work"),
                                parent=body.get("parent"),
                                own_log=body.get("own_log") is True))
                        except writer_boundary.EnvelopeError as exc:
                            return self.send_data(400, {"error": str(exc),
                                "census": True})
                        except provision_service.ProvisionError as exc:
                            return self.send_data(409, {"error": str(exc)})
                    if path in ("/api/registry/list",
                                "/api/registry/describe",
                                "/api/registry/verify"):
                        try:
                            if path.endswith("/list"):
                                return self.send_data(
                                    200, registry_service.list_declarations())
                            if path.endswith("/verify"):
                                return self.send_data(
                                    200, registry_service.verify())
                            return self.send_data(200, registry_service.describe(
                                body.get("id", "")))
                        except registry_service.RegistryError as exc:
                            return self.send_data(400, {"error": str(exc)})
                    if path in ("/api/logger/capture",
                                "/api/logger/list",
                                "/api/logger/read"):
                        try:
                            if path.endswith("/capture"):
                                return self.send_data(200, logger_service.capture(
                                    app.writer,
                                    board=body.get("board", "babb-work"),
                                    principal=body.get("principal", "root"),
                                    recorder=body.get("recorder"),
                                    operator_stance=body.get(
                                        "operator_stance", "operator"),
                                    text=body.get("text", ""),
                                    topic=body.get("topic", "stream"),
                                    sensitivity=body.get(
                                        "sensitivity", "private"),
                                    request_key=body.get("request_key"),
                                    identity=body.get("identity")))
                            if path.endswith("/list"):
                                d = logger_service.list_notes(
                                    app.writer, body.get("board", "babb-work"),
                                    topic=body.get("topic"),
                                    sensitivity=body.get("sensitivity"),
                                    search=body.get("search"))
                                d["notes"], d["reveal"] = _gate_items(
                                    app, body,
                                    body.get("board", "babb-work"),
                                    d["notes"],
                                    filter_active=bool(
                                        body.get("topic")
                                        or body.get("search")))
                                d["count"] = len(d["notes"])
                                return self.send_data(200, d)
                            note = logger_service.read_note(
                                app.writer, body.get("board", "babb-work"),
                                body.get("digest", ""))
                            if note:
                                gated, _ = _gate_items(
                                    app, body,
                                    body.get("board", "babb-work"), [note])
                                note = gated[0]
                            return self.send_data(
                                200 if note else 404,
                                note or {"error": "log note not found"})
                        except (logger_service.LoggerError,
                                writer_boundary.EnvelopeError) as exc:
                            return self.send_data(400, {"error": str(exc),
                                "census": True})
                    if path in ("/api/questions/capture",
                                "/api/questions/list",
                                "/api/questions/read",
                                "/api/writer/status"):
                        try:
                            if path.endswith("/capture"):
                                return self.send_data(200, questions_service.capture(
                                    app.writer,
                                    board=body.get("board", "babb-work"),
                                    principal=body.get("principal", "root"),
                                    recorder=body.get("recorder"),
                                    operator_stance=body.get(
                                        "operator_stance", "operator"),
                                    text=body.get("text", ""),
                                    topic=body.get("topic", "stream"),
                                    sensitivity=body.get(
                                        "sensitivity", "private"),
                                    request_key=body.get("request_key"),
                                    identity=body.get("identity")))
                            if path.endswith("/list"):
                                d = questions_service.list_questions(
                                    app.writer, body.get("board", "babb-work"),
                                    topic=body.get("topic"),
                                    sensitivity=body.get("sensitivity"))
                                d["questions"], d["reveal"] = _gate_items(
                                    app, body,
                                    body.get("board", "babb-work"),
                                    d["questions"],
                                    filter_active=bool(body.get("topic")))
                                d["count"] = len(d["questions"])
                                return self.send_data(200, d)
                            if path.endswith("/read"):
                                q = questions_service.read_question(
                                    app.writer, body.get("board", "babb-work"),
                                    body.get("digest", ""))
                                if q:
                                    gated, _ = _gate_items(
                                        app, body,
                                        body.get("board", "babb-work"),
                                        [q])
                                    q = gated[0]
                                return self.send_data(
                                    200 if q else 404,
                                    q or {"error": "question not found"})
                            status = questions_service.writer_status(
                                app.writer, body.get("board", "babb-work"))
                            # Orphan CAS digests are private material
                            # identifiers (missing sensitivity, no
                            # owner): count only, never the digests.
                            status["cas_orphan_count"] = len(
                                status.get("cas_orphans") or [])
                            status["cas_orphans"] = []
                            return self.send_data(200, status)
                        except (questions_service.QuestionsError,
                                writer_boundary.EnvelopeError) as exc:
                            return self.send_data(400, {"error": str(exc),
                                "census": True})
                    if path == "/api/writer/viewer/verify":
                        board_name = namefold.fold_name(body.get("board", "babb-work"), "board")
                        records = app.writer.board(board_name).acts()
                        try:
                            verified = viewer_auth.authorize_private(app.writer, body,
                                {viewer_auth.board_owner(records)}, "board-read", {"board": board_name})
                        except viewer_auth.ViewerRefusal as exc:
                            return self.send_data(exc.status, exc.body())
                        return self.send_data(200, {"board": board_name, "status": "verified",
                            "operator": verified.get("operator"), "note": "Claim is checked again on each read."})
                    if path == "/api/writer/boards":
                        return self.send_data(200, board_index.discover(app.workspace))
                    if path == "/api/writer/boards/awaiting":
                        return self.send_data(200, board_index.awaiting(
                            app.writer, app.workspace, body.get("claims")))
                    if path == "/api/writer/boards/freshness":
                        return self.send_data(200, board_index.freshness(
                            app.workspace, body.get("heads")))
                    if path in ("/api/writer/act", "/api/writer/refusals"):
                        board_name = body.get("board", "babb-work")
                        records = app.writer.board(board_name).acts()
                        # These polish-branch routes expose canonical acts and
                        # an operator-only journal. Require the same bound,
                        # authenticated owner used for raw board reads.
                        try:
                            viewer_auth.authorize_private(
                                app.writer, body,
                                {viewer_auth.board_owner(records)}, "board-read",
                                {"board": namefold.fold_name(board_name, "board")})
                        except viewer_auth.ViewerRefusal as exc:
                            return self.send_data(exc.status, exc.body())
                        if path.endswith("/act"):
                            detail = act_views.act_detail(app.writer, board_name, int(body.get("position", 0)), reveal_private=True)
                            return self.send_data(200 if detail else 404, detail or {"error": "no act at that position"})
                        return self.send_data(200, act_views.refusal_rows(app.writer, board_name))
                    if path == "/api/writer/boards/tree":
                        return self.send_data(200, {
                            "boards": app.writer.boards()})
                    if path == "/api/writer/board-nature":
                        board_name = body.get("board", "babb-work")
                        records = app.writer.board(board_name).acts()
                        visible = board_index._visible_records(records)
                        if len(visible) != len(records):
                            try:
                                viewer_auth.authorize_private(app.writer, body, {viewer_auth.board_owner(records)},
                                    "board-read", {"board": namefold.fold_name(board_name, "board")})
                            except viewer_auth.ViewerRefusal as exc:
                                return self.send_data(200, {"derived": True, "board": board_name,
                                    "partial": True, "reason": exc.reason,
                                    "note": "Nature may depend on withheld acts; authenticate owner to expand."})
                        acts = [{**r["envelope"]["act"], "actor": r["envelope"].get("principal"),
                                 "board": r["envelope"].get("board")} for r in records]
                        return self.send_data(200, gen2_adapter.board_nature(acts, board_name))
                    if path == "/api/writer/import-assemble":
                        import json as _json
                        board_name = body.get("board", "babb-work")
                        board = app.writer.board(board_name)
                        try:
                            records = frame_bridge.assemble_journal_to_reader_records(
                                body["acts_log"].encode())
                        except (ValueError, KeyError) as e:
                            return self.send_data(400, {"error": str(e)})
                        existing = board.acts()
                        if existing:
                            same = ([r.get("act_digest") for r in existing] ==
                                    [r["act_digest"] for r in records])
                            if not same:
                                return self.send_data(409, {
                                    "error": "board already has a different log; "
                                             "import refused, nothing written"})
                            return self.send_data(200, {
                                "status": "already-imported",
                                "verify": board.verify()})
                        stray = writer_boundary.foreign_record(
                            board.name, records)
                        if stray is not None:
                            return self.send_data(422, {
                                "error": "the journal holds records for "
                                         "another board; nothing written",
                                "position": stray})
                        acts = []
                        for rec in records:
                            act = _json.loads(rec["canonical"])
                            verdict = gen2_adapter.judge(act, acts)
                            if not verdict.accepted:
                                return self.send_data(422, {
                                    "error": "kernel refuses imported act",
                                    "position": rec["position"],
                                    "code": verdict.code,
                                    "reason": verdict.reason})
                            acts.append(act)
                        with app.writer._naming({"act": {"kind": "genesis"}}), \
                                board.lock():
                            if app.writer._name_taken({
                                    "board": board.name,
                                    "act": {"kind": "genesis"}}):
                                return self.send_data(409, {
                                    "error": "the board was made meanwhile; "
                                             "nothing written"})
                            for rec, act in zip(records, acts):
                                env = dict(rec["envelope"] or {})
                                env.pop("act_canonical_digest", None)
                                env["act"] = act
                                board.append_act({
                                    "prev": rec["prev"],
                                    "act_digest": rec["act_digest"],
                                    "canonical": rec["canonical"],
                                    "envelope": env})
                        return self.send_data(200, {
                            "status": "imported", "acts": len(records),
                            "verify": board.verify(),
                            "rows": viewer_auth.redact_rows(
                                gen2_adapter.row_model(acts),
                                board.acts()),
                            "state": gen2_adapter.derived_state(acts)})
                    if path == "/api/writer/export-assemble":
                        board_name = body.get("board", "babb-work")
                        board = app.writer.board(board_name)
                        records = board.acts()
                        # The journal carries canonical acts and
                        # envelope context (facets, material
                        # digests, identity claims): a board with
                        # any private record exports only to its
                        # authenticated owner.
                        if viewer_auth.board_is_private(records):
                            try:
                                viewer_auth.authorize_private(
                                    app.writer, body,
                                    {viewer_auth.board_owner(records)},
                                    "export-assemble",
                                    {"board": namefold.fold_name(
                                        board_name, "board")})
                            except viewer_auth.ViewerRefusal as exc:
                                return self.send_data(
                                    exc.status, exc.body())
                        start = body.get("from_sequence", 0)
                        if type(start) is not int or start < 0:
                            return self.send_data(400, {
                                "error": "from_sequence must be a whole "
                                         "number, 0 or more"})
                        journal = frame_bridge.reader_log_to_assemble_journal(
                            records, start)
                        return self.send_data(200, {
                            "format": frame_bridge.FORMAT,
                            "from_sequence": start,
                            "acts_log": journal.decode()})
                    if path == "/api/writer/verify":
                        board = app.writer.board(body.get("board", "babb-work"))
                        return self.send_data(200, board.verify())
                    if path == "/api/writer/demo-seed":
                        receipts = [app.writer.submit(e) for e in
                                    gen2_adapter.grant_demo_envelopes(
                                        body.get("board", "babb-work"))]
                        board = app.writer.board(body.get("board", "babb-work"))
                        acts = [r["envelope"]["act"] | {
                            "actor": r["envelope"]["principal"],
                            "board": r["envelope"]["board"]}
                            for r in board.acts()]
                        return self.send_data(200, {"law": gen2_adapter.LAW,
                            "receipts": receipts,
                            "rows": viewer_auth.redact_rows(
                                gen2_adapter.row_model(acts),
                                board.acts()),
                            "state": gen2_adapter.derived_state(acts)})
                    if path in ("/api/writer/preview", "/api/writer/confirm",
                                "/api/writer/submit", "/api/writer/receipt",
                                "/api/writer/rows"):
                        try:
                            if path.endswith("/preview"):
                                return self.send_data(200, app.writer.preview(body["envelope"]))
                            if path.endswith("/confirm"):
                                return self.send_data(200, app.writer.confirm(
                                    body["envelope"], body["review_id"]))
                            if path.endswith("/submit"):
                                return self.send_data(200, app.writer.submit(body["envelope"]))
                            if path.endswith("/receipt"):
                                receipt = app.writer.receipt(
                                    body["board"], body["request_key"])
                                is_private, owner = \
                                    viewer_auth.receipt_private_owner(
                                        app.writer, body["board"], receipt)
                                if is_private:
                                    try:
                                        viewer_auth.authorize_private(
                                            app.writer, body, {owner},
                                            "receipt",
                                            {"board": namefold.fold_name(
                                                body["board"], "board"),
                                             "request_key":
                                                 namefold.fold_request_key(
                                                     body["request_key"])})
                                    except viewer_auth.ViewerRefusal as exc:
                                        return self.send_data(
                                            exc.status, exc.body())
                                return self.send_data(
                                    200, {"receipt": receipt})
                            board = app.writer.board(body["board"])
                            records = board.acts()
                            acts = [r["envelope"]["act"] | {
                                "actor": r["envelope"]["principal"],
                                "board": r["envelope"]["board"]}
                                for r in records]
                            return self.send_data(200, {"law": gen2_adapter.LAW,
                                "rows": viewer_auth.redact_rows(
                                    gen2_adapter.row_model(acts),
                                    records)})
                        except writer_boundary.EnvelopeError as exc:
                            return self.send_data(400, {"error": str(exc),
                                "census": True})
                    if path == "/api/gen2/log":
                        log = app.child(body.get("name"))
                        if body.get("name") not in app.logs():
                            raise ValueError("open an available local log first")
                        _, _, _, verdicts, _ = stream.decoded_log(log)
                        import view as reader_view
                        records = reader_view.View(
                            (log / "log.stream").read_bytes(), {}).records(verdicts, {})
                        rows = gen2_adapter.rejudge_view(records, board=body["name"])
                        return self.send_data(200, {"law": gen2_adapter.LAW,
                            "rows": rows,
                            "note": "open log rejudged under gen-spec-2; "
                                    "mapping lossy by declaration, legacy "
                                    "verdict shown beside gen-spec-2 verdict"})
                    if path == "/api/gen2/demo":
                        return self.send_data(200, {"law": gen2_adapter.LAW,
                            "rows": gen2_adapter.row_model(gen2_adapter.demo_acts()),
                            "note": "demonstration acts judged live; nothing stored"})
                    if path in ("/api/gen2/judge", "/api/gen2/rows", "/api/gen2/state"):
                        acts = body.get("acts", [])
                        if not isinstance(acts, list) or len(acts) > 1000:
                            raise ValueError("acts must be a list of at most 1000")
                        if path.endswith("/judge"):
                            v = gen2_adapter.judge(body.get("act", {}), acts)
                            return self.send_data(200, {"law": gen2_adapter.LAW,
                                "accepted": v.accepted, "code": v.code,
                                "reason": v.reason, "effects": list(v.effects),
                                "noop": v.noop})
                        if path.endswith("/rows"):
                            return self.send_data(200, {"law": gen2_adapter.LAW,
                                "rows": gen2_adapter.row_model(acts)})
                        return self.send_data(200, gen2_adapter.derived_state(acts))
                    if path == "/api/command":
                        return self.send_data(200, run_reader_command(app, body))
                    if path == "/api/inspect":
                        log = app.child(body.get("name"))
                        details = stream.genesis_details(log)
                        log_items, entries, _, verdicts, _ = stream.decoded_log(log)
                        labels = {}
                        label_source = {"mode": "plain"}
                        if "label_pack" in body:
                            if not isinstance(body["label_pack"], str):
                                raise ValueError("label pack must be UTF-8 text")
                            doc, digest = stream.parse_label_pack(body["label_pack"].encode("utf-8"))
                            labels = doc["labels"]
                            label_source = {"mode": "local preview", "sha256": digest, "binding": "not checked"}
                        import view as reader_view
                        data = (log / "log.stream").read_bytes()
                        use_words = body.get("seed_words", False)
                        if not isinstance(use_words, bool):
                            raise ValueError("seed_words must be true or false")
                        if use_words and log_items[0].get("kernel") != seed.SEED:
                            raise ValueError("seed vocabulary does not match the log kernel")
                        assessments = {}
                        if details["replay"]["status"] == "complete":
                            import support
                            _, _, policy = stream.load(log)
                            assessments = support.assess(data, policy)
                        rendered = reader_view.View(data, labels).records(verdicts, assessments)
                        if not use_words:
                            for record in rendered:
                                record.pop("verb", None)
                        word_source = {"mode": "local preview", "sha256": seed_labels.HASH,
                                       "binding": "not checked"} if use_words else {"mode": "plain"}
                        return self.send_data(200, {"genesis": details, "label_source": label_source,
                            "word_source": word_source, "view": rendered, "entries": [
                            {"position": e["pos"], "facts": e["facts"],
                             "support": assessments.get(e["pos"], []), "verdict": stream.verdict_data(verdicts.get(e["pos"]))} for e in entries]})
                    if path == "/api/table":
                        log = app.child(body.get("name"))
                        items, entries, _, _, _ = stream.decoded_log(log)
                        if items[0].get("kernel") != seed.SEED:
                            raise ValueError("table selection does not match the log kernel")
                        return self.send_data(200, table_view.select(entries, body.get("filters", {})))
                    if path == "/api/state":
                        return self.send_data(200, stream.state_details(app.child(body.get("name"))))
                    if path in ("/api/recovery/prepare", "/api/recovery/commit"):
                        import actions
                        log = app.child(body.get("name"))
                        if path.endswith("/prepare"):
                            return self.send_data(200, actions.recovery_preview(log))
                        return self.send_data(200, actions.recover(log, body.get("review_id")))
                    if path in ("/api/anchor/prepare", "/api/anchor/commit"):
                        import actions
                        log = app.child(body.get("name"))
                        timestamp, recorder = anchor_request(body)
                        if path.endswith("/prepare"):
                            return self.send_data(200, actions.preview(log, timestamp, recorder))
                        result = actions.commit(log, timestamp, recorder, body.get("review_id"))
                        return self.send_data(200, result)
                    if path in ("/api/entry/prepare", "/api/entry/commit"):
                        import entry_actions
                        log = app.child(body.get("name"))
                        if body.get("name") not in app.logs():
                            raise ValueError("open an available local log first")
                        args = (log, body.get("focus"), body.get("category"), body.get("commentary"),
                                None, body.get("mode", "note"), body.get("source"),
                                body.get("member"), body.get("boundary"))
                        if path.endswith("/prepare"):
                            return self.send_data(200, entry_actions.preview(*args))
                        result = entry_actions.commit(log, body.get("focus"), body.get("category"),
                            body.get("commentary"), body.get("review_id"), None,
                            body.get("mode", "note"), body.get("source"),
                            body.get("member"), body.get("boundary"))
                        return self.send_data(200, result)
                    if path == "/api/entry/options":
                        import entry_actions
                        log = app.child(body.get("name"))
                        if body.get("name") not in app.logs():
                            raise ValueError("open an available local log first")
                        return self.send_data(200, entry_actions.identity_options(log))
                    if path == "/api/identity":
                        return self.send_data(200, stream.identity_details(app.child(body.get("name")), body.get("identity")))
                    if path == "/api/prepare":
                        target, args, proposed, digest = prepare_request(app, body)
                        return self.send_data(200, {"directory": target.name,
                            "review_id": digest, "policy_hash": proposed["policy_hash"],
                            "seed_hash": proposed["kernel"], "roots": proposed["roots"],
                            "log_register": proposed["log_reg"], "root_register": proposed["root_reg"],
                            "entries": proposed["entries"], "verdict": "accepted"})
                    if path == "/api/create":
                        target, args, proposed, digest = prepare_request(app, body)
                        if not isinstance(body.get("review_id"), str) or not hmac.compare_digest(body["review_id"], digest):
                            raise ValueError("review the current GENESIS before creating the log")
                        stream.commit_genesis(target, proposed)
                        return self.send_data(200, {"created": target.name, "genesis": stream.genesis_details(target)})
                    if path == "/api/catalog":
                        return self.send_data(200, catalog.inspect(body.get("id")))
                    if path == "/api/pack":
                        name = body.get("name", "")
                        packs = stream.ROOT / "packs"
                        if not isinstance(name, str) or Path(name).name != name or not name.endswith(".pack"):
                            raise ValueError("unknown pack")
                        raw = (packs / name).read_bytes()
                        return self.send_data(200, {"name": name, "sha256": hashlib.sha256(raw).hexdigest(),
                            "format": "PACK/1", "status": "available; not adopted by this action",
                            "content": raw.decode("utf-8")})
                return self.send_data(404, {"error": "not found"})
            except (OSError, ValueError, KeyError, TypeError, UnicodeError, stream.w.WireError) as exc:
                return self.send_data(400, {"error": str(exc)})

    return Handler


def serve(workspace, port=8765, page=None, apps=()):
    app = App(workspace)
    app.page = page
    app.subapps = tuple(apps)
    server = ThreadingHTTPServer(("127.0.0.1", port), handler(app))
    app.port = server.server_address[1]
    print(f"Stream: http://127.0.0.1:{app.port}/  workspace: {app.workspace}  head: {head()}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


def head():
    try:
        out = subprocess.run(["git", "-C", str(HERE), "rev-parse", "--short", "HEAD"],
                             capture_output=True, text=True, timeout=5)
        return out.stdout.strip() or "unknown"
    except Exception:
        return "unknown"


def doctor(workspace):
    ws = Path(workspace).expanduser()
    print(f"stream head: {head()}")
    print(f"workspace: {ws} ({'exists' if ws.is_dir() else 'will be created on serve'})")
    if ws.is_dir():
        logs = sorted(p.name for p in ws.iterdir() if p.is_dir() and (p / "log.stream").is_file())
        print(f"logs: {', '.join(logs) or 'none'}")
        print(f"writer boards: {sorted(p.name for p in (ws / '.writer').iterdir()) if (ws / '.writer').is_dir() else 'none yet'}")
    print("provider token: " + ("set (STREAM_READER_TOKEN)" if os.environ.get("STREAM_READER_TOKEN") else "unset; per-run token generated, Bonjour needs matching token"))
    print("trusted keys: " + ("set (STREAM_BONJOUR_TRUSTED_KEYS)" if os.environ.get("STREAM_BONJOUR_TRUSTED_KEYS") else "unset; signed Bonjour claims will refuse, label-only compose works"))
    print("bind: 127.0.0.1 loopback only")
    return 0


def main():
    parser = argparse.ArgumentParser(description="Stream: Views and bridged services over Stream logs")
    parser.add_argument("workspace", nargs="?", default="~/stream-workspace",
                        help="directory whose immediate children hold logs (default ~/stream-workspace, created if missing)")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--app", metavar="VARIANT", default=None,
                        help="serve a frozen design variant by name from app/variants/ (default: the working index.html)")
    parser.add_argument("--subapp", action="append", default=[], metavar="TITLE=URL",
                        help="show a local program below the top bar and list it in the main menu")
    parser.add_argument("--doctor", action="store_true", help="print workspace/board/provider checks and exit")
    args = parser.parse_args()
    if args.doctor:
        return doctor(args.workspace)
    try:
        page = resolve_app(args.app)
        apps = [subapps.parse(spec) for spec in args.subapp]
    except ValueError as exc:
        parser.error(str(exc))
    Path(args.workspace).expanduser().mkdir(parents=True, exist_ok=True)
    serve(args.workspace, args.port, page, apps)


if __name__ == "__main__":
    raise SystemExit(main())
