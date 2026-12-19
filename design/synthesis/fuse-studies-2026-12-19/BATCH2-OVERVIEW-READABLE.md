# Fuse Batch 2 — readable overview

**Date:** 2026-12-19 · **Lane:** fuse studies, issue babbworks/stream#178 ·
**Standing:** gen-spec-2 adopted; stream main verified at `c00b86a` before
and after the work. **Nothing was adopted, no spec or kernel code was
changed, nothing was pushed.** Everything is staged locally in
`~/workspace/stream-fuse-studies-2026-12-19/`.

## What this round was for, in everyday words

Fuse work takes ideas that came from outside STREAM — from mathematics,
network theory, manufacturing, and other fields — and asks, one by one:
does STREAM already do this, should it learn to do this, or should it
refuse to do this? Your direction for how to carry it out: accumulate
evidence and log it well, do not patch the spec or the code at every step,
and adopt changes only in a batch you tap, with a declared break if
behaviour changes.

Batch 1 (earlier today) covered five ideas that only affect how the
Reader *shows* things. Batch 2 covered the four ideas that touch legality
itself — what the kernel accepts and refuses — plus a census of one
candidate idea. Concretely, the round did five things:

1. Wrote a small lab model (`batch2-kernel-profile-probe.py`) that encodes
   only what gen-spec-2 already says, and ran each idea against it.
   Where the spec was silent, the model recorded a **gap** instead of
   inventing an answer. All assertions in the model pass.
2. Checked each result against the actual spec text (§7.2, §11.3, §11.5,
   §11.6, §14) rather than against memory of it.
3. Wrote the findings report (`BATCH2-FINDINGS-2026-12-19.md`).
4. Updated the accumulating study ledger (`fuse-study-ledger.csv`) with
   Batch 2 evidence for each of the five items.
5. Logged the work in Workwarrior (task completed, journal entry written)
   and updated long-term memory with the two gaps and the decisions owed.

**Headline result: two real gaps found, both recorded as gaps, neither
patched.** That is the accumulation manner working as you intended — the
study found places where the spec does not yet say what happens, and
instead of an implementer quietly choosing, the choice is now written
down for you.

---

## Item 1 — C010: parallel causes (the manufacturing case)

**What it is for.** In a factory, two things can work at the same time and
together produce the next part. A log system has to tell apart three
situations that look similar but mean different things:

- **Joint causes:** both causes are needed; the effect happens only when
  both are present. Example: a part needs both a machined blank *and* a
  heat-treatment record before it can be assembled.
- **Identical retry:** the same act is submitted twice, perhaps because a
  network reply was lost. It must produce its effect once, not twice.
- **Rivals:** two different acts each claim to be the one that produced
  the same effect. Neither may silently win.

**What the study found.** The spec (§7.2) already settles all three, and
the model confirms the behaviour: an effect citing both joint causes is
accepted once; citing only one is refused because the co-cause set is
incomplete; a flagged identical retry is an accepted no-op that records
nothing and consumes no grant use; an unflagged identical retry refuses
with code 611; rival acts are both recorded, neither wins, the effect is
not posted, and the Reader shows the rivalry.

**The gap.** There is a fourth situation the spec has no form for: the
**benign race**, where *either* cause alone is enough. Example: two
redundant sensors can each certify a part; whichever reports first
certifies it, and the second report is harmless. This fits none of the
three settled forms:

- Treated as joint causes, it would wrongly refuse until both arrive —
  but either one alone should be enough.
- Treated as rivals, it would wrongly block both — but neither is
  illegitimate.
- Treated as a retry, it is wrong because the two causes are genuinely
  different acts, not the same act sent twice.

An earlier statement about this (STMT-220) was parked, and the study
confirms parking was correct. **Your decision, when you want it:** declare
benign race as a fourth history with its own form (for example, a profile
declares a sufficient-cause set; first arrival produces the effect and is
recorded as the producer; second arrival is recorded as a benign duplicate
of the *effect*, not of the act) — or deliberately refuse it, meaning
manufacturing processes must declare joint causation or accept rivalry —
or point to a construction that already expresses it. The principle behind
the other three (your card 13: legality distinguishes histories rather
than merging them) argues against quietly folding benign race into
rivals. Cost if declared: a profile declaration, a local check on effect
acts, and Reader display of which cause produced and which arrived
benignly; only profiles that declare it pay anything.

