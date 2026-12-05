# Zone map 001 — where Stream's work happens (granular)

**Status: draft, proposed for owner review. Nothing here is adopted.** Built
2026-12-03 from the r3 reader on main `0a26d6c`
(`reader/python/stream01b/{cli,kernel,logfile,header,canon,names}.py`).
Every zone and sub-zone names its source; the map carries no copy of the
code. The tracking set is `traces/zones.csv` (same rows, machine-readable).

## Reconciliation — read this first

Two parallel drafts of this map were written on 2026-12-03: the coarse
five-zone map in `notes/zones-001.md` (Z1 decode, Z2 construction, Z3
replay, Z4 submit, Z5 view/render, borders B1–B6, negative space, open
questions Q-Z1–Q-Z4) and this one. They are merged here into **one
numbering**: the filed five zones stand, Z0 Invocation is added in front
(the coarse map starts at Z1), and write/commit — which this draft had as
its own zone — sits as sub-zones Z4.10–Z4.12 inside Z4 submit. This note
**extends** `zones-001.md` with sub-zones, the granularity ladder and
further findings; it does not replace it. The coarse map's borders B1–B6,
its negative space and its open questions Q-Z1–Q-Z4 stand, and are
referenced here rather than repeated.

## The zones

| Zone | Name | What it does | Cost shape |
|---|---|---|---|
| Z0 | Invocation | Process start, interpreter, imports, argv, dispatch | Once per process; interpreter start dominates |
| Z1 | Decode | Stateless, bounded: bytes → header → canonical body → names | O(line), bounded; no I/O, no state |
| Z2 | Construction | The math path: descriptor, tables, law checks, empty state | Fixed: 1 hash + 768 comparisons + op laws |
| Z3 | Replay | Read the file, check the preamble, dispatch framing lines, submit entries | O(N) lines; every command pays it |
| Z4 | Submit | One entry through the 8 stages (P1–P8) to commit-or-refusal, then write | O(N) replay + O(1) pipeline + O(1) write |
| Z5 | View / render | Read-only folds: entries, state, trace, serve | O(N) replay + O(1) per view |

Yes, there are sub-zones within zones — and the start is the most subdivided
part of the map, because launch is where control lives. Z0 has 4, Z1 has 6,
Z2 has 6. The full list is in `traces/zones.csv`; the start is spelled out
here because it is the part the launch contract will select over.

## Z0 — Invocation

- **Z0.1 Process spawn (OS).** Shell → `python3 -I terminal.py …`.
  Needs the OS and the interpreter binary. Failure: interpreter or file
  missing. Nothing of Stream exists yet.
- **Z0.2 Interpreter start (`-I`, isolated).** No user site, no `PYTHONPATH`;
  `terminal.py` puts its own directory on `sys.path` itself. Needs stdlib
  only. Cost: interpreter startup, tens of ms — the largest fixed cost of a
  short command, and the first thing a multi-language init utility changes.
- **Z0.3 Import graph.** `argparse, json, sys, time`, then `stream01b.cli`
  → `header, model, views, kernel, logfile`; the kernel pulls in `hashlib,
  copy, Decimal`. Each import is a file read plus execution. Cost: once per
  process. Failure: a missing module fails before any Stream code runs.
- **Z0.4 argv parse + dispatch.** `argparse` subparsers; the subcommand is
  required; the dispatch dict maps it to `cmd_init / cmd_add / …`. A
  `LogError` becomes `sys.exit("log broken: …")`. Cost: negligible.
  Failure: unknown subcommand → usage error.

## Z1 — Decode (stateless, bounded)

No I/O, no state, a pure function of the line. **This is where the dense
instruction word's decode must live** (Track B): if decoding is expensive
or ambiguous, every follow-on process pays for it, so decode is zone one
for a reason.

- **Z1.1 Byte-length gate.** Line ≤ 65,536 UTF-8 bytes, else refusal 102.
- **Z1.2 Header-length scan.** `header_length` reads the extended-follows
  bit out of the 2nd symbol alone — a one-symbol lookahead decides 5 vs 10
  symbols.
- **Z1.3 Header decode.** 5 or 10 symbols → 30 or 60 bits → fields,
  most-significant-bit first: change 1 · c 7 · extended 1 · opens 1 ·
  closes 1 · roles 4 (s o k m) · estimate 1 · delta 14; extended adds
  absence 3 bits × 4 roles and a 12-bit index, plus a 10th symbol that is
  the XOR fold of the first nine. Refusals 300 (shape/check), 301
  (reserved absence code 7), 302 (delta overflow). The bit views of `c`
  (F = c>>6&1, S = c>>5&1, M = c>>4&1, O = c>>3&1, R = c>>1&3, D = c&1)
  are computed here, not stored anywhere else.
