#!/usr/bin/env python3
"""Standalone Writer service: the Writer boundary as its own process.

Same envelope, same receipts, three deployment modes (see
docs/WRITER-PROCESS-BOUNDARY.md):
  in-process  Stream app imports writer_boundary.Writer directly (today)
  subprocess  this file with --stdio: one JSON {path, body} per line in,
              one JSON receipt per line out (Bonjour provider contract)
  http        this file with --port: POST /api/writer/<op>, token auth

Auth: STREAM_WRITER_TOKEN (falls back to STREAM_READER_TOKEN) bearer/
X-Stream-Token header, checked before census (401
missing-or-invalid-stream-token). The token names no viewer:
receipt lookup for private material additionally requires an
authenticated board-owner viewer_envelope in the body (see
viewer_auth); public/internal receipts keep token-only behaviour.
Bonjour signed claims
verify inside writer_boundary.validate_envelope against
STREAM_BONJOUR_TRUSTED_KEYS — the verification point does not move
with deployment mode. No token configured in http mode = refuse to
start (fail closed); stdio mode inherits the parent process boundary.
"""
from __future__ import annotations

import argparse
import hmac
import json
import os
import pathlib
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import gen2_adapter  # noqa: E402
import namefold  # noqa: E402
import viewer_auth  # noqa: E402
import writer_boundary  # noqa: E402

OPS = ("preview", "confirm", "submit", "submit-batch", "receipt",
       "status", "verify")


def trusted_keys() -> dict:
    trusted = {}
    for pair in os.environ.get("STREAM_BONJOUR_TRUSTED_KEYS", "").split(","):
        if "=" in pair:
            name, key = pair.split("=", 1)
            trusted[namefold.try_fold(
                lambda v: namefold.fold_name(v, "operator"),
                name.strip())] = key.strip()
    return trusted


def make_writer(workspace: pathlib.Path) -> writer_boundary.Writer:
    return writer_boundary.Writer(
        workspace / ".writer", gen2_adapter.judge,
        canonicalize=gen2_adapter.canonical_act,
        trusted_identity_keys=trusted_keys())


def dispatch(writer: writer_boundary.Writer, path: str, body: dict) -> dict:
    """One operation, transport-free. Census errors raise EnvelopeError;
    kernel refusals return as receipts, never as transport errors."""
    op = path.rstrip("/").rsplit("/", 1)[-1]
    if op == "preview":
        return writer.preview(body["envelope"])
    if op == "confirm":
        return writer.confirm(body["envelope"], body["review_id"])
    if op == "submit":
        return writer.submit(body["envelope"])
    if op == "submit-batch":
        if "atomic" in body:
            # Card 4: indivisibility is declared in the bridge
            # record; a submitter flag refuses at census.
            raise writer_boundary.EnvelopeError(
                "submitter cannot declare atomicity; indivisibility "
                "is declared in the bridge record")
        receipts = writer.submit_batch(body["envelopes"])
        statuses = [r["status"] for r in receipts]
        overall = ("accepted" if all(s == "accepted" for s in statuses)
                   else "partial" if "accepted" in statuses else
                   "unknown" if "unknown" in statuses else "refused")
        return {"status": overall, "receipts": receipts}
    if op == "receipt":
        receipt = writer.receipt(body["board"], body["request_key"])
        is_private, owner = viewer_auth.receipt_private_owner(
            writer, body["board"], receipt)
        if is_private:
            viewer_auth.authorize_private(
                writer, body, {owner}, "receipt",
                {"board": namefold.fold_name(body["board"], "board"),
                 "request_key": namefold.fold_request_key(
                     body["request_key"])})
        return {"receipt": receipt}
    if op in ("status", "verify"):
        board = writer.board(body.get("board", "babb-work"))
        result = board.verify()
        return {"board": namefold.fold_name(
                    body.get("board", "babb-work"), "board"),
                "acts": len(board.acts()),
                "refusals": len(board.refusals()), **result}
    raise writer_boundary.EnvelopeError(f"unmapped writer op {op!r}")


def serve_stdio(writer) -> int:
    for line in sys.stdin:
        if not line.strip():
            continue
        try:
            req = json.loads(line)
            out = dispatch(writer, req["path"], req.get("body") or {})
        except viewer_auth.ViewerRefusal as exc:
            out = {**exc.body(), "status_code": exc.status}
        except writer_boundary.EnvelopeError as exc:
            out = {"error": str(exc), "census": True}
        except Exception as exc:  # outcome uncertain, never fake success
            out = {"status": "unknown", "error": f"{type(exc).__name__}: {exc}"}
        sys.stdout.write(json.dumps(out) + "\n")
        sys.stdout.flush()
    return 0


def serve_http(writer, port: int, token: str) -> int:
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def do_POST(self):
            given = (self.headers.get("X-Stream-Token")
                     or self.headers.get("Authorization", "")
                     .removeprefix("Bearer "))
            if not hmac.compare_digest(given, token):
                return self._send(401, {
                    "error": "unauthenticated",
                    "reason": "missing-or-invalid-stream-token"})
            try:
                body = json.loads(self.rfile.read(
                    int(self.headers.get("Content-Length", 0))) or b"{}")
                return self._send(200, dispatch(writer, self.path, body))
            except viewer_auth.ViewerRefusal as exc:
                return self._send(exc.status, exc.body())
            except writer_boundary.EnvelopeError as exc:
                return self._send(400, {"error": str(exc), "census": True})
            except Exception as exc:
                return self._send(500, {"status": "unknown",
                                        "error": f"{type(exc).__name__}: {exc}"})

        def _send(self, code, obj):
            data = json.dumps(obj).encode()
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"writer service: http://127.0.0.1:{server.server_address[1]}/",
          flush=True)
    server.serve_forever()
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workspace", help="directory holding .writer/")
    parser.add_argument("--stdio", action="store_true",
                        help="JSON-lines subprocess mode")
    parser.add_argument("--port", type=int, default=8767)
    args = parser.parse_args(argv)
    workspace = pathlib.Path(args.workspace)
    workspace.mkdir(parents=True, exist_ok=True)
    writer = make_writer(workspace)
    if args.stdio:
        return serve_stdio(writer)
    token = (os.environ.get("STREAM_WRITER_TOKEN")
             or os.environ.get("STREAM_READER_TOKEN"))
    if not token:
        print("refusing to start: set STREAM_WRITER_TOKEN", file=sys.stderr)
        return 2
    return serve_http(writer, args.port, token)


if __name__ == "__main__":
    raise SystemExit(main())
