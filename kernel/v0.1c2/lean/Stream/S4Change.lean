import Stream.S3Comparison
/-! # S4 · Change
change = X(eq(before, after)); the state before is recovered from the state after and the change. -/
namespace Stream

def change (before after : Mark) : Mark := cross (eqm before after)

/-- Recover the earlier state: cross the later one if a change happened. -/
def recover (after ch : Mark) : Mark := if ch = .marked then cross after else after

theorem change_law (b a : Mark) : recover a (change b a) = b := by
  cases b <;> cases a <;> decide

end Stream
