# Competing versions of the derivation, steps 1–13 (recovered 2026-12-03)

The owner asked for the notes and observations about Claude's suggested
corrections to the necessity of the later derivation steps, and how they
might be compressed or adjusted — material that may not have been adopted
but offers insight into competing versions of how steps 1–13 take place.
Recovered from the record on 2026-12-03. **Status of everything below:
proposed or under review, except where marked approved.** Nothing here is
adopted unless the owner approved it.

## Sources

- `labs/2026-11-29-unfolding-kernel-muse/notes/amendments-claude-2026-11-29.md`
  — Claude's two replies (2026-11-29 ~13:08 EST), verified on this VM
  against the plan file and source reports. Appendix, PROPOSED, not
  decided. R1-1–R1-8 (plan review), R2-1–R2-8 (docs review).
- `labs/2026-11-30-v0-1b-direction-claude/files/docs/labs/v01b-direction/master-design-note.md`
  — the direction lab's record, iterations 3–5 (§3.4 operations, §3.6
  phase, §3.7 links, §15 open questions). Direction approved by the owner
  2026-12-01 where stated.
- `design/stream/relations-and-matrix.md` — the current design record of
  the derivation and its grading.
- `labs/2026-11-30-v0-1b-direction-claude/files/docs/labs/v01b-direction/design-rationale.md`
  and `build-specs.md` — lineage references to DIGEST steps 11 and 12.
- **Not located in this checkout:** the DIGEST document itself (the
  source of the step 1–13 list and its gradings). It is cited throughout
  the direction lab but no file of that name exists in `design/` or the
  labs here. The gradings below are as quoted in `relations-and-matrix.md`
  and the master-design-note; the DIGEST's own text was not re-read.

## The standing grading (design record)

`relations-and-matrix.md` ("A derivation, graded"): the steps from the
mark through direction, assertion, the four relations and acts, together
with phase, are **forced**; fact or possible, frame or world, sign or
substance, the crossings between rows and the fact roles are **strong**;
self or other is **promising and newest**; the naming of the pairing that
yields the four relations is **interpretive**. And the later review's
verdict, recorded in the same section: **"unique derivation of the
phases, the roles and the 128 meanings is not established."** That later
review is Claude's direction work. The 128 as a coordinate stands; the
claim that the derivation uniquely produces it does not.

The compression test the derivation sets for itself (note 19 §7,
`relations-and-matrix.md`): **each split must earn its bit** — two cases
alike in every other coordinate must differ in some calculable
consequence. Finding two different verbs is not enough. This is the
unfoldment test applied to the derivation itself.

## Steps 1–5: mark → direction → assertion → combine → four relations

**DIGEST version (as graded):** steps 1–5 are forced — mark, cross and
direction, call and assertion, combine, the four relations (in/is/may/to)
and the 8 acts.

**Competing version — four operations with laws (master-design-note §3.4,
iteration 3).** Instead of five steps, four primitive operations, each
with one checkable law, and a relation is the name of an operation's
effect — it earns the name by passing the law:

| Relation | Operation | Law |
|---|---|---|
| in | enclose: draw a boundary with an inside | containment transitive and irreflexive; a resource has one place |
| is | call: give a thing a value under a name | idempotent; one value per name |
| to | cross: move a measure from one side to the other | involution (crossing back returns); legs sum to zero |
| may | self-apply: the log's distinctions applied to its own later lines | least fixed point; every chain ends at a root |

The order they unfold in from genesis (each needs the one before):
GENESIS (mark: log boundary, inside = this log, outside = everything
else, roots inside) → in (enclose) → is (call) → to (cross) → may
(self-apply). The effect-law self-check runs next to the bit-law check at
start-up and in the conformance suite. **What stays stipulated:** that
these four operations exist (the kernel's primitives, note 05), trust in
the roots, measure (units and quantities), and time (the clock). The words
in, is, may, to are names given after the behaviour is established — the
naming is interpretive, the operations and laws are the substance. The
name of may's operation is itself open (§15 Q9).

## Steps 6–8: fact/possible, frame/world, sign/substance (16 → 32 → 64)

Graded **strong**, not forced. The compression question on these steps is
R2-1 (amendments, CHECKS OUT): the 6 stored bits are R(2) + D(1) + M(1)
+ phase(2), leaving only 16 type cells, but 51 + 35 = 86 named positions
need ⌈log₂ 86⌉ = 7 bits of type. L1 (the same stored bits carrying
different context) is the pigeonhole witness. L2/L3 sharpen it: in the
corpus, O does not track whether the actor is the recorder — the same
actor is "self" for ACT and "other" for QUERY — it tracks the verb. So
**the corpus's F/S/O bits are verb-class labels, while the naming map
says they are relations between the operands: the data and the names
disagree.** Two coherent architectures, pick one:

- **A: F/S/O are type bits.** Store the full 7-bit coordinate + 2 phase
  bits (E2). 128 types. Matches the data as it is.
- **B: F/S/O are views.** 4-bit cell (R, D, M) + 2 phase bits: honestly
  6 bits. F/S/O computed at read time from roles (subject = recorder →
  self; object anchors the frame → frame; kind has a conserved unit →
  substance). 16 types × 8 contextual readings. Mathematically elegant —
  it keeps the 6-bit claim and makes `derive_context` a well-posed
  function of roles. The catch: the corpus doesn't behave the operand way
  (v2 scored 6/75), so B needs corpus entries that name the respondent,
  or verbs split/merged. Untested.

**Morgen's open question (Claude's, endorsed in the amendments):** the
naming map says O is an operand relation; the corpus behaves as if O is a
verb class. Which is the intended meaning? That one answer picks between A
and B, and with it most of D-03 and Q9. R1-1 is the same fork in plan
terms: "6 bits + a verb table" is not a third option — it is E1 (verb ID
stored, i.e. a verb code) or E2. Stage C failed as specified; the gate
must be redefined or the Rust work stays blocked forever. The plan's
line-176 bug ("Stages A–C have passed") is a genuine bug, confirmed.

