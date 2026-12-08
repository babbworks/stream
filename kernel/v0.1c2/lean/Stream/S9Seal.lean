import Stream.S8Laws
/-! # S9 · Seal
The seed hash is SHA-256 of seed A1's canonical tables (3,517 bytes). Lean does not hash here; it
fixes the numbers those tables hold, so a mismatch between this file and the seed program shows up
as a failed proof, and the Python, C and assembly programs check the bytes and the hash. -/
namespace Stream

def weights : List Nat := [64, 32, 16, 8, 2, 1]

theorem weights_from_order : (Cell.all.map Cell.c).take 2 = [0, 1] ∧ weights.foldl (· + ·) 0 = 123 := by decide

/-- The counts seed A1 records in its trace (S6, S7). -/
theorem seed_counts :
    Cell.all.length = 128 ∧ continuations.length = 768 ∧ (cells.map stem).eraseDups.length = 16 := by
  exact ⟨cells_count, continuations_768, sixteen_stems⟩

/-- The seed hash the tables seal to (seed.py, seed.c, seed.asm agree). -/
def seedHash : String := "0698d3dbb07386f4149b9fc7cf2198180d0a8caf4a756b9301e2f8924650e268"

end Stream
