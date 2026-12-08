import Stream.Stipulations
/-! # S6 · Axes and positions
A cell is one reading on each axis. Read as a number, the weights fall out of the product order. -/
namespace Stream

structure Cell where
  F : Mark
  S : Mark
  M : Mark
  O : Mark
  R : Relation
  D : Mark
  deriving DecidableEq, Repr

def Relation.code (r : Relation) : Nat := 2 * r.1.bit + r.2.bit

/-- c = 64F + 32S + 16M + 8O + 2R + D -/
def Cell.c (x : Cell) : Nat :=
  64 * x.F.bit + 32 * x.S.bit + 16 * x.M.bit + 8 * x.O.bit + 2 * x.R.code + x.D.bit

def marks : List Mark := Mark.all
def rels : List Relation := [(.unmarked, .unmarked), (.unmarked, .marked), (.marked, .unmarked), (.marked, .marked)]

/-- Every cell, in product order F, S, M, O, R, D. -/
def Cell.all : List Cell :=
  marks.flatMap fun f => marks.flatMap fun s => marks.flatMap fun m => marks.flatMap fun o =>
    rels.flatMap fun r => marks.map fun d => ⟨f, s, m, o, r, d⟩

theorem cells_count : Cell.all.length = 128 := by native_decide

/-- Read in product order, the cells are exactly 0, 1, …, 127: the weights are forced. -/
theorem positions_are_0_to_127 : Cell.all.map Cell.c = List.range 128 := by native_decide

/-- Four phases (opens, closes) on every cell: 512 entry types. -/
theorem entry_types : Cell.all.length * (marks.length * marks.length) = 512 := by native_decide

end Stream
