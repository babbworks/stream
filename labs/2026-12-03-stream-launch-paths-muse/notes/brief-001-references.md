# Brief 001 — Reference set

**Status: brief, issued by the owner 2026-12-03.** Every file both agents
must read, with the exact path and what to take from it. Paths are
repo-relative to `babbworks/stream` at main `0a26d6c` unless noted. **Draw
from these by reference, never copy them.** Where several copies exist, the
canonical one is named — the others are lab copies and are not to be cited
as authority.

## The spec (normative)

- `spec/versions/v0.1b.md` — the normative spec. §2 pipeline and framing
  lines; §3 header (the 30-bit layout, item 11's shadow); §5.1 names;
  §5.5 evidence kinds (`acknowledges`, d-021); §5.6.1 authority (the
  load-bearing rule); §7 the pipeline order; §9 conformance; §10 the ten
  accepted choices; §10.1 items 12–16.
- `spec/kernel.descriptor` — the kernel's identity. "Changing one byte
  here makes a new kernel." Its SHA-256 is K.
- `spec/decisions/decisions.csv`, `spec/decisions/options.csv`,
  `spec/decisions/README.md` — the Decisions log (38 decisions, 65
  options). Verdict × grounding × reversibility. d-011 (item 11), d-020
  (F3), d-021 (F4), d-022–d-025 (direction), d-027 (Q3 trait set), d-038
  (who may write an anchor, open). Checker:
  `python3 design/tools/spec_register.py check` (sibling tool
  `design/tools/decision_register.py check`).
- `spec/versions/index.json`, `spec/versions/proposals.csv` — the version
  register (v0.1b draft, default, supersedes v0a) and the promotion queue
  (p-001–p-010 adopted).
- `spec/conformance/` — the 6 cases (01-minimal, 02-sealed, 03-tampered,
  04-not-canonical, 05-unknown-kernel, 06-broken-chain) + `EXPECTED` +
  `README.md` (v0a-era) and `t1-expected.jsonl` (27 rows; the `source`
  field disambiguates the H01/H02 id collision; X01 is a marker, no T1
  line).

## The reader (r3, the implementation under test)

- `reader/python/stream01b/kernel.py` — `Reader.__init__` (128–170:
  descriptor load/hash, table build, move-law check 768 comparisons,
  operation-law check, state init), `open` (216–244), `_framing`
  (254–296), `submit`/`submit_batch` (329–371), `derive` (373–386),
  `_parse` (395–424), `_entry` (572–946), `_apply` (947–1013). The 35
  refusal codes and 26 trace events live here.
- `reader/python/stream01b/header.py` — the 30/60-bit header: `ALPHABET`,
  `_bits` (field order MSB-first), `_symbols`, `encode`/`decode`,
  `header_length`, `position`, `ABSENCE`. The `_check` parity function is
  defined but unused (finding F-Z1).
- `reader/python/stream01b/canon.py` — canonical JSON v1 (sorted keys, no
  whitespace, integers only, no duplicate keys, no floats, re-dump must
  equal input).
- `reader/python/stream01b/names.py` — names: `[kind:]local`, NFC,
  `KIND_RE = [a-z][a-z0-9-]{0,31}`, local 1–256 UTF-8 bytes, no
  control/whitespace, **compared exactly** (the case-sensitivity rule the
  owner has now dropped — see CS-1/CS-2).
- `reader/python/stream01b/logfile.py` — `LogFile`: `reader`, `lines`
  (no UTF-8 handling — finding F-Z3), `init` (the STARTER policy),
  `append` (incl. `complete` — the derive probe on a copy, zone Z4.0),
  `preview`, `anchor`, `seal`, `bind`, `_append` (no fsync, no locking —
  finding F-Z4.11).
- `reader/python/stream01b/cli.py` + `terminal.py` — the command surface
  (init/add/show/state/trace/anchor/seal/bind/serve) and `main`.
- `reader/python/stream01b/model.py` — `build` (full replay + render),
  `REFUSALS` (40 named codes), `positions` (all 128 with counts).
- `reader/python/stream01b/views.py` — pure functions of a Header ("Not
  part of the kernel").
- `reader/python/stream01b/server.py` — the browser face (port 8765).
  **Not yet read for the zone map** (question L-QZ3).
- `reader/python/stream01b/vectors.py` — the vector runner: core vectors,
  then the hardening vectors.
- `reader/python/spec/core-v0.1b.jsonl` — **canonical core vectors (24).**
  The direction lab's copy at
  `labs/2026-11-30-v0-1b-direction-claude/files/docs/labs/v01b-direction/
  vectors/core-v0.1b.jsonl` is a lab copy, not canonical.
- `reader/python/spec/spec-v0.1b.md` — the reader's spec copy at round 14
  (hash `cf899584…`).
- `reader/index.json` — the reader register (r1 superseded, r2 superseded,
  r3 current). PR #24 open (r1's `tag` field).

## The hardening record (v0.1c — a record, not a Rust change)

- `kernel/v0.1c/vectors/hardening-v0.1c.jsonl` — **canonical hardening
  vectors (3).** H01/H02 (F1), H03 (F2).
- `kernel/v0.1c/tests/test_laws.py` — the law tests (5 tests): the
  continuation rule equals the image of the 8-element link monoid (768 of
  16,384 ordered pairs).
- Note: `crates/` last changed at `4f08699` — the Rust kernel implements
  v0a, not v0.1b. Do not cite the Rust code as v0.1b behaviour.

## The v0a generation (contrast, not template)

- `crates/stream-cli/src/main.rs`, `crates/stream-log/src/lib.rs`,
  `crates/stream-kernel/src/entry.rs` — the v0a launch path. v0a opens
  without verifying seals or calling `Entry::check()` — the disagreement
  with v0.1b is a finding, not a detail to smooth over.

## The design record

- `design/README.md` — read first (per the repo AGENTS.md). Status model,
  the standing record, what a build is not.
- `design/stream/relations-and-matrix.md` — the derivation, with the
  grading (steps 1–5 and 10 forced; 6–8, 11, 12 strong; 9 promising;
  step-4 naming interpretive).
- `design/register/elements.csv` — 150 elements (do not rename ids; they
  are public link targets).
- `design/inventory.json` — the inventory (regenerate after file changes:
  `BABB_HOME=<babb-home checkout> python3
  design/tools/stream-inventory.py <stream-path> --write
  design/inventory.json`).
- `design/tools/record.py` — the lab tooling (`lab new/open/check/test/
  save/index/engage`).

## This lab (the work so far — read all of it)

- `labs/2026-12-03-stream-launch-paths-muse/notes/existing-indexes.md`
  (S1–S14, the survey; the rule is draw by reference, never copy).
- `labs/2026-12-03-stream-launch-paths-muse/notes/principles-001.md`
  (P1–P10, draft, nothing adopted).
- `labs/2026-12-03-stream-launch-paths-muse/traces/launch-paths.csv`
  (24 rows: L0, L0.1, L0.2, L1–L1.2, L2–L2.6, P1–P8, R1, T1, V0).
- `labs/2026-12-03-stream-launch-paths-muse/notes/parts-001.md` (9
  running-system parts, 7 record parts, 6 implicit/missing).
- `labs/2026-12-03-stream-launch-paths-muse/notes/zones-001.md` (the
  coarse 5-zone map: Z1 decode, Z2 construction, Z3 replay, Z4 submit, Z5
  view/render; borders B1–B6; negative space; open questions Q-Z1–Q-Z4).
- `labs/2026-12-03-stream-launch-paths-muse/notes/zone-map-001.md` (the
  granular map: Z0 + 38 sub-zones, borders B0/B7/B8, infra-vs-inter, the
  granularity ladder L1–L7, findings F-Z1–F-Z2.6).
- `labs/2026-12-03-stream-launch-paths-muse/traces/zones.csv` (44 rows:
  6 top-level zones + 38 sub-zones).
- `labs/2026-12-03-stream-launch-paths-muse/notes/hardware-line-001.md`
  (the byte boundary; the three contract choices; the return addresses).
- `labs/2026-12-03-stream-launch-paths-muse/notes/vectors-001.md` (the 27
  as oracle; the honest limit; the three ways time is well spent).
- `labs/2026-12-03-stream-launch-paths-muse/notes/vectors-critique-001.md`
  (weak assumptions A1–A8, consolidation table, coverage gaps C1–C11,
  what not to consolidate).
- `labs/2026-12-03-stream-launch-paths-muse/README.md` (the lab's own
  record of what was done and learned).

## Neighbouring labs (context, not authority for this lab)

- `labs/2026-11-30-v0-1b-direction-claude/` — the direction lab
  (master-design-note §14–15 settled: F/S/O stored+checked, Option 9
  direction, ACT end D=0 phase end, book key (boundary, unit)).
- `labs/2026-12-01-assemble-on-stream-claude/` (branch
  `lab/assemble-study`) — the six confirmed compositions, the D1 decision,
  the P1 receipt contract, ASM-003. Its open items (ASM-002/004/005, X1,
  A-089, S1 timing) are out of scope unless an issue here touches them.
- `labs/2026-12-02-f3-f4-probe-muse/` — the F3/F4 probe (anchors-only,
  `acknowledges`, idempotence is not a substitute).
- `labs/2026-12-01-stream-alpha-kernel-hardening-reader-experience-claude/`
  — the v0.1c hardening lab (F1/F2, vectors H01–H03).

## Packs and the web app (for Track A/B context)

- `packs/agent-ops@1.pack`, `packs/si-units@1.pack` (PACK/1 format).
- `web/` — the Rust kernel compiled to WebAssembly, Now/Act screens,
  simulated agent, IndexedDB persistence.
