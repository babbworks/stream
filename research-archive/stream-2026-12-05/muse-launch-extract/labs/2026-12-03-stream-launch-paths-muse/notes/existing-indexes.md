# Existing indexes the launch-paths lab draws from

Surveyed 2026-12-03, base `0a26d6c`. Rule for this lab: **draw from these
indexes by reference, never copy them.** A copy drifts; a reference names the
file and the exact place, so the map stays true when the source moves. Where a
row below says "draws", the lab's tracking set (`traces/launch-paths.csv`)
names that source in its `source_index` column and carries no duplicate of
its content.

## What exists

| # | Index | Where | What it holds | This lab draws |
|---|---|---|---|---|
| S1 | Spec v0.1b, pipeline + refusals | `spec/versions/v0.1b.md` §2, §7, line 213 | The normative 8-stage pipeline (bytes 1xx → chain 2xx → header 3xx → names/births 4xx → derive 5xx → links 6xx → guards 7xx → effect → commit-or-refusal); framing lines; refusal-code additions (709, 203, 705/707 per §5.6.1) | Stage names, stage order, refusal-code ranges |
| S2 | Reader implementation | `reader/python/stream01b/kernel.py` | The pipeline as code: 35 distinct refusal codes; 26 trace events (`_ev(...)`); law checks at construction (`_check_move_laws`, 768 comparisons; `_check_operation_laws`); `Reader.open`, `submit`, `submit_batch`, `derive`, `_entry`, `_apply` | Exact operation names, refusal codes, trace-event names, construction checks |
| S3 | Reader terminal | `reader/python/stream01b/cli.py`, `reader/python/terminal.py` | The v0.1b command surface: init, add, show, state, trace, anchor, seal, bind, serve; `LogFile` (init, append, anchor, seal, bind, reader, complete, preview) | Launch paths per subcommand |
| S4 | Rust CLI (v0a) | `crates/stream-cli/src/main.rs`, `crates/stream-log/src/lib.rs`, `crates/stream-kernel/src/entry.rs` | The v0a command surface (kernel, init, append, adopt, seal, close, verify, view, encode, decode); `Log::init/open/submit/validate/apply/write`; `Entry::check` | The earlier generation's launch path — a difference, not a template |
| S5 | Build specs | `labs/2026-11-30-v0-1b-direction-claude/files/docs/labs/v01b-direction/build-specs.md` (#12–17) | Roles, names, quantities, refusal codes, evidence contracts, policy pack; `kernel-descriptor-v0.1b.txt`; `iterations.csv`; `master-design-note.md` §14–15 (settled: F/S/O stored+checked, Option 9, D-03, ACT end, book key) | The settled math-path decisions the launch path must honour |
| S6 | The 128 table | `docs/labs/stream-128-positions.md` | The derivation's 13 steps; the coordinate `c = 64F + 32S + 16M + 8O + 2R + D`; the full 128-row table; the naming-map caveat (Note 05) | The math path itself — step 0 of every launch |
| S7 | Design prose | `design/stream/relations-and-matrix.md` | The four relations, the coordinate, the grading (steps 1–5 and 10 forced; 6–8, 11, 12 strong; 9 promising; step-4 naming interpretive), open questions | The grading — what is forced vs interpretive, so the launch path does not over-claim |
| S8 | Decisions log | `spec/decisions/decisions.csv`, `options.csv` | 38 decisions, 65 options; verdict × grounding × reversibility; checker `design/tools/decision_register.py` | Decision ids (d-020, d-021, d-038, d-011, …) as the authority behind admission rules |
| S9 | Elements register | `design/register/elements.csv` | 150 elements with slugs and anchors | Element ids as link targets for path rows that touch a design element |
| S10 | Kernel descriptor | `spec/kernel.descriptor` | The kernel's identity: its SHA-256; "changing one byte here makes a new kernel" | The identity check at the head of every launch |
| S11 | Conformance | `spec/conformance/` (6 cases + `t1-expected.jsonl`, 27 rows) | Expected T1 encodings and state hashes for the 27 vectors | The test set a new implementation must pass |
| S12 | Reader register | `reader/index.json` | r1 superseded, r2 superseded, r3 current (27/27 vectors, 46 tests) | Which reader a path row is verified against |
| S13 | Design inventory | `design/inventory.json` | Generated list of tracked files outside `design/`, with hashes and publication status | The file list the map must stay consistent with |
| S14 | Lab tooling | `design/tools/record.py` | Lab creation, check, save, publish; `elements build/check` | The lab's own house rules |

## What does not exist yet (the gap this lab fills)

- **No complete named map of launch paths.** The pipeline is specified in
  prose (S1) and code (S2), but not as a tracked set of named paths with
  triggers, admission rules and costs. The v0a CLI path (S4) and the v0.1b
  terminal path (S3) have never been laid side by side as one map.
- **No admission rules written as design.** Refusal codes exist (S1, S2), but
  there is no statement, per step, of what is admitted and what is refused
  *as a launch principle* — including the opening checks (preamble, descriptor
  hash, segment chain, policy pack) and what may be skipped, by whom, and at
  what cost.
- **No cost annotations.** No step carries its cost in steps or compute, so
  the tension the owner named — conserve steps and compute energy, while some
  paths are less concerned — has nowhere to be decided.
- **No CLI↔kernel mutual design document.** The subcommands and the kernel's
  opening sequence were built separately; there is no record of which
  subcommand selects which opening checks.
- **No multi-language launch contract.** The init utility and the reader are
  to be written in several languages for resiliency and operational
  responsiveness. The language-agnostic contract they must all satisfy does
  not exist yet; S1 is the closest thing to it.

## How the lab uses these

- Every row of `traces/launch-paths.csv` names its source in `source_index`
  (file + section/line/function). If the source moves, the row is updated to
  the new reference; the row never carries a copy of the source's content.
- Differences between generations (v0a vs v0.1b) and between implementations
  are findings, recorded in the CSV's `notes` column — not smoothed over.
- Only the owner changes a version or a state. Nothing in this lab adopts,
  freezes, or approves anything.
