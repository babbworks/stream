import Stream.S7Moves
/-! # S8 · Relation laws, at the level of the table
The four laws of the relations act on a log's state and are checked by the kernel's vectors; what
the table itself guarantees is that a continuation never changes its relation, and that commitment
is one way. -/
namespace Stream

def rel (c : Nat) : Nat := (c >>> 1) &&& 3

theorem relation_kept : Elem.all.all (fun e => cells.all fun c => decide (rel (e.act c) = rel c)) = true := by native_decide

/-- σ only ever clears M: nothing moves a fact back to possible. -/
theorem commit_one_way : Elem.all.all (fun e => cells.all fun c =>
    decide (c &&& 16 = 0 → e.act c &&& 16 = 0)) = true := by native_decide

/-- μ undoes itself, and so does ν: a reversal of a reversal is the original. -/
theorem mu_mu : cells.all (fun c => decide (mu (mu c) = c)) = true := by native_decide
theorem nu_nu : cells.all (fun c => decide (nu (nu c) = c)) = true := by native_decide

end Stream
