# Fuse Batch 2 — findings (staged locally, nothing adopted, nothing pushed)

Date: 2026-12-19. Owner approved the 3-batch order and Batch 2 staged
locally. Main re-verified `c00b86a`. Items: C010 parallel causes, C014
authored co-evolution, C044 authored thresholds, C037 standing stages,
plus the C006 no-supremum census as a paper annex. Probe:
`batch2-kernel-profile-probe.py`, output `batch2-probe-results.json.txt`,
all assertions pass. The probe is a lab model encoding only what
gen-spec-2 already states; where the spec is silent it records a GAP
rather than inventing law. Two gaps found. Neither is filed as a finding
in the repo yet — that is landing-batch work on a watching tap.

## C010 — parallel causes: two of three histories settled, one gap

Card 13's three histories, checked against §7.2:

1. **Joint co-cause** (two causes together produce one effect, the
   Petri/manufacturing case): §7.2 "Co-caused acts form a co-cause set
   jointly producing one effect." Model: effect citing both causes
   accepts once; citing one refuses, co-cause set incomplete. Settled in
   words; still owed as kernel vectors (refuse-until-both, accept-once,
   no double-produce on re-citation).
2. **Identical retry**: fully settled §7.2 — flagged retry is an accepted
   no-op (records nothing, consumes no grant use, never double-produces),
   unflagged refuses 611, legitimate identical repeat needs a
   distinguishing field. Duplicate classes are in the conformance corpus.
3. **Rivals**: settled §7.2 — both recorded, neither silently wins,
   Reader shows rivalry, effect not posted. Owed: Reader presentation
   distinguishing co-caused vs retry vs rival as three visible classes.

**Gap found — benign race (STMT-220, correctly parked).** "Either cause
suffices": two distinct sufficient causes, whichever arrives produces the
effect, the second arrival is benign. It fits none of the three settled
forms. As a co-cause set it would wrongly refuse until both arrive. As
rivals it would wrongly block both legitimate causes. As retry it is
wrong because the causes are distinct acts, not identical content. The
spec has no form for it. This is exactly the owner-framing question the
tracking row named, now sharpened: is benign race (a) a fourth history
needing a declared form (e.g. profile-declared sufficient-cause set with
first-arrival-wins recorded, second arrival recorded as benign duplicate
of effect, not of act), (b) deliberately refused — manufacturing must
declare joint causation or accept rivalry, or (c) expressible already by
a construction we have not found? Cost if (a): declaration in profile,
local check on effect acts, Reader shows which cause produced and which
arrived benignly; author pays only in profiles that declare it. Principle:
legality distinguishes histories rather than merging them (card 13) — a
fourth history merged into rivals would violate the principle that
justified the other three. What it removes: false rivalry blocks in
genuinely redundant-cause processes. Recommendation: frame as a decision
card when Batch 2 lands; do not let implementation choose silently.

## C014 — authored rewiring: typology table, one shape missing

| Move | Guard | Spec anchor | Probe verdict |
|---|---|---|---|
| grant | covering grant + scope | §5 | accept guarded, refuse unguarded |
| revoke | granter or root standing | §5.2, 702 | accept guarded, refuse unguarded |
| amend | never widens | §15; centre vocab unchangeable by amend | accept guarded, refuse unguarded |
| defer | **no direct act shape** | horizon/pace annotation §3.2; profile promotion §11.6 | **GAP** |
| reach | contact homomorphism-or-refuse + receiver admission | §11.7, 708 | accept guarded, refuse unguarded |
| continuous weight flow | — | rejected in fuse dialogue | refuse: no act shape |
| off-log change | — | fold reproduces state from acts only | refuse: no act shape |

Four of five shapes are existing law in stronger form, as the
adopted-in-part statements said. **Gap: "defer" is not a rewiring act.**
Deferring is horizon/pace annotation in the base kernel, legality-bearing
only inside a profile that promotes it (§11.6). So the typology should
record defer as annotation/promotion, not as a graph move — otherwise a
future implementer invents a defer verb. No fixture names become kernel
verbs; same discipline as board lifecycle. Cost unchanged: guard check on
rewiring acts only, author pays only when rewiring, 0 on ordinary acts.

## C044 — authored thresholds: discriminating vectors work in model

