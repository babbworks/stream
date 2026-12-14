# Gen-spec kernel prototype: strict Legal default, own effect fold, end-state/2, in-rule C and auto-accept scope, ported vectors, reliability

Research guidance, never normative; registration is not adoption and nothing here is adopted. v0.1c is evidence, not oracle. Every number is from
`files/experiments/gen-spec-kernel/gen-spec-kernel-results.json` (written by `report.py`, recorded through `record.py lab test`); the 12 tests of
`test_gen_spec_kernel.py` pass (recorded). The scripts find the kernel and the vectors by a path relative to `experiments/`, so they run from the repository root in
the lab's working folder, not from the saved copy. **No speed claim is made: nothing here is timed.**

## Read status

Read: the in-rule-C session note, d-110 and d-112 (rows), the PR #121 lab and its results, the v0.1c kernel source (as documentation of the data model and effects,
not called by the prototype), alpha 8.3 rules 2 to 6 as quoted in earlier labs. **Not read:** the init sketch's page images, the auto-accept session note, the fuse
decisions, PR #119 (Codex F1/F2 lane) and what main gained after this branch was cut (check discipline, gates, fuse scan; see the PR for the rebase). The prototype does not
depend on them.

## What the prototype is, and what it is not

`gen_kernel.py` (495 lines) with `gen_model.py` (44), `gen_digest.py` (94) and `gen_legal.py` (608, the Legal() lab's clause core, copied, reading the prototype's state):
1,241 lines. **It imports nothing from the v0.1c kernel**: state, births, verdicts and effects are its own; a test checks the sources, and `run_vectors.py` replays the
vectors in a clean interpreter and fails if `kernel01c` is loaded. **Independence is of state and effects, not of the clauses**: the clauses are the Legal() lab's, by the same
author, from the same reading of alpha; so agreement with Legal() is not independent evidence that a clause is right.

Modelled (a vertical slice): genesis (roots, log; the births policy is ASSUMED `allow`, a stipulation); single-fact entries of the four relations in the four phases; pending,
settle, retire, undo; grants (actions, uses, unit limit, parent, frame) and revocation; conservation and reserves; frame partitions (reported, enacted); one place for a
resource; in-rule C (d-110, standing consent); scoped auto-acceptance (d-112: counterparty, kind, boundary, bounded by uses or validity, else refused); all-or-nothing batches;
the two-section end state. **Not modelled, and each such entry TAINS the log from there** (every later entry is reported "not modelled", never as agreement): compound entries,
contexts, bookkeeping (time anchors, binds, peers), move records, amend, deference, validity windows (no clock), the reversal interval (end of a pending begin), an unknown register.

Gen-spec rules where it differs from v0.1c on purpose: a sample is a reading and changes nothing, and may cite a terminal item (alpha 8.3 r4, r5); a grant's use is consumed by the
COMPLETING act only (instant, end, settle, undo), not by a begin, a pending creation or a sample (d-096); an event coordinate no phase law admits is refused (strict, proposed).

**Atomicity.** An entry is judged on the pre-state without mutating it; the effects are a plan of small operations applied to a copy of ALL derived state, and the copy replaces
the state in one assignment. `fail_at` injects a fault before any operation or before the swap.

## 1. The strict Legal default as a candidate, on the prototype's own state

Two modes of the same prototype: **strict** (the candidate default: the sample rows 8.3-r4b and 8.3-r5b plus the eight phase laws as a check) and **lenient** (without the phase-law
check). A row is **downstream** when an earlier entry of its log made the prototype's state differ from v0.1c's (a different verdict, or a different balance, reserve, membership,
property, item state or clock); it is not independently classified, because with independent state a divergence in a set-up entry contaminates every later verdict in its log.

