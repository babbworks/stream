# Type bits vs views: what the six stored bits can and cannot carry

**Status:** DRAFT — UNDECIDED. A design note for Lab
`2026-11-29-unfolding-kernel-muse`, written 2026-11-29 from Claude's review of
the work plan and the three design docs. Nothing here is decided. It records a
fork that D-03 must resolve, and the open question that picks between the two
branches.

**Owner decision, 2026-11-29 13:43 EST:** Morgen decided to keep both readings
(operand relation / architecture B, and verb class / architecture A) until the
corpus is re-read. Neither branch is adopted; the re-read is the next evidence.

## The question

The unfolding kernel proposes six stored bits per fact — relation 2, direction
1, modality 1, phase 2 — with the three context bits (frame/world,
sign/substance, self/other) **derived** from the kind, the roles, and the log
frame by `derive_context(...)`. Can six stored bits recover the full
128-position context?

## The information-content argument

The six stored bits are R(2) + D(1) + M(1) + phase(2). They leave 16 type
cells. The corpus and the naming map together name **86 positions** (51 ZAKO
verbs at positions + 35 proposed names). Telling 86 things apart needs
⌈log₂ 86⌉ = **7 bits** of type (2⁶ = 64 < 86 ≤ 128 = 2⁷). The 3 missing bits
cannot be free: they have to come from somewhere else in the record — the
payload (roles plus the Register) — or they have to be stored.

This is not a testing failure. It is a counting failure, and the tests are the
witness to it.

## The evidence (all computed by the harness, not asserted)

- **L1 — the pigeonhole witness.** Two stored-6 groups carry mixed context:
  `(is,0,0,instant)` → `{000 CREATE, 101 NOTE}` and
  `(to,1,0,instant)` → `{001 ACK, 111 PAY}`. Identical stored bits, different
  context. Stored bits alone cannot determine context. (`derive_context` v2
  report, §3.)
- **L2 — the same actor, different O.** Actor `agent:claude-07` is O=0
  (self) for ACT and O=1 (other) for QUERY. No owner-boundary rule over the
  actor can get both right.
- **L3 — the same object, different F.** Object `task-83` is F=0 (frame) for
  AMEND and F=1 (world) for ACT, QUERY, NOTE, ESTIMATE. No frame-anchor rule
  over the object can get both right.
- **L4 — FSO is constant per verb, 13/13 verbs.** The verb is the only input
  that varies exactly as FSO varies.
- **L5/L6 — the verb-proxy artefact.** Kind-field presence implies F=0 and
  S=0 in this corpus (42/42), because kind-carrying facts are all
  definitional/log verbs. The kind table has no demonstrated ability to say
  "world" or "substance".

And the sharpest instance: QUERY's `other` is the intended respondent, who is
**not named in any role** of the fact. The corpus does not carry the principal
whose membership would decide O.

The consequence of L2/L3 together: in the corpus as it stands, F/S/O behave
as **verb-class labels**, while the naming map says they are **relations
between the operands**. The data and the names disagree. Any architecture has
to pick a side; pretending both is what produced the 6/75 score.

## The two architectures

| | A: F/S/O are type bits | B: F/S/O are views |
|---|---|---|
| Stored type | Full 7-bit coordinate c + 2 phase bits (E2) | 4-bit cell (R, D, M) + 2 phase bits: honestly 6 bits |
| F/S/O | Stored, constant per verb | Computed at read time from roles: subject = recorder → self; object anchors the frame → frame; kind has a conserved unit → substance |
| "128 positions" | 128 types | 16 types × 8 contextual readings |
| Consequence | The 6-bit claim is dropped | The 6-bit claim becomes true, but the corpus verbs have to be re-read under the operand meanings, and some ZAKO verbs will split or merge |

- **A** matches the data as it is. It is E2 as the stored form: the full
  coordinate, no derivation needed, no ambiguity possible. What it gives up is
  the compactness claim — 7 bits + 2 phase bits = 9 bits on the wire (or a
  packed form), and the "six stored bits" sentence in the design docs is
  withdrawn.