**A third reading (Morgen, 2026-11-29 13:44, PROPOSED): the
construction-order reading.** The seed is the minimal needed to make the
first mark; the construction is deterministic (mark → cross → call →
combine → …), so the tables and their addresses are known by
construction, and the verb table is applied **after the fact** — we know
which sequence of established addresses belongs to which verb. Neither A
nor B, but "the mapping is known because the construction is
deterministic." The honest caveat, stated in the amendments: it works only
if the reader replays the same construction deterministically; it holds
only for entries produced by the canonical construction (a foreign log, a
hand-written entry, a migrated v1 entry carry no construction history);
and the verb table must still be part of the trusted, versioned seed
package — the lookup is relocated from per-record storage to the seed
package, not eliminated. The test is
`~/workspace/stream-unfolding-work/construction-order-test.md`. D-03
remains undecided; both readings are kept until the corpus is re-read.

## Step 9: self/other (64 → 128)

Graded **promising and newest** — the weakest grade, and the step that
doubles 64 to 128, so the whole 128 rests on the newest, least-established
distinction. R2-1's L2/L3 are the evidence against its current reading:
O does not track actor-vs-recorder in the corpus; it tracks the verb.
No competing version of step 9's content was proposed in the recovered
material — the competition is at the level of what O *means* (the A/B
fork above), not at the level of whether the step exists. Open: whether
self/other is a bit of the coordinate at all (A), a reading computed from
roles (B), or known from construction history (construction-order).

## Step 10: phase (×4)

The grading dispute, and its resolution. DIGEST graded phase **forced**;
notes 05 and 06 held that time is interpretive (note 06: re-entry →
time is interpretive). R2-6 (CHECKS OUT): "Forced" is the wrong grade —
begin/end imply pairing (an interval needs a reference from end back to
begin) and sample implies a series, and those are constraints **between
entries**, not a property of a single fact. Treat phase as a small
temporal role with its own pairing rule, grade **Strong** (a stipulated
design), not Forced. That also explains why 13 ZAKO verbs are phase
variants rather than positions. Master-design-note §3.6 resolves the two
descriptions: **the shape (four values from two questions) is forced;
time itself comes from the clock supplied at genesis.** They were
describing different things. Also the iteration-5 correction: iteration 4
marked may × {begin, end, sample} invalid (96 of 512 fact-forms) — wrong;
applying the separation rule evenly, every relation has acts that take
time and states that can be read. Phase numbering is open (§15 Q10);
phase and relation interaction is settled by the separation rule (D = 1,
phase begin/end, validity, use count, M = 1, absence not-yet each answer
one question).

## Step 11: crossings between rows (+5 kinds)

