# Fuse studies — evidence vs owed, proposed order, Batch 1 begun

Date: 2026-12-19. Owner: Morgen Peers. Tracking home: babbworks/stream#178.
Verified standing before writing: stream main is `c00b86a` (PR #177 merge,
2026-12-19 15:16 UTC), no open PRs, issue #178 open. Gen-spec-2 §14 carries
the 12 fuse-approved concepts at their stated layers, C006 as candidate
appendix material, C040 parked — and says in the same breath
"Implementation/tests pending; fuse approval is not adoption."
Manner, per owner direction: studies accumulate evidence, vectors and
findings in ledgers and labs. No spec or code adjustment at each step.
Adoption only in an owner-tapped batch, with a declared break if behaviour
changes. Nothing in this document adopts anything.

## A stale-ledger warning first

The three tracking surfaces do not yet agree with gen-spec-2 §14, and the
study work should not be read off them uncritically:

- `design/synthesis/fuse-tracking.csv` (52 rows) still records every one of
  the 12 as `fuse-approved-dialogue-implementation-test-pending` with owner
  gate "spec adoption gate", and several `proposed_rule` cells still say
  "park …" (C017, C024, C029, C030) — that was the pre-adoption
  recommendation, overtaken by the 2026-12-17 determination that
  fuse-approved items enter the spec with settling tests in the audit
  program (AUD).
- `design/synthesis/statements.csv` (356 statements) markers for these
  concepts are still mostly candidate / parked / not-adopted. That is
  honest about adoption, but the status histories stop at 2026-12-13.
- Findings FND-122/FND-123 still say "Nothing spec-adopted" and "spec
  adoption gate per item".

So the first ledger job in any landing batch is a currency pass: status
becomes "in gen-spec-2 §14 at stated layer, settling-test evidence owed",
proposed-rule cells rewritten to the §14 layer, FND-122/123 superseded by a
new finding. That is bookkeeping, not a spec change, but it still waits for
a watching tap like every other write.

## What "evidence" exists today, in plain terms

For almost every item the evidence is *structural*: the concept was mined
from outside sources, cross-walked against the spec, given a settling test
and a falsifier, and approved in dialogue. That is a reason to study it,
not a demonstration that it works. Only three items have anything stronger:

- C012 has a measured result behind it (FND-089, anchor-reversal
  path dependence — "two truths" from two routes).
- C010 and C011 are already partly *law in the spec body*, not just §14:
  §7.2 settles co-cause sets, flagged identical retry as accepted no-op,
  unflagged identical retry refusing 611, rivals never silently winning,
  and contact-history as a derived Reader view, not kernel.
- C044 is already wired into profile law: §11.5 makes authored thresholds
  typed parameters with no legality defaults; §11.6 lets a profile promote
  them to legality-bearing only with bridge rule, declared loss,
  discriminating vectors and a cost statement.
- C006, though only a candidate, is also partly in the body: §7.2 carries
  no-supremum for rivals, §11.3 carries it for profile composition
  ("composition only by authored move, no invented join"), and §14 itself
  orders a census reconciling C006 against those clauses.

Everything else is owed its settling test. Per item:

### The 12 fuse-approved

**C007 — derived partial-order view.** Idea: the log is one sequence, but
causality is only where an act explicitly cites another; two acts neither
of which cites the other (directly or through a chain) are concurrent, and
the Reader should show that instead of implying the earlier one caused the
later. Evidence: structural; statements STMT-070/071/200–202/285, mostly
candidate. Owed: the settling test names a prerequisite — the replay-order
probe criterion (does swapping disconnected acts preserve verdicts and end
state?) — plus a Reader sketch using explicit links only. Cost if adopted:
0 kernel checks, 0 author steps, 0 wire bytes; Reader pays graph
construction. Removal condition: if the derived order adds no distinction
over chain-plus-cites, drop it. Batch 1 below tests exactly that
distinction on a fixture.

**C010 — parallel causes / identical retry.** Idea: two causes can jointly
produce one effect (the Petri-net / manufacturing case: two things working
at once instantly produce the next part); an identical retry must not
double-produce; rival acts claiming the same effect must not silently win.
Evidence: strongest of the twelve — §7.2 already legislates most of it,
and duplicate semantics (611, flagged-retry no-op) are in the conformance
corpus. Owed: vectors for the co-cause set itself (effect refuses until
both causes present; benign race where either cause suffices — STMT-220 is
still parked), and a Reader showing co-caused vs retry vs rival as three
different things. Cost: local duplicate/cause check on retry/contact acts
only; author declares retry identity only where a profile requires it;
possible identity field still unpriced. This is the one item where a study
could find a kernel gap, so it should not wait behind pure view work for
long.

