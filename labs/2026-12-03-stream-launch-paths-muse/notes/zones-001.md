# Zones of execution — draft 001

**Status: draft, proposed for owner review. Nothing here is adopted.** This note
maps the r3 reader (`reader/python/stream01b/`, base `0a26d6c`) into zones of
execution: bounded stretches of computation with a stated cost, stated needs,
and stated borders. It is the foundation for the cost model (P6), the launch
profiles (Track C) and the dense instruction word (Track B). The zone map is
drawn from the code as it runs today; where the code's behaviour differs from
the spec's story, that is a finding, not a correction.

## The five zones

| Zone | Name | What it does | Functions (r3) | Cost | Infra needs | Inter needs | Failure modes |
|---|---|---|---|---|---|---|---|
| Z1 | Decode | Turns raw text into a parsed header + canonical body. No state, no I/O. | `header.decode/encode/header_length`, `canon.loads_canonical/dumps`, `names.canonical/split`, `writer.line_of/body_of`, `views.*` (pure) | O(line length), one line at a time | CPU + memory for one line. No disk, no clock, no network. | None — constants only (alphabet, bit layout, BODY_KEYS). | 1xx bytes/canonical; 3xx header (300, 301, 302, 303). |
| Z2 | Construction | Builds the kernel's tables and checks its laws. **This is the math path running.** | `Reader.__init__`: descriptor hash K, tables build (128 positions, 4 phases, seed kinds), `_check_move_laws` (768 comparisons), `_check_operation_laws` | Once per process; 768 + op-law comparisons | Reads one file (the descriptor); CPU. | None — self-contained. | Descriptor unreadable/missing; **a law-check failure has no refusal code and no journaling (open row L0.1).** |
| Z3 | Replay | Reads the whole log and folds it into state. The pricey zone. | `LogFile.reader/lines`, `Reader.open`, `_preamble`, `_framing` (seal/segment/time/bind/refused), `submit/submit_batch` in replay mode | O(N lines × pipeline), on **every** command that touches a log | Full disk read; memory for the whole folded state. | Z2's tables + K. | 200 preamble; 201/202 seal/chain; 203 backwards anchor; 213 policy. |
| Z4 | Submit | Accepts one entry (or one batch) on top of replayed state. | `LogFile.append` (incl. `complete` — the derive probe on a copy), `preview`, `Reader.submit/submit_batch`, `_entry` (8 stages), `_apply`, `LogFile.anchor/seal/bind` | O(N) replay + O(1) pipeline — **every add pays a full replay before it writes one line.** | Disk read (via Z3) + disk append; clock for `now` (anchor/seal). | Z3's folded state (books, registry, members, grants, items, refusals, chain, time). | Any pipeline refusal 1xx–8xx, journaled as a refused framing line. |
| Z5 | View/render | Renders replayed state for a human or a browser. Read-only, but not cheap. | `model.build`, `views.*`, `cmd_show/cmd_state/cmd_trace`, `server.serve` | O(N) replay + O(state) render (positions table over all 128, notices per principal, trace last 3000) | Disk read (via Z3); network for `serve`. | Z3's state — **rebuilt by its own replay; it does not trust Z4's state.** | LogError → "log broken" (code, reason, line). |

## The borders — what crosses, and what doesn't

| Border | From → to | What crosses | What does not cross |
|---|---|---|---|
| B1 | Z1 → Z2 | Nothing. Z2 builds from the descriptor, not from decoded text. | Decode and construction are independent — which is why the instruction word's decode can be zone-one cheap. |
| B2 | Z2 → Z3 | The tables (128 positions, 4 phases, seed kinds), K, the policy defaults. | Nothing else. Z3 never re-derives the tables. |
| B3 | Z3 → Z4 | The folded state: books, registry, members, grants, items, refusals, chain, time, segment bytes. The fattest border in the system; every guard in Z4 reads it. | The raw file bytes. Z4's guards never touch the disk directly. |
| B4 | Z4 → file → Z3/Z5 | Appended lines (accepted entries, refused framing lines, anchors, seals, binds). **The file is the border.** There is no in-memory handoff from submit to view. | No state object, no shared memory. In the current terminal every command is a fresh process anyway, so the file is the only border that exists. |
| B5 | Z3 → Z5 | The folded state, re-computed by Z5's own replay. | Z4's state. Z5 rebuilds rather than trusting. |
| B6 | Z1 ↔ Z5 | A decoded header alone. `views.*` are pure functions of a Header — a line can be rendered (compact, complete, glyphs, reading) with no folded state, no log, no kernel tables. | Everything else. This is the cheapest border in the system, and the reason a lens is arithmetic: mask bits, don't re-read payloads. |

