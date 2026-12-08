import Stream.S2Crossing
/-! # S3 · Comparison
Equality, combined with crossing and a direction, gives exactly four relations. -/
namespace Stream

/-- eq(a, b): marked when the two are the same. -/
def eqm (a b : Mark) : Mark := if a = b then .marked else .unmarked

/-- q(d, r) = eq(X(d), r). -/
def q (d r : Mark) : Mark := eqm (cross d) r

/-- A relation is a direction and its comparison. -/
abbrev Relation := Mark × Mark

def relate (d r : Mark) : Relation := (d, q d r)

def Relation.all : List Relation :=
  [relate .unmarked .unmarked, relate .unmarked .marked, relate .marked .unmarked, relate .marked .marked]

theorem relations_distinct : Relation.all = [(.unmarked, .unmarked), (.unmarked, .marked),
    (.marked, .marked), (.marked, .unmarked)] := by decide

/-- Four relations, all different: comparison gives exactly four. -/
theorem four_relations : (Relation.all.eraseDups).length = 4 := by decide

end Stream
