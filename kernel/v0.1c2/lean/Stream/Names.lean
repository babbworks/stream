import Stream.S9Seal
/-! # N1-N9 · Names, given back after the seal
Labels for computed coordinates. No proof imports this module: names cannot change a theorem,
just as the label pack cannot change the seed hash. -/
namespace Stream.Names

def mark : Stream.Mark → String
  | .unmarked => "unmarked"
  | .marked => "marked"

def relation (code : Nat) : String :=
  match code with
  | 0 => "in" | 1 => "is" | 2 => "may" | _ => "to"

def stems : List (Nat × String) :=
  [(0x00, "ENCLOSURE"), (0x02, "CLAIM"), (0x04, "PERMISSION"), (0x06, "POSTING"),
   (0x20, "OPERATION"), (0x22, "SETTING"), (0x24, "CLEARANCE"), (0x26, "SUPPLY"),
   (0x40, "ENROLMENT"), (0x42, "NOTATION"), (0x44, "SHARING"), (0x46, "MESSAGE"),
   (0x60, "PRESENCE"), (0x62, "PROGRESS"), (0x64, "ACCESS"), (0x66, "MOVEMENT")]

def roots : List (Nat × String) :=
  [(0, "ENTRY"), (1, "EXIT"), (2, "ASSERTION"), (3, "WITHDRAWAL"),
   (4, "ALLOWANCE"), (5, "REVOCATION"), (6, "TRANSFER"), (7, "REVERSAL")]

end Stream.Names
