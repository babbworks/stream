# Writer process boundary — staged design, 2026-12-19

Status: staged locally, not pushed, not adopted. Owner decision still
owed: which deployment mode is canonical for Morgen's setup (below).

## The seam

`writer_boundary.Writer` is already transport-free: envelope in,
receipt out, law-blind behind `judge`, one serialized lane per board.
`writer_service.py` (staged beside it) exposes exactly that surface as
its own process without changing envelope or receipt semantics:

| Mode | Transport | Who uses it |
|---|---|---|
| in-process | direct import | Stream app today (`server.py` lazy Writer) |
| subprocess | `--stdio`, one JSON `{path, body}` line in, one JSON receipt line out | Bonjour provider contract; Assemble provider spawn |
| HTTP | `--port`, `POST /api/writer/<op>` | Assemble provider backend (`ASSEMBLE_BACKEND_URL`), remote Bonjour |

Operations, all modes identical: `preview`, `confirm`, `submit`,
`submit-batch`, `receipt`, `status`, `verify`. Same envelope fields,
same census, same receipts. A caller cannot tell which mode judged it
except by latency — that is the point of the seam.

## One writer per board

Unchanged in every mode: `BoardLog.lock()` takes the thread lock plus
an advisory `flock` on `.writer.lock` for the whole confirm
(receipt-index check → re-judge → append → fsync). Two Writer
processes on one workspace therefore serialize correctly; they do not
need to know about each other. The lock is per board, so boards never
block each other. Single-host only: `flock` does not cross machines —
multi-host boards need a different lane owner, out of scope here.

## Receipt semantics across the boundary

- **accepted** — act appended and fsynced; receipt carries position,
  canonical act digest, authentication state. Recoverable after a
  lost response: receipt index rebuilds from log + refusal journal,
  never stored as truth.
- **refused** — kernel verdict or material/CAS refusal; durable in
  `refusals.jsonl`, binds the request key across restarts. A refusal
  is a receipt (HTTP 200), never a transport error. The journal is
  operator-only and kept forever (hardening Card 1): code/clause/
  reason preserved, file mode 0600, status exposes only a count,
  never board-visible, no expiry or digest-only reduction.
- **partial** — batch frames only: members expand to separate acts,
  per-act receipts returned, overall `partial` when some accepted and
  some did not. Atomic all-or-nothing only when the bridge record
  declares the operation indivisible (Card 4); a submitter `atomic`
  flag in envelope, bridge object, or batch body refuses at census,
  and the declaration is never a log act.
- **unknown** — append outcome uncertain, or transport failure after
  submit. Never auto-retried by the service; caller reconciles with
  `receipt` / exact retry under the same request key. Same key +
  different envelope is a census error, in every mode.
- **census error** — undeclared field/facet/bucket, bad digest form,
  identity failure: HTTP 400 / `{"census": true}`, explicitly not a
  kernel verdict.
- **stale** — confirm whose review_id no longer matches the log head:
  nothing written, re-preview.

## Request keys and material (hardening Cards 2-3)

The client proposes the request key before submit (Bonjour intent
persisted first, exact envelope incl. key signed); the Writer
validates its format and namespaces it under the authenticated
caller. Receipts return the canonical namespaced key
(`caller:proposed`) plus the proposed key; the stored envelope is
never mutated. Receipt lookup accepts the canonical key, or a bare
proposed key only when one caller used it on that board. Text
material is sensitivity-dependent: private always CAS regardless of
length, internal/public inline up to 1024 bytes, CAS beyond.

## Authentication: two distinct checks, fixed points

1. **Transport token** (HTTP mode only): `STREAM_WRITER_TOKEN`
   (fallback `STREAM_READER_TOKEN`), `X-Stream-Token` or Bearer,
   constant-time compare, checked before census. No token configured
   = service refuses to start. Stdio mode inherits the parent process
   boundary — whoever can spawn it already holds the workspace.
2. **Bonjour signed claim**: verified inside
   `writer_boundary.validate_envelope` against
   `STREAM_BONJOUR_TRUSTED_KEYS`, at census, before judging — the
   verification point is identical in-process, subprocess and HTTP.
   Receipts state `verified` / `label-only` / `unverified-import`
   honestly. Scope pin grants nothing; board grants govern.

## Deployment guidance (recommendation, not decision)

- Laptop daily use: Stream app in-process stays simplest; nothing to
  supervise.
- Bonjour/Assemble on the same machine: subprocess stdio — no port,
  no token to manage, process boundary gives crash isolation.
- Assemble provider as a standing service, or Bonjour from another
  machine: HTTP mode with token, loopback or private network only.
  The Assemble provider already forwards HTTP, so pointing
  `ASSEMBLE_BACKEND_URL` at a standalone Writer needs no provider
  change.

## What this does not decide

- Canonical mode for Morgen's Babb setup (owner tap).
- Multi-host board ownership / lock service.
- Writer supervision (launchd/systemd/pipx packaging) — packaging lane.
- Whether Stream app should ever *require* the external Writer
  (it should not: in-process remains a supported mode).

## Evidence

`kernel/v0.1c/tests/test_writer_service.py`: grant-demo five envelopes
accepted over stdio subprocess, exact retry idempotent, receipt and
status (5 acts, chain ok, head `47912331…`) read back, census and
unmapped-op refusals; same status over HTTP with token, 401 without;
no-token start refusal. Temp workspace, disposable data.
