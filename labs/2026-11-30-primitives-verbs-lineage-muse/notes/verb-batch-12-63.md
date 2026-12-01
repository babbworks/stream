# The verb question, afresh — batch of 52: positions 12–63

**Status:** Working document, 2026-11-29. Nothing here is decided. Claims are marked
**stipulated** (a convention we chose), **derived** (forced by what came before),
**strong** (well-supported but not forced), **promising** (newest, least tested), or
**interpretive** (a naming choice, not a derivation). Every fresh proposal is marked
**CANDIDATE** — none is adopted. Sources: `primitives-and-first-four.md` (the method
and batch 0–3 verdicts), `verb-batch-4-11.md` (method, batch 4–11 verdicts, the
M=16 correction, and the rehearsal prediction for the possible row),
`workspace/your_files/stream-128-positions/stream-128-positions.md` (the full 128
table), `design/stream/relations-and-matrix.md`, the slot-naming candidates
(`stream-unfolding-lab-prep/08`), and the 75-entry corpus
(`docs/kernel-model/test/corpus.json`) with `model.py`'s ZAKO position map (`POS`).

The earning rule, from note 19 §7, still applies to every proposal: *two cases
alike in every other coordinate must differ in some calculable consequence.
Finding two different verbs is not enough.* Each proposal states the behaviour
that earns it. Each position carries a playful association line and, in §5(d),
a draft orchestration rule.

## Where the ZAKO table stands for this batch

From `model.py`'s `POS` map, the inhabited slots in 12–63 are: c=12 **GRANT**,
c=13 **REVOKE**, c=15 **ACK**, c=21 **EXPIRE**, c=28 **DELEGATE**, c=32 **RESUME**,
c=33 **SUSPEND**, c=34 **MODE_CHANGE**, c=35 **CALIBRATE**, c=36 **RESTORE**,
c=37 **GATE**, c=38 **POWER_CHANGE**, c=39 **ASSIGN_CLASS**, c=50 **AUTOMATE** —
14 of 52. The other 38 slots are open. Two further names are cited in note 19 §8
but are **absent from `model.py`'s POS map** — a discrepancy, flagged where it
matters: **PROPOSE** at 0x12 (= c=18) and **DRAW** at 0x2E (= c=46).

Corpus backing in this batch is thin: only **GRANT** (2 entries, both
`GRANT host:build-01 {"for":"agent:*","may":"record",...}`) and **ACK** (1 entry)
appear in the 75-entry corpus. The other twelve ZAKO names have zero corpus
entries — they are names at positions, not inhabited slots. The single ACK entry
matters: `ACK task-83 {"digest":"ce47…","ps":1,"refused":"human:op-07 may not
record for agent:claude-07"}` — an acknowledgement *of a refusal*, carrying a
digest and a refused-permission note, with no quantity and no book delta.

Coordinate reminder: `c = 64F + 32S + 16M + 8O + 2R + D`. All 52 positions here
are frame (F=0). Positions 12–31 are sign (S=0), 32–63 substance (S=1).
Positions 12–15, 32–47 are fact (M=0); 16–31, 48–63 are possible (M=1).

---

## Batch 12–19 — frame · sign; fact·other (12–15), possible·self (16–19)

### Position 12 — c = 12 · frame · sign · fact · other · may · into

**In words:** a fact, about the record, stated as a sign, by the recorder about
another's boundary — a permission *coming into being for* another.

**Fresh proposal: GRANT.** The behaviour that earns it: a permission interval
opens for another party, granted by a root, with scope, action and validity
named — the granter and the grantee are different parties. Corpus-backed: both
GRANT entries grant `host:build-01` the right to record for `agent:*`.

**Comparison:** AGREE. The slot holds GRANT (ZAKO), and the fresh analysis lands
on the same verb for the same reason. Its self-twin is AUTHORISE (c=4, the root
authorising itself); its contingent twin is DELEGATE (c=28).

**Scene:** a lead handing a badge to a new hire — the badge names what it opens.

### Position 13 — c = 13 · frame · sign · fact · other · may · out of

**In words:** a fact, about the record, stated as a sign, by the recorder about
another's boundary — a permission *leaving* another.

**Fresh proposal: REVOKE.** The behaviour that earns it: the granter closes
another's live grant interval, citing the grant's address — the interval ends,
and no act under it may be performed after the revocation is recorded.

**Comparison:** AGREE. The slot holds REVOKE (ZAKO, 0 corpus entries). Its
neighbours are distinct acts, not synonyms: REFUSE (file 08) refuses a *request*
that never became a grant; SURRENDER (c=5) is the *holder* closing the interval.
Three endings, three actors — granter, asker, holder.

**Scene:** a manager cancelling a key-card — the card stops working at once.

### Position 14 — c = 14 · frame · sign · fact · other · to · into

**In words:** a fact, about the record, stated as a sign, by the recorder about
another's boundary — a conserved quantity *entering* another's boundary.

**Fresh proposal: CREDIT.** The behaviour that earns it: a quantity is booked
into another's book (+q), with the source and amount as evidence and the paired
−q in the giver's book — the booking, not the physical movement.

**Comparison:** OPEN SLOT — no ZAKO verb. File 08's PRODUCE (a quantity entering
the system from an outside source) is the source-side twin, not this slot;
ALLOCATE (internal assignment within one boundary) is the self-side twin.
DELIVER is the movement; CREDIT is the booking, and this row is about the record.

**Scene:** a treasurer crediting a member's account — the ledger moves first.

### Position 15 — c = 15 · frame · sign · fact · other · to · out of

**In words:** a fact, about the record, stated as a sign, by the recorder about
another's boundary — a conserved quantity *leaving* another's boundary.

**Fresh proposal: DISBURSE.** The behaviour that earns it: a quantity leaves
another's book (−q), with a named recipient and amount — a payment out of
another's account, booked at both ends.

**Comparison:** DIFFER — the slot holds **ACK** (ZAKO), and ACK does not earn a
`to` position. The corpus ACK entry acknowledges a *refusal* (a MAY outcome),
carries a digest, and moves no quantity: acknowledgement is a receipt act, not
a conserved-quantity act. ACK belongs elsewhere — a receipt/acknowledgement slot
in the is/in family, or a sample-phase record of a MAY act — and its proper home
is an open question (§5c). DISBURSE earns this slot; the sign twin of DISBURSE
is SPEND (c=7, one's own book).

**Scene:** a cashier paying out from the till to a supplier — and, for ACK, the
nod that says "got it" when told no.

### Position 16 — c = 16 · frame · sign · possible · self · in · into

**In words:** a possibility, about the record, stated as a sign, by the recorder
about its own boundary — a containment *proposed* for one's own boundary.

**Fresh proposal: NEST.** The behaviour that earns it: a proposed containment —
a plan to place X inside Y, not yet performed, changing no actual membership;
if enacted it becomes OPEN (c=0) or ADMIT (c=8).

**Comparison:** AGREE — with the batch 4–11 prediction (§5b) and file 08. The
prediction said the possible twins are rehearsal-register verbs; NEST confirms
it at the first test. OPEN SLOT in the ZAKO map, filled by the candidate.

**Scene:** sketching an org chart on a napkin — nothing has moved yet.

### Position 17 — c = 17 · frame · sign · possible · self · in · out of

**In words:** a possibility, about the record, stated as a sign, by the recorder
about its own boundary — a containment *proposed to end* for one's own boundary.

**Fresh proposal: UNNEST.** The behaviour that earns it: a proposed removal of
X from Y, not yet performed — a planned exit from containment, naming what
leaves and where it goes; actual membership unchanged until enacted.

**Comparison:** FILLS OPEN SLOT. The batch 4–11 prediction listed five names
(NEST, DECLARE, REQUEST, CONDITION, RESERVE) for the four slots 16–19 — a loose
mapping, corrected here: DECLARE belongs to 18, REQUEST/CONDITION/RESERVE to the
MAY/TO possible slots (20, 28, 22). File 08's SPLIT (a proposed *division* into
two) is the other-row twin at c=25, not this slot: SPLIT names two resulting
boundaries, UNNEST names one departure.

**Scene:** drawing a line through a name on a draft roster — in pencil.

### Position 18 — c = 18 · frame · sign · possible · self · is · into

**In words:** a possibility, about the record, stated as a sign, by the recorder
about its own boundary — a property *claimed for a future state* of one's own.

**Fresh proposal: DECLARE.** The behaviour that earns it: a claim about a future
state is stated as a possibility — a forecast, a bid, a promise about a future
property — standing as stated until superseded, needing no acceptance to stand.

**Comparison:** SPLIT. Note 19 §8 cites **PROPOSE** at 0x12 (= c=18), but PROPOSE
is absent from `model.py`'s POS map. DECLARE and PROPOSE split the slot by
acceptance: a declaration stands on its own (a forecast needs no one to accept
it); a proposal lapses if unaccepted (a bid needs a decider). DECLARE earns the
forecast/claim reading; PROPOSE earns the bid/offer reading.

