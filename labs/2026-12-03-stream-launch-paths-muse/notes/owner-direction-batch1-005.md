# Owner direction — Forward design from the B probe (2026-12-03)

The owner asked: based on the B probe findings, what is the best design
if we ignore past test findings somewhat and just design to overcome them
and shape it all in the best way? With two further requirements: the 128
must properly follow the 64, not just be an arbitrary factoring; and
clarity about the register or registers versus book or books — applying
the same analysis that produced the kind / kind:kind insights, what is
the maximum we can derive from unfoldment?

## 1. The stance: design forward; the old corpus is not the constraint

The probe's verdict (honest B 0/75, ceiling 15/75) is about the old
corpus, not about B as a design. The corpus was built under the old
assumptions (stored F/S/O, verb-class O, no O-relevant party named). The
best design overcomes the findings by changing the inputs — what an
entry carries and what the log knows — and the corpus gets rebuilt and
re-read under the new design. The test findings are not the design
constraint; the laws and the unfoldment principle are. A test that fails
because the entries don't carry what the design needs is a test of the
old entries, not of the design.

## 2. The redesigned entry — what an entry must carry for B to work

The probe's missing inputs were the act (for S), the anchor and
anchor-relation (for F), and the O-relevant party (for O). Each has an
honest source under unfoldment — in the entry's own roles, or in the
log's own state. No verb table.

- **S from the kind definition, not an act table.** The spec reassigns
  the effect class from the entity kind to the act, and with no act
  table there is no S source — that is why S was ambiguous on all 75.
  The honest source is the kind: "kind has a conserved unit →
  substance." The kind definition lives in the Register (the log's own
  state). So S is derived from the entry's kind (`k`, already carried)
  plus the Register's definition of that kind. No act table; the kind
  definition is the input, and it is in the log.
- **F from the anchor-relation.** The relation field genuinely decides F
  when supplied (probe counterexamples C1, C3). So the entry carries its
  anchor and its relation to the anchor — or the frame/world distinction
  from `source` (a reported line is world, F=1). The anchor is a role in
  the entry.
- **O from the O-relevant party.** The probe's own spec already defines
  it: the actor, else the grantee (`for`), else …; for QUERY, `for` is
  the party the question is put to. The problem is the corpus does not
  set `for` on those entries — the respondent is unnamed in the entries.
  The design: the entry MUST carry its O-relevant party, and the leading
  candidate is the existing framing field `for`, defined as the
  O-relevant party. An entry that needs an O determination but names no
  O-relevant party is refused with a named code (incomplete entry) or
  defaults by a stated rule — the O rule for entries naming no party is
  a required piece of the design, not an afterthought.
- **The act is R — no new act field.** The act (which of the four
  operations the entry performs) is the entry's relation, already
  carried: in/is/may/to = enclose/call/cross/self-apply. The "act
  table" the probe needed was for the effect class (S), and that comes
  from the kind definition instead. So the redesigned entry carries: R
  (the act, already there), `k` (the kind, already there — its
  definition in the Register gives S), anchor + anchor-relation (gives
  F), `for` (the O-relevant party — gives O), plus the existing roles
  (`s`, `o`, `m`, `rec`, `source`, `cites`, `at`, validity). Two
  additions (anchor/anchor-relation, `for` as O-relevant party) plus one
  use of existing state (kind definitions in the Register). That is the
  minimal redesign that makes B honest. The verb table is gone: the verb
  is the reading (type + context), computed from the entry's roles plus
  the log's kind definitions.

## 3. The 128 properly following the 64

The requirement: the 128 must be a genuine doubling of the 64 by the
self/other distinction, not an arbitrary factoring. 16 types × 8 readings
is a factoring — a storage view. The meanings must follow.

