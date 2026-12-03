# Workshop draft — What unfoldment looks like under the O rewrite (2026-12-03)

**Status: workshop draft, not a direction, not adopted.** The owner asked
to workshop it all in detail, presuming we go with the O rewrite — O
computed from operands at read time (B), the redesigned entry (R is the
act; S from the kind definition in the Register; F from the
anchor-relation or `source`; O from the O-relevant party, leading
candidate `for`), the 128 following the 64 by the O function. This note
walks the unfolding step by step under that presumption. Open questions
at the end are the workshop's live points — they need the owner's
judgment, not a record.

## 0. Construction — the laws unfold first

Before any log line is read, the kernel builds the 128-position tables
and checks the move laws over all 128 values (768 comparisons) and the
operation laws (enclose transitive/irreflexive; call idempotent; cross
involutive with legs summing to zero; self-apply least fixed point).
The derive function (B) is part of the kernel: F/S/O computed at read
time from roles + kind definitions + containment state. Nothing has been
read yet; the tables exist because the laws were applied. The cost is
the law checks (P5). The math unfolds first, and the log unfolds after
it.

## 1. GENESIS (position 0) — the first mark

One entry, c=0, no role bits. The law-based genesis (baseline): the laws
plus the minimal declarations — identity (log name), roots (trust
anchor), kernel hash, policy by reference, time source (clock,
time-unit, tz), first quantity (1, unit named at genesis — "cross"),
kind "kind" (the root kind). The mark draws the log boundary L: inside =
this log, outside = everything else. The roots are inside (trust
supplied). The first quantity is 1 unit:cross — the mark itself is the
first quantity, held by the root. The first kind is "kind" — the kind of
kinds.

**O for GENESIS: not applicable (⊥), not 0.** The mark has no other yet;
self/other arises only after the first distinction. Claiming O=0 would
say "self" before there is a self to be. GENESIS is the entry that
creates the frame in which O will be computed — it is not itself inside
that frame. (Workshop Q3.)

State S₀ after GENESIS: Struct = {L}; Register = {kind "kind" = the
definition of kind-ness}; Books = {(root, unit): 1}; Auth = {roots}.
(Workshop Q1, Q2: is kind "kind" in the Register at S₀, or does the
first `is` entry put it there? And does the first quantity live in the
root's book, or in a book keyed by (L, unit)?)

## 2. The first namings (is / call — the Register emerges)

The first entries name things. Each is an `is` (call): one value per
name, idempotent — calling the same value twice changes nothing.

- Entry 1 names kind "unit" (a kind of kind). Entry 2 names book "ops"
  (`book:ops`, a book of kind `book`). Entry 3 names actor "alice".

O for each: the affected thing is the name being defined. Is it inside
the actor's ownership boundary? The actor is the root (owner), defining
names inside its own log → **self (O=0)**. The O function reads the
operands: the object (`o` = the name) is inside the actor's boundary
(the log L, owned by the root) → self. So the first namings are self —
the log naming its own contents.

The doubling, made concrete here: the same `is` position with O=1 would
be *another* log's naming reported here — a world line (F=1,
source=another log). The same act, self (we name it) vs other (they name
it, we record it). That is the 64 doubling into the 128 at the first
step: not a factoring, but the same act written from two sides.

## 3. The first movements (to / cross — the Books emerge)

The first quantity moves. The relational amounts (002): send half the
balance (accepted), send double the balance (refused 703).