Pilot declaration staged in the probe: typed parameter `max_posting_kg`,
unit kg, range [0,100], no default, promotion block with bridge rule,
declared loss, and cost statement — the §11.6 form. Vectors:

- 100 kg, promoted: accept (at bound).
- 101 kg, promoted: **refuse 707 at clause 12** (profile parameter bound).
- 101 kg, declared but unpromoted: accept at base — declaration alone
  promotes nothing (§11.6). This pair is the discriminating vector §11.6
  requires: legal without the bound, refused with it, clause named.
- Bound omitted at opening: refuse — no default enters legality (§11.5).

So C044 needs no new mechanism; it needs a real sector pilot to declare a
real threshold and run these vectors against the kernel/profile checker.
Cost: profile author at setup, one local comparison per posting inside
the profile, declaration bytes once, 0 on ordinary acts. Who pays is
clear and small. This is the ripest Batch 2 item for an adoption batch.

## C037 — standing stages: vocabulary ready for register practice

Stages recognition → realisation → verification, sequential, no skipping,
transition only on owner tap recorded; a high score does not admit
(probe: score 0.99 without tap refuses; score 0.10 with tap accepts —
admissibility is owner-set, not inferred). Current assignment of the 14:

- **Recognition** (named, usefulness/form unproven): C017, C029, C030.
  C040 sits below recognition: parked, verbal only.
- **Realisation** (form stated, evidence accumulating): C007, C011, C012,
  C014, C016, C024, C037 itself, C044, and C006 as candidate under census.
- **Verification** (checked against kernel/vectors): C010 partially —
  duplicate classes verified in conformance; co-cause vectors and benign
  race not yet.

Owed: put the stage names into register/README practice at landing, and
use them in fuse-tracking status so "pending" stops covering three
different standings. Cost: method owner only, 0 log bytes.

## C006 census annex — clause by clause vs §7/§11

§14 orders this census and says differences are a finding. Result: C006 is
partly landed in three places, absent in two.

| C006 element | Where it stands | Verdict |
|---|---|---|
| Absence kinds incomparable, no supremum, no catch-all | §7.1, kernel both layers | landed |
| Rival acts: no silent winner, Reader shows rivalry | §7.2 | landed |
| Profile composition only by authored move, no invented join, no strictest-wins | §11.3 | landed, named as C006 in profile form |
| Variant homomorphism preserves incomparability | §11.1 | stated; no vectors yet |
| General composition of boards/gaps/strata only by legal move or declared lawful join | nowhere general | **absent** |
| Reader annotates incomparability + possible relating act | §7.2 rivalry only | **absent in general** |
| Declared lawful-join form (profile declares joins) | nowhere | **absent** |

Exhibits for the absent parts, ready to become vectors: two absence kinds
with no least combination; two boards with no contact and no lawful join;
two conflicting profiles where strictest-wins would invent a join §11.3
forbids; a profile-declared lawful join that should accept. Difference
recorded as a finding candidate: adopting C006 would add the general
composition clause, the lawful-join declaration form, and the general
Reader annotation — or the owner decides the three landed pieces are
enough and C006 closes as absorbed. Either outcome is clean; leaving it
candidate-forever is the only bad one. Cost if adopted: local check only
when a join is claimed, 0 author steps per act, 0 wire bytes, Reader
annotation. Earlier principle: legal-moves-only plus typed absence as
positions. Removal condition from the tracking row — "remove if
legal-moves geometry already refuses every invented join in tests" — is
testable now: write the invented-join refusal vectors; if they all refuse
under current law, C006's remaining content is Reader annotation only.

## Batch 2 summary for the eventual owner batch

- Ripe: C044 (needs only a real pilot declaration + kernel vectors),
  C037 (register practice), C014 typology with defer corrected to
  annotation/promotion.
- Decision owed: C010 benign race — fourth history, deliberate refusal,
  or existing construction. One card, explained, park legitimate.
- Decision owed: C006 — adopt general clause, or close as absorbed by
  §7.1/§7.2/§11.3 after invented-join vectors.
- Nothing here changes spec or kernel behaviour; both gaps are recorded
  as gaps, which is the accumulation manner working as intended.

Ledger updated: `fuse-study-ledger.csv` gains Batch 2 evidence per row.
Next in order: Batch 3 (C016 genesis wording audit, C024 estimate fence,
C029 global question) — or land Batches 1–2 evidence + ledger currency
pass first, on a watching tap.