- **Z1.4 Canonical body parse.** `json.loads` with duplicate-key rejection;
  no floats; the re-dump must equal the input byte for byte (sorted keys,
  no whitespace, integers only). Refusals 100 (not canonical), 101 (not
  JSON). This is the JSON spelling's rule — a BitPads spelling would
  replace exactly this sub-zone (Track A).
- **Z1.5 Body shape.** Must be an object; known keys only (101);
  role-presence bits must agree with the body keys (303); absence marks
  must agree with presence (303).
- **Z1.6 Name canonicalisation.** NFC; kind `[a-z][a-z0-9-]{0,31}`; local
  part 1–256 UTF-8 bytes; no control or whitespace characters (400).
  Names are *parsed* here but *resolved* (born) in Z4.4 — the border
  between parsing a name and admitting a thing into the log.

## Z2 — Construction (the math path)

Runs before any log line is read, once per process, inside
`Reader.__init__`. This is the derivation running at launch, which is why
it holds pride of place (P5).

- **Z2.1 Descriptor load.** `read_bytes()` of `spec/kernel.descriptor`.
  Trace: `descriptor.load`. Needs the file present and readable.
- **Z2.2 Descriptor hash.** SHA-256 → K, hex text. Trace:
  `descriptor.hash`. K is the kernel's identity; every log names it on
  line one.
- **Z2.3 Table build.** 128 positions, 4 phases, seed kinds. Trace:
  `tables.build`.
- **Z2.4 Move-law check.** μ = c^1, ν = c^8, σ = c & ~16; for all 128 c:
  both involutions and all three commutations — 768 comparisons. Trace:
  `laws.moves.check`. The single most expensive construction step, still
  trivial in absolute terms, and fixed: it scales with nothing.
- **Z2.5 Operation-law check.** `is` idempotent; `to` legs sum to zero and
  reverse returns; `in` transitive and irreflexive; `may` a fixed point.
  Trace: `laws.ops.check`, laws `["enclose", "call", "cross",
  "self-apply"]`. These are the four relations' behaviours, checked as
  code before any entry is read.
- **Z2.6 State init.** Empty symbol table seeded with the seed kinds;
  roots empty; log None; policy {}; packs []; aliases {}; invalid set;
  items, refusals, members, registry, books (auth + obs), reserved,
  grants, scales, used, readings; time None; chain `"0"*64` (64 zero
  *characters* as hex text, not 32 zero bytes — the chain is text
  throughout); segment 1; `segment_bytes` []; seals []. Trace:
  `state.init`.

Failure mode (finding F-Z2): the law checks use `assert`. A failure raises
`AssertionError`, not a `Refusal`. No refusal code exists for it — the one
path in the whole map with no named refusal (launch-paths row L0.1, open
question Q-Z1 in `zones-001.md`).

## Z3 — Replay

- **Z3.1 File read.** `read_text(encoding="utf-8")` + `splitlines()`.
  Needs the file to exist and decode as UTF-8. Finding F-Z3: r3 has no
  UTF-8 error handling here — a `UnicodeDecodeError` propagates out of
  `lines()`; the v0a CLI names it `Corrupt`. A difference between
  generations, recorded not smoothed over.
- **Z3.2 Preamble check.** Line 0 must equal
  `STREAM/1 kernel=sha256:<K>` (200). The preamble line also joins
  `segment_bytes`, so it is covered by the seal hash.
- **Z3.3 Framing dispatch.** Seal (recompute the segment hash, check the
  chain, 201/202); segment (`prev` must equal the running chain, 202);
  time (parse `t`, backwards → 203, a log error not an entry refusal);
  bind (pack resolve + authority 709 + policy 801 + class 402); refused
  (record the refusal, advance the position counter).
- **Z3.4 Batch grouping.** Consecutive lines sharing a batch id go to one
  `submit_batch`: all-or-nothing on a deep copy of the reader.
- **Z3.5 Per-line submit.** Hands each entry line to Z4.

## Z4 — Submit (one entry, then write)

- **Z4.0 (candidate) The derive probe.** `complete()` runs `derive` on a
  deep copy of the reader to fill in the stored F/S/O bits before encoding
  — a Z3 in miniature inside Z4, costing one pipeline run per submitted
  entry on top of the replay. Open (Q-Z2 in `zones-001.md`): its own zone
  or part of Z4? Recorded here as a candidate sub-zone, not decided.
