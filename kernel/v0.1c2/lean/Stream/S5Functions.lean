import Stream.S4Change
/-! # S5 · One-bit functions
Every map from the carrier to itself: there are exactly four, found, not listed by hand. -/
namespace Stream

def fid : Mark → Mark := fun m => m
def fset : Mark → Mark := fun _ => .marked
def fclear : Mark → Mark := fun _ => .unmarked
def ftoggle : Mark → Mark := cross

theorem every_function_is_one_of_four (f : Mark → Mark) :
    f = fid ∨ f = fset ∨ f = fclear ∨ f = ftoggle := by
  cases h0 : f .unmarked <;> cases h1 : f .marked
  · exact Or.inr (Or.inr (Or.inl (funext fun m => by cases m <;> simp [fclear, h0, h1])))
  · exact Or.inl (funext fun m => by cases m <;> simp [fid, h0, h1])
  · exact Or.inr (Or.inr (Or.inr (funext fun m => by cases m <;> simp [ftoggle, cross, h0, h1])))
  · exact Or.inr (Or.inl (funext fun m => by cases m <;> simp [fset, h0, h1]))

/-- The four differ: they are told apart by their table on the two marks. -/
def table (f : Mark → Mark) : Mark × Mark := (f .unmarked, f .marked)

theorem four_functions : ([table fid, table fset, table fclear, table ftoggle].eraseDups).length = 4 := by decide

end Stream
