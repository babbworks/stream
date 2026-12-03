# Owner direction — Kinds and units corrected; law-based genesis; leaning B; kernel strategy (2026-12-03)

## 1. Kinds vs units — the conflation corrected

The owner corrected his own previous message: kinds and units were
conflated there. Separated:

- **Kind** is what a thing is. In the name form `[kind:]local`, the kind
  is the type prefix (`book:ops` — kind `book`; `actor:owner` — kind
  `actor`; `unit:EUR` — kind `unit`). The kind universal to be named at
  genesis is **"kind"** — the kind of kinds, the root of the kind
  hierarchy, the platonic form all other kinds follow.
- **Unit** is what a quantity is measured in (EUR, kg, kWh, m, s). A unit
  is itself a thing of kind `unit` (`unit:EUR` — kind `unit`, local
  `EUR`). The unit at genesis is **less clear** — perhaps it is a word
  describing the primitives.

The unfolding chain the separation gives, each step depending on the
previous: mark → kind "kind" (the root) → kind "unit" (a kind of kind) →
unit "cross" (a member of kind `unit`, named for the primitive) → first
quantity 1. Kind and unit are different levels: the kind is the type,
the unit is the measure; the unit is named under kind `unit`, and the
kind hierarchy has root "kind". Open: whether the unit is a member of
kind `unit` or a word describing the primitives — and whether those are
the same thing, since the unit's name describes the primitive that
produced the quantity. The leading candidate is "cross" (the owner's
word): the first act crosses a boundary, so the first quantity is one
crossing. One-line alternative noted, not pursued: the mark is also a
boundary (enclose), so the first quantity could be one enclosed thing.

## 2. The kind registry as a book — strongest reading

"If the first mark created kind named kind then the book becomes kind and
the book then tracks the existence of types of kinds — therefore we've
birthed the tracking file for kinds using just the elements of the
system." Strongest reading from the system's own elements:

- Kinds are definitions, and definitions live in the **Register** as `is`
  facts (call: give a thing a value under a name) — kind "kind" is the
  definition of kind-ness, and every other kind is an `is` fact under it.
- Quantities live in the **Books**, whose key is (boundary, kind) —
  decided 2026-11-29 — so the Books already track existence per kind.
- The "tracking file for kinds" is therefore the Books' (boundary, kind)
  key space plus the Register's kind definitions: both built from system
  elements, no separate external file. The book "becomes kind" in that
  the book is organized by kind — kind is in its key.

Residual ambiguity, recorded not resolved: which book (the log's Books
generally, or a specific book of kinds), and the precise sense of "the
book becomes kind". The kind-before-book ordering stays open (003
correction): under the platonic form it may dissolve, since kinds always
exist by descent from the root.

## 3. Law-based genesis is the baseline (owner preference, 2026-12-03)

"We are preferring the genesis mode that is based on laws, this is meant
to be the baseline against which we analyze and design our kernel."
Genesis carries the **laws**; everything else derives by applying them.
The laws: the four operations with their laws (enclose — transitive and
irreflexive; call — idempotent; cross — involution, legs sum to zero;
self-apply — least fixed point, every chain ends at a root) and the move
laws (μ=c^1, ν=c^8, σ=c&~16; the 768-comparison check at construction)
and the derivation itself. The minimal declarations that cannot be
derived and so stay in genesis: identity (log name), trust anchor
(roots), kernel hash, policy by reference, time source (clock,
time-unit, tz), first quantity (1, unit named at genesis), kind "kind".
Any proposed kernel behaviour must be derivable from the laws, or it is
a stipulation that must be justified and recorded as such ("what stays
stipulated": the four operations exist, trust in the roots, measure,
time). This is the working baseline for analysis and design, not a final
adoption.

## 4. Leaning B — F/S/O computed at read time from roles (owner leaning, 2026-12-03)

Architecture B from the amendments (R2-1): the stored form is honestly
6 bits — a 4-bit cell (R, D, M) + 2 phase bits — and F/S/O are computed
at read time from roles (subject = recorder → self; object anchors the
frame → frame; kind has a conserved unit → substance). The 128 becomes 16
types × 8 contextual readings. The leaning decides Claude's open
question: **O is an operand relation (the naming map), not a verb class —
the corpus is wrong, not the map.** The cost is the corpus re-read: the
75 entries re-read under the operand meanings, verbs split or merged,
the respondent named where needed (QUERY's `other` is the intended
respondent, who is not named in any role of the fact today — v2 report
§3). Consequences: the stored form changes (no stored F/S/O); the
vectors and T1 change shape (expected F/S/O are derived at read time,
not stored); Batch 2's drafts are written in the new form. Relation to
the construction-order reading (PROPOSED): B subsumes its verb-mapping
benefit — under B the verb is the reading (type + context), computed from
the entry, so construction history is not needed for the mapping; and the
seed-minimality point is preserved because the derive function lives in
the seed/kernel, not per record. That subsumption is a conclusion to
check, not a decision.