- **Z4.1–Z4.8 The eight stages P1–P8** from `traces/launch-paths.csv`
  (bytes, chain, header, names/births, derive, links, guards, effect).
  The refusal codes live in the launch-paths CSV; this map does not
  duplicate them.
- **Z4.9 Commit-or-refusal journal.** Accepted → `Result` and the line
  joins `segment_bytes`; refused → `refusals[pos]` records code, reason,
  digest and the line itself, with a trace event.
- **Z4.10 Line assembly.** Accepted lines are appended verbatim; refused
  ones are written as `STREAM/1 refused pos=… digest=… code=…` framing
  lines. The disk never sees state, only lines.
- **Z4.11 File append.** `open("a")` + write + newline. Needs the disk
  writable. Findings: **no fsync** — durability is the OS's business and a
  crash can lose the tail; **single-writer assumed, no locking** — two
  processes appending to one log interleave. Both are facts about this
  implementation, not accusations; a launch profile for a constrained or
  shared store would name them as paths.
- **Z4.12 Seal.** SHA-256 of `segment_bytes`; chain = SHA-256(chain +
  hash); append the seal line and the next segment line.

## Z5 — View / render (read-only)

- **Z5.1 `model.build`.** Replay + views (compact, complete, a, b,
  reading; idiom names from `labels.json`).
- **Z5.2 `state`.** Books, grants, open items, members, registry values,
  printed from folded state.
- **Z5.3 `trace`.** The kernel's event trace as JSON.
- **Z5.4 `serve`.** HTTP server (port 8765) — the browser face. Open
  (Q-Z3 in `zones-001.md`): in a long-lived process, is the replay cached
  or re-run per request? `server.py` not yet read for this note.

## Borders — what crosses, what doesn't

B1–B6 are the coarse map's (`zones-001.md`); B0, B7, B8 are added here.

| Border | From → to | Crosses | Does not cross |
|---|---|---|---|
| B0 | Z0 → Z1/Z2/Z3 | Parsed args, the log path, the subcommand; triggers construction; opens the file | Any log content |
| B1 | Z1 → Z2 | Nothing. Z2 builds from the descriptor, not from decoded text. | Decode and construction are independent — which is why the instruction word's decode can be zone-one cheap. |
| B2 | Z2 → Z3 | The tables (128 positions, 4 phases, seed kinds), K, the policy defaults. | Nothing else. Z3 never re-derives the tables. |
| B3 | Z3 → Z4 | The folded state: books, registry, members, grants, items, refusals, chain, time, segment bytes. The fattest border in the system; every guard in Z4 reads it. | The raw file bytes. Z4's guards never touch the disk directly. |
| B4 | Z4 → file → Z3/Z5 | Appended lines (accepted entries, refused framing lines, anchors, seals, binds). **The file is the border.** There is no in-memory handoff from submit to view. | No state object, no shared memory. In the current terminal every command is a fresh process anyway, so the file is the only border that exists. |
| B5 | Z3 → Z5 | The folded state, re-computed by Z5's own replay. | Z4's state. Z5 rebuilds rather than trusting. |
| B6 | Z1 ↔ Z5 | A decoded header alone. `views.*` are pure functions of a Header — a line can be rendered (compact, complete, glyphs, reading) with no folded state, no log, no kernel tables. | Everything else. This is the cheapest border in the system, and the reason a lens is arithmetic: mask bits, don't re-read payloads. |
| B7 | Z1 → Z4 | The decoded header, the canonical body. | The raw line (except for digest/accounting). |
| B8 | within Z4 | Derived F/S/O → the 500 check; slots, births, link → guards; `used_grant` → effect. | The disk, the raw line. |

The border that matters most for the launch contract is B2: construction
hands a law-checked reader to replay, and replay trusts nothing the file
says beyond what the pipeline re-proves. A cheaper opening is, concretely,
a different choice at B2/B3 — which checks replay performs, and which it
defers — and the deferral must be a named path, not an omission (P6).

## Infra vs inter — what each zone needs

| Zone | Infra (from the machine) | Inter (from another zone) |
|---|---|---|
| Z0 | OS, interpreter, argv | None |
| Z1 | CPU only — no I/O, no state | None: a pure function of the line |
| Z2 | One file read (descriptor) + CPU (hash, law checks) | None: no log content |
| Z3 | File read, UTF-8 decode | Z2's Reader (K, tables) |
| Z4 | Disk append (Z4.11) + clock for `now` (anchor/seal); otherwise CPU only | Z2's tables + Z3's folded state so far |
| Z5 | stdout / HTTP socket | Z3's folded state + trace (rebuilt by its own replay) |