**C011 — contact-history view.** Idea: which boards have contacted which,
in what order, with refusals and partitions shown — computed by the
Reader, never written back, and inferred succession (guessing a contact
from timing) labelled inferred or absent, never presented as record.
Evidence: §7.2 already fixes its layer ("derived Reader view, not
kernel"); statements mostly candidate. Owed: the sketch over a real log
with the edge definition stated (what counts as a contact edge is an owner
decision), and a check that a hub board does not silently dominate the
picture. Cost: Reader only; 0 kernel checks if contacts are existing acts.

**C012 — path dependence.** Idea: current state does not contain its own
history; the same end state reached by two routes can admit different next
acts, so views must show route/clock basis, not snapshot only. Evidence:
the only measured one (FND-089). Owed: the settling demonstration on a
dataset — same current graph, different routes, different admissibility —
recorded as vectors, plus the Reader route annotation. Cost: Reader only,
0 kernel checks beyond replay. Batch 1 includes the minimal form of the
demonstration (spend-and-refund vs idle: identical snapshot, opposite next
verdict).

**C014 — authored co-evolution / rewiring.** Idea: the contact/grant graph
changes only through recorded, guard-checked acts (grant, revoke, amend,
defer, reach); continuous weight-flow adaptation from outside network
theory is rejected. Evidence: structural, and three statements already
adopted-in-part because existing law is stronger than the source concept.
Owed: the typology table mapping grant/revoke/amend/defer/reach to
rewiring shapes, and a check that no graph change can happen off-log.
Cost: guard check on rewiring acts only; author pays only when rewiring.

**C016 — genesis honesty.** Idea: GENESIS is an authored, forced first
distinction — a policy act with content — not spontaneous emergence, not
an automatic empty bottom. Evidence: structural plus divergence notes;
several source statements correctly marked not-adopted. Owed: a wording
audit of genesis/init material for language implying spontaneity, and
anchor-shape rules stated plainly. Cost: genesis validation only; author
declares once. Cheap, mostly editorial, but it protects the project's
sensibility, so it should not be left to rot.

**C017 — differentiation view.** Idea: discrete Reader counts over time —
births, boundaries, live grants, refusals by log position — no
interpolation or smoothing, and a board sharing nothing with others
(zero-shared) is a normal case, not an error. Evidence: weakest of the
twelve; the tracking row itself says usefulness unproven and possibly
duplicating contact/predominance views. Owed: owner picks which counts, if
any, are worth showing; sketch over a real log. Cost: Reader only.
Batch 1 shows the counts are at least well-defined including zero-shared;
usefulness remains unproven and is the real gate.

**C024 — estimate discipline.** Idea: an estimate is labelled an estimate;
a sample observes and changes nothing; probability lives in views and must
never leak into enacted state or move an authority clock. Evidence:
sample purity is already law (STMT-041 adopted-in-part); the estimate half
is candidate (STMT-092). Owed: the fence analysis — how reported/estimated
state is tagged and filtered so it cannot leak — before any estimate view.
Cost: local stratum/sample check; author declares estimate source/basis
where a profile requires it; estimate metadata unpriced. Medium invariant
risk precisely because of leak potential.

**C029 — local arithmetic vs global hardness.** Idea: per-act guards are
cheap local arithmetic; some global questions (whole-log consistency,
candidate-set size for two-byte addressing) are hard or invisible locally,
and their costs must be priced separately, not hidden inside per-act
numbers. Evidence: structural; §13 already legislates population bounds
and distributions for byte/speed claims, which is this concept partly
landed. Owed: name one global question precisely, with its cost measured,
or park the remainder. STMT-390 honestly records that such a question may
not yet have been asked. Cost: sender/receiver and kernel at setup/sync,
0 on ordinary acts if the fold is shared.

**C030 — unfolding/folding view pair.** Idea: genesis unfolds a compact
beginning into what can happen; replay folds the log back into state; show
both. Evidence: structural; tracking row flags duplication risk against
C007/C011. Owed: paper sketch plus overlap check. Batch 1 ran the overlap
check on the fixture: the pair added no distinction beyond C007 order +
C011 contact + the ordinary fold. That is evidence toward keeping it as
naming for a view pair, not as a separate element — its own removal
condition ("if they rename existing views, only naming was added",
STMT-397) appears to fire. One fixture is not a proof; a trace diagram
that reveals a contact log order hides would reopen it (STMT-396).

**C037 — standing stages.** Idea: recognition, realisation and
verification are distinct standings; what is admissible is owner-set, not
inferred from a score or loss. Evidence: method-level, structural; source
statements mostly not-adopted, which is fine — the fused form is register
practice, not kernel law. Owed: name the stages in register/README
practice and use them in triage; check no transition happens without the
owner gate. Cost: method owner only; 0 log bytes. This one is nearly free
and makes the other eleven easier to track honestly.

**C044 — authored thresholds.** Idea: continuum-to-band thresholds are
exact authored entries in a profile, never emergent and never silent
defaults. Evidence: already in profile law (§11.5/§11.6). Owed: a
declaration form in a sector pilot and discriminating vectors (act legal
without the bound, refused with it, clause named) per §11.6. Cost: profile
author at setup; local check only for acts in the scoped profile; 0 bytes
on ordinary acts.

### Candidate and parked — not in the study queue proper

**C006 — no-supremum / typed gaps (candidate, owner looks-good).** Two
partial pictures may have no smallest completion containing both; the
Reader annotates incomparability and the possible relating act instead of
inventing a join or default. Evidence: structural; §7.2 and §11.3 already
carry pieces. Owed before any adoption decision: the census §14 orders —
reconcile C006 against §7/§11.3 clause by clause and record differences as
a finding — plus exhibits of incomparable gaps/boards with no lawful join
and of profile-declared lawful joins. Cost: Reader annotation; local check
only when a join is claimed. The census is paper work and can ride along
with Batch 2; the adoption decision stays the owner's, separately.

**C040 — identifiability strata (parked).** Verbal analogy, necessity
unproven, no settling test. Not touched, not unparked, per standing
direction. Alternatives on record: provenance, typed gap,
contact-promotion, Reader label.

## Proposed study order, in bulk

Three batches, grouped by what they share, so each batch produces one
evidence pack and at most one eventual landing decision:

**Batch 1 — derived views on one fixture (begun below): C007, C011, C012,
C017, C030.** All five are Reader-only, 0 kernel checks, 0 wire bytes,
Reader pays. They share one explicit-link fixture, and the batch answers
the removal-condition questions cheaply: does the partial order add a
distinction, does contact history stay honest about inference, does route
change admissibility, are differentiation counts even well-defined, does
the unfolding/folding pair add anything beyond the others. Reason not to
start here: it postpones C010, the only kernel-adjacent item. Mitigation:
Batch 1 is small and already run; C010 leads Batch 2.

**Batch 2 — kernel/profile/method evidence: C010, C014, C044, C037, plus
the C006 census as a paper annex.** C010 co-cause/retry/rival vectors
against §7.2; C014 rewiring typology table; C044 threshold declaration +
discriminating vectors in a pilot profile; C037 stage names into register
practice; C006 clause census. These share profile/grant machinery and are
the items most likely to produce a declared-break candidate, so they
should accumulate together and reach the owner as one ripe batch.

**Batch 3 — framing and fences: C016, C024, C029.** Genesis wording audit;
estimate fence analysis (tag-and-filter, leak vectors); name one global
question precisely and price it, or park the remainder with the reason
recorded. These are wording/analysis first and would be wasted effort
before Batches 1–2 settle what the views and profile law actually show.

C040 stays parked throughout. No batch edits spec or kernel; each appends
evidence to the study ledger and, on a watching tap, to fuse-tracking /
statements / findings in the repo.

## Batch 1 — begun, staged locally

`batch1-derived-view-probe.py` (lab, abstract fixture, not kernel code)
builds one 8-act log across three boards with explicit cites and one
explicit contact, keeps two inferred-succession candidates in a separate
list, and checks each concept's settling question in miniature.
`batch1-probe-results.json.txt` is its output; all assertions pass.
Findings, stated at fixture strength only:

- **C007 adds a real distinction.** 28 log-order pairs vs 10 causal pairs;
  18 concurrent pairs, including A∥B where A precedes B in the log and both
  co-cause C. Removal condition does not fire on this fixture. Still owed:
  replay-order probe criterion (swap disconnected acts, verdicts/end state
  preserved) on real kernel vectors, and the Reader sketch.
- **C011 stays honest if edges are explicit-only.** One explicit contact
  edge (beta→alpha); inferred candidates C→D and E→F were not promoted.
  Still owed: owner edge definition, sketch over a real log, hub-dominance
  check at scale.
- **C012 demonstration works in minimal form.** Spend-and-refund vs idle
  routes give identical snapshots {grant live, balance 0} and opposite
  next verdicts (refuse: grant exhausted vs accept). Still owed: the same
  on a real dataset/log with route/clock annotation in the Reader.
- **C017 counts are well-defined, usefulness unproven.** Births/acts/
  refusals/shared-cites per board computed discretely; gamma is
  zero-shared and defined, not an error. Still owed: owner picks counts
  worth showing, or the item parks on usefulness.
- **C030 adds nothing on this fixture beyond C007 + C011 + ordinary fold.**
  Evidence toward naming-only. Still owed before any removal decision: a
  trace-diagram attempt that might reveal a contact log order hides.

Costs confirmed at fixture level: every Batch 1 view is derived from
recorded links; no new state, no wire bytes, no author steps; Reader pays
graph/count construction. Earlier principle in each case is the same —
append-only log plus explicit citation already records the causality;
the view only refuses to invent more. What each removes: C007 removes
false sequencing, C011 removes inferred-contact laundering, C012 removes
snapshot-only misleading, C017 removes smoothing (if kept), C030 removes
nothing yet found.

## Ledger

`fuse-study-ledger.csv` in this folder is the accumulating study ledger:
one row per concept with evidence before, evidence added, what is still
owed, next gate, and cost (checks / author steps / bytes / state / Reader /
who pays). It is staged locally; appending it into the repo's
fuse-tracking/statements/findings surfaces is a landing batch for a
watching tap, together with the currency pass described above.