| | strict: vectors | strict: 3,192 probes | strict: 1,043 corpus logs | lenient: probes |
|---|---|---|---|---|
| same | 165 | 1,696 | 758 | 1,856 |
| same verdict, other clause | 2 | 114 | 6 | 118 |
| declared break (alpha 8.3 register) | 0 | 582 | 52 | 710 |
| declared relaxation | 0 | 0 | 3 | 0 |
| proposed (strict phase law or row 8.3-r5b; not adopted) | 0 | 96 | 64 | 16 |
| **undeclared divergence** | **0** | **0** | **0** | **0** |
| downstream of an earlier divergence | 0 | 352 | 50 | 96 |
| not modelled | 46 | 352 | 110 | 396 |

**Remaining undeclared: 0 in both modes; remaining not modelled: 46, 352 and 110 (strict).** Not-modelled reasons (strict, all sets): state tainted by an unmodelled entry 202; candidate not
observed because the wire refused it (compound) 144; a continuation shape on the other side 52; the end of a pending begin 48 (92 in lenient); an entry the prototype accepts and v0.1c
refuses outside the modelled clauses 18; bookkeeping 14; a grant limit with no unit 13; amend 9; a copy made for a compound or batch entry 3; move record 2; unknown register 1; context 1;
validity window 1.

The 352 + 50 downstream rows have a single set of first causes, by position of the divergence: a **pending sample** (M=1) that the strict phase law refuses and v0.1c accepts (256 rows;
the probes use pending samples as set-up), a pending instant citing something refused 8.1 (104), a begin-phase undo refused by the strict check (32), and ten others (a settlement or a transfer refused by 4.2, 6.1, 7.2 or 7.4, or accepted where v0.1c refuses). The lenient
mode recovers most of them (96 + 42 remain) at the price of letting the LEGAL-GAP shapes through.

**Effect audit** (both accept, the prototype modelled the entry; distinct log prefixes):

| | strict | lenient |
|---|---|---|
| effect sections agree | 931 | 1,027 |
| a sample changed an item's state in v0.1c (proposed row 8.3-r4b) | 32 | 48 |
| grant uses only (the prototype consumes a use at the completing act only, d-096) | 3 | 23 |
| a begin-phase settlement or undo that lenient Legal() allows (LEGAL-GAP-2 and 3) | 0 | 36 |
| downstream of an earlier divergence (not classified) | 32 | 36 |
| **unattributed first differences** | **0** | **0** |

## 2. The prototype's divergences from v0.1c, classified

