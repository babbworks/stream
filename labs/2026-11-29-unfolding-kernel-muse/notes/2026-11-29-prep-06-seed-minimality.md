# 06 — Seed minimality: re-examining the options (no decision)

**Morgen's direction:** "For seed minimality I'm not sure, we'll need to re-examine options but we have a few already."

## The governing warning

"Minimum size is undefined until cost is named. A byte-minimal seed, a smallest trusted implementation, a smallest primitive set, and a smallest total trust/evaluator contract are different optimization problems." (seed-boundary process log, 2026-11-26 19:04 UTC)

And: "The seed is the smallest possible — Not established." (unfolding-kernel.md grading table)

So the first job is not to pick the smallest seed — it is to name the cost. Each option below is a different cost, and they give different answers.

## The options already on the table

### Option M1 — Smallest trusted implementation (Reader B's direction)

- **Cost metric:** lines of code + premise-inventory entries in the reader (the supplied capabilities, as in `experiments/mark-boundary/premises.json`).
- **Candidate:** Reader B (finite derived expressions / forest traversal). It reproduces the L:1–L:16 transcript with fewer fields — no one-use counter, no separate grant ID, no independent entity allocator, no primitive principal, no materialized tables, no general recursive engine.
- **What it optimises for:** auditability — the smallest thing a reviewer must trust.
- **What it gives up:** general recursive inference; "cannot necessarily accept same definitions" — a semantic translation for a restricted domain, not byte compatibility.
- **How to measure it:** count the premise inventory for each reader (supplied capabilities, each named) and compare. The comparison is in file 01.

### Option M2 — Smallest seed text (the "short text" recommendation)

- **Cost metric:** bytes of the seed text (plus test vectors, both hashed).
- **Candidate:** OVERVIEW Arc IV's recommendation — "a short text plus test vectors, both hashed. The regress ends in people agreeing, as a log's authority ends in its root."
- **What it optimises for:** transmissibility — a seed you can print, quote, and agree on.
- **What it gives up:** a short text may hide complexity in the reader (the evaluator still supplies parsing/matching/equality/evaluation/admission/atomic commit — note 15 §12). "Encoding everything into pairs/bits can reduce surface constructs while enlarging interpreter/definitions; it is not automatically reduction in trusted complexity." (note 17 #4)
- **How to measure it:** bytes of the seed text v0.1, once written (file 07). Until the seed text exists, this option cannot be scored.

### Option M3 — Smallest primitive set (the distinction-algebra direction)

- **Cost metric:** number of primitives the seed must stipulate (constructors, operations, laws).
- **Candidate:** the mark-boundary experiment's set — empty sequence + `mark` + `enclose` (+ `relocate` as a supplied v1 law) — and the DIGEST's 13-step derivation from a single primitive (a boundary).
- **What it optimises for:** conceptual minimality — fewest ideas.
- **What it gives up:** the experiment's own honesty inventory says it does not derive MAY, IS, TO, authority, phases, or the 128-cell map — so a small primitive set may need a large *interpretation* layer to reach a usable kernel. "That these are the uniquely necessary or mathematically smallest primitives" is **not established** (premises.json).
- **How to measure it:** count primitives, and separately count the interpretation rules needed to reach the eight forms.

### Option M4 — Smallest total trust/evaluator contract (note 05's layered boot)

- **Cost metric:** the whole contract — reader + seed + trust assumptions together.
- **Candidate:** note 05's Layer 0–3: Layer 0 tiny reader contract (framing, equality, one generic fact constructor, `step` + fold, seed/version id, conformance vectors); Layer 1 root declarations; Layer 2 semantic maps; Layer 3 ordinary facts and views.
- **What it optimises for:** the honest total — nothing hidden in a layer you forgot to count.
- **What it gives up:** it is the hardest to measure, because it requires the dependency accounting (note 17 #4, M4 in the deep dive) — explicit dependencies and a comparative trusted-complexity analysis of candidate readers.
- **How to measure it:** the dependency accounting itself is the work; it does not exist yet.

### Option M5 — Smallest definition size for a given transcript (note 18's reduction)

- **Cost metric:** bytes of definitions needed to run a specific transcript (L:1–L:16).
- **Candidate:** note 18's reduced transcript — consume/produce as one shared delta `B_next = (B_current ∖ C) ∪ A`.
- **What it optimises for:** a concrete, measurable number for a concrete job.
- **What it gives up:** it is transcript-relative. A seed that is minimal for L:1–L:16 may not be minimal for the next transcript. "Neither result establishes a universally minimal reader." (note 18)

## The three beginnings, kept distinct

Whichever cost is chosen, note 16 §2's three beginnings stay distinct: formal (an initial expression and permitted transformations), machine (an interpreter able to represent and run them), organizational (the trust and governance under which records and activations are accepted). "An empty formal state still presupposes the calculus that interprets it." A seed that is minimal on one beginning may be large on another — that is not a contradiction, it is the reason the beginnings are kept apart.

## What is needed before a decision

1. The seed text v0.1 written (file 07) — without it, M2 cannot be scored.
2. Reader A and Reader B coded (file 01) — without them, M1 cannot be scored.
3. The dependency accounting (note 17 #4) — without it, M4 cannot be scored.
4. Morgen naming the cost he cares most about. The candidates are: auditability (M1), transmissibility (M2), conceptual minimality (M3), honest total (M4), or transcript-relative size (M5). They are different goals, and the Lab should say which one it is optimising for before it claims any seed is "minimal".

**No decision is made in this file.** That is deliberate, per Morgen's direction.
