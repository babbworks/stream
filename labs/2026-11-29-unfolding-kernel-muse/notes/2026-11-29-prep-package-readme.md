# STREAM Unfolding Kernel — Lab Prep Package

**Prepared:** Sun 2026-11-29, for Morgen, at his direction after the blockers list (reply 05-issues-before-coding.md).
**Status:** Prep only. Nothing here is adopted, frozen, built, or pushed. No repo writes, no PRs, no merges.
**Lab framework:** `design/specs/2026-11-29-labs-and-releases-design.md` + `design/plans/2026-11-29-stream-labs.md`, merged into main as PR #8 at `7761b9a` (2026-11-29 03:09 EST); main has since moved to `5d18970` (PR #7 merged). See `10-lab-framework.md`.
**Proposed Lab:** `labs/2026-11-29-unfolding-kernel-muse/` — base `5d18970` (full `5d18970655d14a4bf67394345e377c7a763c73f0`; main after PR #7 merged). Kind: `changes`. Author: `muse`.
**Sources:** deep dive `~/workspace/stream-unfolding-deep-dive/README.md`; Genesis dossier `~/workspace/stream-genesis-materials/`; the five replies in `~/workspace/stream-recent-replies/`; repo at main `5d18970`.

## What Morgen decided (his words, paraphrased only for brevity — see the log)

1. Blocker #1: just run the tests — Stage C on the 75-entry corpus. Code BOTH Reader A and Reader B and compare them; do not silently exchange them.
2. Direction bit: help him choose — design a test for outcomes.
3. Three type encodings: this work will be a named Lab, initiated once the remote changes are fetched. His foggy sense: the 3rd encoding (six stored bits + 3 derived context bits) is the relevant one — a leaning, not a decision.
4. Trusted root: devise a simple solution with normal command-line dev practices — a name, or a supplied key.
5. Genesis enforcement: YES — the new reader enforces genesis-first/only when loading a new kernel.
6. Seed minimality: re-examine the options already on the table; do not decide yet.
7. Seed text for mapping, plus Books: minimal vs generous book set, and how books could autogenerate from the creation of things (objects, subjects, kinds).
8. Naming all 128 slots: start from the corpus (51 ZAKO / 35 proposed / 42 open) and do back-and-forth analysis for human and agentic primitives.
9. First exploration: what it would mean to include Heidegger absent-ness / missing-ness types at the START of the kernel, vs later.
10. Keep a detailed running log so it can be backfilled into the Lab folder once the framework is pulled from remote.

## Files in this package

| File | Covers |
|---|---|
| `README.md` | This file |
| `01-stage-c-and-readers.md` | Stage C audit plan + Reader A vs B comparison plan |
| `02-direction-bit-test.md` | Direction-bit experiments — the observables that decide it |
| `03-type-encodings-lab.md` | The three encodings; what choosing the 3rd commits to |
| `04-trusted-root-cli.md` | Trusted-root CLI draft + genesis entry it produces |
| `05-genesis-enforcement.md` | Genesis-first/only rule and rejection behaviour |
| `06-seed-minimality.md` | Cost metrics for each minimality option |
| `07-seed-text-and-books.md` | Seed text for mapping + Books autogeneration rule |
| `08-slot-naming-candidates.md` | Candidate names for the 42 open slots, by family |
| `09-missingness-at-start.md` | Absence kinds in the seed from line one, vs as an extension |
| `10-lab-framework.md` | What the Lab framework actually is on remote (PR #8, merged) |
| `labs/2026-11-29-unfolding-kernel-muse/` | Skeleton of the proposed Lab folder (spec §7 shape), ready to backfill |
| `../stream-unfolding-prep-log.md` | The running log Morgen asked for (dated entries, decisions, open questions, files produced) |

## Order of work (recommended, from the dive: E → A → B → (C in parallel) → D)

1. **E** — publish seed text v0.1 + transcript as Open design prose (not in this package; needs Morgen's approval as a design document).
2. **A** — Stage C audit + operator workbook (file 01 here).
3. **B** — Toy reader v2 / Reader A + Reader B in Python (file 01 here).
4. **C in parallel** — MOV seed comparison (optional; see deep dive §5 option C).
5. **D** — full Rust unfolding kernel, only after A–C gates pass.

## The do-not list (still binding, from the PR #2 analysis)

- Do not rebuild the Rust kernel until Stages A–C pass.
- Do not freeze the glyph/head layout until context derivation is proven.
- Do not present the synthesis as a v2 kernel until gates A–C pass.
- Do not let a published draft be read as ratified.
- Do not add a domain assertion to make a derivation pass.
- Do not conflate evidence classes.
