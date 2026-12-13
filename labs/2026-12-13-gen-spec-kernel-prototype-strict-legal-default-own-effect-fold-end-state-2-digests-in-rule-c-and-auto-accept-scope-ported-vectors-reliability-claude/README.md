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

On the 52 vectors, the 18 new vectors and the corpora, every difference falls in one class: **declared** (an alpha 8.3 register row), **proposed** (rows 8.3-r4b, 8.3-r5b and
LEGAL-GAP-1 to 3 of PR #121; not adopted), **decided departure** (d-110 in-rule C, d-112 auto-acceptance), **v0.1c bug candidate** (the sample that settles a pending item), **downstream**
or **not modelled**. None is left undeclared. A **v0.1c bug candidate** is a question for the owner, not a verdict.

## 3. Vectors

**The 52 vectors, ported** (`gen-vectors-ported.jsonl`, 213 entries; decoded entries as the wire bridge produces them, the vector's own expected verdicts, the prototype's frozen verdicts
and four digests): 166 entries agree, 3 same verdict by another clause (the two genesis refusals 210 and 211, and a promotion refused 611), 44 not modelled, 0 undeclared. By vector: 28 agree on
every entry, 6 are fully modelled with a difference of clause, 18 contain an unmodelled entry. (The corpus run counts 46 not-modelled vector entries rather than 44: it judges a repeated log
from v0.1c's entry stream, the port from the vector once.) The first port had 1 undeclared: an **all-or-nothing batch**, which the prototype took entry by entry; it now has `submit_batch`.

**18 new vectors** (`gen-vectors-new.jsonl`, 111 steps): sample (S01 to S06), uses at the completing act (U01), in-rule C (C01 to C03), scoped auto-acceptance (A01 to A06), F stored (F01, F02).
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

- **Crash and half-apply.** A fault was injected before every operation of the effect plan of every accepted entry, and before the swap: **247 accepted entries, 1,536 fault points, 0** left any
  visible change (history, effect, verdicts or taint), and **0** retries differed from a clean run. (A first version swapped 16 fields one by one, which is not atomic; the state is now one object
  replaced in one assignment.) Not tested: a process killed mid-write, a fault inside a batch, durability of a log.
- **Replay determinism.** All 70 vectors: replayed twice equal; with every dict's key order shuffled equal; equal digests in separate processes under three hash seeds (0, 1, 424242).
- **Seal prefix.** 320 prefixes: the digests after n entries from a full replay equal those of the first n entries alone (0 mismatches); 86 mutations of an accepted amount split the history-digest
  chain exactly at the mutated entry (0 exceptions). This is prefix integrity only; finality is external (d-100) and nothing here claims it.
- **Bounded checks per act.** At most **2** authority-check calls and **8** effect operations per act over all vectors; a growth test (one admission, 0 to 200 unrelated grants) gives 2 calls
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

## Limits

- The prototype is a vertical slice; 704 of the 3,192 probes (22%) and 160 of the 1,043 corpus logs (15%) are not modelled or downstream (strict), so "0 undeclared" is about what it models.
- The clause core is shared with the Legal() lab; independence is of state and effects (and of all v0.1c code), not of the reading of alpha.
- The births policy is assumed `allow`; there is no clock, so validity windows and expiry are not modelled; the reversal interval, amend, move records, contexts and bookkeeping are not.
- Auto-acceptance scope is enforced for `in` acts only; request expiry, rate limits and the Reader's provenance label are not modelled.
- Fault injection is in-process; the batch path was not fault-injected; mutation tests changed amounts only.
- The 601, 603 and 703 families are evidence for a decision, built from v0.1c's wording; the 703 sample is small.
- The checks-per-act bound is for calls; the grant scan is linear. No benchmark exists, so no speed claim is made.
