# STREAM

For the latest design direction, read the [current design vision](docs/overview/current-design-vision.md), the [candidate seed language](docs/creation/review/15-candidate-seed-language-and-activation.md), and the [conversation coverage audit](docs/creation/review/17-conversation-coverage-and-open-obligations.md). The implementation described below and the newer design proposals have distinct status.

One append-only log of acts by people, machines and AI agents, with what each
act consumed. Balances, boards, traces and the applications themselves are
functions of that log.

This is the first Rust implementation. How the design came about, and the
decisions behind it, are in [`docs/creation/`](docs/creation/), with the
reasoning step by step in [`docs/creation/analysis/`](docs/creation/analysis/)
and the design documents in [`docs/overview/`](docs/overview/).

## Design record

[`design/`](design/) is the versioned, ongoing record of the whole standard:
what exists, how it relates, its status and the earlier designs that led to it.
The Rust code here is built on parts of that design and is not itself a design
version.

## Kernel

```
kernel = sha256:fed5b36e80bad10c0545aa82ad5996175cebeb56e0af166162ddb5ff0c09202b
```

[`spec/kernel.descriptor`](spec/kernel.descriptor) is the kernel: about one
page, and its hash is its identity. Every log starts with
`STREAM/1 kernel=sha256:<hash>` and is read under exactly that kernel.
[`spec/conformance/`](spec/conformance/) holds sample logs that every
implementation must judge the same way.

Every spec version, from the v0a kernel descriptor to the v0.1b draft, is listed in
[`spec/versions/`](spec/versions/); its README explains versions, subversions and
revisions, and how lab findings are promoted into the next revision. Readers live in
[`reader/`](reader/), each with its own register, tests and recorded runs. The [lens register](spec/lenses/)
traces the view families and how to specify their methods against STREAM.

## Crates

| Crate | What it does |
| --- | --- |
| `stream-kernel` | Entry grammar, canonical JSON, exact decimals, the 64 verbs and the phase (one type byte), addresses, hashing, seals. `no_std`: builds for servers, `wasm32-unknown-unknown` and `thumbv7em-none-eabihf`. Depends only on `sha2`. |
| `stream-log` | Append-only segments in any `Store` (a directory, or memory), receipts, retries by `(rec, ps)`, journaled rejections, authority from genesis roots and grants, the Register, pack adoption, seals, verification, capture gaps. |
| `stream-books` | Built-in views as pure folds: balances from explicit legs and implied `use`, Close by hash, span pairing, attribution with remainders, utilisation and parallelism. |
| `stream-codec` | Run form: shared context once, then deltas. Decodes byte for byte to canonical lines. |
| `stream-cli` | The `stream` command. |
| `stream-wasm` | The log's rules for the browser: the same `Log` over memory, behind one JSON entry point. Used by [`web/`](web/). |

## Quick start

```sh
cargo build --release
S=target/release/stream
$S init ./demo --log demo --root actor:founder --tz Europe/London
$S adopt ./demo --as actor:founder packs/si-units@1.pack
$S adopt ./demo --as actor:founder packs/agent-ops@1.pack
$S append ./demo --as actor:founder '1752300002 GRANT host:build-01 {"for":"agent:*","may":"record","to":"host:build-01"}'
echo '1752300000 R:ACT( task-42 {"actor":"agent:claude-07","ps":1,"run":"k42"}' | $S append ./demo --as host:build-01
echo '1752300060 R:ACT) task-42 {"actor":"agent:claude-07","pool":"host:build-01","ps":2,"run":"k42","use":{"J":"610","xs":"41.0"}}' | $S append ./demo --as host:build-01
$S seal ./demo
$S close ./demo --as actor:founder --book -
$S view ./demo balances
$S verify ./demo
```

## An entry

```
<time> [P:]VERB[phase] <object> <canonical JSON payload>
1752300000.1 R:QUERY( task-42 {"actor":"agent:claude-07","parent":"k42","ps":2,"rec":"host:build-01","run":"k42.m1"}
```

The phase marks are `(` begin, `)` end, `*` sample, and nothing for an
instant. The profile is an optional uppercase letter. The journal sets `rec`
from the authenticated submitter.

## Decisions made in code

- **Unique verb names.** The Codebook uses ASSIGN for both 0x05 and 0x20, and
  DELEGATE for both 0x0A and 0x37. Here 0x05 is `ASSIGN_CLASS` and 0x37 is
  `DELEGATE_EVENT`. Mapping to ZAKO is by code.
- **Four fields, not five.** Verb and phase replace v1's OP and action. v1
  logs come in through an importer, not unchanged.
- **Integers only in canonical JSON.** Quantities are decimal strings, and `~`
  marks an estimate.
- **Rejections are ACK entries carrying `refused`.** A retry gets the same
  answer, and capture gaps count them as received.
- **Implied postings.** An end-phase entry with `use` and `pool` moves each
  quantity from the pool to the activity. Nothing extra is written.
- **Amending a declaration** carries `set`, which is merged into the Register entry.
- **Authority.** CREATE, BIND, GRANT, REVOKE and COMMIT need a root or an admin
  grant. Recording for another actor needs a `record` grant whose `for`
  pattern matches.

## Status

- **Built and tested:** kernel, log, Register, packs, Books, run form, CLI,
  and the browser engine. There are 21 tests, including the conformance
  cases. Clippy is clean.
- **In the browser:** [`web/`](web/) has the Now and Act screens working
  locally, with the simulated agent. See its README.
- **Next:**
  1. A WebAssembly view host (wasmtime, no imports), with `stream-books`
     moving onto it.
  2. Positional payloads and template rows in the run form. The trial reaches
     about 28 times smaller than canonical on meter data; this version reaches
     about 3.2 times.
  3. Packed binary and control-character framing.
  4. A declarative view language.
  5. The web shell.
  6. Importers for Workwarrior `stream.log` v1, Taskwarrior, Timewarrior and hledger.
  7. A C interface for ZAKO devices.
  8. The Python trial as a second implementation, run against the conformance logs.
- **Limits:**
  - One writer per log directory.
  - The full Register and index are held in memory.
  - Closes are verified by recomputing from the start of the log, not from a
    checkpoint.

## Research and educational content


## Review trail

- 2026-12-09: The first `lab engage` attempts used `file:<path>#<id>` and unqualified workbook/vector row ids. The tool accepts indexed `element:` ids or exact `file:` paths; spec and vector rows are linked by their source files where they are not in the design prose element index. No files were changed by the rejected reference attempts.
- 2026-12-09: `python3 design/tools/concordance.py where ...` could not run because this machine's Python environment lacks `openpyxl`. The existing `design/register/concordance-ids.csv` was read directly to verify qualified vector ids; the lab source list uses supported file and lab references.
- 2026-12-09: The ODS inspection read the `Read first`, `Pairs`, `Phrases (56)`, and `Groups` sheets in `stream-accounting-pairs.ods`. It confirmed the different denominators; no workbook values were changed.
