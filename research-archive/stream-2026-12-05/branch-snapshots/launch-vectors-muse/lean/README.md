# STREAM in Lean — Phase 1 probe

**Status: probe, not a spec change, not a design version.** This is a
Lean 4 formalization of the STREAM kernel's math core — the coordinate
system and the move laws — built as the first step named in
`labs/2026-12-03-stream-launch-paths-muse/notes/lean-formalization-001.md`.

## What is formalized

- `Stream.Coordinate` — the coordinate `c = 64F + 32S + 16M + 8O + 2R + D`
  (7 bits, 0–127); encode/decode and the round-trip; the bit views.
- `Stream.Moves` — the three moves μ = c^1, ν = c^8, σ = c & ~16; the
  8-element link monoid; the continuation rule and its 768 pairs; the
  F-flip widening (1536).
- `Stream.Phase` — phase as a separate 2-bit header field
  (sample/begin/end/instant), not part of `c`; the header-fields
  round-trip and the independence of the coordinate from the phase bits.

## Toolchain

Lean 4.36.0 (stable, via elan), Lake 5.0.0. Core Lean only — no Mathlib.
See `lean-toolchain` and `lakefile.toml`.

## Build

```sh
lake build
```

Exit 0 is the evidence. `lake build` takes ~10s on this VM.

## What it proves and does not prove

Lean proves things about this *model*, not about the world. The
correspondence between this model and the Python reader is checked by the
27 conformance vectors, not by Lean. The `decide` theorems are
kernel-checked (no axioms, or `propext` only); the `native_decide`
theorems rest on a per-theorem trust axiom for the native evaluation —
see the results note for the full axioms table.

Results and follow-on work:
`labs/2026-12-03-stream-launch-paths-muse/notes/lean-probe-001.md`.