Z1 is the pure zone: it needs nothing from the machine beyond CPU, and
nothing from any other zone. The pipeline half of Z4 is pure the same way
— it needs nothing from the machine beyond CPU, only folded state. That is
why the dense instruction word's decode belongs in Z1 and the pipeline
belongs in Z4. The zones that touch the machine are Z0, Z2 (descriptor),
Z3 (the file), Z4.11 (the disk), Z5 (the socket).

## Granularity ladder — how deep this map can go

The user asked for the levels, not just the level we're at. The ladder:

- **L1 Zones (Z0–Z5).** The coarse map (`zones-001.md`). The level the
  launch contract selects over: a profile is a selection of zones and
  sub-zones.
- **L2 Sub-zones (Z0.1–Z5.4).** This map. The level admission rules are
  written at: each sub-zone has a trigger, an admits and a refuses.
- **L3 Operations.** Individual function calls and checks inside a
  sub-zone — `hdr.decode`'s `take()` loop, `canon.loads_canonical`'s
  re-dump comparison, `_check_move_laws`' six assertions per c,
  `_resolve`'s kind-ensure-then-birth sequence. Not enumerated here; each
  sub-zone names its operations by reference to the source file, and L3 is
  where a per-operation cost table would be built (with more time: measure
  each operation on a 1,200-job workload, as the Lenses lab did). Open
  (Q-Z4 in `zones-001.md`): the `step.limit` policy (refusal 708, "step
  limit reached") is a zone cost cap of some kind — where is it enforced,
  and against which zone's steps? Not yet traced; L3 is where that gets
  answered.
- **L4 Bit level.** The 30-bit header layout (field order,
  most-significant-bit first, 5 symbols × 6 bits), the extended 60-bit
  form, the XOR-fold 10th symbol, the alphabet index mapping, the delta's
  14-bit range (0–16,383). **Rock bottom for the design**: below this, the
  design makes no distinctions. This level is enumerated in this map for
  the header (Z1.3) and named for the rest (the canonical body's byte
  rules live at L5). Going deeper than L4 is not designing Stream — it is
  designing the machine Stream runs on.
- **L5 Byte level.** UTF-8 decoding of lines, newline splitting, hex-text
  hashes, canonical JSON byte rules (sorted keys, no whitespace, integers
  only). Worth naming because the kernel *sidesteps* endianness by storing
  hashes as hex text and headers as ASCII characters — that is a design
  decision, not an accident, and a binary spelling (Track A) would have to
  make it deliberately instead. Enumerate when a spelling is designed.
- **L6 OS / syscall level.** `read`/`write` syscalls, page cache, file
  descriptors, process spawn, interpreter startup time, signal handling.
  The kernel assumes these work. A launch profile for constrained hardware
  would name them — which syscalls a profile may make, what it does when
  the page cache is cold, how it behaves under `SIGTERM` mid-append. Not
  the kernel's design, but the launch contract's environment.
- **L7 Hardware / chip level.** Instruction ordering, cache lines, branch
  prediction, SHA-256 hardware acceleration (or its absence), memory
  ordering for multi-writer, disk-controller write ordering and durability.
  These influence bit ordering and process sequencing from below: the
  header's MSB-first field order is a choice that has to survive every
  layer below it unchanged; the seal's hash covers bytes, so
  crash-consistency rests on the disk's write ordering, and the kernel
  performs no `fsync` (Z4.11). Outside the kernel's control; flagged here
  for agents with hardware knowledge, not decided here. The open question
  for that work: which L7 facts change a launch profile's choices, and
  which are invisible to the design above L4?

## Findings recorded

- **F-Z1.** `_check` (even/odd XOR parity) is defined in `header.py` but
  the short header carries no check bits — the check machinery exists, the
  bits don't fit (item 11, in code as well as in the spec).
- **F-Z2.** Law-check failure raises `AssertionError`; no refusal code
  exists (launch-paths row L0.1; Q-Z1).
- **F-Z3.** r3's `lines()` has no UTF-8 error handling; v0a names the
  same condition `Corrupt`.
- **F-Z4.11.** No `fsync` on append; single-writer assumed, no locking.
- **F-Z1.2.** `header_length` decides 5 vs 10 symbols from one bit of
  the 2nd symbol alone.
- **F-Z2.6.** The chain starts as `"0"*64` — 64 zero characters as hex
  text, not 32 zero bytes.