**Still owed regardless:** kernel test vectors for the joint-cause case
(refuse until both present, accept once, no double-produce), and Reader
presentation showing co-caused, retry, and rival as three visibly
different things.

## Item 2 — C014: authored rewiring (how the graph is allowed to change)

**What it is for.** Boards, grants, and contacts form a graph. Outside
network theory often lets that graph adapt continuously, with connection
strengths drifting as the system runs. STREAM's position is the opposite:
the graph changes only when someone authors a recorded, guard-checked act
that changes it. Nothing drifts, nothing changes off the log.

**What the study found.** Four of the five named rewiring moves are
already existing law in stronger form: **grant** (needs a covering grant
and scope), **revoke** (only the granter or root may revoke), **amend**
(never widens authority), and **reach** (contact between boards requires
a homomorphism — a structure-preserving map — or refuses, and the
receiver must admit the act under its own profile). Guarded versions
accept in the model; unguarded versions refuse. Continuous weight-flow
and off-log changes have no act shape at all and refuse, as intended,
because replaying the log must reproduce the state exactly.

**The gap.** The fifth move, **defer**, is not a rewiring act. Deferring
something is horizon/pace annotation in the base kernel — a note about
timing, not a change to the graph — and it only becomes legality-bearing
inside a profile that explicitly promotes it under §11.6. The typology
table now records defer that way. This matters because otherwise a future
implementer, reading "defer" in a list of moves, invents a defer verb.
Fixture names must never become kernel verbs; this is that discipline
applied to our own table.

**Cost:** a guard check on rewiring acts only; the author pays only when
actually rewiring; ordinary acts pay nothing.

## Item 3 — C044: authored thresholds (the ripest item)

**What it is for.** Sometimes a continuous quantity needs a band or a
limit: postings up to 100 kg are fine, above that are not. The rule is
that such a threshold is an exact, authored entry in a profile — never
emergent, never a silent default that nobody chose.

**What the study found.** The mechanism already exists in profile law.
§11.5 makes thresholds typed parameters declared when a board opens, with
no legality defaults: a value the opener did not state never enters
legality from the profile author's choice. §11.6 says a profile may
promote a threshold to legality-bearing only if it supplies a bridge rule
(how the field compiles to discipline acts), the declared loss (what
becomes inexpressible), discriminating test vectors, and a cost statement.
The study staged a pilot declaration in exactly that form and ran the
vectors in the model:

- A 100 kg posting under a promoted 100 kg bound: **accepted** (at bound).
- A 101 kg posting, bound promoted: **refused, code 707 at clause 12**
  (profile parameter bound).
- The same 101 kg posting, bound merely declared but not promoted:
  **accepted** — declaration alone promotes nothing.
- The bound omitted at board opening: **refused** — no default sneaks in.

That middle pair is precisely the discriminating vector §11.6 demands:
the same act legal without the bound, refused with it, refusal clause
named. So C044 needs no new mechanism at all. It needs one real sector
pilot to declare a real threshold, and these vectors run against the real
kernel/profile checker instead of the lab model.

**Cost:** the profile author at setup; one local comparison per posting
inside that profile; declaration bytes once; ordinary acts elsewhere pay
nothing. Who pays is clear and small, which is why this is the ripest
Batch 2 item for an eventual adoption batch.

## Item 4 — C037: standing stages (how ideas earn their way in)

**What it is for.** Recognition, realisation, and verification are
different standings, and what is admissible is set by you, the owner —
not inferred from a score, a loss function, or an agent's confidence.
This is method, not kernel law: it governs how the project itself tracks
candidates like the fourteen fuse items.

