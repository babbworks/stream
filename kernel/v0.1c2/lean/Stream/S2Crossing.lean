import Stream.S1Distinction
/-! # S2 · Crossing and calling
Crossing gives the other state; calling states a value. -/
namespace Stream

/-- X(x): cross to the other state. -/
def cross : Mark → Mark
  | .unmarked => .marked
  | .marked => .unmarked

/-- call(a, b): marked if either is marked. -/
def call : Mark → Mark → Mark
  | .unmarked, b => b
  | .marked, _ => .marked

theorem cross_cross (x : Mark) : cross (cross x) = x := by cases x <;> rfl

theorem cross_ne (x : Mark) : cross x ≠ x := by cases x <;> decide

theorem call_idem (a : Mark) : call a a = a := by cases a <;> rfl

theorem call_comm (a b : Mark) : call a b = call b a := by cases a <;> cases b <;> rfl

end Stream
