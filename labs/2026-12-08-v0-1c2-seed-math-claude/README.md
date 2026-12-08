# v0.1c2 seed math

## Question

Can the kernel's tables be computed at start-up from nothing but a first distinction, step by step, with every stipulation named, instead of being supplied?

## What was done

**Attempt A1: distinction and product.** From the void (S0), a first mark gives a carrier of two states (S1); crossing and calling are built on it with equality alone (S2); comparison against a reference gives four relation positions (S3); change and its direction follow (S4); every one-bit function is enumerated (S5); further distinctions multiply into the positions, phases and entry types, and the bit weights fall out of the order of the products (S6); toggle and clear acting on three axes generate the moves, whose closure is the monoid, whose image pairs are the continuations and whose orbits are the stems (S7); the four relation laws are checked on structures built from the carrier (S8); the 18 tables are serialized and sealed (S9).

Files (under `kernel/v0.1c2/`):

- `seed/a1/seed.py`: the attempt; trace, stipulations, canonical tables, seed hash.
- `seed/a1/seed.c` and `seed/a1/seed.asm`: the same tables in C and in x86-64 assembly (no libc).
- `seed/a1/CANON.md`: the canonical byte layout all three must produce.
- `seed/a1/labels.py` and `seed/a1/label_sources.json`: names given back afterwards (N1-N9) as a label pack keyed by coordinates.
- `seed/a1/creation_log.py`: the creation steps recorded as a Stream log in the v0.1c wire format (uses a copy of `kernel/v0.1c/wire/stream_wire.py`, from commit e6ffccb on branch claude/spec-register).
- `seed/a1/build.sh`: builds C and assembly and compares all three outputs.
- `tests/test_seed.py`: 7 tests.

Outputs in `artifacts/a1/`: `tables.bin`, `trace.jsonl`, `stipulations.tsv`, `stream-labels-en.json`, `labels-report.txt`, `creation-log.bin`, `creation-log.json`.

## What was learned

- The tables equal v0.1c's: 128 positions, weights 64 32 16 8 2 1 (computed, not given), the move table μ = c⊕1, ν = c⊕8, σ = c∧¬16, an 8-element monoid, 768 continuation pairs, 16 stems of 8, 512 entry types.
- Python, C (gcc -O0, -O2, -O3, -Os; clang -O2) and assembly produce the same 3,517 bytes. Seed hash `0698d3dbb07386f4149b9fc7cf2198180d0a8caf4a756b9301e2f8924650e268`.
- The assembly seed is 2,428 bytes of machine code (4,456 bytes as a stripped executable).
- Nine stipulations remain (`artifacts/a1/stipulations.tsv`): two from the machine, three readings, one ordering, the relation bridge, the choice of generators and the byte format.
- Names: 127 of 128 cells named (cell 117 keeps its regular reading by decision d-043); no duplicates; no stem or root reuses a verb. Label pack hash `a194f23cce113ffa0db0e0d213022f631819e313164be3acf2274939f5ba4904`.
- The creation log is 2,535 bytes: preamble naming the kernel by the seed hash, GENESIS carrying it, one entry per step, sealed. Chain `1cad928cf738e89d89fe6873091b0fda66682cf9324b7917e50024be1299c4c4` (recomputed after the v0.1c codec fix that makes the first seal cover the preamble; the first value, cfd37454…, came from the codec before that fix).

## Failed attempts

None in A1. One design change while writing: the seal covers the canonical tables only, not the trace, because a trace's formatting differs between languages while the tables must not; the trace is recorded and hashed separately in the creation log.
