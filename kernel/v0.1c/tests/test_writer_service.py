#!/usr/bin/env python3
"""Writer process-boundary tests: submit/receipt/status over stdio
subprocess and HTTP, against a temp workspace. Run from stage root:
  python3 kernel/v0.1c/tests/test_writer_service.py
Expects sibling app modules (writer_boundary, gen2_adapter) beside
writer_service.py once landed; in staging, READER_APP env points at
the existing app dir."""
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import urllib.request

APP = pathlib.Path(os.environ.get(
    "READER_APP",
    pathlib.Path(__file__).resolve().parents[1] / "app"))
STAGE_APP = pathlib.Path(__file__).resolve().parents[1] / "app"
sys.path.insert(0, str(APP))
import gen2_adapter  # noqa: E402

SERVICE = STAGE_APP / "writer_service.py"
ENV = {**os.environ, "PYTHONPATH": str(APP)}


def stdio_roundtrip(workspace):
    proc = subprocess.Popen(
        [sys.executable, str(SERVICE), str(workspace), "--stdio"],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, env=ENV)

    def call(path, body):
        proc.stdin.write(json.dumps({"path": path, "body": body}) + "\n")
        proc.stdin.flush()
        return json.loads(proc.stdout.readline())

    envs = gen2_adapter.grant_demo_envelopes()
    receipts = [call("/api/writer/submit", {"envelope": e}) for e in envs]
    assert [r["status"] for r in receipts] == ["accepted"] * 5, receipts
    retry = call("/api/writer/submit", {"envelope": envs[0]})
    assert retry["status"] == "accepted" and retry["position"] == 1, retry
    got = call("/api/writer/receipt",
               {"board": "babb-work", "request_key": "demo-post-30"})
    assert got["receipt"]["status"] == "accepted", got
    status = call("/api/writer/status", {"board": "babb-work"})
    assert status["acts"] == 5 and status["ok"], status
    bad = call("/api/writer/submit", {"envelope": {"request_key": "x"}})
    assert bad.get("census"), bad
    unmapped = call("/api/writer/nope", {})
    assert unmapped.get("census"), unmapped
    proc.stdin.close()
    proc.wait(timeout=10)
    return status


def http_roundtrip(workspace):
    env = {**ENV, "STREAM_WRITER_TOKEN": "test-token"}
    proc = subprocess.Popen(
        [sys.executable, str(SERVICE), str(workspace), "--port", "0"],
        stdout=subprocess.PIPE, text=True, env=env)
    try:
        line = proc.stdout.readline()
        base = line.split("http://", 1)[1].strip().rstrip("/")
        body = json.dumps({"board": "babb-work"}).encode()
        req = urllib.request.Request(
            f"http://{base}/api/writer/status", data=body,
            headers={"Content-Type": "application/json"})
        try:
            urllib.request.urlopen(req, timeout=5)
            raise AssertionError("unauthenticated request accepted")
        except urllib.error.HTTPError as exc:
            assert exc.code == 401, exc.code
        req.add_header("X-Stream-Token", "test-token")
        with urllib.request.urlopen(req, timeout=5) as resp:
            status = json.loads(resp.read())
        assert status["acts"] == 5 and status["ok"], status
        return status
    finally:
        proc.terminate()
        proc.wait(timeout=10)


def no_token_refuses(workspace):
    env = {k: v for k, v in ENV.items()
           if k not in ("STREAM_WRITER_TOKEN", "STREAM_READER_TOKEN")}
    proc = subprocess.run(
        [sys.executable, str(SERVICE), str(workspace), "--port", "0"],
        capture_output=True, text=True, env=env, timeout=10)
    assert proc.returncode == 2 and "refusing" in proc.stderr, proc


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        workspace = pathlib.Path(tmp)
        print("stdio:", stdio_roundtrip(workspace))
        print("http:", http_roundtrip(workspace))
        no_token_refuses(workspace)
        print("no-token refusal ok")
    print("writer service boundary tests ok")
