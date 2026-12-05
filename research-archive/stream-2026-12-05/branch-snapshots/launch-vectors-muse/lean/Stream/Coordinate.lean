/- The coordinate system of STREAM (Phase 1 probe).

The coordinate `c` of a position is a 7-bit number built from six fields
(spec v0.1b §3.1; `reader/python/stream01b/header.py`, `position`):

    c = 64F + 32S + 16M + 8O + 2R + D

where F, S, M, O, D are one bit each and R is two bits (the relation,
`R in=0 / is=1 / may=2 / to=3` — `reader/python/stream01b/kernel.py:19`,
`writer.py:5`). Phase is NOT part of `c`: it is a separate 2-bit header
field (opens/closes) — see `Stream.Phase`.

This file is a model, not the kernel: Lean proves things about this
model, not about the world. The correspondence between this model and
the Python reader is a claim checked by the 27 conformance vectors, not
by Lean. -/

/-- The six fields of a coordinate. -/
structure CoordFields where
  F : Bool
  S : Bool
  M : Bool
  O : Bool
  R : Fin 4
  D : Bool
  deriving DecidableEq, Repr

/-- Encode fields to a coordinate: `c = 64F + 32S + 16M + 8O + 2R + D`.
This is `header.position` in the Python reader. -/
def CoordFields.encode (f : CoordFields) : Nat :=
  64 * f.F.toNat + 32 * f.S.toNat + 16 * f.M.toNat +
    8 * f.O.toNat + 2 * f.R.val + f.D.toNat

/-- Bit views of a coordinate, matching `Header.F/S/M/O/R/D` in the
Python reader. -/
def bitF (c : Nat) : Bool := ((c / 64) % 2) == 1
def bitS (c : Nat) : Bool := ((c / 32) % 2) == 1
def bitM (c : Nat) : Bool := ((c / 16) % 2) == 1
def bitO (c : Nat) : Bool := ((c / 8) % 2) == 1
def bitR (c : Nat) : Nat := (c / 2) % 4
def bitD (c : Nat) : Bool := (c % 2) == 1

/-- Decode a coordinate to its fields. -/
def CoordFields.decode (c : Nat) : CoordFields where
  F := bitF c
  S := bitS c
  M := bitM c
  O := bitO c
  R := ⟨bitR c, Nat.mod_lt _ (by decide)⟩
  D := bitD c

/-- Every field-tuple encodes to a coordinate in range. -/
theorem encode_lt : ∀ (fb sb mb ob db : Bool) (r : Fin 4),
    (CoordFields.mk fb sb mb ob r db).encode < 128 := by decide

/-- Decoding then encoding is the identity on coordinates in range. -/
theorem decode_encode : ∀ c : Nat, c < 128 →
    (CoordFields.decode c).encode = c := by decide

/-- Encoding then decoding is the identity on field-tuples. -/
theorem encode_decode : ∀ (fb sb mb ob db : Bool) (r : Fin 4),
    CoordFields.decode (CoordFields.mk fb sb mb ob r db).encode =
      CoordFields.mk fb sb mb ob r db := by decide

/-- The bit views recover the fields they were encoded from. -/
theorem bit_views : ∀ (fb sb mb ob db : Bool) (r : Fin 4),
    bitF (CoordFields.mk fb sb mb ob r db).encode = fb ∧
      bitS (CoordFields.mk fb sb mb ob r db).encode = sb ∧
      bitM (CoordFields.mk fb sb mb ob r db).encode = mb ∧
      bitO (CoordFields.mk fb sb mb ob r db).encode = ob ∧
      bitR (CoordFields.mk fb sb mb ob r db).encode = r.val ∧
      bitD (CoordFields.mk fb sb mb ob r db).encode = db := by decide