## Negative space — what never crosses a border

- Z1 never touches disk, clock, or state. A decode that did would stop being zone-one cheap.
- Z2 never touches the log file. Construction knows the kernel, not any log.
- Z3 never writes. Replay is read-only; `_account` only accumulates segment bytes in memory.
- Z4's guards never touch the disk. They read folded state or they refuse.
- Z5 never writes to the log. `serve` is read-only.

## What this means for the dense instruction word (Track B)

The word is decoded in Z1: stateless, bounded, no I/O. It selects a profile,
and the profile selects which zones run. The word must never need Z3 or Z4 to
decode — if decoding required replayed state or the disk, the pickup cost
would defeat the purpose, and every follow-on process would pay for it. The
word's decode is zone one for a reason: it is the only zone whose cost does
not grow with the log.

## What this means for the profiles (Track C)

The cost driver is Z3. Every command today pays a full replay, and every
`add` pays it twice over in effect (once to replay, once to submit — plus a
third time if you then `show` the result). Any profile cheaper than exhaustive
is a profile that runs less of Z3, and the risk it takes is exactly the checks
Z3 would have run. The zone map makes the trade visible: there is no profile
that is both cheap and fully re-proven. The profiles choose which Z3 sub-paths
run — preamble only, preamble + genesis + last seal, seal + chain only, full
replay — and each choice names its cost and its risk in the CSV.

## What this means for the body spellings (Track A)

A body spelling lives in Z1: it is a decode from bytes to the canonical body.
A spelling that needed folded state to decode would break Z1's contract and
push body decoding into Z3, where it would be paid once per line per replay.
That is a hard constraint on any BitPads or minimal-binary spelling: decode
must be stateless, from the bytes alone, to the identical canonical form.

## Open questions

- **Q-Z1** (carried from L0.1): a construction-time law-check failure has no
  refusal code and no journaling. Which zone owns that failure, and what is
  its record? It is Z2's failure, but Z2 has no log to write to yet.
- **Q-Z2**: `complete()` runs the derive probe on a deep copy of the reader —
  a Z3 in miniature inside Z4. Is the probe a zone of its own, or part of Z4?
  Its cost is one pipeline run per submitted entry, on top of the replay.
- **Q-Z3**: Z5 replays independently of Z4, so a read-after-write in one
  session pays two replays. In a long-lived process (`serve`), is the replay
  cached, or re-run per request? `server.py` not yet read for this note.
- **Q-Z4**: the `step.limit` policy (refusal 708, "step limit reached") is a
  zone cost cap of some kind. Where is it enforced, and against which zone's
  steps? Not yet traced.

## Sources (drawn from, not copied)

- `reader/python/stream01b/kernel.py` — `Reader.__init__` (128–180),
  `open` (216–244), `_framing` (254–296), `submit`/`submit_batch`
  (329–371), `derive` (373–386), `_parse` (395–424), `_entry` (572–946),
  `_apply` (947–1013).
- `reader/python/stream01b/logfile.py` — `reader`, `init`, `append`,
  `complete`, `preview`, `anchor`, `seal`, `bind`.
- `reader/python/stream01b/cli.py` — `cmd_init/add/show/state/trace/
  anchor/seal/bind/serve`, `main`.
- `reader/python/stream01b/header.py` — `DELTA_BITS = 14`, phases,
  `Header` bit accessors, `position`.
- `reader/python/stream01b/model.py` — `build` (full replay + render),
  `REFUSALS` (40 named codes), `positions` (all 128 with counts).
- `reader/python/stream01b/views.py` — pure functions of a Header ("Not
  part of the kernel").
- Lab: `notes/principles-001.md` (P6 cost, P3 one pipeline),
  `notes/existing-indexes.md` (S2, S3), `traces/launch-paths.csv`
  (L0.1, L2, P1–P8, R1, T1).