- Entry: move the first quantity into book:ops (or send half, 0.5
  unit:cross, from the root's book to book:ops — accepted; balance 0.5).
- Entry: send double the balance (2 unit:cross — refused 703, overdraw).

The Books change (balances); the legs sum to zero per (book, kind) —
conservation is the cross law, not a check added on top. O: the affected
thing is the quantity/book. Is book:ops inside the actor's boundary? The
root owns book:ops → **self (O=0)**. A send to *another's* book
(book:acme, owned by someone else) → **other (O=1)** — the same `to`
position, doubled by O. The Books conserve; the O function says whose
side the movement is on.

## 4. The first permissions (may / self-apply — Auth emerges)

A grant. Entry: the root grants alice the right to record (or to spend
from book:ops). Auth is the least fixed point over grants; the chain
ends at the root.

O: the affected thing is the permission, and its beneficiary is alice
(`for` = alice, another party) → **other (O=1)**. A grant is inherently
other-directed — it gives something to another. (Workshop Q5: is O
determined by the beneficiary `for`, or by the object — the permission
itself?) A request from alice to the root (may, M=1): actor=alice,
affected thing concerns the root (outside alice's boundary) → O=1 as
well. O is relative to the actor: the same position can be O=0 or O=1
depending on the actor and the operands. That relativity is the
doubling — the 64 positions × the actor/operand relation.

The counterparty rule (c ⊕ 8): the counterparty of a position c is c
with the O bit flipped. Under the O rewrite the counterparty is the same
act seen from the other side. (Workshop Q4: does every entry have a
counterparty *entry* in the log, or is the counterparty a *reading* of
the same entry — one entry read two ways?)

## 5. The first report (F=1, world lines — the observed partition)

Another log's entry reported here. Alice's log records a transfer; our
log records it (F=1, source=alice's log). The observed partition holds
what outside sources report; the authoritative partition holds what this
log enacts; drift is the difference, reconciliation is a frame line
citing the observation.

O for a reported line: the affected thing is in *another* log's world →
**other (O=1)** from our log's perspective. So world lines (F=1) are
typically O=1 — the other side reporting. The exception that tests the
rule: an external auditor reporting on *our* book would be F=1, O=0
(other observer, self's thing). (Workshop Q6: is the F/O correlation
real, and is the auditor case genuine? If it is, F and O are independent
bits that usually coincide — which is itself a finding about the design.)

## 6. Replay — opening an existing log

Every command replays the whole log through the same pipeline — the
unfolding is re-run. State is re-derived (folded), not loaded. The O
function runs at read time (B), so O is computed fresh on every replay
from the roles + kind definitions + containment. The profiles are
unfoldings of different depths: minimal (preamble only), fast (preamble
+ genesis + last seal), verified (seal/chain only), exhaustive (full
replay). The cost lives in the replay (file read, per-line submit). A
profile that unfolds less is a profile that trusts more — and the trust
is named as the profile's risk, not hidden.

## 7. What unfoldment looks like, as a whole

The log is a chain where each entry depends only on prior entries. The
structures emerge in order (Struct → Register → Books → Auth), each
needing the one before. The 128 arises as the 64 acts each written from
one of two sides, O computed from the operands — the doubling is
perspectival: each act has two sides, and O says which side the entry is
written from. The kind registry is a book (Register definitions + Books
keys). The corpus is rebuilt under the new design. The launch profiles
are unfoldings of different depths. And the P11 test applied throughout:
at each step, "derived from what came before, or needs something from
outside?" The only outside things are the genesis declarations
(identity, roots, kernel hash, policy reference, time source, first
quantity, kind "kind") and the laws themselves.

## Workshop questions (live — need the owner's judgment)

- **Q1.** Is kind "kind" in the Register at S₀ (born by the GENESIS
  declaration), or does the first `is` entry put it there? (Whether
  GENESIS births anything besides the boundary.)
- **Q2.** Where does the first quantity live — the root's book, or a book
  keyed by (L, unit)? (What the first Books entry is.)
- **Q3.** Is GENESIS's O ⊥ (not applicable) or 0 (self)? (Whether "no
  other yet" is the same as "self".)
- **Q4.** Does every entry have a counterparty *entry* in the log, or is
  the counterparty a *reading* of the same entry — one entry read two
  ways? (What c ⊕ 8 means under the O rewrite.)
- **Q5.** For a grant, is O determined by the beneficiary (`for`) or by
  the object (the permission itself)?
- **Q6.** Are F=1 (world) lines typically O=1 — and is the auditor case
  (F=1, O=0) genuine? (Whether F and O are independent bits that usually
  coincide.)
- **Q7.** In step 2, is the first `is` entry naming kind "unit" — or
  does the genesis process itself name kind "unit" (and unit "cross")
  before the log's first entry, so the log's unfolding starts with
  book:ops? (Where the genesis process ends and the log's unfolding
  begins.)

## Correction (2026-12-03, O probe)

The O formulation in the walkthrough above ("the affected thing inside
the actor's ownership boundary") is superseded by the O probe's per-act
O rule (O-relevant principal per act; comparator = the owner boundary
declared in GENESIS). The walkthrough's conclusions mostly survive; the
reasoning is superseded. See `notes/derive-function-o-results-001.md`
and the workshop answers in `notes/unfoldment-workshop-answers-001.md`
(Q1–Q7).