**Scene:** a weather forecast pinned to the board — nobody accepts a forecast.

### Position 19 — c = 19 · frame · sign · possible · self · is · out of

**In words:** a possibility, about the record, stated as a sign, by the recorder
about its own boundary — a property of one's own *flagged to leave* standing.

**Fresh proposal: RETRACT.** The behaviour that earns it: a named claim is marked
as to-be-withdrawn, with reason — still current until the retraction lands as a
fact (WITHDRAW/SUPERSEDE, c=3), and no downstream act may rely on it once flagged.

**Comparison:** FILLS OPEN SLOT. WITHHOLD (file 08, is·out·fact) is the fact twin;
RETRACT is its rehearsal. The self/other pair: RETRACT here, DISAVOW at c=27.

**Scene:** pencilling "to be struck" beside a ledger line — the ink stays for now.

### Batch summary, 12–19

| c | Position | Existing name | Fresh proposal | Verdict |
|---|---|---|---|---|
| 12 | fact · other · may · into | GRANT (ZAKO) | GRANT | AGREE — corpus-backed |
| 13 | fact · other · may · out | REVOKE (ZAKO) | REVOKE | AGREE |
| 14 | fact · other · to · into | — (open) | CREDIT | FILLS OPEN SLOT |
| 15 | fact · other · to · out | ACK (ZAKO) | DISBURSE | DIFFER — ACK misplaced, no quantity |
| 16 | possible · self · in · into | — (open) | NEST | AGREE — prediction confirmed |
| 17 | possible · self · in · out | — (open) | UNNEST | FILLS OPEN SLOT — prediction mapping corrected |
| 18 | possible · self · is · into | PROPOSE (note 19 §8 only) | DECLARE | SPLIT — DECLARE vs PROPOSE by acceptance |
| 19 | possible · self · is · out | — (open) | RETRACT | FILLS OPEN SLOT |

---

## Batch 20–27 — frame · sign · possible; self (20–23), other (24–27)

### Position 20 — c = 20 · frame · sign · possible · self · may · into

**In words:** a possibility, about the record, stated as a sign, by the recorder
about its own boundary — a permission *asked for* by oneself.

**Fresh proposal: REQUEST.** The behaviour that earns it: a recorded ask for
permission — asker, action and scope named — creating no interval and granting
nothing; it waits for a GRANT, a REFUSE, or a lapse.

**Comparison:** AGREE with file 08 (REQUEST at may·into·possible). OPEN SLOT in
the ZAKO map. The asker-side twin of CONDITION (c=28 is the granter's conditional
grant); the fact twin is AUTHORISE (c=4) for self, GRANT (c=12) for other.

**Scene:** filling in a permission-slip request form — the asking is the act.

### Position 21 — c = 21 · frame · sign · possible · self · may · out of

**In words:** a possibility, about the record, stated as a sign, by the recorder
about its own boundary — a permission of one's own *ending on its own*.

**Fresh proposal: EXPIRE.** The behaviour that earns it: a permission interval
ends by its own clock — its validity window passes — with no actor closing it,
no decision, and no surrender; after the expiry no act under it may be performed.

**Comparison:** AGREE. The slot holds EXPIRE (ZAKO, 0 corpus entries). How it
differs from SURRENDER (c=5, the landmark question): SURRENDER is the *holder's
act* closing the interval — the holder returns the keys; EXPIRE is the interval
ending *with no actor at all* — the key-card dies at midnight. The modality
placement is itself the pattern: the fact row holds the active ending
(SURRENDER), the possible row holds the passive ending (EXPIRE). LAPSE is a
synonym here, not a split — it reappears as the substance twin at c=53.

**Scene:** a key-card quietly dying at midnight — nobody took it, nobody gave it back.

### Position 22 — c = 22 · frame · sign · possible · self · to · into

**In words:** a possibility, about the record, stated as a sign, by the recorder
about its own boundary — a quantity *earmarked to enter* one's own boundary.

**Fresh proposal: RESERVE.** The behaviour that earns it: a quantity is earmarked
for a future transfer into the boundary — a hold recorded, books unchanged, no
delta until the transfer lands as ACCEPT (c=6).

**Comparison:** AGREE with file 08 (RESERVE at to·into·possible). OPEN SLOT in
the ZAKO map. Discriminator against ACCEPT: ACCEPT books +q; RESERVE books
nothing, only a hold — a reservation that lapses if unused.

**Scene:** putting a hold on a library book — it is yours to collect, not yet yours.

### Position 23 — c = 23 · frame · sign · possible · self · to · out of

**In words:** a possibility, about the record, stated as a sign, by the recorder
about its own boundary — a quantity *planned to leave* one's own boundary.

**Fresh proposal: BUDGET.** The behaviour that earns it: a planned outlay — an
amount earmarked for a named purpose, not yet spent, books unchanged; the budget
is the plan the later SPEND (c=7) is judged against.

**Comparison:** FILLS OPEN SLOT. SPEND is the fact twin; CONSUME is the sink twin
of SPEND, not of this slot. The substance twin is PROJECT (c=55).

**Scene:** writing a shopping list with prices before going to market.

### Position 24 — c = 24 · frame · sign · possible · other · in · into

**In words:** a possibility, about the record, stated as a sign, by the recorder
about another's boundary — a membership *proposed* for another.

**Fresh proposal: INVITE.** The behaviour that earns it: another is invited to
enter a boundary — the invitation is issued by the boundary and recorded, but
membership has not begun; it begins only on acceptance (ADMIT, c=8).

