# Owner direction — Batch 1, funding range and genesis-as-quantity (2026-12-03)

Follow-on from `owner-direction-batch1-001.md`. The owner asked for the
funding range to be explained plainly, then developed two ideas in more
detail: genesis as the first quantity, and density/parity between machine
instructions and code (with the braille lab as the example). Nothing here
is decided; this is exploration before moving on.

## 1. The funding range [120, 600) — what it is

It is not a law of the system. It is an artifact of two arbitrary numbers
the vector authors picked, and the funding has to sit between them for
the tests to mean what they say. Worked by hand, from the vector file:

- `book:ops` starts at 0. The intake adds 500.00 → balance 500.00.
- T01 sends 120.00 from `book:ops` to `book:acme`. 120 < 500, so it is
  accepted; the book ends at 380.00. T01 is the test that a legitimate
  send works.
- T02 sends 600.00 from the same funded book. 600 > 500, so it is
  refused 703 (overdraw). T02 is the test that an overdrawn send is
  refused.

If the funding were 100: T01's 120 would exceed it, T01 would be refused,
and the "legitimate send works" test would break. If the funding were
700: T02's 600 would fit inside it, T02 would be accepted, and the
"overdraw is refused" test would break. So the funding must be at least
120 and below 600 — the range [120, 600). The range is forced by 120 and
600; 120 and 600 are themselves arbitrary. The same shape holds
elsewhere: T03 holds then posts 100.00 (must fit inside the funding);
P03 grants 80.00 where the granter holds 50.00 (the grant must exceed
the holdings, or the 707 never fires). Every test amount is a constant
chosen so that a relation (less than / greater than) comes out the right
way. The relations are the content; the numbers are scaffolding.

## 2. Genesis as the first quantity

The owner's radical example: the creation of the first mark or cut is
itself the first quantity. At some point in that process, or at its
conclusion, the unit is named — "cross" or the like — with the first
quantity being one. The log then builds its quantities from its own
first act instead of importing them (no 500 EUR from outside).

Concretely, this collapses the funding into the genesis process: GENESIS
establishes the log, the roots, the policy, and the first quantity — one
unit, named at genesis after the act that creates it. The unit is not
imported from outside (EUR); it is named from the log's own first act.
The first quantity being one is the natural unit: the mark itself.

What it does and does not address (owner's own qualification): it may
not by itself address the preservation/exchange testing required. A
single unit of 1 does not obviously fund a test that sends 120 and
refuses 600. The direction the owner points to: work with the math that
is to be enacted to establish relationships — derive the test amounts
from the genesis quantity by the operations, rather than by fiat.

## 3. Relational amounts — the form that follows

The preservation/exchange tests only need relations, not constants. The
amounts can be expressed as functions of the genesis quantity (or of the
log's own state) instead of as constants:

- T01: send half the balance (accepted). T02: send double the balance
  (refused 703). The funding is the genesis quantity (1); the test
  amounts are half and double — derived, not chosen.
- P03: grant the holdings plus one (refused 707). The grant amount is
  computed from what the granter holds, by rule.
- T03: hold half, then post it. Same shape.

In this form the vector file would carry expressions (half, double,
+1) or the runner would compute the amounts from the log's state, and
the T1 file would still record the fully expanded wire lines. The
funding is then calculated and documented from the genesis process
itself, with the reader's admission checks — the limited checks on top —
unchanged. Open: the scale question (how multi-unit exchange is tested
when the total quantity is 1 — by fractions, or by operations that grow
quantity by rule), and whether amounts-as-expressions belong in the
vector format or in the runner.

The principle behind it, in the owner's words: the more the record is
self-referential — building logic as well as confirming validity through
sequential actions and logging — the better. The log should generate its
quantities and its checks from its own process, not import arbitrary
external facts. The genesis-as-quantity is the seed of that: everything
downstream is derived from the first mark.

## 4. Density, parity, and the braille lab — the single-letter correction

The owner corrected the earlier dense-naming proposal: the right answer
might not be single letters, since those characterize the header. The
header IS single letters/symbols (the 64-symbol alphabet), so using
single letters for JSON keys or code variables would blur the line
between the header (the instruction set) and the body (the data). The
direction is instead greater parity between machine instructions and
code: the code's terms should be structured like the instructions they
handle, so one value serves as instruction field, code variable, and
rendering at once.

The example the owner cited is the braille lab (direction lab,
`glyph-sets.md` Set B, round 9, proposal): Unicode's Braille Patterns
block (U+2800–U+28FF) has 256 characters, one for every 8-bit value —
character U+2800 + n shows dot k raised exactly when bit k−1 of n is 1.
**A byte is a cell.** The whole two-byte header is two cells: byte 1
(change + c) and byte 2 (extended + phase + roles + estimate) are each
one Braille character, and every byte value is printable. The laws are
dot toggles: undo toggles dot 1, the other side toggles dot 4, settling
removes dot 5. A send is one cell and its reverse is one more dot. The
composition of the header word determines the braille cells — the same
6-bit/8-bit value appears as an alphabet symbol, a braille cell, and an
instruction field. That is the parity: one value, multiple renderings,
no separate mapping table (the glyph is the byte). The caution recorded
there: a Braille reader may at first take the cells for letters (⠁ is
"a"), so readers showing Set B should give a text equivalent alongside.

Consequences for the dense-naming design:

- `"pr"` for profile (the owner's suggestion) is fine: two letters, not
  a single header symbol, and unambiguous where `"p"` would collide
  (policy, pack, phase, principal).
- Single-letter JSON keys (`"g"` for genesis, single-letter genesis
  keys) are now questioned, not adopted. The dense tokens should be
  instruction-like — header words themselves, or multi-symbol tokens
  from a single registry — rather than abbreviated English squeezed to
  one letter.
- The token registry idea stands, sharpened: one canonical table where
  each token is a value with its renderings (ASCII symbol, braille cell,
  integer field), so the code, the header and the tactile form are the
  same thing seen three ways. The registry is what makes the parity
  checkable: a token means the same thing everywhere, and collisions are
  caught by construction.
- Braille cells are valid string tokens in JSON/data (U+2800–U+28FF),
  but not valid Python identifiers (they are symbols, not letters), so
  they can be data tokens, not code variable names. The code layer holds
  the same values as integers/fields; the data layer renders them as
  cells. That split is the parity, not a violation of it.

Open: whether the fixture-layer tokens should be two-letter words
(`"pr"`), header words, or braille cells; and the scope question from
001 (fixture layer only vs wire-deep) now has a third input — the
braille rendering shows the wire already has a dense form, so the
wire-deep version may be closer than it looked.
