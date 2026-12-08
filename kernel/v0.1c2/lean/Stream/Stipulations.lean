import Stream.S5Functions
/-! # Stipulations
What the unfolding cannot derive and must be given, in one place. Seed A1 lists nine (ST01-ST09,
kernel/v0.1c2/seed/a1/seed.py); those the proofs use are stated here as definitions, nothing hidden. -/
namespace Stream

/-- ST: the six readings of a record, in the order that fixes the weights (S6). -/
inductive Axis where
  | F | S | M | O | R | D
  deriving DecidableEq, Repr

/-- ST: R takes two bits (a relation, S3); every other axis takes one. -/
def Axis.width : Axis → Nat
  | .R => 2
  | _ => 1

/-- ST07: which one-bit function acts on which axis to make the moves (S7). -/
def moveAxes : List (Axis × String) := [(.D, "toggle"), (.O, "toggle"), (.M, "clear")]

end Stream