**What the study found.** The vocabulary works as register practice. The
model enforces three rules: stages are sequential with no skipping;
transition happens only on your recorded tap; a high score does not admit
(the model refuses a 0.99-scored item without your tap and accepts a
0.10-scored item with it — admissibility is yours, not the score's). All
fourteen fuse items were assigned a stage:

- **Recognition** — named, but form or usefulness unproven: C017
  (differentiation counts), C029 (local/global hardness), C030
  (unfolding/folding pair). C040 sits below recognition: parked, verbal
  analogy only, untouched.
- **Realisation** — form stated, evidence accumulating: C007, C011, C012,
  C014, C016, C024, C037 itself, C044, and C006 as a candidate under
  census.
- **Verification** — checked against kernel and test vectors: C010
  partially. Its duplicate classes are verified in the conformance
  corpus; its co-cause vectors and the benign race are not yet.

**Still owed:** put the stage names into the register/README practice when
evidence lands in the repo, and use them in fuse-tracking status, so the
word "pending" stops covering three different standings. **Cost:** method
owner only; zero log bytes.

## Item 5 — C006 census: no-supremum (candidate, not fuse-approved)

**What it is for.** Two partial pictures may have no smallest completion
that contains both — like two maps of overlapping territory that cannot
be merged without inventing territory neither map claims. The honest
response is to annotate the incomparability and show the act that could
relate them, never to invent a join, a default, or a bottom element. You
marked this "looks good" as a candidate; it is not adopted. §14 of the
spec itself ordered a census: reconcile C006 clause by clause against
what the spec already carries, and record differences as a finding.

**What the census found.** C006 is partly landed in three places and
absent in two:

- **Landed:** absence kinds are incomparable with no supremum and no
  catch-all (§7.1, kernel in both layers); rival acts never silently win
  and the Reader shows rivalry (§7.2); profile composition happens only
  by authored move with no invented join and no strictest-wins rule
  (§11.3, which names itself "C006 no-supremum in profile form").
- **Stated but unverified:** variant homomorphisms must preserve
  incomparability (§11.1) — written, but no test vectors yet.
- **Absent:** a general clause that boards, gaps, and strata compose only
  by legal move or declared lawful join; a declaration form by which a
  profile declares its lawful joins; and general Reader annotation of
  incomparability with the possible relating act (today only rivalry gets
  that treatment).

**Your eventual decision:** adopt the general clause (plus join
declaration form and Reader annotation), or close C006 as absorbed by
§7.1/§7.2/§11.3 once invented-join refusal vectors show current law
already refuses every invented join. Either outcome is clean; leaving it
candidate forever is the only bad one. The tracking row's own removal
condition is testable now, which is what makes this decidable rather than
a matter of taste. **Cost if adopted:** a local check only when a join is
claimed, zero author steps per act, zero wire bytes, Reader annotation.
The earlier principle it rests on is legal-moves-only plus typed absence
as positions; what it removes is invented merges.

---

## What this round does not prove

The probe is a lab model, not the kernel. It proves the distinctions are
coherent and that the spec text does or does not cover each case; it does
not prove the kernel implementation behaves this way. That requires
vectors run against the real kernel, which is landing-batch work. The
pilot threshold is a staged form, not a real sector profile. The stage
assignments are a proposal for register practice, not yet in the repo.
And the two gaps are recorded, not resolved — resolving them is your call,
in a batch, not an implementer's.

## Where everything lives

- `BATCH2-FINDINGS-2026-12-19.md` — the findings report this overview
  expands.
- `batch2-kernel-profile-probe.py` and `batch2-probe-results.json.txt` —
  the lab model and its output.
- `fuse-study-ledger.csv` — the accumulating ledger, now with Batch 1 and
  Batch 2 evidence columns for all fourteen items.
- Batch 1 materials and the original evidence-vs-owed report are in the
  same folder. Issue #178 remains the tracking home.

## Decisions and next steps

Two design decisions surfaced, neither urgent, both yours: the **benign
race** framing (C010) and **adopt-or-close** for C006. Three ways to
proceed, as presented before this overview:

1. **Begin Batch 3 staged locally** — C016 genesis wording audit (does
   any genesis text falsely imply spontaneity?), C024 estimate fence (how
   estimates are tagged so they can never leak into enacted state), C029
   global question (name one precisely and price it, or park the
   remainder with the reason recorded). Keeps evidence accumulating;
   repo untouched.
2. **Land Batches 1–2 plus the ledger currency pass while you watch** —
   one branch, one PR: the evidence, the ledger, and repairing the stale
   tracking surfaces (fuse-tracking status, statement markers, FND-122/123
   superseded). No spec or kernel behaviour changes in that PR.
3. **Benign-race decision card first, then Batch 3** — settle the one
   genuine design question Batch 2 surfaced while it is fresh, with the
   options explained in the card, park legitimate; then continue
   accumulating.

Recommendation: option 3 if the manufacturing case is live in your mind,
option 1 if you would rather finish the evidence sweep and decide both
open questions together in one ripe batch. Option 2 is best when you want
the repo to stop being stale before more evidence piles up locally.
