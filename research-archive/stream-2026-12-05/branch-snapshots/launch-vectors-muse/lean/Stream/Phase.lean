/- Phase as a separate 2-bit header field (Phase 1 probe).

Phase is NOT part of the coordinate `c`. It is a 2-bit header field
(opens/closes) — `reader/python/stream01b/header.py`, `PHASES`:

    sample  (0, 0)    begin   (1, 0)
    end     (0, 1)    instant (1, 1)

where the pair is (opens, closes). The coordinate `c` carries the act;
phase carries how the act sits in time. The two are independent: the
coordinate encode/decode never takes a phase, and decoding a coordinate
is unaffected by the phase bits it is paired with
(`phase_independent` below). -/

import Stream.Coordinate

/-- The four phases. -/
inductive Phase | Sample | Begin | End | Instant
  deriving DecidableEq, Repr

/-- The opens bit of a phase (header.py `PHASES`, first component). -/
def Phase.opens : Phase → Bool
  | .Sample => false
  | .Begin => true
  | .End => false
  | .Instant => true

/-- The closes bit of a phase (header.py `PHASES`, second component). -/
def Phase.closes : Phase → Bool
  | .Sample => false
  | .Begin => false
  | .End => true
  | .Instant => true

/-- Encode a phase as its 2-bit value, opens first (MSB). -/
def Phase.toBits (p : Phase) : Nat := p.opens.toNat * 2 + p.closes.toNat

/-- Decode a 2-bit value to a phase (`none` outside 0..3). -/
def Phase.ofBits : Nat → Option Phase
  | 0 => some .Sample
  | 1 => some .End
  | 2 => some .Begin
  | 3 => some .Instant
  | _ => none

/-- The 2-bit values of the four phases. -/
theorem phase_bits : Phase.toBits Phase.Sample = 0 ∧
    Phase.toBits Phase.Begin = 2 ∧
    Phase.toBits Phase.End = 1 ∧
    Phase.toBits Phase.Instant = 3 := by decide

/-- Encoding then decoding is the identity on phases. -/
theorem phase_roundtrip (p : Phase) :
    Phase.ofBits (Phase.toBits p) = some p := by
  cases p <;> rfl

/-- The opens/closes bits of each phase, as in `header.py`. -/
theorem phase_opens_closes :
    (Phase.Sample.opens = false ∧ Phase.Sample.closes = false) ∧
    (Phase.Begin.opens = true ∧ Phase.Begin.closes = false) ∧
    (Phase.End.opens = false ∧ Phase.End.closes = true) ∧
    (Phase.Instant.opens = true ∧ Phase.Instant.closes = true) := by decide

/-- A header's fields: a coordinate plus a phase. The two are carried
separately — the coordinate never contains the phase. -/
structure HeaderFields where
  coord : CoordFields
  phase : Phase
  deriving DecidableEq, Repr

/-- Encode a header's fields to (coordinate, phase-bits). -/
def HeaderFields.encode (h : HeaderFields) : Nat × Nat :=
  (h.coord.encode, h.phase.toBits)

/-- Decode (coordinate, phase-bits) to a header's fields. Phase bits
outside 0..3 default to `instant`. -/
def HeaderFields.decode (w : Nat × Nat) : HeaderFields where
  coord := CoordFields.decode w.1
  phase := (Phase.ofBits w.2).getD Phase.Instant

/-- Encoding then decoding is the identity on header fields. -/
theorem header_roundtrip (h : HeaderFields) :
    HeaderFields.decode (HeaderFields.encode h) = h := by
  obtain ⟨coord, phase⟩ := h
  obtain ⟨fb, sb, mb, ob, r, db⟩ := coord
  have hcoord : CoordFields.decode (CoordFields.mk fb sb mb ob r db).encode =
      CoordFields.mk fb sb mb ob r db := encode_decode fb sb mb ob db r
  have hphase : (Phase.ofBits (Phase.toBits phase)).getD Phase.Instant = phase := by
    cases phase <;> rfl
  simp only [HeaderFields.encode, HeaderFields.decode, hcoord, hphase]

/-- Phase is not part of the coordinate: decoding a coordinate is
unaffected by whatever phase bits (0..3) it is paired with. -/
theorem phase_independent : ∀ (fb sb mb ob db : Bool) (r : Fin 4) (pb : Nat),
    pb < 4 →
    (HeaderFields.decode ((CoordFields.mk fb sb mb ob r db).encode, pb)).coord =
      CoordFields.mk fb sb mb ob r db := by decide
