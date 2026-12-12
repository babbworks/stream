# Lean probe 001 — the coordinate system and the move laws (2026-12-03)

**Status: probe results. The owner directed this as the next step
("Let's put Stream into Lean"); this is Phase 1 as named in
`notes/lean-formalization-001.md` — formalize the move laws + the 128.
Analysis only: nothing here changes the kernel, the reader, the spec,
or the corpus. The Lean project is a new top-level `lean/` directory
in the repo (branch `lab/launch-vectors-muse`, commit recorded below).**

## Toolchain

- elan (the Lean toolchain manager), installed with the standard
  installer (this VM had no Lean).
- Lean **4.36.0** (stable; commit
  `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, Release),
  Lake **5.0.0-src+611c117**. `lean --version` and `lake --version`
  verified after install.
- Core Lean ONLY — no Mathlib (kept the build light; Mathlib is a large
  dependency and a separate decision). Nothing in Phase 1 needed it.

## What was formalized and proved

All in `lean/`, `lake build` exit 0 ("Build completed successfully",
~10s). No `sorry` anywhere (verified by `#print axioms` — see below).

### Coordinate (`Stream.Coordinate`)

`c = 64F + 32S + 16M + 8O + 2R + D`, 7 bits, 0–127; F/S/M/O 1 bit each,
R 2 bits (`in=0 / is=1 / may=2 / to=3` — verified from
`reader/python/stream01b/kernel.py:19` and `writer.py:5`), D 1 bit.
`CoordFields.encode` is `header.position` in the Python reader; the
bit views match `Header.F/S/M/O/R/D`.

- `encode_lt` — every field-tuple encodes to a coordinate < 128.
- `decode_encode` — decoding then encoding is the identity on
  coordinates in range.
- `encode_decode` — encoding then decoding is the identity on
  field-tuples.
- `bit_views` — the bit views recover the fields they were encoded
  from.
- All four by `decide` (kernel-checked, no axioms).

### Move laws (`Stream.Moves`)

μ = c^1, ν = c^8, σ = c & ~16 — verified from
`kernel/v0.1c/tests/test_laws.py` (the authoritative executable check).
Two representation notes: Lean's `Nat` has no bitwise complement, so σ
is written `c &&& 111` (111 = 0b1101111); for `c < 128` this clears bit
4 and preserves every other bit, which is exactly `c & ~16` in the
Python sense (`sigma_clears_bit4` proves it). Words are applied
leftmost-first (`List.foldl`); the Python test composes rightmost-first
— the set of maps from all words of a given length is the same either
way, so the 8-map count and the image are unaffected.

- `defining_relations` — the six relations (μ, ν involutions; σ
  idempotent; the three moves commute pairwise), `∀ c < 128`, by
  `decide`.
- `sigma_clears_bit4` — σ clears bit 4 and preserves every other bit.
- `sigma_not_identity`, `sigma_not_injective` — σ moves 16 to 0 and
  sends both 16 and 0 to 0 (explicit witnesses).
- `eight_maps` — exactly eight distinct maps from words of length 4
  (by `native_decide`).
- `monoid_contains_generators` — the monoid contains the identity and
  the three moves.
- `idTable_eq_range` — the identity table is the range 0..127.
- `monoid_closed`, `monoid_assoc`, `monoid_id` — the 8 maps are closed
  under composition, composition is associative on them, and the
  identity table is the identity (all by `native_decide`).
- `continuation_is_image` — the continuation rule is exactly the image
  of the monoid (by `native_decide`). Stated with a single bounded
  quantifier (`k < 16384`, `a = k / 128`, `b = k % 128`) because nested
  bounded quantifiers do not synthesize a `Decidable` instance in core
  Lean (`Nat.decidableBallLT` does not compose) — verified in scratch
  probes before adopting the form.
- `continuation_count` — the rule accepts **768** pairs (by
  `native_decide`). `continuation_count_formula` — 768 = 128×8 − 64×4
  (settle merges a pending line with its fact twin), by `decide`.
  The 768 was verified three ways: the Lean count, the Python test
  (`test_laws.py`, run as a cross-check), and the formula.
- `image_count` — the monoid's action produces 768 pairs (the same set,
  counted the other way).
- `widened_count`, `widened_is_double` — widening with a flip of F
  accepts 1536 pairs, exactly twice the narrow set.

### Phase (`Stream.Phase`)

Phase as a separate 2-bit header field (opens/closes):
sample (0,0), begin (1,0), end (0,1), instant (1,1) — verified from
`reader/python/stream01b/header.py:15` (`PHASES`). NOT part of `c`.