## 5. Step 9 — why it is weak (for the record)

Step 9 (self/other, O) doubles 64 to 128. It is graded promising and
newest — the weakest grade — for three reasons: (a) it is the newest step
with the least analysis behind it (steps 1–5 are forced, 6–8 strong, 9
promising); (b) the corpus evidence goes against its current reading —
L2/L3: the same actor is O=0 for ACT and O=1 for QUERY, so O tracks the
verb, not the operand relation (the data and the names disagree); (c) the
earn-its-bit test is unmet as an operand relation — the self/other split
has not been shown to change a calculable consequence *as O* (as a verb
distinction it is already covered by the cell). The 128 rests on it: if
step 9's bit is not earned as an operand relation, the 128 are not 128
distinct meanings. Under B the weakness is sidestepped by definition: O
is a function of roles (subject = recorder → self), not a derived
distinction — B does not need step 9 to be forced, it needs O to be a
well-defined function.

## 6. The strongest strategy now — kernel design, sequencing, unfoldment

**The kernel's shape.** A law-based kernel: the descriptor (identity =
hash) + the four operations with their laws + the derive function (B:
roles → F/S/O) + the admission pipeline (8 stages; submission and replay
run the same pipeline) + the log (the record). The kernel does NOT
contain: the verb table as a lookup (under B the verb is the reading,
computed, not looked up); the glyph sets (view packs in readers); the
kind registry as a separate structure (it is a book); authority beyond
the grant rules (authority is the least fixed point over grants; roots
are supplied). The kernel's job: admit or refuse entries with named
codes, fold state, verify seals. Everything else is derived or a view.

**Sequencing.** (1) Confirm B and define the derive function precisely —
the mapping roles → F/S/O, with the respondent-naming rule and the O
definition. This is first because everything downstream (stored form,
vectors, T1, packs) depends on it. (2) Write the law-based genesis
format — the minimal declarations plus the laws — as spec text the kernel
can be built against. (3) Re-read the corpus under B (the 75 entries;
verbs split/merged; respondent named) — the discriminating evidence for
B. (4) Rebuild the vectors in the new form (genesis-as-quantity,
relational amounts, B stored form, sequential naming) — Batch 2's work,
now with the kernel direction settled enough to draft against. (5) Build
the next kernel/reader generation against the law-based genesis + B
derive function, with the operation laws as the checks. (6) Launch
profiles — unfoldings of different depths against the new kernel. Open
decisions the kernel must not silently settle: d-038 (who may write a
time anchor), item 11 (check bits), trait set Q3, phase numbering.

**Holding to unfoldment.** At each design decision, apply the P11 test:
derived from what came before, or needs something from outside? The
kernel's own structure is the unfolding: genesis (laws + minimal
declarations) → operations (enclose, call, cross, self-apply, in order,
each needing the one before) → entries (each depending only on prior
entries) → state (folded from the log) → views (derived from state). No
step imports anything the log does not already contain, except the
genesis declarations. Compression: four operations replace five
derivation steps; B replaces the verb-table lookup with a computed
reading; the fixture unfolds from genesis; relational amounts replace
constants; the kind registry is a book; the unit is named from the
primitive. Dependency elimination: F/S/O depend on roles in the entry;
amounts depend on the log's state; kinds descend from kind "kind";
profiles unfold from the same kernel. Compromise admitted openly (P11
yardstick qualification): the trust anchor and the clock cannot be
derived — they are declared, and the declaration is recorded as a
compromise, not hidden. Where the corpus re-read shows B needs entries
the corpus does not have, that gap is recorded the same way.

**What stays open, in order.** The derive function (B) and its O
definition; the genesis format (fields, and whether the first quantity
is a GENESIS field or the first entry); the unit at genesis ("cross" vs
a member of kind `unit`; cross vs enclose); the kind registry as a book
(which book; the sense of "the book becomes kind"); the kind-before-book
ordering (may dissolve under the platonic form); step 9's status under B
(sidstepped by definition; the 128 becomes 16 × 8 and the 42 open slots
need re-reading as readings); B vs construction-order (subsumption to
check); d-038, item 11, Q3, phase numbering.
