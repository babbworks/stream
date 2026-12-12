import Stream.S9Seal

/-! Finite position-level audit against v0.1b §5.5 and v0.1c §13.5.
This is not the complete stateful continuation guard: liveness, citations,
phase, identity, authority and policy are outside this theorem. -/
namespace Stream.ContinuationAudit

/-- The spec's bit condition on two seven-bit positions. -/
def specRule (a b : Nat) : Bool :=
  decide (((a ^^^ b) &&& 0x66) = 0) &&
    !(decide (a &&& 16 = 0) && decide (b &&& 16 = 16))

/-- Image of the eight generated functions, including identity. -/
def generated (a b : Nat) : Bool :=
  Stream.Elem.all.any (fun e => decide (e.act a = b))

/-- Exact equality on all 128 × 128 ordered pairs, not only equal counts. -/
theorem spec_iff_generated : ∀ a b : Fin 128,
    specRule a.val b.val = generated a.val b.val := by
  native_decide

/-- An already committed position cannot move back to pending. -/
theorem committed_cannot_become_pending : ∀ a b : Fin 128,
    specRule a.val b.val = true → a.val &&& 16 = 0 → b.val &&& 16 = 0 := by
  native_decide

end Stream.ContinuationAudit