- **B** is the mathematically elegant one. It keeps the 6-bit claim and makes
  `derive_context` a well-posed function of roles rather than of the type
  field. What it costs is a re-reading of the corpus: the verbs as currently
  coded do not behave the operand way (v2 scored 6/75 for exactly this
  reason), so entries must be re-read — and where the operand reading
  distinguishes two cases the corpus currently codes as one verb, the verb
  splits; where it merges two cases, the verb merges. B also needs corpus
  entries that name the respondent for QUERY-like facts, since no role
  currently carries that principal.

## What discriminates them

The discriminating facts are the ones v2 already found:

1. **A verb whose O bit changes with the operand, not the verb.** Under A,
   O is constant per verb (L4 holds by construction); under B, the same verb
   with a different subject/object can flip O. The corpus has no such entry
   today — every verb in it is single-valued in FSO. Finding or constructing
   one is the test.
2. **A fact whose respondent is named.** Under B, QUERY's `other` must be
   decidable from the roles; today the respondent is unnamed, so B cannot
   even be run on the existing QUERY entries without new data.
3. **A split/merge candidate.** Under B, two ZAKO verbs that differ only in
   a context bit and share all operand relations should merge; one verb
   whose operand relations differ across entries should split. The workbook
   (Stage A) is where those candidates are listed, one family at a time.

Until at least (1) exists, B is an elegant hypothesis about a corpus that does
not yet behave that way, and A is the description of the corpus that exists.

## The open question (for Morgen)

The naming map says O is an operand relation. The corpus behaves as if O is a
verb class. **Which is the intended meaning?**

That one answer picks between A and B — and with it most of D-03 (the stored
form) and Q9 (the three type encodings). It is not a question the Lab can
answer from the data, because the data is the thing in dispute.

## A third way of seeing the fork: construction order — PROPOSED, NOT DECIDED

Morgen, 2026-11-29 ~13:44 EST: something simple is being missed. If the seed
is the minimal needed to make the first mark and logs and build out according
to established math, then we know what the resulting tables will be and their
addresses (codings) — so it is just a procedural question of applying the verb
table after the fact, since we know which sequence of established addresses
belongs to which verb.

Under this reading the fork is not A ("F/S/O are type bits, stored") versus B
("F/S/O are views, computed at read time"). It is a third position: **the
mapping is known because the construction is deterministic**. The seed's
construction — mark → cross → call → combine → … — produces the tables and
their addresses by a fixed procedure, so the address→verb mapping is known by
construction, and the verb table is applied after the fact rather than looked
up per record.

The caveat, stated precisely: this reframes Stage C rather than passing it as
specified. The address is a function of **construction history**, not of the 6
stored bits alone — so it works only if the reader replays the same
construction deterministically, and only for entries produced by the canonical
construction. An entry that arrives from outside that construction (a foreign
log, a hand-written entry, a migrated v1 entry) carries no construction
history, and the mapping does not hold for it. And the verb table itself must
still be part of the trusted, versioned seed package — agreed, not stored per
record. The lookup is relocated, not eliminated; whether that rescues the 6-bit
claim or just moves it is what the construction-order test must settle (see
`~/workspace/stream-unfolding-work/construction-order-test.md`).

Status: PROPOSED. D-03 remains undecided, and the 13:43 EST decision to keep
both readings until the corpus is re-read stands. The corpus re-read — in
particular the discriminating cases in the test doc — is the evidence that
would discriminate this reading from A and B.

## What is untested

- Architecture B's read-time computation has never been run: no
  `derive_context` variant computes F/S/O from roles, and v2's 6/75 is a
  score for the type-field derivation, not for B.
- Architecture A's cost is known only in the abstract: storing the full
  coordinate is 9 bits per fact; no wire form, no migration story, and no
  measurement against the 5 MB Lab limit or the bitpack header exists yet.
- The 42 open slots are untouched by this fork: under A they are 42 unfilled
  types; under B they are 42 unfilled type×reading combinations. Either way,
  no slot is filled until its behaviour is demonstrated (note 19 §7).