The O function: **O = 0 (self) iff the affected thing (`o`) is inside
the actor's ownership boundary** (per Struct, the log's own containment
state); **O = 1 (other) iff it is outside, or the entry is addressed to
another party** (per `for`). So the 128 = the 64 positions, each with the
O bit computed from the operands — the doubling is a function of the
64-position's operands. The O function is part of the derivation (step 9
becomes a function, not a stipulation), and it is what makes the 128
follow the 64 by construction. The two views are both true and must not
be confused: 16 × 8 is the storage factoring (B's honest 6 bits); the
128 meanings are the 64 positions doubled by the O function.

The test that makes step 9 strong: for each of the 64 positions, exhibit
a self entry and an other entry differing only in O, with different
calculable consequences (e.g. authority: a self entry is authorized by
the actor's own authority; an other entry needs a grant). That is the
earn-its-bit test applied per position. If it passes for all 64, step 9
is strong (or forced) and the 128 follows the 64. If it fails for some
positions, those positions do not double — and the honest statement is
that the 128 is 64 doubled only where the distinction is earned, with
the un-doubled positions marked invalid (R2-7: mark cells invalid where
no behaviour earns them).

## 4. Register vs Books — clarity

Four structures, one per operation (master-design-note §3.4):

| Relation | Operation | Structure | What it is |
|---|---|---|---|
| in | enclose | Struct | partial order — containment, boundaries and members |
| is | call | Register | override map — name → value, one value per name, superseded never erased |
| to | cross | Books | abelian group — deltas per (book, kind), legs sum to zero |
| may | self-apply | Auth | closure over grants — least fixed point, every chain ends at a root |

**Singular vs plural.** The Register is ONE map keyed by name
(singular). The kind partition is in the keys (`[kind:]local`), not in
separate registers — a "register per kind" would be a factoring of the
one map by key prefix, an arbitrary factoring, not a derivation. The
Books are ONE map keyed by (boundary, kind) (singular as a structure)
with MANY books as its entries (plural in the keys). So: Register
singular; Books plural-in-entries and singular-as-structure. The
plurality is in the keys, not in separate structures — the same
dissolution as the kind-before-book question.

**The order they emerge (derived, not stipulated).** GENESIS → in
(enclose draws boundaries — Struct) → is (call names things inside —
Register) → to (cross moves measures between books — Books) → may
(self-apply applies the log's distinctions to its own lines — Auth).
Each needs the one before: you cannot name things inside until
boundaries are drawn; you cannot move measures between books until books
are named; you cannot apply the log's distinctions until there are
distinctions to apply. So the Register comes before the Books (is before
to), by derivation — that is the sequencing of the structures.

**The difference that matters.** The Register is order-dependent (later
definitions override earlier ones; a sequential state machine — R2-4);
the Books are commutative (order does not matter for balances — an
abelian group). That is why they are different structures and cannot be
unified without losing the algebra. The Register answers "what is it
called / what value does it have now" (a definition); the Books answer
"how much is where" (a quantity). A kind definition lives in the
Register (an `is` fact); a quantity of that kind lives in the Books (a
book keyed by (boundary, kind)). The kind registry is not a fifth
structure: it is the Register's kind definitions plus the Books'
(boundary, kind) key space — a book built from system elements (004).

## 5. Maximum derivable from unfoldment

Applying the kind analysis (mark → unit → kind → name; root hierarchy;
registry as a book) to Register/Books, the maximum derivable is:

- (a) The four structures, from the four operations + their laws.
- (b) Their key shapes (Register by name; Books by (boundary, kind);
  Struct by containment; Auth as a closure).
- (c) Their order of emergence (in → is → to → may).
- (d) Their contents — folded from the log by replay. State is derived,
  not stored as a separate store; the log is the only store.
- (e) The singular/plural answer (one map per operation; plurality in
  keys).
- (f) The kind registry as a book (Register definitions + Books keys).
- (g) The O function as a function of operands (the 128 from the 64).
- (h) The entry's required roles — from what the derive function needs.
  The entry must carry what the laws need to read; a role the laws need
  and the entry lacks is a design gap, not a data gap.

Not derivable — the stipulation boundary: the four operations exist;
trust in the roots; measure; time. And the names (Register, Books, the
kind names) are given after the behaviour is established (interpretive).
The maximum is everything except the operations, the trust anchor,
measure, and time — and the names. The test for whether the maximum has
been reached: for each stipulated thing, ask "can this be derived from
what came before?" If yes, derive it (compress); if no, record it as a
stipulation with the reason. The current stipulation list is the boundary
until someone shows one of them can be derived.

## 6. The forward design, stated as a whole

- **Genesis** (law-based baseline): the laws + the minimal declarations
  (identity, roots, kernel hash, policy by reference, time source, first
  quantity, kind "kind").
- **Entry** (redesigned): R (the act), `k` (the kind — its definition in
  the Register gives S), anchor + anchor-relation (gives F), `for` (the
  O-relevant party — gives O), plus the existing roles. No verb table.
- **Derive function** (B): F/S/O computed at read time from roles +
  kind definitions + containment state. O is the function that doubles
  the 64 into the 128.
- **Kernel**: descriptor + operations with laws + derive function +
  8-stage pipeline + log. State = Struct / Register / Books / Auth,
  folded by replay.
- **Corpus**: rebuilt and re-read under the new design. The old corpus is
  a test artifact under old assumptions, not a constraint.
- **Evidence**: the earn-its-bit test per position (64 self/other pairs)
  as the proof that step 9 is strong and the 128 follows the 64.

## Correction, 2026-12-03 — the O function (from the O probe)

§3 stated the O function as "O = 0 (self) iff the affected thing (`o`)
is inside the actor's ownership boundary." **Corrected:** the comparator
is the owner boundary declared in GENESIS (not the actor's boundary),
and the input is the O-relevant principal determined per act — actor,
else grantee (`for`), else subject-if-principal; the TO legs rule
(spanning → other, wholly inside → self); the respondent rule for QUERY,
the concerned-party rule for ACK, the noted-work-owner rule for NOTE
(all via `for`). The affected-thing formulation was a simplification
that differs from the B spec (`notes/derive-function-b-001.md`) in both
the comparator and the input. The O probe
(`notes/derive-function-o-001.md`, `notes/derive-function-o-results-001.md`)
implements the spec's rule: 20/20 on new-form entries, C1 fixed
(O=1 when the party is named, Ambiguous — never guessed — when it is
not), earn-its-bit coverage 4/64. The 128-from-64 claim stands in the
corrected form: the doubling is a function of (O-relevant principal,
owner boundary, legs) — the operands.