- `phase_bits`, `phase_opens_closes` — the 2-bit values and the
  opens/closes bits, as in `header.py`.
- `phase_roundtrip` — encoding then decoding is the identity on phases.
- `header_roundtrip` — encoding then decoding is the identity on
  header fields (coordinate + phase).
- `phase_independent` — decoding a coordinate is unaffected by whatever
  phase bits (0..3) it is paired with. This is the theorem that says
  phase is not part of `c`.

## Axioms (`#print axioms`, all 25 theorems)

No theorem depends on `sorryAx` — there is no `sorry` in the project.
- The `decide` theorems depend on **no axioms at all**
  (`encode_lt`, `decode_encode`, `encode_decode`, `bit_views`,
  `continuation_count_formula`, `phase_bits`, `phase_roundtrip`,
  `phase_opens_closes`, `phase_independent`) or on **`propext` only**
  (`defining_relations`, `sigma_clears_bit4`, `sigma_not_identity`,
  `sigma_not_injective`, `header_roundtrip`).
- The `native_decide` theorems depend on `propext` plus a per-theorem
  trust axiom for the native evaluation (e.g.
  `continuation_is_image._native.native_decide.ax_1_1`). That is the
  known `native_decide` caveat: the compiled evaluation is trusted,
  not kernel-checked. The `decide` theorems above are kernel-checked.
- One exception to note: `monoid_closed` additionally depends on
  `Classical.choice` and `Quot.sound` (via the list-membership
  decidability instance). It is the only theorem with classical axioms.

## What it proves and what it does not prove

**It proves:** the coordinate system round-trips; the move laws hold on
all 128 positions; the 8 maps form a monoid (closed, associative,
identity); the continuation rule is exactly the monoid's image, with
768 pairs; widening with an F-flip doubles it; phase is a separate
2-bit field independent of the coordinate. The `decide` theorems are
kernel-checked; the `native_decide` theorems are native-evaluated (see
the axioms above).

**It does not prove:** that this model is the kernel. Lean proves
things about the model; the correspondence between the model and the
Python reader (and the Rust kernel) is a claim checked by the 27
conformance vectors, not by Lean — the correspondence gap (form (b) in
the sidebar note) is real and unchanged. It does not prove the
derivation (steps 1–13) is forced — only that the coordinate system and
the move laws, as defined, have the stated properties. It does not
prove the names are right (labels are interpretive — Q7).

## Incidents and design decisions (recorded, not hidden)

- `lakefile.lean` failed: Lake 5.0's `lake new` generates
  `lakefile.toml`, and the `.lean` form hit a DSL error
  (`toConfigDecl`). Switched to `lakefile.toml` (package `stream`, lib
  `Stream`, `defaultTargets = ["Stream"]`).
- `decide` cannot prove goals with binders *outside* the proposition
  ("Expected type must not contain free variables") — the theorems are
  stated with the `∀` inside the proposition.
- Two consecutive `/--` doc comments are a parse error in Lean 4.36
  (a doc comment must be followed by a declaration) — module-level
  comments are regular `/- ... -/` blocks.
- `List.dedup` does not exist in core Lean (it is Mathlib) — the
  monoid uses `List.eraseDups`.
- `decide` hits "maximum recursion depth" on 128-element list
  aggregates — the big computations use `native_decide`; `decide` is
  used only for small/quantified statements.
- `rulePairs` first collected bare coordinates instead of pairs (a
  type error caught by Lean) — fixed to map each accepted `b` to
  `(a, b)`.
- The `legal` mask was first written as 104 (0b1101000) and
  `native_decide` refuted the 768 count — the correct outside-mask is
  102 (0b1100110: bits {2,4,32,64}). The tactic caught the error; the
  count was then verified three ways (Lean, Python, formula).
- `continuation_is_image` is stated with a single bounded quantifier
  (see above) because nested bounded `∀`s do not synthesize a
  `Decidable` instance in core Lean.

## Follow-on work (not Phase 1 — do not build now)

- The O function (needs the entry model).
- Conservation (needs the Books fold).
- The fold / replay.
- The full 30-bit header codec round-trip.
- Mathlib (a separate decision — nothing in Phase 1 needed it).
- The coordinate-grid test's 48 open coordinate pairs (from the
  64-pair results note) — the Lean coordinate system is the frame that
  test would be stated in.
- Whether the `native_decide` theorems should be re-proved by
  `decide` (kernel-checked, no trust axiom) at the cost of slower
  elaboration, or kept as `native_decide` with the trust axiom stated.
