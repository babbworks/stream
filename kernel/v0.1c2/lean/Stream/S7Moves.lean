import Stream.S6Positions
/-! # S7 · Moves and monoid
ST07 applies toggle to D, toggle to O and clear to M. On positions: μ = c ⊕ 1, ν = c ⊕ 8, σ = c ∧ ¬16. -/
namespace Stream

def mu (c : Nat) : Nat := c ^^^ 1
def nu (c : Nat) : Nat := c ^^^ 8
def sigma (c : Nat) : Nat := if c &&& 16 = 16 then c - 16 else c

/-- An element of the monoid: whether it toggles D, toggles O, clears M. -/
abbrev Elem := Bool × Bool × Bool

def Elem.act : Elem → Nat → Nat
  | (a, b, s), c => (if s then sigma else id) ((if b then nu else id) ((if a then mu else id) c))

def bools : List Bool := [false, true]
def Elem.all : List Elem := bools.flatMap fun a => bools.flatMap fun b => bools.map fun s => (a, b, s)

def cells : List Nat := List.range 128

/-- The table of an element: its value on every cell. -/
def Elem.table (e : Elem) : List Nat := cells.map e.act

/-- Eight elements, all different as functions on the 128 cells. -/
theorem eight_elements : (Elem.all.map Elem.table).eraseDups.length = 8 := by native_decide

/-- Closed: composing any two elements is again one of the eight. -/
theorem closed : Elem.all.all (fun e => Elem.all.all fun f =>
    (Elem.all.map Elem.table).contains (cells.map fun c => f.act (e.act c))) = true := by native_decide

/-- Moves never leave the table. -/
theorem stays_in_table : Elem.all.all (fun e => cells.all fun c => decide (e.act c < 128)) = true := by native_decide

/-- Distinct (from, to) pairs reachable by a move, staying put included: 768. -/
def continuations : List (Nat × Nat) := (cells.flatMap fun c => Elem.all.map fun e => (c, e.act c)).eraseDups

theorem continuations_768 : continuations.length = 768 := by native_decide

/-- A stem: the bits moves never change (F, S, R: mask 0x66). Moves keep it. -/
def stem (c : Nat) : Nat := c &&& 0x66

theorem moves_keep_stem : Elem.all.all (fun e => cells.all fun c => decide (stem (e.act c) = stem c)) = true := by
  native_decide

theorem sixteen_stems : (cells.map stem).eraseDups.length = 16 := by native_decide

theorem eight_per_stem : ((cells.map stem).eraseDups).all (fun s => decide ((cells.filter fun c => stem c = s).length = 8)) = true := by
  native_decide

/-- Eight roots, by R and D. -/
theorem eight_roots : (cells.map fun c => c &&& 0x07).eraseDups.length = 8 := by native_decide

end Stream
