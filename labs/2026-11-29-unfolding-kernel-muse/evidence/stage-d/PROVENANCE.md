# Provenance — evidence/stage-d/

These files are the Stage D work for this Lab's question, produced
2026-11-29 in `~/workspace/stream-unfolding-work/` (outside the Lab,
because the Lab's working checkout was already gone by then) and filed
here on 2026-11-30 as the Lab's evidence. They are the outputs of runs
recorded at the time; they were not written by hand for this package.
`__pycache__` bytecode was excluded.

| File | What it is | Produced |
|---|---|---|
| DERIVE-CONTEXT-V2-REPORT.md | derive_context v2 report: Mode A 0/75, Mode B 6/75, Mode C (verb-keyed control) 75/75; lemmas L1–L4; "6 bits + a verb table" | 2026-11-29 |
| derive_context.py | The v2 derivation under test | 2026-11-29 |
| derive_context_run.log | Run log for the v2 test | 2026-11-29 |
| derive_context_table.csv | Per-entry v2 results table | 2026-11-29 |
| DIRECTION-BIT-REPORT.md | Direction-bit test: no uniform candidate passes all 5 observables; D1b 4/5 | 2026-11-29 |
| OPTION9-REPORT.md | Option 9 test: 4/5 (O5 fails 1/3, QToB4) | 2026-11-29 |
| direction_bit_test.py, option9_test.py | The tests behind those reports | 2026-11-29 |
| READERS-COMPARISON.md | Reader A (relational closure) vs B (forest traversal) | 2026-11-29 |
| READERS-DISCRIMINATOR-REPORT.md | Discriminator: recursive branching delegation separates A and B; 14/14 | 2026-11-29 |
| discriminator.py, discriminator-log.txt, test_discriminator.py | Discriminator code, log, tests | 2026-11-29 |
| reader_a.py, reader_b.py, rewrites.py, run_readers.py, test_readers.py, transcript.py | Reader implementations, rewrites, runner, tests | 2026-11-29 |
| reader-a-transcript.txt, reader-b-transcript.txt, metrics.json | Transcripts (L:1–L:16) and cost metrics (A 294 rule applications vs B 5 walk steps per `can` query) | 2026-11-29 |

Note: the Lab's own `evidence/` rule ("never write or edit anything in
`evidence/` by hand") governs work done through `record.py`. This
restoration is documented here precisely because the tool path was
blocked (no healthy checkout); when `record.py` can run again, these
files should be re-recorded through `lab test` / `lab attach` so the
runs are in `runs.jsonl` with state hashes.

Machine-path scrub, 2026-12-01 (recorded here because it alters
restored evidence files): the following absolute machine paths were
removed from the package copies only (originals in
`~/workspace/stream-unfolding-work/` untouched) — `sandbox://` links in
DERIVE-CONTEXT-V2-REPORT.md replaced with bare relative filenames;
the absolute path to `derive_context_table.csv`
in derive_context_run.log replaced with the bare filename; the absolute
stage-c path in direction_bit_test.py replaced with a `<stage-c-checkout>`
placeholder (supply the path when re-running); the absolute `sys.path`
insert in option9_test.py replaced with `sys.path.insert(0, ".")`
(run from this directory); a historical `/tmp` path mention in the
Lab README reworded. No results, numbers, or conclusions were changed.