**Comparison:** FILLS OPEN SLOT. ADMIT is the fact twin; NEST (c=16) is the self
twin (a proposed containment of one's own); TRIAL (c=56) is the substance twin.

**Scene:** sending an invitation to join the club — the door is not yet open.

### Position 25 — c = 25 · frame · sign · possible · other · in · out of

**In words:** a possibility, about the record, stated as a sign, by the recorder
about another's boundary — a boundary *proposed to divide*, for another.

**Fresh proposal: SPLIT.** The behaviour that earns it: a proposed division of a
boundary into two, with the membership of each part stated in advance — enacted,
it becomes two ADMIT/RELEASE acts; un-enacted, nothing moves.

**Comparison:** AGREE with file 08 (SPLIT at in·out·possible/other). OPEN SLOT
in the ZAKO map. UNNEST (c=17) is the self twin (one departure, no division):
SPLIT names two resulting boundaries, UNNEST names one departure — a calculable
difference in what the plan must state.

**Scene:** a proposed team split drawn on a whiteboard — two boxes where one was.

### Position 26 — c = 26 · frame · sign · possible · other · is · into

**In words:** a possibility, about the record, stated as a sign, by the recorder
about another's boundary — a property *claimed, unproven*, about another.

**Fresh proposal: ALLEGE.** The behaviour that earns it: a claim about another's
property is entered as unproven, attributed to the alleger — it has no standing
and no downstream act may rely on it until it is ATTESTed (c=10) or DISPUTEd
(c=11).

**Comparison:** FILLS OPEN SLOT. DECLARE (c=18) is the self twin (a claim about
one's own future state); ATTEST is the fact twin. ALLEGE differs from DECLARE
in calculable consequence: a declaration stands as stated, an allegation stands
only as attributed-and-unproven.

**Scene:** a rumour written down with "allegedly" beside it — in pencil, with a name.

### Position 27 — c = 27 · frame · sign · possible · other · is · out of

**In words:** a possibility, about the record, stated as a sign, by the recorder
about another's boundary — a claim about another *flagged to lose* standing.

**Fresh proposal: DISAVOW.** The behaviour that earns it: a claim about another
is disavowed by its maker — support for it is withdrawn, the claim stays in the
record marked disavowed, and no downstream act may rely on it.

**Comparison:** FILLS OPEN SLOT. RETRACT (c=19) is the self twin (one's own claim
flagged for withdrawal); DISPUTE (c=11) is the fact twin — but DISPUTE is a
*challenger* attacking another's claim, while DISAVOW is the *maker* withdrawing
support for their own claim about another. Different actor, different act.

**Scene:** crossing out a rumour you yourself wrote down — with your initials beside it.

### Batch summary, 20–27

| c | Position | Existing name | Fresh proposal | Verdict |
|---|---|---|---|---|
| 20 | possible · self · may · into | — (open) | REQUEST | AGREE with file 08 |
| 21 | possible · self · may · out | EXPIRE (ZAKO) | EXPIRE | AGREE — passive ending, no actor |
| 22 | possible · self · to · into | — (open) | RESERVE | AGREE with file 08 |
| 23 | possible · self · to · out | — (open) | BUDGET | FILLS OPEN SLOT |
| 24 | possible · other · in · into | — (open) | INVITE | FILLS OPEN SLOT |
| 25 | possible · other · in · out | — (open) | SPLIT | AGREE with file 08 |
| 26 | possible · other · is · into | — (open) | ALLEGE | FILLS OPEN SLOT |
| 27 | possible · other · is · out | — (open) | DISAVOW | FILLS OPEN SLOT |

---

## Batch 28–35 — possible·other (28–31, sign), fact·self (32–35, substance)

### Position 28 — c = 28 · frame · sign · possible · other · may · into

**In words:** a possibility, about the record, stated as a sign, by the recorder
about another's boundary — authority *passed to* another, contingently.

**Fresh proposal: DELEGATE.** The behaviour that earns it: authority is passed
to another with scope and depth — child grant ⪯ parent by action subset, nested
scope, contained validity, strictly smaller delegation depth (BKL-03) — and the
sub-grant lives only while the parent grant lives, which is why it sits in the
possible row: a delegation is a *contingent* grant, not a freestanding fact.

**Comparison:** AGREE. The slot holds DELEGATE (ZAKO, 0 corpus entries), and the
fresh analysis lands on it — but for a reason the ZAKO name alone does not state:
the possible-row placement is earned by contingency, not by accident. GRANT
(c=12) is the freestanding twin. CONDITION (file 08, a grant with a condition) is
the split candidate: if a corpus entry shows a conditional grant that is *not* a
delegation, CONDITION splits this slot.

**Scene:** a lead handing a sub-task to a deputy — "you may do this while I may."

### Position 29 — c = 29 · frame · sign · possible · other · may · out of

**In words:** a possibility, about the record, stated as a sign, by the recorder
about another's boundary — another's permission *announced to end*.

**Fresh proposal: RECALL.** The behaviour that earns it: a granter signals intent
to revoke another's permission — the recall is recorded with notice and an end
date, but the interval stays live until the recall lands as REVOKE (c=13).

**Comparison:** FILLS OPEN SLOT. REVOKE is the fact twin; EXPIRE (c=21) is the
passive twin (no actor, no notice). RECALL differs from both: it has an actor
and a notice, but no immediate effect.

**Scene:** a manager telling someone "your access ends Friday" — the card works until then.

### Position 30 — c = 30 · frame · sign · possible · other · to · into

**In words:** a possibility, about the record, stated as a sign, by the recorder
about another's boundary — a quantity *promised to* another.

**Fresh proposal: PLEDGE.** The behaviour that earns it: a named quantity is
committed to a future transfer to another — an obligation is recorded, books
unchanged, no delta until the transfer lands as CREDIT (c=14).

**Comparison:** FILLS OPEN SLOT. RESERVE (c=22) is the self twin (a hold for
oneself); CREDIT is the fact twin. PLEDGE differs from RESERVE in calculable
consequence: a pledge creates an obligation *to another* that the other can call
on; a reserve creates a hold no one else can call on.

**Scene:** promising to pay a supplier next week — the promise is in the book.

### Position 31 — c = 31 · frame · sign · possible · other · to · out of

**In words:** a possibility, about the record, stated as a sign, by the recorder
about another's boundary — a quantity *set aside for* another's future spending.

**Fresh proposal: ALLOT.** The behaviour that earns it: a quantity is allotted to
another for a named future outlay — set aside in their book, no delta yet, lapsing
if unused; the allotment is the plan the later DISBURSE (c=15) draws on.

**Comparison:** FILLS OPEN SLOT. BUDGET (c=23) is the self twin; DISBURSE is the
fact twin. ALLOT differs from PLEDGE (c=30): a pledge is a promise *to give*, an
allotment is a quantity *already set aside* for another's use — the allotment is
earmarked funds, the pledge is a bare promise.

**Scene:** a parent giving a child a weekly allowance envelope — set aside, not yet spent.

### Position 32 — c = 32 · frame · substance · fact · self · in · into

**In words:** a fact, about the work itself, as the thing, by the recorder about
its own boundary — the work itself *re-entering* its own boundary.

**Fresh proposal: RESUME.** The behaviour that earns it: a suspended activity
re-enters its working state — the work itself returns to its boundary, the
suspension interval closes, and the work proceeds from where it stopped.

**Comparison:** AGREE. The slot holds RESUME (ZAKO, 0 corpus entries). OPEN (c=0)
is the sign twin — OPEN creates the *record* boundary with its first member,
RESUME re-enters the *work* boundary. The sign/substance flip changes the verb
from a record-act to a work-act, and this is the first of 32 such pairs (§5b).

**Scene:** a workshop reopening after lunch — the work itself walks back in.

### Position 33 — c = 33 · frame · substance · fact · self · in · out of

**In words:** a fact, about the work itself, as the thing, by the recorder about
its own boundary — the work itself *leaving* its active boundary, paused.

**Fresh proposal: SUSPEND.** The behaviour that earns it: the work itself leaves
its active boundary, paused not ended — the interval is preserved, the work
untouched, and resumption (RESUME, c=32) remains possible.

**Comparison:** AGREE. The slot holds SUSPEND (ZAKO, 0 corpus entries). SEAL
(c=1) is the sign twin (the *record* closes, contents fixed); SUSPEND is the
work twin (the *work* pauses, contents preserved). Discriminator: SEAL ends
editability; SUSPEND preserves resumability.

**Scene:** pausing a machine mid-job — the work steps out, the job waits.

### Position 34 — c = 34 · frame · substance · fact · self · is · into

**In words:** a fact, about the work itself, as the thing, by the recorder about
its own boundary — a property *asserted into* the work's own standing.

**Fresh proposal: CONFIGURE.** The behaviour that earns it: a property of the
work itself is set to a new value — the setting stands as the thing's current
state, superseding the old value, which stays in the record.

**Comparison:** DIFFER IN NAME, NARROW. The slot holds **MODE_CHANGE** (ZAKO, 0
corpus entries) — a change of *mode*, which is one kind of property, not the act
itself. MODE_CHANGE survives as a named kind under CONFIGURE (mode is one
property among others: speed, temperature, tolerance). CREATE (c=2) is the sign
twin (a new identity into the Register); CONFIGURE is the work twin (a new
property into the thing).

**Scene:** flipping a machine from manual to automatic — or setting a thermostat.

### Position 35 — c = 35 · frame · substance · fact · self · is · out of

**In words:** a fact, about the work itself, as the thing, by the recorder about
its own boundary — a property *leaving* the work's own standing.

**Fresh proposal: UNSET.** The behaviour that earns it: a property of the work
itself leaves current standing with no replacement — the thing no longer claims
it, and the record keeps the superseded value.

**Comparison:** SPLIT — the slot holds **CALIBRATE** (ZAKO, 0 corpus entries),
and calibrating is a *compound* act like AMEND at c=3: it withdraws the old
(wrong) reading (this position) *and* asserts the true one (CONFIGURE, c=34).
The pure out-of half is UNSET. What would settle it: a corpus CALIBRATE entry —
if it cites an old reading and a new one, the compound reading is confirmed.

**Scene:** striking a wrong gauge reading — the needle no longer claims what it claimed.

### Batch summary, 28–35

| c | Position | Existing name | Fresh proposal | Verdict |
|---|---|---|---|---|
| 28 | possible · other · may · into | DELEGATE (ZAKO) | DELEGATE | AGREE — contingency earns the possible row |
| 29 | possible · other · may · out | — (open) | RECALL | FILLS OPEN SLOT |
| 30 | possible · other · to · into | — (open) | PLEDGE | FILLS OPEN SLOT |
| 31 | possible · other · to · out | — (open) | ALLOT | FILLS OPEN SLOT |
| 32 | substance · fact · self · in · into | RESUME (ZAKO) | RESUME | AGREE — work twin of OPEN |
| 33 | substance · fact · self · in · out | SUSPEND (ZAKO) | SUSPEND | AGREE — work twin of SEAL |
| 34 | substance · fact · self · is · into | MODE_CHANGE (ZAKO) | CONFIGURE | DIFFER — MODE_CHANGE is one kind under it |
| 35 | substance · fact · self · is · out | CALIBRATE (ZAKO) | UNSET | SPLIT — CALIBRATE is a compound, like AMEND |

---

## Batch 36–43 — frame · substance · fact; self (36–39), other (40–43)

### Position 36 — c = 36 · frame · substance · fact · self · may · into

**In words:** a fact, about the work itself, as the thing, by the recorder about
its own boundary — a permission *coming back into force* for the work itself.

**Fresh proposal: REINSTATE.** The behaviour that earns it: a permission of the
work itself that was suspended is brought back into force, citing the original
grant, with its original scope — the interval re-opens, not as a new grant.

**Comparison:** DIFFER IN NAME, AGREE IN BEHAVIOUR. The slot holds **RESTORE**
(ZAKO, 0 corpus entries): restoring is the general act (restore a thing, a state,
a file), and REINSTATE is the permission-specific act this `may` position earns.
RESTORE survives as the broader verb; a restoration of a *work-state* belongs to
the in/is family, not to `may`. AUTHORISE (c=4) is the sign twin.

**Scene:** a licence reinstated after a suspension — the same licence, live again.

### Position 37 — c = 37 · frame · substance · fact · self · may · out of

**In words:** a fact, about the work itself, as the thing, by the recorder about
its own boundary — the work's own permission to proceed *leaving*.

**Fresh proposal: LOCK.** The behaviour that earns it: the work's permission to
proceed is withdrawn by its own safety state — the lock engages, recorded with
its cause, and no act may proceed until it is unlocked.

**Comparison:** DIFFER. The slot holds **GATE** (ZAKO, 0 corpus entries), which
names the *checkpoint*, not the act: a gate can open or close, so gating has no
single calculable effect. LOCK's effect is one thing — the permission interval
closes by the work's own state. GATE survives as the noun (the place where
permission is checked), not the verb. SURRENDER (c=5) is the sign twin (the
holder gives the permission up); LOCK is the work twin (the work bars itself).

**Scene:** a machine locking its own door when the guard opens — the work stops itself.

### Position 38 — c = 38 · frame · substance · fact · self · to · into

**In words:** a fact, about the work itself, as the thing, by the recorder about
its own boundary — a conserved quantity *entering* the work's own store.

**Fresh proposal: CHARGE.** The behaviour that earns it: energy (or another
conserved quantity) is taken into the work's own store, metered, booked +q —
the thing itself takes the quantity in.

**Comparison:** DIFFER IN NAME. The slot holds **POWER_CHANGE** (ZAKO, 0 corpus
entries), which names the *measurement* (the power level changed), not the act.
The ZAKO map itself supports this: `model.py`'s `PHASE_NAME` makes MEASURE the
sample phase of this very position (0x26) — the position is a measurement site,
and the act it measures is the intake. ACCEPT (c=6) is the sign twin (the record
books the intake); CHARGE is the work twin (the thing takes the energy).

**Scene:** plugging in a battery — the charge flows in, the meter moves.

### Position 39 — c = 39 · frame · substance · fact · self · to · out of

**In words:** a fact, about the work itself, as the thing, by the recorder about
its own boundary — a conserved quantity *leaving* the work's own store.

**Fresh proposal: DISCHARGE.** The behaviour that earns it: a quantity leaves
the work's own store, booked −q, with a recipient or sink named — the thing
itself spends its store.

**Comparison:** DIFFER — the slot holds **ASSIGN_CLASS** (ZAKO, 0 corpus
entries), which is an `is` act (assigning a class asserts a property) sitting at
a `to` position: misplaced. Its natural home is the is family, near CONFIGURE
(c=34) or GRADE (c=42). DISCHARGE earns this slot; SPEND (c=7) is the sign twin
(the record books the spend), DISCHARGE the work twin.

**Scene:** a battery powering a tool — the charge flows out, the meter falls.

### Position 40 — c = 40 · frame · substance · fact · other · in · into

**In words:** a fact, about the work itself, as the thing, by the recorder about
another's boundary — another's thing *entering* a boundary, in the work.

**Fresh proposal: INTAKE.** The behaviour that earns it: a thing of another's is
taken into the boundary — custody changes, the thing is now inside, the taking
itself is the act (not the record of it).

**Comparison:** FILLS OPEN SLOT. ADMIT (c=8) is the sign twin (the record admits
a *member*); INTAKE is the work twin (the work takes a *thing* in). JOIN (c=72)
is the world twin, seen from the joiner's side.

**Scene:** a delivery van unloading crates into the workshop — the crates cross the threshold.

### Position 41 — c = 41 · frame · substance · fact · other · in · out of

**In words:** a fact, about the work itself, as the thing, by the recorder about
another's boundary — another's thing *leaving* a boundary, in the work.

**Fresh proposal: RETURN.** The behaviour that earns it: a thing of another's is
given back — it leaves the boundary, custody returns to the other, and the exit
is the act.

**Comparison:** FILLS OPEN SLOT. RELEASE (c=9) is the sign twin (the record closes
the membership interval); RETURN is the work twin (the thing goes back). LEAVE
(c=73) is the world twin.

**Scene:** handing a borrowed tool back over the counter — custody changes hands.

### Position 42 — c = 42 · frame · substance · fact · other · is · into

**In words:** a fact, about the work itself, as the thing, by the recorder about
another's boundary — a property *asserted* about another's thing.

**Fresh proposal: GRADE.** The behaviour that earns it: a property of another's
thing is asserted into standing with evidence (the measurement), attributed to
the grader — the grade stands until superseded.

**Comparison:** FILLS OPEN SLOT. ATTEST (c=10) is the sign twin (the record
attests a claim about another); GRADE is the work twin (the thing itself is
characterised). MEASURE survives as the sample-phase verb, not the position verb.

**Scene:** a grader stamping a steel beam with its grade — the stamp is the claim.

### Position 43 — c = 43 · frame · substance · fact · other · is · out of

**In words:** a fact, about the work itself, as the thing, by the recorder about
another's boundary — a property *leaving* another's thing's standing.

**Fresh proposal: DEGRADE.** The behaviour that earns it: a property of another's
thing leaves current standing — the grade is lowered or withdrawn, the old
standing stays in the record, superseded.

**Comparison:** FILLS OPEN SLOT. DISPUTE (c=11) is the sign twin (the record
challenges a claim about another); DEGRADE is the work twin (the thing loses the
property). The pair GRADE/DEGRADE mirrors ATTEST/DISPUTE exactly.

**Scene:** a beam failing inspection and losing its grade stamp — the stamp comes off.

### Batch summary, 36–43

| c | Position | Existing name | Fresh proposal | Verdict |
|---|---|---|---|---|
| 36 | substance · fact · self · may · into | RESTORE (ZAKO) | REINSTATE | DIFFER IN NAME — RESTORE is the general verb |
| 37 | substance · fact · self · may · out | GATE (ZAKO) | LOCK | DIFFER — GATE is the checkpoint, not the act |
| 38 | substance · fact · self · to · into | POWER_CHANGE (ZAKO) | CHARGE | DIFFER IN NAME — POWER_CHANGE is a reading |
| 39 | substance · fact · self · to · out | ASSIGN_CLASS (ZAKO) | DISCHARGE | DIFFER — ASSIGN_CLASS is an is-act, misplaced |
| 40 | substance · fact · other · in · into | — (open) | INTAKE | FILLS OPEN SLOT |
| 41 | substance · fact · other · in · out | — (open) | RETURN | FILLS OPEN SLOT |
| 42 | substance · fact · other · is · into | — (open) | GRADE | FILLS OPEN SLOT |
| 43 | substance · fact · other · is · out | — (open) | DEGRADE | FILLS OPEN SLOT |

---

## Batch 44–51 — substance·fact·other (44–47), substance·possible·self (48–51)

### Position 44 — c = 44 · frame · substance · fact · other · may · into

**In words:** a fact, about the work itself, as the thing, by the recorder about
another's boundary — permission *coming into being for* another, over the work.

**Fresh proposal: LICENCE.** The behaviour that earns it: another is licensed to
use the work (a machine, a process) — a licence interval opens, granted by the
work's owner, scope and validity named.

**Comparison:** FILLS OPEN SLOT. GRANT (c=12) is the sign twin (the record grants
a permission); LICENCE is the work twin (the work itself is licensed). DELEGATE
(c=28) is the possible twin. OFFER (c=60) is the proposal of this act.

**Scene:** licensing a workshop's press to another shop for a week — the press is theirs to run.

### Position 45 — c = 45 · frame · substance · fact · other · may · out of

**In words:** a fact, about the work itself, as the thing, by the recorder about
another's boundary — another's permission over the work *ending*.

**Fresh proposal: FORBID.** The behaviour that earns it: another's licence over
the work is withdrawn by the granter — the interval closes, and the work refuses
them thereafter.

**Comparison:** FILLS OPEN SLOT. REVOKE (c=13) is the sign twin (the record closes
the grant); FORBID is the work twin (the work is closed to them). LOCK (c=37) is
the self twin (the work bars itself); FORBID is the other twin (the work bars
another).

**Scene:** a bouncer barring someone from the workshop floor — the door knows their name.

### Position 46 — c = 46 · frame · substance · fact · other · to · into

**In words:** a fact, about the work itself, as the thing, by the recorder about
another's boundary — a conserved quantity *entering* another's boundary, in the work.

**Fresh proposal: DRAW.** The behaviour that earns it: a quantity is drawn into
another's boundary from a named source, booked +q, the draw recorded against the
source — the physical intake into another's store.

**Comparison:** AGREE — with note 19 §8, which cites **DRAW** at 0x2E (= c=46),
though DRAW is absent from `model.py`'s POS map (flagged discrepancy). One
ambiguity stays open: whether the "other" is the destination (drawing *into*
another's tank, this reading) or the source (drawing *from* another's store into
one's own — which would belong to the self row, near CHARGE at c=38). A typed
signature would settle it. SUPPLY is the rejected twin: supplying is giving, and
the position's verb should name the intake as the record sees it.

**Scene:** drawing water from a well into a neighbour's tank — the bucket goes one way.

### Position 47 — c = 47 · frame · substance · fact · other · to · out of

**In words:** a fact, about the work itself, as the thing, by the recorder about
another's boundary — a conserved quantity *leaving* another's boundary, in the work.

**Fresh proposal: TAP.** The behaviour that earns it: a quantity is tapped from
another's store through a controlled outlet — metered, booked −q, recipient named.

**Comparison:** FILLS OPEN SLOT. DISBURSE (c=15) is the sign twin (the record pays
out of another's book); TAP is the work twin (the quantity physically leaves
another's store). DRAW (c=46) is the into-twin: what is drawn in can later be
tapped out.

**Scene:** tapping a maple tree — the sap runs, the bucket fills, someone is counting.

### Position 48 — c = 48 · frame · substance · possible · self · in · into

**In words:** a possibility, about the work itself, as the thing, by the recorder
about its own boundary — the work itself *tried* inside its boundary.

**Fresh proposal: REHEARSE.** The behaviour that earns it: the act of the work
entering its boundary is performed in trial, with no effect on actual membership
— a dress rehearsal, recorded as such; if it passes it becomes RESUME (c=32).

**Comparison:** FILLS OPEN SLOT. NEST (c=16) is the sign twin (the record plans a
containment); REHEARSE is the work twin (the work itself is tried in place).
PROTOTYPE is the near neighbour — a trial *thing* rather than a trial *act* —
and would split the slot only if a corpus entry shows a trial object with no act.

**Scene:** a dress rehearsal — the actors walk the stage, nothing counts yet.

### Position 49 — c = 49 · frame · substance · possible · self · in · out of

**In words:** a possibility, about the work itself, as the thing, by the recorder
about its own boundary — the work itself *planned to leave* its active boundary.

**Fresh proposal: MOTHBALL.** The behaviour that earns it: a planned withdrawal
of the work from its active boundary, preserving it for later return — nothing
moves yet; the plan names the work, the covering, and the conditions of return.

**Comparison:** FILLS OPEN SLOT. UNNEST (c=17) is the sign twin (the record plans
a removal); MOTHBALL is the work twin (the work itself is put aside). It differs
from SUSPEND (c=33, the fact twin) in calculable consequence: a suspension is in
force, a mothballing is only planned.

**Scene:** covering a machine with a tarp for the winter — planned, not yet done.

### Position 50 — c = 50 · frame · substance · possible · self · is · into

**In words:** a possibility, about the work itself, as the thing, by the recorder
about its own boundary — a property the work itself *is to gain*.

**Fresh proposal: AUTOMATE.** The behaviour that earns it: the work is given the
property "automatic" — stated in advance, as a property not yet in force; until
the automation is built it is a stated intention, and when built it lands as
CONFIGURE (c=34).

**Comparison:** AGREE. The slot holds AUTOMATE (ZAKO, 0 corpus entries), and the
fresh analysis lands on it — with the reason the name alone does not state: the
possible-row placement is earned because automation is a property asserted *in
advance of its being true*. DECLARE (c=18) is the sign twin (the record declares
a future property); AUTOMATE is the work twin (the work itself is to gain it).

**Scene:** sketching the robot that will one day run the press — the press is still manual.

### Position 51 — c = 51 · frame · substance · possible · self · is · out of

**In words:** a possibility, about the work itself, as the thing, by the recorder
about its own boundary — a property of the work itself *flagged to be withdrawn*.

**Fresh proposal: DEPRECATE.** The behaviour that earns it: a property of the
work (a method, a mode, a feature) is marked as to-be-withdrawn, with reason and
date — it stays current until the withdrawal lands as UNSET (c=35).

**Comparison:** FILLS OPEN SLOT. RETRACT (c=19) is the sign twin (the record flags
a claim for withdrawal); DEPRECATE is the work twin (the work's own property is
flagged). It differs from a mere plan: a deprecation is a public flag with a date,
not a private intention.

**Scene:** stamping "deprecated" on an old procedure — still in use, already on its way out.

### Batch summary, 44–51

| c | Position | Existing name | Fresh proposal | Verdict |
|---|---|---|---|---|
| 44 | substance · fact · other · may · into | — (open) | LICENCE | FILLS OPEN SLOT |
| 45 | substance · fact · other · may · out | — (open) | FORBID | FILLS OPEN SLOT |
| 46 | substance · fact · other · to · into | DRAW (note 19 §8 only) | DRAW | AGREE — source/destination ambiguity flagged |
| 47 | substance · fact · other · to · out | — (open) | TAP | FILLS OPEN SLOT |
| 48 | substance · possible · self · in · into | — (open) | REHEARSE | FILLS OPEN SLOT |
| 49 | substance · possible · self · in · out | — (open) | MOTHBALL | FILLS OPEN SLOT |
| 50 | substance · possible · self · is · into | AUTOMATE (ZAKO) | AUTOMATE | AGREE — property asserted in advance |
| 51 | substance · possible · self · is · out | — (open) | DEPRECATE | FILLS OPEN SLOT |

---

## Batch 52–59 — frame · substance · possible; self (52–55), other (56–59)

### Position 52 — c = 52 · frame · substance · possible · self · may · into

**In words:** a possibility, about the work itself, as the thing, by the recorder
about its own boundary — permission *sought for* the work itself.

**Fresh proposal: APPLY.** The behaviour that earns it: an application for the
work's own permission is recorded — asker, work, and scope named, no interval
yet; it waits for a LICENCE (c=44) or a refusal.

**Comparison:** FILLS OPEN SLOT. REQUEST (c=20) is the sign twin (the record asks
for a permission); APPLY is the work twin (the work itself seeks its permit —
a building permit, an operating licence).

**Scene:** applying for a building permit — the form is the act, the permit is not yet real.

### Position 53 — c = 53 · frame · substance · possible · self · may · out of

**In words:** a possibility, about the work itself, as the thing, by the recorder
about its own boundary — the work's own permission *lapsing by time*.

**Fresh proposal: LAPSE.** The behaviour that earns it: the work's permission
interval ends by its own clock, with no actor — the work must stop until
re-permitted (REINSTATE, c=36).

**Comparison:** FILLS OPEN SLOT. EXPIRE (c=21) is the sign twin (the record's date
passes); LAPSE is the work twin (the work's authority quietly goes). Merge
question (§5c): LAPSE and EXPIRE may be one verb in two registers — the split
earns itself only because sign/substance differ in what ends (a date vs an
authority). If a future corpus entry uses either word across the flip, merge them.

**Scene:** a licence expiring on the wall of the workshop — the paper is still there, the authority is gone.

### Position 54 — c = 54 · frame · substance · possible · self · to · into

**In words:** a possibility, about the work itself, as the thing, by the recorder
about its own boundary — a quantity *ordered for* the work's own store.

**Fresh proposal: ORDER.** The behaviour that earns it: a named quantity is
ordered for the work's own store — supplier and amount named, books unchanged
until delivery lands as CHARGE (c=38).

**Comparison:** FILLS OPEN SLOT. RESERVE (c=22) is the sign twin (the record holds
a quantity); ORDER is the work twin (the work awaits its supply). It differs from
RESERVE in calculable consequence: an order names a supplier and creates an
expectation of delivery; a reserve names only a hold.

**Scene:** ordering steel for next month's jobs — the steel is not here, the order is.

### Position 55 — c = 55 · frame · substance · possible · self · to · out of

**In words:** a possibility, about the work itself, as the thing, by the recorder
about its own boundary — a quantity the work's own store *may spend*.

**Fresh proposal: PROJECT.** The behaviour that earns it: a future outlay from
the work's own store is stated as a projection — amount and purpose named, no
delta; the projection is what the later DISCHARGE (c=39) is judged against.

**Comparison:** FILLS OPEN SLOT. BUDGET (c=23) is the sign twin (the record plans
an outlay); PROJECT is the work twin (the work's own future spending, forecast).
It differs from BUDGET in calculable consequence: a budget is an *authorisation*
to spend, a projection is a *forecast* of spending — one binds, the other predicts.

**Scene:** a foreman projecting next month's fuel use — a guess with numbers, not a limit.

### Position 56 — c = 56 · frame · substance · possible · other · in · into

**In words:** a possibility, about the work itself, as the thing, by the recorder
about another's boundary — another's thing *tried* inside the boundary.

**Fresh proposal: TRIAL.** The behaviour that earns it: another's thing is placed
inside on trial, with terms — if it passes it stays (INTAKE, c=40), if not it
leaves (RETURN, c=41); membership has not begun.

**Comparison:** FILLS OPEN SLOT. INVITE (c=24) is the sign twin (the record invites
a member); TRIAL is the work twin (the thing itself is tried). It differs from
REHEARSE (c=48, the self twin) in calculable consequence: a trial judges
*another's* thing against terms, a rehearsal practices *one's own* act.

**Scene:** a trial shift — a new worker tries the job for a day, and the day decides.

### Position 57 — c = 57 · frame · substance · possible · other · in · out of

**In words:** a possibility, about the work itself, as the thing, by the recorder
about another's boundary — another's thing *to be taken back*.

**Fresh proposal: RECLAIM.** The behaviour that earns it: another states they
will reclaim their thing — the claim is recorded, custody unchanged until the
reclaim lands as RETURN (c=41).

**Comparison:** FILLS OPEN SLOT. SPLIT (c=25) is the sign twin (a proposed
division); RECLAIM is the work twin (a planned taking-back). Note RECALL (c=29)
is a different verb: RECALL ends a *permission*, RECLAIM takes back a *thing* —
different operands, no collision.

**Scene:** a lender asking for their ladder back next week — the ladder stays until then.

### Position 58 — c = 58 · frame · substance · possible · other · is · into

**In words:** a possibility, about the work itself, as the thing, by the recorder
about another's boundary — a property another's thing *must have*, stated in advance.

**Fresh proposal: SPECIFY.** The behaviour that earns it: a required property of
another's thing is stated as a specification, with tolerance — the thing is judged
against it when delivered (GRADE, c=42), and fails if it does not meet it.

**Comparison:** FILLS OPEN SLOT. ALLEGE (c=26) is the sign twin (an unproven claim
about another); SPECIFY is the work twin (a required property, not a claim about a
present one). The difference is calculable: ALLEGE claims what *is*, SPECIFY states
what *must be* — one is judged by evidence, the other by delivery.

**Scene:** writing a spec sheet for steel to be delivered — the numbers are the demand.

### Position 59 — c = 59 · frame · substance · possible · other · is · out of

**In words:** a possibility, about the work itself, as the thing, by the recorder
about another's boundary — a required property of another's thing *waived in advance*.

**Fresh proposal: WAIVE.** The behaviour that earns it: a property requirement on
another's thing is waived, with reason — recorded before the thing is judged, so
the judgement (GRADE, c=42) does not apply it.

**Comparison:** FILLS OPEN SLOT. DISAVOW (c=27) is the sign twin (the record
withdraws support for a claim); WAIVE is the work twin (a requirement is lifted
before judgement). It differs from DEPRECATE (c=51, the self twin) in actor: a
waiver lifts a requirement *on another's* thing, a deprecation flags *one's own*
property for withdrawal.

**Scene:** waiving the paint requirement on a rush order — the steel ships bare, by permission.

### Batch summary, 52–59

| c | Position | Existing name | Fresh proposal | Verdict |
|---|---|---|---|---|
| 52 | possible · self · may · into | — (open) | APPLY | FILLS OPEN SLOT |
| 53 | possible · self · may · out | — (open) | LAPSE | FILLS OPEN SLOT — merge question vs EXPIRE |
| 54 | possible · self · to · into | — (open) | ORDER | FILLS OPEN SLOT |
| 55 | possible · self · to · out | — (open) | PROJECT | FILLS OPEN SLOT — budget binds, projection predicts |
| 56 | possible · other · in · into | — (open) | TRIAL | FILLS OPEN SLOT |
| 57 | possible · other · in · out | — (open) | RECLAIM | FILLS OPEN SLOT |
| 58 | possible · other · is · into | — (open) | SPECIFY | FILLS OPEN SLOT |
| 59 | possible · other · is · out | — (open) | WAIVE | FILLS OPEN SLOT |

---

## Batch 60–63 — frame · substance · possible · other (may/to)

### Position 60 — c = 60 · frame · substance · possible · other · may · into

**In words:** a possibility, about the work itself, as the thing, by the recorder
about another's boundary — permission over the work *offered to* another.

**Fresh proposal: OFFER.** The behaviour that earns it: a licence over the work
is offered to another — scope and terms named, no interval until accepted; on
acceptance it becomes LICENCE (c=44).

**Comparison:** FILLS OPEN SLOT. REQUEST (c=20) and APPLY (c=52) are the asker-side
twins; OFFER is the granter-side proposal. LICENCE is the fact twin. It differs
from PLEDGE (c=30, the sign twin) in operand: a pledge promises a *quantity*, an
offer promises a *permission*.

**Scene:** offering a neighbouring shop the use of your press — the press is idle, the offer is open.

### Position 61 — c = 61 · frame · substance · possible · other · may · out of

**In words:** a possibility, about the work itself, as the thing, by the recorder
about another's boundary — another's permission over the work *warned to end*.

**Fresh proposal: WARN.** The behaviour that earns it: another is warned their
licence over the work ends on a date, with reason — the interval stays live until
then; the warning is the notice, delivered to the other.

**Comparison:** FILLS OPEN SLOT. RECALL (c=29) is the sign twin — but the pair is
a live question: RECALL is the record of the withdrawal *decision*, WARN is the
*notice delivered* to the other. Different calculable consequence (a decision
changes the interval's recorded end; a notice changes what the other knows), so
both stand for now; if a corpus entry shows one act doing both, merge them.

**Scene:** a notice on the door — "access ends Friday" — the door still opens until then.

### Position 62 — c = 62 · frame · substance · possible · other · to · into

**In words:** a possibility, about the work itself, as the thing, by the recorder
about another's boundary — a quantity *tendered into* another's store.

**Fresh proposal: TENDER.** The behaviour that earns it: a named quantity is
tendered for delivery into another's store at a stated price and terms — no delta
until accepted and delivered as DRAW (c=46).

**Comparison:** FILLS OPEN SLOT. PLEDGE (c=30) is the sign twin (a promised
quantity); TENDER is the work twin (a priced offer of supply). INVOICE (c=126,
world twin) is the same act seen from the world side — a tender is the offer, an
invoice is the claim that follows it.

**Scene:** tendering a bid to supply steel — the price is on the paper, the steel is not yet moving.

### Position 63 — c = 63 · frame · substance · possible · other · to · out of

**In words:** a possibility, about the work itself, as the thing, by the recorder
about another's boundary — a quantity *claimed from* another's store.

**Fresh proposal: BILL.** The behaviour that earns it: a bill names a quantity
owed by another, for a named cause — no delta until paid as TAP (c=47) or
DISBURSE (c=15); the bill is the claim, and the claim is what the later payment
discharges.

**Comparison:** FILLS OPEN SLOT. ALLOT (c=31) is the sign twin (a quantity set
aside for another's spending); BILL is the work twin (a claim on another's
store). QUOTE (c=127, world twin) is the same act seen from the world side — a
quote states what a quantity *would* cost, a bill states what *is* owed.

**Scene:** sending a bill for work done — the money is not here, the claim is.

### Batch summary, 60–63

| c | Position | Existing name | Fresh proposal | Verdict |
|---|---|---|---|---|
| 60 | possible · other · may · into | — (open) | OFFER | FILLS OPEN SLOT |
| 61 | possible · other · may · out | — (open) | WARN | FILLS OPEN SLOT — merge question vs RECALL |
| 62 | possible · other · to · into | — (open) | TENDER | FILLS OPEN SLOT |
| 63 | possible · other · to · out | — (open) | BILL | FILLS OPEN SLOT |

---

## 5. Synthesis

### (a) The MAY/TO pattern as it continues

The pattern from batch 4–11 holds and sharpens across all 52. MAY splits three
ways by actor: the **asker** (REQUEST c=20, APPLY c=52), the **granter**
(GRANT c=12, REVOKE c=13, DELEGATE c=28, RECALL c=29, OFFER c=60, WARN c=61,
LICENCE c=44, FORBID c=45), and the **holder** (AUTHORISE c=4, SURRENDER c=5,
REINSTATE c=36, LOCK c=37). The fact row holds live intervals; the possible row
holds asks, offers, notices, and contingent grants — nothing in the possible row
creates or closes an interval, which is the rehearsal rule in MAY form. The one
surprise is DELEGATE at c=28: a delegation *looks* like a fact (it creates a live
sub-grant) but sits in the possible row, and the fresh analysis earns that
placement — a delegation is contingent on its parent, so its standing is
possible, not freestanding fact. GRANT is the root act; DELEGATE is the derived act.

TO splits by **booking vs movement vs plan**. The sign row books the movement
(CREDIT c=14, DISBURSE c=15, ACCEPT c=6, SPEND c=7); the substance row moves the
thing (CHARGE c=38, DISCHARGE c=39, DRAW c=46, TAP c=47, SUPPLY's twin); the
possible row plans it (RESERVE c=22, BUDGET c=23, PLEDGE c=30, ALLOT c=31, ORDER
c=54, PROJECT c=55, TENDER c=62, BILL c=63). Every TO position in the batch names
its far end — recipient, sink, source, or supplier — and every possible-row TO
verb creates an obligation or a plan, never a delta. That is the TO half of the
rehearsal rule: a possible entry cannot move a book.

### (b) What the sign (S) flip does to the verbs

Positions 32–63 are the substance twins of 0–31, and the flip is systematic —
**the same grid, with the work itself as the operand instead of the record**.
Every sign verb has a substance twin, and the twin is always the same act done
to the thing rather than written about it:

| Sign (0–31) | Substance (32–63) | What changes |
|---|---|---|
| OPEN (0) — creates a record boundary | RESUME (32) — the work re-enters its boundary | record-act → work-act |
| SEAL (1) — closes the record | SUSPEND (33) — the work pauses | closing a thing → pausing a thing |
| CREATE (2) — new identity into the Register | CONFIGURE (34) — new property into the thing | identity → property |
| SUPERSEDE (3) — claim leaves standing | UNSET (35) — property leaves the thing | claim → property |
| AUTHORISE (4) — root authorises itself | REINSTATE (36) — permission back in force | granting → restoring |
| SURRENDER (5) — holder gives permission up | LOCK (37) — the work bars itself | giving up → barring |
| ACCEPT (6) — quantity booked in | CHARGE (38) — the thing takes energy in | booking → taking |
| SPEND (7) — quantity booked out | DISCHARGE (39) — the thing spends its store | booking → spending |
| ADMIT (8) — boundary admits a member | INTAKE (40) — the work takes a thing in | member → thing |
| RELEASE (9) — membership interval closes | RETURN (41) — the thing goes back | interval → custody |
| ATTEST (10) — claim about another, with evidence | GRADE (42) — the thing characterised, with evidence | claim → grade |
| DISPUTE (11) — claim challenged | DEGRADE (43) — the thing loses its grade | challenging → downgrading |
| GRANT (12) — permission granted to another | LICENCE (44) — the work licensed to another | permission → licence |
| REVOKE (13) — grant closed by granter | FORBID (45) — the work closed to another | closing a grant → barring a person |
| CREDIT (14) — quantity booked into another's book | DRAW (46) — quantity drawn into another's store | booking → drawing |
| DISBURSE (15) — quantity paid out of another's book | TAP (47) — quantity tapped from another's store | booking → tapping |
| NEST (16) — proposed containment | REHEARSE (48) — the work tried in place | plan → trial |
| UNNEST (17) — proposed removal | MOTHBALL (49) — the work put aside | plan → preservation |
| DECLARE (18) — future property declared | AUTOMATE (50) — the work to gain a property | declaration → intention |
| RETRACT (19) — claim flagged for withdrawal | DEPRECATE (51) — property flagged for withdrawal | claim → property |
| REQUEST (20) — permission asked for | APPLY (52) — the work's permit sought | asking → applying |
| EXPIRE (21) — permission ends by its clock | LAPSE (53) — the work's authority lapses | date passing → authority going |
| RESERVE (22) — quantity held | ORDER (54) — quantity ordered for the work | holding → ordering |
| BUDGET (23) — outlay planned | PROJECT (55) — outlay forecast | authorising → predicting |
| INVITE (24) — another invited in | TRIAL (56) — another's thing tried inside | inviting → trying |
| SPLIT (25) — boundary proposed to divide | RECLAIM (57) — another's thing to be taken back | dividing → taking back |
| ALLEGE (26) — unproven claim about another | SPECIFY (58) — required property of another's thing | claiming what is → stating what must be |
| DISAVOW (27) — claim disavowed by its maker | WAIVE (59) — requirement lifted before judgement | withdrawing support → lifting a requirement |
| DELEGATE (28) — authority passed, contingently | OFFER (60) — licence offered to another | passing → offering |
| RECALL (29) — revocation announced | WARN (61) — ending warned to the other | announcing → notifying |
| PLEDGE (30) — quantity promised to another | TENDER (62) — quantity tendered at a price | promising → pricing |
| ALLOT (31) — quantity set aside for another | BILL (63) — quantity claimed from another | setting aside → claiming |

The flip is uniform enough to be a rule for the remaining batches (64–127, the
world row): **the world twins of these verbs should be the same acts seen from
the work's side rather than the record's** — and the frame/world flip can now be
predicted and tested the same way the sign/substance flip was. Two cautions: the
twins are not synonyms — each differs in a calculable consequence (a booking vs
a taking, an interval vs custody) — and four slots in the substance row carry
ZAKO names that do *not* fit the twin pattern (MODE_CHANGE, CALIBRATE, GATE,
POWER_CHANGE, ASSIGN_CLASS, RESTORE — six names, all reading as measurements,
kinds, or general verbs rather than the work-act the position earns), which
suggests the ZAKO substance names were placed by association rather than by the
coordinate, and should be re-examined as a group.

### (c) New split/merge questions this batch raises

1. **Where does ACK live?** (c=15) ACK's behaviour — acknowledging receipt of a
   decision, carrying a digest — has no quantity and no book delta, so it cannot
   sit at a `to` position. Candidates: an `is` position (an attributed claim of
   receipt, near ATTEST c=10), or a sample-phase record of a MAY act. Open.
2. **CALIBRATE is a compound.** (c=35) Like AMEND at c=3: withdrawing the old
   reading + asserting the true one. The pure out-of half is UNSET. A corpus
   CALIBRATE entry citing old and new readings would confirm the compound.
3. **LAPSE vs EXPIRE — one verb or two?** (c=53 vs c=21) The split earns itself
   only through the sign/substance flip (a date passing vs an authority going).
   If a corpus entry uses either word across the flip, merge them.
4. **RECALL vs WARN — decision vs notice.** (c=29 vs c=61) RECALL records the
   withdrawal decision; WARN delivers the notice. If one corpus entry does both,
   merge them.
5. **DRAW's direction is ambiguous.** (c=46) Note 19 §8 cites DRAW at 0x2E, but
   `model.py`'s POS map omits it — and "draw" can mean drawing *into* another's
   boundary (this reading) or drawing *from* another's store into one's own
   (which would sit near CHARGE, c=38). Needs a typed signature. The
   PROPOSE/DRAW absence from `model.py` POS is itself a discrepancy to resolve:
   either the map is incomplete or note 19's citations are stale.
6. **CONDITION vs DELEGATE.** (c=28) A conditional grant that is not a delegation
   would split the slot: CONDITION names the condition, DELEGATE names the
   passing. No corpus evidence either way.
7. **ASSIGN_CLASS is misplaced.** (c=39) An `is` act at a `to` position. Its
   natural home is the is family, near CONFIGURE (c=34) or GRADE (c=42) — it
   may be the substance twin of a classification act not yet named.
8. **MODE_CHANGE, GATE, POWER_CHANGE, RESTORE as a group.** (c=34, 37, 38, 36)
   Four ZAKO substance names that name a kind, a checkpoint, a reading, or a
   general verb rather than the work-act the position earns. Worth re-examining
   together in the next batch rather than one at a time.
9. **The rehearsal prediction is confirmed — with a nuance.** Batch 4–11
   predicted the possible row as "the same verbs in a rehearsal register." All
   32 possible positions in this batch (16–31, 48–63) confirm it: every possible
   twin is a plan, promise, trial, draft, ask, or notice of its fact twin, and
   none of them mutates actual membership, permission, or books. The nuance:
   the rehearsal register is not one register — IN/IS-possible verbs are
   proposals (NEST, DECLARE, ALLEGE, SPECIFY), MAY-possible verbs are asks and
   notices (REQUEST, RECALL, WARN, APPLY, OFFER), TO-possible verbs are plans
   and obligations (RESERVE, BUDGET, PLEDGE, ALLOT, ORDER, PROJECT, TENDER,
   BILL). And the 16–19 prediction's *mapping* was loose: five names for four
   slots, with REQUEST/CONDITION/RESERVE belonging to 20/28/22, not 16–19 —
   corrected in this batch (17 is UNNEST, not DECLARE).
10. **The frame/world flip is now predictable.** The sign/substance flip proved
    uniform across 32 pairs. The same test should apply to the world row
    (64–127): each world verb should be the frame verb's twin seen from the
    work's side — e.g. the world twins of CREDIT/DISBURSE should already be
    visible in RECEIVE (c=78) and SEND (c=79).

### (d) The emerging rule shape — one draft rule per position

- **c=12 GRANT:** when another needs a permission, the root may grant it — and the grant must record granter, grantee, action, scope and validity before any act under it is performed.
- **c=13 REVOKE:** when a live grant must end, the granter may revoke it — citing the grant's address, and no act under that grant may be performed after the revocation is recorded.
- **c=14 CREDIT:** when a conserved quantity is due to another, the system has to book +q in the other's book with source and amount as evidence, and the paired −q in the giver's book.
- **c=15 DISBURSE:** when a quantity is paid out of another's book, the system has to book −q, name the recipient, and refuse the disbursement if the balance does not cover it.
- **c=16 NEST:** when a containment is proposed for one's own boundary, the system may record the plan — and the plan must not change any actual membership until it is enacted as OPEN or ADMIT.
- **c=17 UNNEST:** when a removal from one's own boundary is proposed, the system may record the plan — naming what leaves and where it goes — and actual membership is unchanged until enactment.
- **c=18 DECLARE:** when a future property of one's own is claimed, the system may record the declaration — and the declaration stands as stated until superseded, needing no acceptance.
- **c=19 RETRACT:** when a claim of one's own is flagged for withdrawal, the system has to mark it flagged with the reason — and no downstream act may rely on a flagged claim.
- **c=20 REQUEST:** when a permission is needed, the asker may record a request — naming asker, action and scope — and the request creates no interval until granted or refused.
- **c=21 EXPIRE:** when a permission's validity window passes, the system has to mark it expired — with no actor and no decision — and no act under it may be performed after the expiry is recorded.
- **c=22 RESERVE:** when a quantity is earmarked for a future transfer into one's own boundary, the system may record the hold — and the hold books no delta and lapses if unused.
- **c=23 BUDGET:** when a future outlay from one's own boundary is planned, the system may record the budget — amount and purpose named — and the later SPEND is judged against it.
- **c=24 INVITE:** when another is invited into a boundary, the system may record the invitation — and membership begins only on acceptance as ADMIT.
- **c=25 SPLIT:** when a boundary is proposed to divide, the system may record the split — stating the membership of each resulting part — and nothing moves until enactment.
- **c=26 ALLEGE:** when an unproven claim about another is entered, the system has to mark it alleged with its attributor — and no downstream act may rely on an alleged claim until it is attested or disputed.
- **c=27 DISAVOW:** when a claim about another is disavowed by its maker, the system has to mark it disavowed with the reason — and no downstream act may rely on it.
- **c=28 DELEGATE:** when authority is passed to another, the granter may delegate it — with scope and depth within the parent grant — and the sub-grant lapses when the parent grant ends.
- **c=29 RECALL:** when another's permission is to end, the granter may record a recall — with notice and an end date — and the interval stays live until the recall lands as REVOKE.
- **c=30 PLEDGE:** when a quantity is promised to another, the system may record the pledge — and the pledge creates an obligation the other can call on, but books no delta.
- **c=31 ALLOT:** when a quantity is set aside for another's future spending, the system may record the allotment — and the allotment books no delta and lapses if unused.
- **c=32 RESUME:** when suspended work is to proceed again, the system may resume it — closing the suspension interval — and the work proceeds from where it stopped.
- **c=33 SUSPEND:** when work must pause, the system may suspend it — the interval is preserved, the work untouched — and no act may proceed under it until resumed.
- **c=34 CONFIGURE:** when a property of the work itself is set, the system has to record the new value as the thing's current state — and the old value stays in the record, superseded.
- **c=35 UNSET:** when a property of the work itself leaves standing, the system has to record the unset with no replacement — and the superseded value stays in the record.
- **c=36 REINSTATE:** when a suspended permission of the work itself is to return, the system may reinstate it — citing the original grant and scope — and no new grant is created.
- **c=37 LOCK:** when the work's own safety state withdraws its permission to proceed, the system has to record the lock with its cause — and no act may proceed until it is unlocked.
- **c=38 CHARGE:** when a conserved quantity enters the work's own store, the system has to book +q with the meter reading as evidence — and the quantity is not treated as held until booked.
- **c=39 DISCHARGE:** when a conserved quantity leaves the work's own store, the system has to book −q and name the far end — a recipient boundary or a sink — and refuse the discharge if the balance does not cover it.
- **c=40 INTAKE:** when another's thing is taken into a boundary, the system has to record the intake with custody changing — and the thing is not treated as inside until the intake is recorded.
- **c=41 RETURN:** when another's thing is given back, the system has to record the return with custody restored — and no act may be performed on the thing under the old custody after the return is recorded.
- **c=42 GRADE:** when a property of another's thing is asserted, the system has to record the grade with the measurement as evidence and the grader named — and an unattributed grade is invalid.
- **c=43 DEGRADE:** when a property of another's thing leaves standing, the system has to record the downgrade with the reason — and the old grade stays in the record, superseded.
- **c=44 LICENCE:** when another is to use the work, the owner may license them — scope and validity named — and use without a live licence is invalid.
- **c=45 FORBID:** when another's licence over the work must end, the granter may forbid them — and the work must refuse them thereafter.
- **c=46 DRAW:** when a quantity is drawn into another's boundary, the system has to book +q with the source named — and the draw is refused if the source cannot supply it.
- **c=47 TAP:** when a quantity is tapped from another's store, the system has to book −q, name the recipient, and refuse the tap if the balance does not cover it.
- **c=48 REHEARSE:** when the work's entry into its boundary is tried, the system may record the rehearsal — and the rehearsal must not change any actual membership.
- **c=49 MOTHBALL:** when the work is planned to be put aside, the system may record the mothballing — naming the work, the covering, and the conditions of return — and nothing moves until enactment.
- **c=50 AUTOMATE:** when the work is to gain the property "automatic", the system may record the automation as intended — and the property is not treated as in force until the automation is built and lands as CONFIGURE.
- **c=51 DEPRECATE:** when a property of the work is to be withdrawn, the system has to mark it deprecated with reason and date — and the property stays current until the withdrawal lands as UNSET.
- **c=52 APPLY:** when the work itself needs a permission, the asker may record an application — naming asker, work and scope — and the application creates no interval until licensed or refused.
- **c=53 LAPSE:** when the work's own permission lapses by time, the system has to mark it lapsed — with no actor — and the work must stop until re-permitted.
- **c=54 ORDER:** when a quantity is ordered for the work's own store, the system may record the order — supplier and amount named — and the books are unchanged until delivery lands as CHARGE.
- **c=55 PROJECT:** when a future outlay from the work's own store is forecast, the system may record the projection — amount and purpose named — and the projection binds nothing; only a BUDGET binds.
- **c=56 TRIAL:** when another's thing is tried inside a boundary, the system may record the trial with its terms — and if it passes it becomes INTAKE, if not RETURN.
- **c=57 RECLAIM:** when another states they will take their thing back, the system may record the reclaim — and custody is unchanged until the reclaim lands as RETURN.
- **c=58 SPECIFY:** when a property is required of another's thing, the system may record the specification with tolerance — and the thing is judged against it on delivery.
- **c=59 WAIVE:** when a required property of another's thing is waived, the system has to record the waiver with reason before judgement — and the judgement must not apply the waived requirement.
- **c=60 OFFER:** when a licence over the work is offered to another, the system may record the offer — scope and terms named — and no interval opens until the offer is accepted as LICENCE.
- **c=61 WARN:** when another's licence over the work is to end, the system has to warn them with the end date and reason — and the interval stays live until then.
- **c=62 TENDER:** when a quantity is tendered into another's store, the system may record the tender — quantity, price and terms named — and no delta books until acceptance and delivery as DRAW.
- **c=63 BILL:** when a quantity is owed by another, the system may record the bill — amount and cause named — and the bill is the claim the later payment discharges.

---

## Open items carried forward

1. **The ACK question (§5c.1).** ACK has no home: a receipt act with no quantity
   at a `to` position. Next batch should ask where acknowledgement lives — an
   `is` position, or a sample-phase record of a MAY act.
2. **The PROPOSE/DRAW discrepancy (§5c.5).** Note 19 §8 cites PROPOSE (0x12) and
   DRAW (0x2E); `model.py`'s POS map omits both. Either the map is incomplete or
   the citations are stale — resolve before the next batch leans on either name.
3. **The substance ZAKO group (§5c.8).** MODE_CHANGE, CALIBRATE, GATE,
   POWER_CHANGE, ASSIGN_CLASS, RESTORE — six names that read as measurements,
   kinds, or general verbs rather than the work-acts their positions earn.
   Re-examine as a group.
4. **The world row (64–127).** The sign/substance flip proved uniform across 32
   pairs; the frame/world flip is now predictable and testable — each world verb
   should be the frame verb's twin seen from the work's side. Next batch is
   naturally 64–71 (world · sign · fact · self), with RECEIVE (c=78) and SEND
   (c=79) as the first checkable twins of CREDIT/DISBURSE.
5. **Corpus thinness.** Only GRANT (2) and ACK (1) of the 14 ZAKO names in this
   batch appear in the corpus. Every other verdict here rests on the coordinate
   and the earning rule, not on observed behaviour — a corpus entry for any of
   the twelve (especially DELEGATE, EXPIRE, REVOKE, RESUME, SUSPEND, CALIBRATE)
   would test its slot directly.
6. **The three candidate columns** (batch 4–11 §5c) — phase, crossing kinds,
   roles — still named, none adopted. Nothing in this batch decides them; the
   substance row's uniformity (work-acts vs record-acts) is, if anything, an
   argument that the roles column (who/what/kind/how-much) would carry the
   sign/substance distinction more cheaply than 32 new verbs.
