import Stream.S0Void
/-! # S1 · Distinction
Drawing one mark divides unmarked from marked. That is the whole carrier. -/
namespace Stream

inductive Mark where
  | unmarked
  | marked
  deriving DecidableEq, Repr

/-- Every mark, listed once. -/
def Mark.all : List Mark := [.unmarked, .marked]

theorem Mark.mem_all (m : Mark) : m ∈ Mark.all := by cases m <;> simp [Mark.all]

theorem Mark.carrier_has_two : Mark.all.length = 2 := rfl

theorem Mark.distinct : Mark.unmarked ≠ Mark.marked := by decide

/-- The carrier written as 0 and 1 (used from S6 on; the numbers are a reading, not an assumption). -/
def Mark.bit : Mark → Nat
  | .unmarked => 0
  | .marked => 1

end Stream