On the 52 vectors, the 22 new vectors and the corpora, every difference falls in one class: **declared** (an alpha 8.3 register row), **proposed** (rows 8.3-r4b, 8.3-r5b and
LEGAL-GAP-1 to 3 of PR #121; not adopted), **decided departure** (d-110 in-rule C, d-112 auto-acceptance), **v0.1c bug candidate** (the sample that settles a pending item), **downstream**
or **not modelled**. None is left undeclared. A **v0.1c bug candidate** is a question for the owner, not a verdict.

## 3. Vectors

**The 52 vectors, ported** (`gen-vectors-ported.jsonl`, 213 entries; decoded entries as the wire bridge produces them, the vector's own expected verdicts, the prototype's frozen verdicts
and four digests): 166 entries agree, 3 same verdict by another clause (the two genesis refusals 210 and 211, and a promotion refused 611), 44 not modelled, 0 undeclared. By vector: 28 agree on
every entry, 6 are fully modelled with a difference of clause, 18 contain an unmodelled entry. (The corpus run counts 46 not-modelled vector entries rather than 44: it judges a repeated log
from v0.1c's entry stream, the port from the vector once.) The first port had 1 undeclared: an **all-or-nothing batch**, which the prototype took entry by entry; it now has `submit_batch`.

**22 new vectors** (`gen-vectors-new.jsonl`, 216 steps): sample and strict coordinates (S01 to S08), uses at the completing act, one vector per phase (U01a, U01b), in-rule C (C01 to C03), scoped auto-acceptance (A01 to A07, A07 generated: 27 combinations), F stored (F01, F02).
The expected outcome of each step was **written by hand before the prototype ran**: **111 of 111 intents met** (the first run met 108: three steps in two vectors, S01 and S02, cited a pending transfer
with the wrong destination book, an authoring error both kernels refused; fixed). Against v0.1c the same entries give 98 agreements and 13 differences, each classified:

| difference | vectors | class |
|---|---|---|
| a sample (M=0) that cites a pending item leaves it pending; v0.1c settles it, so v0.1c then refuses the real settlement (602) | S01 | v0.1c bug candidate, row 8.3-r4b |
| a sample with D=1; a sample with a retire link | S03, S05 | declared (alpha 8.3 r3, r6) |
| a pending sample; a begin-phase settlement | S04, S06 | proposed (strict phase law) |
| admission of another owner's member without consent; consent used up; consent revoked; counterparty, kind or boundary outside the scope; a pending admission after revocation | C01, C02, C03, A02, A03, A04, A06 | decided departure (d-110) |
| a scoped grant with neither uses nor validity | A05 | decided departure (d-112: never unbounded by default) |

**Replay on the prototype alone** (`run_vectors.py`): all **70** vectors reproduce their frozen verdicts, clauses, families and the four digests, in a clean interpreter that never loads the
v0.1c kernel.

**Refusal families for 601, 603 and 703** (`refusal-families.csv`; the evidence, not a decision). What v0.1c's reason text said against the family the prototype assigned the same entry:
- **601** (574 refusals): "the cells differ in bits a continuation can't change" is a stratum refusal (F differs) in **290** entries and an identity refusal in 1; "settling goes from pending to
  committed" 144 and "settling posts the pending amount" 6 are phase pairing; "a continuation names the same s, o or k as what it cites" 129 is identity. Proposed split: 601.stratum,
  601.identity, 601.settle-direction, 601.settle-amount.
- **603** (533): ONE reason text, "an end cites an open begin with the same position", covers phase pairing 256, stratum 96, coordinate 16 (101 not modelled, 64 downstream). It is a catch-all of three
  conditions (not a begin, not live, not the same cell). Proposed split: 603.not-an-open-begin, 603.cell-differs (stratum when F differs, identity otherwise).
- **703** (26): "not enough available" lands on conservation 4, phase pairing 6, identity 4, promotion 1 (3 the prototype accepts). Too few to propose more than: split balance from the cases where a
  continuation, not the balance, is the problem.
Part of this is check order (the clause that decides depends on the order of checks), so it describes how v0.1c uses the codes. d-094 (typed refusals) needs the split, or a clause field beside the code.

## 4. Reliability (measured, nothing timed)

- **Crash and half-apply.** A fault was injected before every operation of the effect plan of every accepted entry, and before the swap: **329 accepted entries, 1,900 fault points, 0** left any
  visible change (history, effect, verdicts or taint), and **0** retries differed from a clean run. (A first version swapped 16 fields one by one, which is not atomic; the state is now one object
  replaced in one assignment.) Not tested: a process killed mid-write, a fault inside a batch, durability of a log.
- **Replay determinism.** All 74 vectors: replayed twice equal; with every dict's key order shuffled equal; equal digests in separate processes under three hash seeds (0, 1, 424242).
- **Seal prefix.** 425 prefixes: the digests after n entries from a full replay equal those of the first n entries alone (0 mismatches); 97 mutations of an accepted amount split the history-digest
  chain exactly at the mutated entry (0 exceptions). This is prefix integrity only; finality is external (d-100) and nothing here claims it.
- **Bounded checks per act.** At most **3** authority-check calls and **8** effect operations per act over all vectors; a growth test (one admission, 0 to 200 unrelated grants) gives 2 calls
  every time but **grants examined 8, 10, 28, 108, 408**: exactly two scans of each added grant. **Calls are constant; the scan is linear in the number of grants.** An index by holder and target
  would change that; it is not built and not claimed.

## Findings registered

FND-131 to FND-134 in `design/registers/findings.csv`. No proposed row is new; rows 8.3-r4b, 8.3-r5b and LEGAL-GAP-1 to 3 are those of PR #121 (`notes/proposed-register-rows.csv` there).

## Failed attempts and corrections

- A name clash (`m` the amount slot against my module alias) broke the first run of the copied clause core; renamed.
- The first full run showed 72 undeclared. They were not: with independent state a divergence in a set-up entry (a pending sample refused by the strict law) makes every later verdict in the log differ;
  the harness now marks them downstream. The first marking was also wrong (it skipped logs seen before, so a replay lost the flag).
- The first effect audit counted cumulative differences again at every later entry; it now classifies the first difference of each log only.
- The first port had a batch entry accepted; batches were added to the prototype.
- Three steps in two new vectors (S01, S02) named the wrong destination book; both kernels refused; fixed.
- A first recorded report said "v0.1c kernel imported: True" because it computed independence in a process that imports the v0.1c-side harness; it is now computed in a clean interpreter.

## 5. Check discipline (standing rule of main 38401d0, applied to this patch)

Every check this patch adds or tightens is listed with its pure statement and decision id, the frozen vector that kills it when it is switched off (a named mutation, `check_discipline.py`), generated rows that change, cost per act, and what it removes. Measured, recorded run: `files/experiments/gen-spec-kernel/check-discipline-results.json`. A check with no adopted statement that names its case, no decision, no killing vector, no generated counterexample, or an open conflict is **LAB-ONLY**: it stays in the prototype and ships nowhere. The rest are **SHIPPABLE AFTER THE GATE**: they need a declared break and a statement amendment first; nothing here is adopted.

| check | statement | decision | counterexample test (kills the mutation) | generated rows that change | cost per act (on minus off) | removed or redundant | verdict |
|---|---|---|---|---|---|---|---|
| sample may cite a terminal item (relaxation of a core clause) | STMT-041 (adopted-in-part) | d-097 | new/S02 | 64 | ops 0.0026, coordinate_lookups 0.0026 | nothing removed | **SHIPPABLE AFTER THE GATE (declared break and statement amendment)** |
| strict coordinates: a pending sample (M=1) is refused | STMT-041 (adopted-in-part); STMT-061 (adopted-in-part) | d-097 | new/S04 | 352 | ops -0.0026 | the general rule 'no phase law admits this coordinate' (STMT-112, candidate) is kept as DENY BY DEFAULT (security review): it changes 0 measured rows, but absence of a row is no proof; strict_case() only names which mutation switches a case off | **SHIPPABLE AFTER THE GATE (declared break and statement amendment)** |
| strict coordinates: a begin-phase settlement is refused | STMT-043 (adopted-in-part) | d-097 | new/S06 | 32 | ops -0.013 | with the table (subsume): event_for's 8.3-r6, 8.3-r3 and 8.1 coordinate refusals are redundant (0 rows change) | **SHIPPABLE AFTER THE GATE (declared break and statement amendment)** |
| strict coordinates: the end of a pending begin with M=1 and D=1 (a pending reversal) is refused | STMT-045 (adopted-in-part) | d-097 | new/S08 | 16 | 0 on every counter | nothing removed | **SHIPPABLE AFTER THE GATE (declared break and statement amendment)** |
| strict coordinates: a begin-phase undo (the reversal interval) is refused | STMT-044 (adopted-in-part) | d-097 | new/S07 | 88 | ops -0.0104 | as above | **LAB-ONLY** |
| auto-acceptance scope match (counterparty, kind, boundary) | STMT-241 (adopted-in-part) | d-112, d-110 | new/A02, new/A03, new/A04, new/A07 | 19 | g_holds_calls -0.0573, grants_examined -0.1146, ops -0.1719, scope_comparisons 0.1615 | nothing removed | **LAB-ONLY** |
| an auto-acceptance grant is bounded by uses or validity | NONE | d-112 | new/A05 | 0 | ops -0.0052 | nothing removed | **LAB-ONLY** |
| in-rule C: standing over BOTH boundary and member | NONE | d-110 | new/A01, new/A02, new/A03, new/A04, new/A06, new/A07, new/C01, new/C02, new/C03 | 19 | g_holds_calls 0.0286, grants_examined 2.2865, ops -0.1094, scope_comparisons 0.1615 | nothing removed | **LAB-ONLY** |
| a grant's use is consumed by the completing act only | STMT-052 (adopted-in-part) | d-096 | new/U01a, new/U01b | 4 | g_holds_calls 0.0052, grants_examined 0.0104, ops 0.0208 | nothing removed | **SHIPPABLE AFTER THE GATE (declared break and statement amendment)** |
| a sample citing a pending item changes nothing | STMT-041 (adopted-in-part) | d-097 | new/S01 | 32 | ops 0.0078, coordinate_lookups 0.0026 | nothing removed | **SHIPPABLE AFTER THE GATE (declared break and statement amendment)** |
| an entry commits atomically (copy then one assignment) | STMT-011 (adopted-in-part); STMT-287 (adopted-in-part) | d-094 | NONE kills it | 1571 | 0 on every counter | nothing removed | **SHIPPABLE AFTER THE GATE (declared break and statement amendment)** |
| a batch is all-or-nothing | STMT-271 (adopted-in-part) | d-094 | ported/KB01 | not applicable | 0 on every counter | nothing removed | **LAB-ONLY** |

Subsume test: event_for's refusals 8.3-r6 (retire outside instant), 8.3-r3 (sample D=1), 8.1 (undo cites nothing) replaced by coordinate_rule(): one table keyed by the phase laws: rows that change 0, vectors that fail [].

**Lab-only flags (fail the rule):**
- *begin-phase undo refused (reversal interval)*: conflicts with alpha 8.3 r3, which allows undo as "instant or a reversal interval"; an owner question (model it or refuse it).
- *auto-acceptance scope match*: STMT-241 says a grant carries scope but names no counterparty, kind or boundary field.
- *grant never unbounded*: no statement, no generated counterexample (validity needs a clock).
- *in-rule C*: no statement for admission standing; not new in this patch (already in Legal since PR 107).
- *batch all-or-nothing*: not new (v0.1c does it); listed so the gap is visible; generic falsifier only.
- *atomic commit* ships as a property only: this implementation copies the whole derived state per act (O(state)); a journal of operations would be O(operations).

**What the measurement removed or changed in my own work:**
- The general strict check "no phase law admits this coordinate" (STMT-112, candidate) changes 0 measured rows beyond the three gap cases. I first narrowed it to those cases; a security review pointed out that no row reaching a coordinate is not proof none can (an unadmitted coordinate that is not one of the three would be accepted). It is back as **deny by default**; the three case names only say which mutation switches a case off. A vector for end with D=1, M=0 was tried and killed nothing (an older clause already refuses it), so it was not kept.
- Replacing event_for's three coordinate refusals (8.3-r6, 8.3-r3, 8.1) by one table keyed by the phase laws changed 0 rows and failed 0 vectors: the three branches are redundant (not removed from the core; frozen clause, a declared break would be needed).
- Duplicate controls U01c and U01d were deleted; U01 was replaced by generated per-phase vectors U01a/U01b; S02 now cites a genuinely terminal item (it killed nothing before); A07 is generated (27 combinations).
- Vectors S03, S05 and F01 kill none of the named mutations; they stay only as conformance candidates for frozen clauses.
- Core mutations measured: dropping the F check is killed only by F02; never consuming a use is killed by A01, A07, C02, C03, U01a, U01b.
- `--render` of the table was added after the recorded run; it changes formatting only (two descriptive strings were also corrected).

## Limits

- The prototype is a vertical slice; 704 of the 3,192 probes (22%) and 160 of the 1,043 corpus logs (15%) are not modelled or downstream (strict), so "0 undeclared" is about what it models.
- The clause core is shared with the Legal() lab; independence is of state and effects (and of all v0.1c code), not of the reading of alpha.
- The births policy is assumed `allow`; there is no clock, so validity windows and expiry are not modelled; the reversal interval, amend, move records, contexts and bookkeeping are not.
- Auto-acceptance scope is enforced for `in` acts only; request expiry, rate limits and the Reader's provenance label are not modelled.
- Fault injection is in-process; the batch path was not fault-injected; mutation tests changed amounts only.
- The 601, 603 and 703 families are evidence for a decision, built from v0.1c's wording; the 703 sample is small.
- The checks-per-act bound is for calls; the grant scan is linear. No benchmark exists, so no speed claim is made.