Graded **strong**. Lineage: DIGEST step 11, `relations-and-matrix.md`
("What happens across row boundaries?"), note 16 (row crossings as
compound operations), note 19 §9 (typed transformations; "flipping a bit
supplies none of the evidence"). The master-design-note §3.7 answer: two
families of links — **continuation links** keep the 8-element monoid, and
**evidence links** (records, actuates, anticipates, realises, senses,
under) each get a contract. Rejected alternative: extending the monoid
with a move that flips F (16 elements, then 24 with a move that sets M,
then moves on R for `under`) — it weakens the check with each move,
asserts that crossings commute (false, note 19: sensing then acting ≠
acting then sensing), cannot be both use-once and reusable, and still
needs the same contracts. F-flip stays available as a **filter** for drift
(positions c and c ⊕ 64), not as a link. Related compression: R2-2 —
direction is a separate axis in the encoding but not in meaning. Step 2's
into/out is used up building the four relations at step 4, then step 5
adds into/out again; D1b gives D a different meaning for each relation
(open/close, assert/withdraw, grant/revoke, incoming/outgoing), so D only
means something **together with R**. A mask on D alone ("all into facts")
is semantically meaningless across relations — the one place the "lens is
arithmetic" claim fails. Masks on R×D are fine. Fix: document D-only
lenses as invalid, or accept Option 9 (a named pair plus a mode), which
makes the dependence explicit.

## Step 12: four roles

Graded **strong** (fact roles). The slots exist: subject, object, kind,
measure (DIGEST step 12; v0.1 test vectors). What is missing is how
v0.1b's relation roles fill them, and where the actor, `source`, `cites`,
evidence links, `at` and validity live (master-design-note §15 Q12, "to
draft"). Proposed: subject = the affected party (member, bearer, holder,
`from`); object = boundary, property, the thing permitted over, `to`;
kind = the member's kind, the value's kind, the action, the unit; measure
= location, value, limit, quantity. The actor (`rec`, `for`) stays in the
line's framing, as in v1. **Conflict to settle:** the v0.1 FAIL preset
says "actor withheld", which reads the subject slot as the actor. No
competing version of the step's existence was proposed; the competition is
over the filling, and over whether the subject slot is the affected party
or the actor.

## Step 13: kind trees

The least discussed in the recovered material. The kind-definition table
is a v2 input (R1-5: where the canonical unit per kind is declared — the
kind-definition table, presumably; that table is already a v2 input). No
Claude correction to step 13's necessity was found in the amendments or
the master-design-note. **A competing version arrived from the owner,
2026-12-03** (`notes/owner-direction-batch1-003.md`, correction same day):
instead of kind trees as a separate step, the first cross is the
"platonic" kind form which all other kinds follow — an ultimate root
hierarchy of the things that exist in the system, gated on performance
and fit, never sacrificing performance for idealistic presentation and
process. If the first mark created kind named "kind", then the book
becomes kind and the book tracks the existence of types of kinds — the
tracking file for kinds is birthed using just the elements of the system.

## Related compressions (not step-numbered)

- **R2-3 (mirror):** the mirror claim mixes type counts with quantities.
  +1/−1 at mirror coordinates counts facts by type; Books conserve
  measures per (book, unit). 5 kg out and 3 kg in balance on type count
  but not on mass. The mirror is a consistency check (every out-leg
  should have an in-leg), not conservation. **Approved by Morgen
  2026-11-29 as a consistency check.**
- **R2-7 (don't fill all 128):** mark cells **invalid** in the workbook
  where no behaviour earns them (note 19 §7). A sparsely filled 7-cube
  keeps every lens property; filling cells to complete the grid is how
  labels get applied without being earned (risk R10).
- **R2-4 (fold efficiency):** split state by its algebra. Books are an
  abelian group (prefix sums or a Fenwick tree, balance at any address in
  O(log n)); Register and authority are sequential state machines
  (checkpoint at every seal, keyed by the chain hash, query costs O(a −
  last seal)); C stays disposable. Two query engines over one log.
- **R2-5 (evaluation strategy):** A vs B is a choice of evaluation
  strategy, not of semantics — goal-directed evaluation of A's own rules
  (magic-sets, tabled top-down Datalog) keeps A's meaning at roughly B's
  cost ("A's meaning, B's strategy"). Retire makes base facts shrink over
  time; incremental closure across a retire needs deletion-aware
  maintenance (DRed or counting) — named nowhere in the plan yet.
- **R2-8 (⊥ before birth, 0 at birth):** resolves a real contradiction
  between Q5 (auto-created book, opening balance zero) and the Genesis
  doc (a query before birth returns ⊥, not 0). Rule: before birth ⊥, at
  birth 0.
- **R1-5 (Books key, approved 2026-11-29 13:44):** book key (boundary,
  kind) with a per-kind canonical unit and refusal of non-canonical units.
  Open: where the canonical unit is declared, and what "refused" means
  (admission vs fold).

## What is decided vs proposed

- **Decided:** R1-5 book key (boundary, kind) + canonical-unit rule;
  mirror as a consistency check; D-03 kept open with both readings until
  the corpus is re-read; direction approved 2026-12-01 (phase, links,
  operations with laws).
- **Proposed, not decided:** everything else in the amendments (A/B fork,
  D-only-lens rule, fold split, goal-directed evaluation, ⊥/0 rule,
  M4 definition, D-08 timing, seed 3a/3b split, 2×2 grid, open() replay);
  the construction-order reading; R1-6 (merge-as-approval) as an open
  alternative contradicting the decided token handover.
- **The owner's question that picks the fork:** is O an operand relation
  (naming map) or a verb class (corpus)? That one answer picks between A
  and B, and with it most of D-03 and Q9.
