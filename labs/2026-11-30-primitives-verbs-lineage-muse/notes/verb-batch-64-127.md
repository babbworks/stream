# The verb question, afresh — batch of 64: positions 64–127 (the world half)

**Status:** Working document, 2026-11-29. Nothing here is decided. Claims are marked
**stipulated** (a convention we chose), **derived** (forced by what came before),
**strong** (well-supported but not forced), **promising** (newest, least tested), or
**interpretive** (a naming choice, not a derivation). Every fresh proposal is marked
**CANDIDATE** — none is adopted. Sources: `primitives-and-first-four.md` (the method
and batch 0–3 verdicts), `verb-batch-4-11.md` (batch 4–11 verdicts, the M=16
correction), `verb-batch-12-63.md` (batch 12–63 verdicts, the sign/substance flip),
`workspace/your_files/stream-128-positions/stream-128-positions.md` (the full 128
table), `design/stream/relations-and-matrix.md`, the slot-naming candidates
(`stream-unfolding-lab-prep/08`), the DIGEST §5 table (ZAKO verbs in plain capitals,
proposed names in italics), and the 75-entry corpus
(`docs/kernel-model/test/corpus.json`) with `model.py`'s ZAKO position map (`POS`).

## Method — as decided

Each world verb is asked **afresh first**, then compared to its frame twin (c−64).
The comparison comes second, so a surprise can show up. The twin comparison has
three possible verdicts: the world verb is **the same verb in a different voice**,
**a different verb**, or **the twin's inverse**. The baseline for the twin is **our
frame-half proposals** (batches 0–3, 4–11, 12–63), not any reader edits — and note
that the DIGEST's own proposed names for the frame rows differ from our fresh
proposals in places (ROOT vs AUTHORISE at c=4, ENROL vs ADMIT at c=8, SUBMIT vs
CREDIT at c=14, PREPARE/DUE vs NEST/UNNEST at c=16–17, CONNECT/PAIR vs
INTAKE/GRADE at c=40–42). The "existing name" compared against for each world slot
is the DIGEST table / `model.py` POS entry for that slot: ZAKO verb, proposed name
in italics, or open (·).

Coordinate reminder: `c = 64F + 32S + 16M + 8O + 2R + D`. All 64 positions here
are world (F=1). Positions 64–95 are sign (S=0), 96–127 substance (S=1).
Positions 64–79, 96–111 are fact (M=0); 80–95, 112–127 are possible (M=1).

The earning rule, from note 19 §7, still applies: *two cases alike in every other
coordinate must differ in some calculable consequence. Finding two different verbs
is not enough.* Each position carries a fresh proposal with the behaviour that earns
it, a comparison with the existing name, a twin comparison, a playful scene, and a
one-sentence draft orchestration rule.

## Where the ZAKO table stands for this batch

From `model.py`'s `POS` map and the DIGEST §5 table, the inhabited/proposed slots
in 64–127 are: c=64 **CAPTURE**, c=65 *DISCARD*, c=66 **JOURNAL**, c=68 *SHARE*,
c=69 *RESTRICT*, c=70 **LEARN**, c=72 **JOIN**, c=73 **LEAVE**, c=74 **NOTE**,
c=78 **RECEIVE**, c=79 **SEND**, c=82 **ESTIMATE**, c=88 **SCHEDULE**, c=89
**CANCEL**, c=90 **RECOMMEND**, c=91 **RESCHEDULE**, c=93 **DEFER**, c=94 **QUERY**,
c=95 **REMIND**, c=96 **ACT**, c=98 **START**, c=99 **FINISH**, c=103 **EXPENSE**,
c=104 **ATTEND**, c=106 **INSPECT**, c=107 *REJECT*, c=108 *ADMIT*, c=109 *DENY*,
c=110 *ACCEPT*, c=111 **PAY**, c=114 *AIM*, c=120 *BOOK*, c=121 *RELEASE*,
c=122 **AGREE**, c=123 **COMPLETE**, c=124 **ASSIGN**, c=125 **DELEGATE_EVENT**,
c=126 **INVOICE**, c=127 **QUOTE** — 39 of 64. The other 25 slots are open. Corpus
backing in this batch is nil: no world-half ZAKO verb appears in the 75-entry
corpus, so every verdict here rests on the coordinate and the earning rule, not on
observed behaviour.

---

## Batch 64–71 — world · sign · fact · self

### Position 64 — c = 64 · world · sign · fact · self · in · into — CAPTURE

**Fresh proposal: CAPTURE.** The behaviour that earns it: a thing from the world
is taken into the record's boundary — the world crossing into the frame, caught with
source and time named; nothing is created, something is caught. **Existing:**
CAPTURE (ZAKO) — AGREE. **Twin (c=0 OPEN):** different verb — OPEN creates the
boundary with its first member; CAPTURE fills a boundary that already exists by
taking a world-thing into it. **Scene:** netting a butterfly into a specimen jar —
the catch is the act. **Rule:** when a world event is to be recorded, the system has
to capture it — source and time named — before any downstream act may rely on it.

### Position 65 — c = 65 · world · sign · fact · self · in · out of — DISCARD

**Fresh proposal: DISCARD.** The behaviour that earns it: a thing previously captured
is set aside as not kept — it leaves the boundary of what is kept, the discard
recorded with reason, the thing itself untouched and the history kept. **Existing:**
DISCARD (proposed) — AGREE. **Twin (c=1 SEAL):** different verb — SEAL closes the
boundary itself, contents fixed; DISCARD removes one member from it, boundary
unchanged. **Scene:** tossing a spoiled sample off the bench, logged not hidden.
**Rule:** when a captured thing is discarded, the system has to record the discard
with reason — and no downstream act may rely on a discarded capture.

### Position 66 — c = 66 · world · sign · fact · self · is · into — JOURNAL

**Fresh proposal: JOURNAL.** The behaviour that earns it: a fact about one's own work
is written into the journal with its value — it stands as the record's standing
until superseded. **Existing:** JOURNAL (ZAKO) — AGREE. **Twin (c=2 CREATE):**
different verb — CREATE brings a new identity into the Register; JOURNAL writes an
observation about work already there. **Scene:** the day's first line in a field
notebook. **Rule:** when work of one's own gains a standing property, the system has
to journal it — value, time, author — before it counts as the record's standing.

### Position 67 — c = 67 · world · sign · fact · self · is · out of — STRIKE

**Fresh proposal: STRIKE.** The behaviour that earns it: a journalled property of
one's own work is struck from current standing — the line stays visible, crossed out,
with reason; no successor is required. **Existing:** open — FILLS OPEN SLOT.
**Twin (c=3 SUPERSEDE):** different verb — SUPERSEDE replaces a claim (a successor
is required); STRIKE only removes it from standing. **Scene:** striking a wrong
reading in the field notebook — the line stays, crossed out. **Rule:** when a
journalled property leaves standing, the system has to strike it with reason — and no
downstream act may rely on a struck entry.

### Position 68 — c = 68 · world · sign · fact · self · may · into — SHARE

**Fresh proposal: SHARE.** The behaviour that earns it: one's own work is opened to
others — a permission interval opens by which another may use or see it, sharer and
scope named. **Existing:** SHARE (proposed) — AGREE. **Twin (c=4 AUTHORISE):**
different verb — AUTHORISE is the root authorising itself to act; SHARE is the self
authorising others to partake of its work; the grantee direction differs. **Scene:**
opening the workshop door — "come and see". **Rule:** when one's own work is shared,
the system has to record the share — sharer, scope, grantee — before any shared act
is performed under it.

### Position 69 — c = 69 · world · sign · fact · self · may · out of — RESTRICT

**Fresh proposal: RESTRICT.** The behaviour that earns it: a standing share is
narrowed or withdrawn for one's own work — the world loses some access, recorded
with scope and cause. **Existing:** RESTRICT (proposed) — AGREE. **Twin (c=5
SURRENDER):** different verb — SURRENDER is the holder giving a permission up;
RESTRICT is the owner tightening what others may do with their own work. **Scene:**
drawing the curtain over part of the workshop. **Rule:** when a share is restricted,
the system has to record the restriction with scope and cause — and no shared act
beyond the new scope may be performed after it.

### Position 70 — c = 70 · world · sign · fact · self · to · into — LEARN

**Fresh proposal: LEARN.** The behaviour that earns it: a unit of know-how is taken in
and counts in the learner's stock — the taking changes what the learner can do, not
only a balance. **Existing:** LEARN (ZAKO) — AGREE. **Twin (c=6 ACCEPT):** different
verb — ACCEPT books any quantity in; LEARN takes in knowledge specifically, and the
intake is a capability, not a balance. **Scene:** an apprentice watching a master
and gaining the trick. **Rule:** when knowledge is learned, the system has to record
it — source, content, learner — before the learner is treated as holding it.

### Position 71 — c = 71 · world · sign · fact · self · to · out of — GIVE

**Fresh proposal: GIVE.** The behaviour that earns it: a quantity leaves one's own
boundary to a named recipient, booked −q — the world's handing-over; TEACH is the
knowledge kind under it, a spend that does not deplete (see §5c). **Existing:** open
— FILLS OPEN SLOT. **Twin (c=7 SPEND):** same verb in a different voice — SPEND is
the book's word for the outlay, GIVE the world's word for the handing; same delta,
same far end. **Scene:** handing a tool across the counter to someone who needs it.
**Rule:** when a quantity is given from one's own boundary, the system has to book −q
and name the recipient — and refuse the gift if the balance does not cover it.

### Batch summary, 64–71

| c | Position | Existing name | Fresh proposal | Verdict | Twin (c−64) | Twin verdict |
|---|---|---|---|---|---|---|
| 64 | fact · self · in · into | CAPTURE (ZAKO) | CAPTURE | AGREE | OPEN | different |
| 65 | fact · self · in · out | DISCARD (prop.) | DISCARD | AGREE | SEAL | different |
| 66 | fact · self · is · into | JOURNAL (ZAKO) | JOURNAL | AGREE | CREATE | different |
| 67 | fact · self · is · out | — (open) | STRIKE | FILLS OPEN SLOT | SUPERSEDE | different |
| 68 | fact · self · may · into | SHARE (prop.) | SHARE | AGREE | AUTHORISE | different |
| 69 | fact · self · may · out | RESTRICT (prop.) | RESTRICT | AGREE | SURRENDER | different |
| 70 | fact · self · to · into | LEARN (ZAKO) | LEARN | AGREE | ACCEPT | different |
| 71 | fact · self · to · out | — (open) | GIVE | FILLS OPEN SLOT | SPEND | same voice |

---

## Batch 72–79 — world · sign · fact · other

### Position 72 — c = 72 · world · sign · fact · other · in · into — JOIN

**Fresh proposal: JOIN.** The behaviour that earns it: another enters a boundary in
the world, recorded by the joiner — membership begins from the joiner's side.
**Existing:** JOIN (ZAKO) — AGREE. **Twin (c=8 ADMIT):** same verb in a different
voice — ADMIT is the boundary's voice (the doorkeeper admits), JOIN the joiner's
voice (the member joins); same membership, same interval, different recorder. This
confirms the batch 4–11 prediction. **Scene:** walking through the open door and
signing the book yourself. **Rule:** when another joins a boundary in the world, the
system has to record the join — joiner, boundary, beginning — and a join without an
admission, or an admission without a join, is a half-record (see §5c).

### Position 73 — c = 73 · world · sign · fact · other · in · out of — LEAVE

**Fresh proposal: LEAVE.** The behaviour that earns it: a member departs a boundary
in the world, recorded by the leaver — the interval closes with the leaver's record.
**Existing:** LEAVE (ZAKO) — AGREE. **Twin (c=9 RELEASE):** same verb in a different
voice — RELEASE is the boundary's voice closing the interval, LEAVE the member's
voice departing. This answers the batch 0–3 discriminator: LEAVE is a member
departing (interval closes), not SEAL (the boundary closing). **Scene:** walking out
and signing out. **Rule:** when a member leaves a boundary in the world, the system
has to record the leave with the end date — and no act under that membership may be
performed after it.

### Position 74 — c = 74 · world · sign · fact · other · is · into — NOTE

**Fresh proposal: NOTE.** The behaviour that earns it: an observation about another's
work is written down with its value and the noter named — it stands as a noted claim,
weaker than an attestation, until superseded. **Existing:** NOTE (ZAKO) — AGREE.
**Twin (c=10 ATTEST):** different verb — ATTEST is a claim about another with
evidence and attester, carrying standing; NOTE is a jotted observation needing no
evidence and grounding nothing. **Scene:** a margin note — "this weld looks cold".
**Rule:** when an observation about another's work is noted, the system has to record
noter, subject and content — and no downstream act may rely on a mere note until it
is attested.

### Position 75 — c = 75 · world · sign · fact · other · is · out of — WITHDRAW

**Fresh proposal: WITHDRAW.** The behaviour that earns it: a noted claim about
another's work is withdrawn from current standing by its maker — no replacement, stays
in the record marked withdrawn. **Existing:** open — FILLS OPEN SLOT. (RETRACT was
considered and set aside: RETRACT at c=19 is the possible-row flag; this is the
fact-row landing, and WITHDRAW names the pure out-of act.) **Twin (c=11 DISPUTE):**
different verb — DISPUTE is a challenger attacking another's claim (standing
suspended pending resolution); WITHDRAW is the maker ending their own note outright.
**Scene:** crossing out your own margin note — "I was wrong about that weld".
**Rule:** when a note about another's work is withdrawn, the system has to mark it
withdrawn with maker and reason — and no downstream act may rely on a withdrawn note.

### Position 76 — c = 76 · world · sign · fact · other · may · into — ALLOW

**Fresh proposal: ALLOW.** The behaviour that earns it: another is allowed to act in
the world — the gate stands open for them, the allowance recorded with allower,
allowed and scope. **Existing:** open — FILLS OPEN SLOT. **Twin (c=12 GRANT):** same
verb in a different voice — GRANT is the record's opening of the interval, ALLOW the
world's standing-open gate; same permission, same interval. **Scene:** the gatekeeper
waving someone through. **Rule:** when another is allowed to act in the world, the
system has to record the allowance — who allowed, whom, scope — promptly after the
allowing, since in the world the wave comes before the record (see §5b).

### Position 77 — c = 77 · world · sign · fact · other · may · out of — BAR

**Fresh proposal: BAR.** The behaviour that earns it: another is barred from acting in
the world — the gate closes on them, recorded with cause. **Existing:** open — FILLS
OPEN SLOT. **Twin (c=13 REVOKE):** same verb in a different voice — REVOKE closes
the grant in the record, BAR closes the gate in the world; same interval ends.
**Scene:** the gatekeeper stepping in front of the door — "not today". **Rule:** when
another is barred, the system has to record the bar with cause — and no act under the
barred permission may be performed after the bar is recorded.

### Position 78 — c = 78 · world · sign · fact · other · to · into — RECEIVE

**Fresh proposal: RECEIVE.** The behaviour that earns it: a quantity is received by
another — the world's taking-in, giver and amount named, booked +q. **Existing:**
RECEIVE (ZAKO) — AGREE. **Twin (c=14 CREDIT):** same verb in a different voice —
CREDIT books +q into another's book, RECEIVE is the world's catching of it; same
delta. **Scene:** catching a parcel handed to you. **Rule:** when a quantity is
received by another, the system has to book +q in their book with source and amount —
and the quantity is not treated as held until the receipt is recorded.

### Position 79 — c = 79 · world · sign · fact · other · to · out of — SEND

**Fresh proposal: SEND.** The behaviour that earns it: a quantity is sent from
another's boundary — the world's dispatch, booked −q, recipient named. **Existing:**
SEND (ZAKO) — AGREE. Landmark answer: the fresh ask earns SEND — neither DISBURSE
(the frame twin's verb) nor ACK (a receipt act with no quantity; its likely home is
the sample phase of RECEIVE, c=78 — see §5c). **Twin (c=15 DISBURSE):** same verb in
a different voice — DISBURSE books the payment out, SEND is the world's dispatch;
same delta. **Scene:** posting a parcel — the handover is the send. **Rule:** when a
quantity is sent from another's boundary, the system has to book −q and name the
recipient — and refuse the send if the balance does not cover it.

### Batch summary, 72–79

| c | Position | Existing name | Fresh proposal | Verdict | Twin (c−64) | Twin verdict |
|---|---|---|---|---|---|---|
| 72 | fact · other · in · into | JOIN (ZAKO) | JOIN | AGREE | ADMIT | same voice |
| 73 | fact · other · in · out | LEAVE (ZAKO) | LEAVE | AGREE | RELEASE | same voice |
| 74 | fact · other · is · into | NOTE (ZAKO) | NOTE | AGREE | ATTEST | different |
| 75 | fact · other · is · out | — (open) | WITHDRAW | FILLS OPEN SLOT | DISPUTE | different |
| 76 | fact · other · may · into | — (open) | ALLOW | FILLS OPEN SLOT | GRANT | same voice |
| 77 | fact · other · may · out | — (open) | BAR | FILLS OPEN SLOT | REVOKE | same voice |
| 78 | fact · other · to · into | RECEIVE (ZAKO) | RECEIVE | AGREE | CREDIT | same voice |
| 79 | fact · other · to · out | SEND (ZAKO) | SEND | AGREE | DISBURSE | same voice |

---

## Batch 80–87 — world · sign · possible · self

### Position 80 — c = 80 · world · sign · possible · self · in · into — STAGE

**Fresh proposal: STAGE.** The behaviour that earns it: things are set in place inside
a boundary on trial — placed as if inside, recorded as a staging, membership
unchanged; if it passes it becomes CAPTURE/JOIN. **Existing:** open — FILLS OPEN
SLOT. **Twin (c=16 NEST):** different verb — NEST is the record's plan (a sketch on
paper); STAGE is the world's trial placement, occupying the space. **Scene:**
furniture on tape marks on the floor — nothing fixed yet. **Rule:** when a
containment is staged for one's own boundary, the system may record the staging — and
the staging must not change any actual membership until enacted.

### Position 81 — c = 81 · world · sign · possible · self · in · out of — PACK

**Fresh proposal: PACK.** The behaviour that earns it: a thing is packed for departure
from one's own boundary — boxed and labelled, still inside, the packing recorded,
membership unchanged until it leaves. **Existing:** open — FILLS OPEN SLOT. **Twin
(c=17 UNNEST):** different verb — UNNEST is the record's plan (a line through a name
in pencil); PACK is the world's preparation (the thing is boxed, ready). **Scene:**
boxes by the door, taped and labelled — still inside, ready to go. **Rule:** when a
departure from one's own boundary is planned, the system may record the packing —
naming what leaves and where it goes — and membership is unchanged until the thing
actually leaves.

### Position 82 — c = 82 · world · sign · possible · self · is · into — ESTIMATE

**Fresh proposal: ESTIMATE.** The behaviour that earns it: a property of one's own
future work is estimated — value and uncertainty named, standing as an estimate until
measured. **Existing:** ESTIMATE (ZAKO) — AGREE. **Twin (c=18 DECLARE):** different
verb — DECLARE states a future property as a claim that stands; ESTIMATE states it as
a number with admitted uncertainty, judged by how close it lands. **Scene:** guessing
a beam's weight before the crane lifts it. **Rule:** when a future property of one's
own work is estimated, the system has to record estimate, range and estimator — and no
downstream act may treat an estimate as a measurement.

### Position 83 — c = 83 · world · sign · possible · self · is · out of — QUESTION

**Fresh proposal: QUESTION.** The behaviour that earns it: a property of one's own work
is questioned — flagged as doubtful, still standing, no downstream act may rely on it
until answered. **Existing:** open — FILLS OPEN SLOT. **Twin (c=19 RETRACT):**
different verb — RETRACT flags a claim for withdrawal (it will go); QUESTION flags it
as doubtful (it may stay). **Scene:** a sticky note on a gauge — "is this right?"
**Rule:** when a property of one's own work is questioned, the system has to mark it
questioned with questioner and question — and no downstream act may rely on a
questioned property until it is answered.

### Position 84 — c = 84 · world · sign · possible · self · may · into — ASK

**Fresh proposal: ASK.** The behaviour that earns it: a permission is asked for in the
world — the asking itself, face to face or by message, recorded as an ask with no
interval created. **Existing:** open — FILLS OPEN SLOT. **Twin (c=20 REQUEST):** same
verb in a different voice — REQUEST is the record's filed form, ASK the world's spoken
act; same ask, same wait for grant or refusal. **Scene:** asking the foreman, face to
face, "can I use the press?" **Rule:** when a permission is asked for in the world,
the system has to record the ask — asker, action, scope — and the ask creates no
interval until granted or refused.

### Position 85 — c = 85 · world · sign · possible · self · may · out of — EXPIRE

**Fresh proposal: EXPIRE.** The behaviour that earns it: a permission's window passes
in the world — the date passes in the record and the card dies in the world together;
no actor, no decision. **Existing:** open — FILLS OPEN SLOT, with the frame twin's
own verb. **Twin (c=21 EXPIRE):** same verb in a different voice — the record's
expiry and the world's expiry are one event; the evidence differs (a date passing vs
a card failing). **Scene:** a key-card blinking red at midnight. **Rule:** when a
permission's window passes in the world, the system has to mark it expired — with no
actor — and no act under it may be performed after.

### Position 86 — c = 86 · world · sign · possible · self · to · into — EARMARK

**Fresh proposal: EARMARK.** The behaviour that earns it: a quantity in the world is
marked for a future transfer into one's own boundary — a pile with a chalk mark, books
unchanged, no delta. **Existing:** open — FILLS OPEN SLOT. **Twin (c=22 RESERVE):**
different verb — RESERVE books a hold in the record (it may exist only as a number);
EARMARK marks the thing itself in the world (it can be seen and pointed at).
**Scene:** a pile of steel chalk-marked "for the Miller job". **Rule:** when a quantity
is earmarked for one's own boundary, the system may record the earmark — and the
earmark books no delta and lapses if unused.

### Position 87 — c = 87 · world · sign · possible · self · to · out of — SAVE

**Fresh proposal: SAVE.** The behaviour that earns it: a quantity is saved toward a
named future outlay — set aside in the world, books unchanged until spent as GIVE
(c=71). **Existing:** open — FILLS OPEN SLOT. **Twin (c=23 BUDGET):** different verb
— BUDGET authorises a future outlay (it binds); SAVE sets the quantity aside (it
accumulates); a budget without saving is permission without funds. **Scene:** coins in
a jar labelled "new saw". **Rule:** when a quantity is saved for a future outlay, the
system may record the saving — amount and purpose named — and the later GIVE is judged
against it.

### Batch summary, 80–87

| c | Position | Existing name | Fresh proposal | Verdict | Twin (c−64) | Twin verdict |
|---|---|---|---|---|---|---|
| 80 | possible · self · in · into | — (open) | STAGE | FILLS OPEN SLOT | NEST | different |
| 81 | possible · self · in · out | — (open) | PACK | FILLS OPEN SLOT | UNNEST | different |
| 82 | possible · self · is · into | ESTIMATE (ZAKO) | ESTIMATE | AGREE | DECLARE | different |
| 83 | possible · self · is · out | — (open) | QUESTION | FILLS OPEN SLOT | RETRACT | different |
| 84 | possible · self · may · into | — (open) | ASK | FILLS OPEN SLOT | REQUEST | same voice |
| 85 | possible · self · may · out | — (open) | EXPIRE | FILLS OPEN SLOT | EXPIRE | same voice |
| 86 | possible · self · to · into | — (open) | EARMARK | FILLS OPEN SLOT | RESERVE | different |
| 87 | possible · self · to · out | — (open) | SAVE | FILLS OPEN SLOT | BUDGET | different |

---

## Batch 88–95 — world · sign · possible · other

### Position 88 — c = 88 · world · sign · possible · other · in · into — SCHEDULE

**Fresh proposal: SCHEDULE.** The behaviour that earns it: another's entry into a
boundary is scheduled — person, boundary and time named, membership not begun until
they arrive as JOIN (c=72). **Existing:** SCHEDULE (ZAKO) — AGREE. **Twin (c=24
INVITE):** different verb — INVITE issues the invitation (the boundary asks them to
come); SCHEDULE sets the time (the entry is placed on the calendar). **Scene:** a
visitor's arrival on the calendar — Tuesday, 10am, front door. **Rule:** when another's
entry is scheduled, the system has to record who, which boundary, and when — and
membership begins only on arrival as JOIN, not on scheduling.

### Position 89 — c = 89 · world · sign · possible · other · in · out of — CANCEL

**Fresh proposal: CANCEL.** The behaviour that earns it: a planned membership or entry
for another is called off — the plan ends, nothing moves, recorded with reason.
**Existing:** CANCEL (ZAKO) — AGREE. **Twin (c=25 SPLIT):** different verb — SPLIT
proposes a division into two boundaries; CANCEL calls off a planned entry. **Scene:**
crossing a visitor off the calendar — "not coming after all". **Rule:** when a planned
entry for another is cancelled, the system has to record the cancellation with reason —
and no membership arises from a cancelled plan.

### Position 90 — c = 90 · world · sign · possible · other · is · into — RECOMMEND

**Fresh proposal: RECOMMEND.** The behaviour that earns it: a claim about another's
property is entered as a recommendation — recommender named, standing as advice, not
as attested fact. **Existing:** RECOMMEND (ZAKO) — AGREE. **Twin (c=26 ALLEGE):**
different verb — ALLEGE enters an unproven claim as attributed-and-unproven (a rumour
with a name, warning); RECOMMEND enters it as advice (a judgement offered, urging).
**Scene:** "you should hire her — she's solid", said out loud, on the record.
**Rule:** when a property of another is recommended, the system has to record
recommender, subject and claim — and no downstream act may rely on a mere
recommendation until it is attested.

### Position 91 — c = 91 · world · sign · possible · other · is · out of — RESCHEDULE

**Fresh proposal: RESCHEDULE.** The behaviour that earns it: a stated time-property
about another leaves standing — the old date is struck, a new one to be set.
**Existing:** RESCHEDULE (ZAKO) — AGREE, narrowly, with a compound flagged:
RESCHEDULE spans this slot (old time out) + c=88 (new time in), like AMEND at c=3
spanning c=3 + c=2. **Twin (c=27 DISAVOW):** different verb — DISAVOW withdraws
support for a claim about another; RESCHEDULE moves a stated time. **Scene:** moving
a visitor from Tuesday to Thursday. **Rule:** when a stated time about another is
rescheduled, the system has to record the old time struck and the new time named — and
no act may proceed on the old time after the reschedule is recorded.

### Position 92 — c = 92 · world · sign · possible · other · may · into — DEPUTISE

**Fresh proposal: DEPUTISE.** The behaviour that earns it: another is put in one's
place, contingently — the deputy stands where the principal stands, recorded with
deputiser, deputy and scope; it lapses when the parent authority ends. **Existing:**
open — FILLS OPEN SLOT. **Twin (c=28 DELEGATE):** different verb — DELEGATE passes
authority over an action with scope and depth; DEPUTISE passes a place. **Scene:**
"you're in charge while I'm away" — the deputy sits in the big chair. **Rule:** when
another is deputised, the system has to record deputiser, deputy and scope — and the
deputisation lapses when the parent authority ends.

### Position 93 — c = 93 · world · sign · possible · other · may · out of — DEFER

**Fresh proposal: DEFER.** The behaviour that earns it: another's permission-ending is
put off — the end date moves later, the interval stays live, recorded with the new
date. **Existing:** DEFER (ZAKO) — AGREE. **Twin (c=29 RECALL):** different verb —
RECALL announces a revocation (the end is coming); DEFER postpones an ending (the end
moves later); near-opposites in time, not inverses of the act (see §5a). **Scene:**
"your access ends Friday — no, make it next Friday". **Rule:** when another's
permission-ending is deferred, the system has to record the new end date — and the
interval stays live until then.

### Position 94 — c = 94 · world · sign · possible · other · to · into — QUERY

**Fresh proposal: QUERY.** The behaviour that earns it: a quantity due to another is
queried — "how much?" — the question recorded, the amount unknown until answered; no
obligation, no delta. **Existing:** QUERY (ZAKO) — AGREE, with the strain noted: a
question moves no quantity, so QUERY earns this to-position only as the question
*about* a quantity. **Twin (c=30 PLEDGE):** different verb — PLEDGE promises a
quantity to another; QUERY asks what quantity is owed. **Scene:** "how much do I owe
you?" — asked and written down, unanswered. **Rule:** when a quantity due to another
is queried, the system has to record the query — and the query books no delta and
creates no obligation until answered.

### Position 95 — c = 95 · world · sign · possible · other · to · out of — REMIND

**Fresh proposal: REMIND.** The behaviour that earns it: another is reminded of a
quantity set aside or owed — the reminder names amount and purpose, creates nothing,
books no delta. **Existing:** REMIND (ZAKO) — AGREE. **Twin (c=31 ALLOT):** different
verb — ALLOT sets a quantity aside for another's spending; REMIND tells them it is
there. **Scene:** "don't forget the envelope on the shelf is yours". **Rule:** when
another is reminded of a set-aside, the system has to record the reminder — and the
reminder books no delta and creates no obligation.

### Batch summary, 88–95

| c | Position | Existing name | Fresh proposal | Verdict | Twin (c−64) | Twin verdict |
|---|---|---|---|---|---|---|
| 88 | possible · other · in · into | SCHEDULE (ZAKO) | SCHEDULE | AGREE | INVITE | different |
| 89 | possible · other · in · out | CANCEL (ZAKO) | CANCEL | AGREE | SPLIT | different |
| 90 | possible · other · is · into | RECOMMEND (ZAKO) | RECOMMEND | AGREE | ALLEGE | different |
| 91 | possible · other · is · out | RESCHEDULE (ZAKO) | RESCHEDULE | AGREE | DISAVOW | different |
| 92 | possible · other · may · into | — (open) | DEPUTISE | FILLS OPEN SLOT | DELEGATE | different |
| 93 | possible · other · may · out | DEFER (ZAKO) | DEFER | AGREE | RECALL | different |
| 94 | possible · other · to · into | QUERY (ZAKO) | QUERY | AGREE | PLEDGE | different |
| 95 | possible · other · to · out | REMIND (ZAKO) | REMIND | AGREE | ALLOT | different |

---

## Batch 96–103 — world · substance · fact · self

### Position 96 — c = 96 · world · substance · fact · self · in · into — ACT

**Fresh proposal: ACT.** The behaviour that earns it: the work itself enters its
active state and does something — the doing, recorded with actor, work and time.
**Existing:** ACT (ZAKO) — AGREE. **Twin (c=32 RESUME):** different verb — RESUME
re-enters a suspended boundary (it returns); ACT enters the boundary to do the work
(it performs). **Scene:** the press coming down on the steel. **Rule:** when work of
one's own is to be done, the system has to record the act — actor, work, time — and no
act may proceed without a live permission for it.

### Position 97 — c = 97 · world · substance · fact · self · in · out of — PAUSE

**Fresh proposal: PAUSE.** The behaviour that earns it: the work itself leaves its
active state and rests — paused, not ended, its place kept, recorded with cause,
resumption possible. **Existing:** open — FILLS OPEN SLOT. **Twin (c=33 SUSPEND):**
same verb in a different voice — SUSPEND is the record's preserving of the interval,
PAUSE the world's stilling of the work; one event, the work stops, the record notes
it, the place is kept. **Scene:** the machine sighing to a stop mid-job. **Rule:** when
work of one's own pauses, the system has to record the pause with cause — and no act
may proceed under it until it resumes.

### Position 98 — c = 98 · world · substance · fact · self · is · into — START

**Fresh proposal: START.** The behaviour that earns it: the work itself begins — it
takes on the property of being underway, recorded with its beginning. **Existing:**
START (ZAKO) — AGREE. **Twin (c=34 CONFIGURE):** different verb — CONFIGURE sets a
property value of the work; START sets the work going. **Scene:** the engine catching.
**Rule:** when work of one's own starts, the system has to record the start with its
time — and the work is not treated as underway until the start is recorded.

### Position 99 — c = 99 · world · substance · fact · self · is · out of — FINISH

**Fresh proposal: FINISH.** The behaviour that earns it: the work itself ends — it
leaves the underway state with the finished work as its product, recorded with its
ending. **Existing:** FINISH (ZAKO) — AGREE. **Twin (c=35 UNSET):** different verb —
UNSET removes a property with no replacement; FINISH ends the underway state with
something produced. **Scene:** the last piece coming off the line. **Rule:** when work
of one's own finishes, the system has to record the finish with its time — and no act
may proceed under it after the finish is recorded.

### Position 100 — c = 100 · world · substance · fact · self · may · into — UNLOCK

**Fresh proposal: UNLOCK.** The behaviour that earns it: the work's permission to
proceed is unlocked — the bar lifts, recorded with cause, the work may proceed.
**Existing:** open — FILLS OPEN SLOT. **Twin (c=36 REINSTATE):** same verb in a
different voice — REINSTATE restores the permission interval by citing the original
grant, UNLOCK lifts the physical bar; same permission live again. **Scene:** the guard
closing and the machine humming back to life. **Rule:** when the work's permission is
unlocked, the system has to record the unlock with cause — and the work may proceed
only after the unlock is recorded.

### Position 101 — c = 101 · world · substance · fact · self · may · out of — TRIP

**Fresh proposal: TRIP.** The behaviour that earns it: the work's permission to proceed
ends by the work's own state — the safety trips, the work stops itself, recorded with
cause; no act until reset. **Existing:** open — FILLS OPEN SLOT. **Twin (c=37 LOCK):**
same verb in a different voice — LOCK is the record's barring by the work's own state,
TRIP the world's own cutting-out; one event. (TRIP is workshop-narrow — a breaker
tripping — and may want a broader twin; flagged.) **Scene:** the breaker tripping and
the whole line going quiet. **Rule:** when the work trips, the system has to record the
trip with cause — and no act may proceed until it is unlocked (c=100).

### Position 102 — c = 102 · world · substance · fact · self · to · into — LOAD

**Fresh proposal: LOAD.** The behaviour that earns it: a quantity is loaded into the
work's own store — fuel into the tank, material into the hopper — metered, booked +q.
**Existing:** open — FILLS OPEN SLOT. **Twin (c=38 CHARGE):** different verb — CHARGE
is energy-specific (a battery charges); LOAD is general (any quantity loaded); the world
twin generalises the frame twin (see §5c). **Scene:** shovelling coal into the hopper.
**Rule:** when a quantity is loaded into the work's own store, the system has to book
+q with the meter reading as evidence — and the quantity is not treated as held until
booked.

### Position 103 — c = 103 · world · substance · fact · self · to · out of — EXPENSE

**Fresh proposal: EXPENSE.** The behaviour that earns it: a quantity leaves the work's
own store as an expense — used up in the doing, booked −q, purpose named. **Existing:**
EXPENSE (ZAKO) — AGREE. **Twin (c=39 DISCHARGE):** different verb — DISCHARGE books a
quantity leaving the store to a recipient or sink; EXPENSE is the world's using-up of
it in work. **Scene:** fuel burning as the engine works. **Rule:** when a quantity is
expended by the work, the system has to book −q and name the purpose — and refuse the
expense if the balance does not cover it.

### Batch summary, 96–103

| c | Position | Existing name | Fresh proposal | Verdict | Twin (c−64) | Twin verdict |
|---|---|---|---|---|---|---|
| 96 | fact · self · in · into | ACT (ZAKO) | ACT | AGREE | RESUME | different |
| 97 | fact · self · in · out | — (open) | PAUSE | FILLS OPEN SLOT | SUSPEND | same voice |
| 98 | fact · self · is · into | START (ZAKO) | START | AGREE | CONFIGURE | different |
| 99 | fact · self · is · out | FINISH (ZAKO) | FINISH | AGREE | UNSET | different |
| 100 | fact · self · may · into | — (open) | UNLOCK | FILLS OPEN SLOT | REINSTATE | same voice |
| 101 | fact · self · may · out | — (open) | TRIP | FILLS OPEN SLOT | LOCK | same voice |
| 102 | fact · self · to · into | — (open) | LOAD | FILLS OPEN SLOT | CHARGE | different |
| 103 | fact · self · to · out | EXPENSE (ZAKO) | EXPENSE | AGREE | DISCHARGE | different |

---

## Batch 104–111 — world · substance · fact · other

### Position 104 — c = 104 · world · substance · fact · other · in · into — ATTEND

**Fresh proposal: ATTEND.** The behaviour that earns it: another enters a boundary in
the work and is present — attendance begins, recorded with attendee, boundary and
time. **Existing:** ATTEND (ZAKO) — AGREE. **Twin (c=40 INTAKE):** different verb —
INTAKE takes another's *thing* in (custody changes); ATTEND brings another *person*
in (presence begins). **Scene:** a visitor taking a seat in the workshop. **Rule:**
when another attends in the work, the system has to record the attendance — attendee,
boundary, time — and attendance without a record is invalid.

### Position 105 — c = 105 · world · substance · fact · other · in · out of — DEPART

**Fresh proposal: DEPART.** The behaviour that earns it: another departs a boundary in
the work — their attendance ends by their leaving, recorded with the time.
**Existing:** open — FILLS OPEN SLOT. **Twin (c=41 RETURN):** different verb —
RETURN gives a thing back (custody restores); DEPART ends a person's presence.
**Scene:** a visitor standing up and heading for the door. **Rule:** when another
departs, the system has to record the departure with time — and no act may be
performed under their attendance after it.

### Position 106 — c = 106 · world · substance · fact · other · is · into — INSPECT

**Fresh proposal: INSPECT.** The behaviour that earns it: a property of another's thing
is asserted by inspection — inspector, measurement and thing named, standing until
superseded. **Existing:** INSPECT (ZAKO) — AGREE. **Twin (c=42 GRADE):** different
verb — GRADE asserts a grade (a judgement with a value); INSPECT asserts what was
observed (a finding). **Scene:** running a hand over a weld and calling out what you
find. **Rule:** when another's thing is inspected, the system has to record inspector,
thing and findings — and an unattributed inspection is invalid.

### Position 107 — c = 107 · world · substance · fact · other · is · out of — REJECT

**Fresh proposal: REJECT.** The behaviour that earns it: a property claimed for
another's thing is rejected on inspection — recorded with reason and inspector, the
old standing superseded. **Existing:** REJECT (proposed) — AGREE. **Twin (c=43
DEGRADE):** different verb — DEGRADE lowers a grade (the thing keeps a lesser
standing); REJECT refuses the thing outright (it leaves standing entirely). **Scene:**
a beam failing inspection and being set aside — "not this one". **Rule:** when another's
thing is rejected, the system has to record the rejection with inspector and reason —
and no downstream act may rely on a rejected property.

### Position 108 — c = 108 · world · substance · fact · other · may · into — ADMIT

**Fresh proposal: ADMIT.** The behaviour that earns it: another is admitted to the work
— a permission interval opens for them over it, admitter and scope named. **Existing:**
ADMIT (proposed) — AGREE, but the homonym is flagged: ADMIT is also our frame
proposal at c=8 (membership, in·into); here it is permission (may·into). Same word,
two relations; see §5c. **Twin (c=44 LICENCE):** same verb in a different voice —
LICENCE is the record's licensing of the work to another, ADMIT the world's letting
them in to use it; licensing is the paper, admitting is the door. **Scene:** the
doorkeeper waving a visitor onto the floor — "you may use the bench". **Rule:** when
another is admitted to the work, the system has to record admitter, admitted and scope
— and use without a live admission is invalid.

### Position 109 — c = 109 · world · substance · fact · other · may · out of — DENY

**Fresh proposal: DENY.** The behaviour that earns it: another's admission to the work
is denied — the interval closes, recorded with denier and cause, the work refuses them
thereafter. **Existing:** DENY (proposed) — AGREE. **Twin (c=45 FORBID):** same verb
in a different voice — FORBID is the record's barring of another from the work, DENY
the world's refusal at the door; same ending. (DENY differs from REFUSE, file 08:
REFUSE refuses a request that never became a permission; DENY ends a live one.)
**Scene:** the doorkeeper shaking their head — "not you, not today". **Rule:** when
another is denied the work, the system has to record the denial with cause — and the
work must refuse them thereafter.

### Position 110 — c = 110 · world · substance · fact · other · to · into — ACCEPT

**Fresh proposal: ACCEPT.** The behaviour that earns it: a quantity is accepted into
another's store in the work — the taking-in metered and booked +q. **Existing:**
ACCEPT (proposed) — AGREE, but the homonym is flagged: ACCEPT is also our frame
proposal at c=6 (self, to·into); here it is other, substance. Same word across the
self/other line; see §5c. **Twin (c=46 DRAW):** same verb in a different voice — DRAW
is the record's drawing of a quantity into another's boundary, ACCEPT the work's
taking of it in; same +q. **Scene:** a neighbour's tank taking water from the hose.
**Rule:** when a quantity is accepted into another's store, the system has to book +q
with source and amount — and the quantity is not treated as held until booked.

### Position 111 — c = 111 · world · substance · fact · other · to · out of — PAY

**Fresh proposal: PAY.** The behaviour that earns it: a quantity is paid out of
another's store — the payment booked −q, recipient and cause named. **Existing:** PAY
(ZAKO) — AGREE. **Twin (c=47 TAP):** different verb — TAP draws a quantity from
another's store through a controlled outlet (the taker extracts); PAY is another
paying out (the holder gives). **Scene:** coins counted out across the counter.
**Rule:** when a quantity is paid from another's store, the system has to book −q and
name the recipient — and refuse the payment if the balance does not cover it.

### Batch summary, 104–111

| c | Position | Existing name | Fresh proposal | Verdict | Twin (c−64) | Twin verdict |
|---|---|---|---|---|---|---|
| 104 | fact · other · in · into | ATTEND (ZAKO) | ATTEND | AGREE | INTAKE | different |
| 105 | fact · other · in · out | — (open) | DEPART | FILLS OPEN SLOT | RETURN | different |
| 106 | fact · other · is · into | INSPECT (ZAKO) | INSPECT | AGREE | GRADE | different |
| 107 | fact · other · is · out | REJECT (prop.) | REJECT | AGREE | DEGRADE | different |
| 108 | fact · other · may · into | ADMIT (prop.) | ADMIT | AGREE | LICENCE | same voice |
| 109 | fact · other · may · out | DENY (prop.) | DENY | AGREE | FORBID | same voice |
| 110 | fact · other · to · into | ACCEPT (prop.) | ACCEPT | AGREE | DRAW | same voice |
| 111 | fact · other · to · out | PAY (ZAKO) | PAY | AGREE | TAP | different |

---

## Batch 112–119 — world · substance · possible · self

### Position 112 — c = 112 · world · substance · possible · self · in · into — TRY

**Fresh proposal: TRY.** The behaviour that earns it: the work itself is tried in the
world on a trial run — performed without counting, recorded as a try; if it passes it
becomes ACT (c=96). **Existing:** open — FILLS OPEN SLOT. **Twin (c=48 REHEARSE):**
same verb in a different voice — REHEARSE is the record's trial, TRY the world's doing
of it. **Scene:** a trial run of the press with no steel in it — the motions, not the
work. **Rule:** when the work is tried, the system may record the try — and the try
must not change any actual state.

### Position 113 — c = 113 · world · substance · possible · self · in · out of — PARK

**Fresh proposal: PARK.** The behaviour that earns it: the work is put aside in the
world, planned — wheeled into the shed, kept, ready to return; the plan names the work
and the conditions of return. **Existing:** open — FILLS OPEN SLOT. **Twin (c=49
MOTHBALL):** different verb — MOTHBALL preserves for a season (a covering, return
conditions); PARK just puts aside (no preservation implied). **Scene:** wheeling the
machine into the shed for the winter — parked, not gone. **Rule:** when work is planned
to be parked, the system may record the parking — naming the work and the conditions of
return — and nothing moves until enactment.

### Position 114 — c = 114 · world · substance · possible · self · is · into — AIM

**Fresh proposal: AIM.** The behaviour that earns it: a property the work is to gain is
aimed at — a target stated with tolerance, not yet in force; when built it lands as
START/CONFIGURE (c=98/34). **Existing:** AIM (proposed) — AGREE. **Twin (c=50
AUTOMATE):** different verb — AUTOMATE states the specific property "automatic" in
advance; AIM states any target property in advance; automation is one aim among
others. **Scene:** sighting along a barrel at a distant target. **Rule:** when the work
is aimed at a property, the system may record the aim with tolerance — and the property
is not treated as in force until it lands.

### Position 115 — c = 115 · world · substance · possible · self · is · out of — CONDEMN

**Fresh proposal: CONDEMN.** The behaviour that earns it: a property of the work is
flagged in the world as to-be-withdrawn — marked on the thing itself, with reason and
date, staying current until the withdrawal lands as UNSET (c=35). **Existing:** open —
FILLS OPEN SLOT. **Twin (c=51 DEPRECATE):** different verb — DEPRECATE is the record's
flag (stamped "deprecated", a notice with a date); CONDEMN is the world's judgement of
unfitness. **Scene:** a red tag on a machine — "do not use this setting after Friday".
**Rule:** when a property of the work is condemned, the system has to mark it condemned
with reason and date — and the property stays current until the withdrawal lands.

### Position 116 — c = 116 · world · substance · possible · self · may · into — PETITION

**Fresh proposal: PETITION.** The behaviour that earns it: permission for the work
itself is petitioned — asked for formally in the world, asker/work/scope named, no
interval yet, waiting for LICENCE/ADMIT (c=44/108) or refusal. **Existing:** open —
FILLS OPEN SLOT. **Twin (c=52 APPLY):** same verb in a different voice — APPLY is the
record's filed form, PETITION the world's formal asking presented to an authority.
**Scene:** standing before the inspector with the papers in hand. **Rule:** when the
work's permission is petitioned, the system has to record the petition — asker, work,
scope — and it creates no interval until licensed or refused.

### Position 117 — c = 117 · world · substance · possible · self · may · out of — LAPSE

**Fresh proposal: LAPSE.** The behaviour that earns it: the work's authority quietly
goes in the world — the licence on the wall passes its date, the paper still there, the
machine standing idle; no actor. **Existing:** open — FILLS OPEN SLOT, with the frame
twin's own verb. **Twin (c=53 LAPSE):** same verb in a different voice — the record's
lapsing and the world's lapsing are one event; the F-flip earns no new verb here (see
§5a/§5c). **Scene:** the licence on the wall passing its date. **Rule:** when the
work's permission lapses, the system has to mark it lapsed — with no actor — and the
work must stop until re-permitted.

### Position 118 — c = 118 · world · substance · possible · self · to · into — FETCH

**Fresh proposal: FETCH.** The behaviour that earns it: a quantity is sent for — called
in from a supplier or store for the work's own store, supplier/source and amount named,
books unchanged until delivery lands as LOAD (c=102). **Existing:** open — FILLS OPEN
SLOT. **Twin (c=54 ORDER):** different verb — ORDER places the demand with a supplier
(an expectation of delivery); FETCH sends for it (a journey); a fetched quantity may
come from one's own stores, not a supplier. **Scene:** sending the apprentice to fetch
steel from the yard. **Rule:** when a quantity is fetched for the work's own store, the
system may record the fetch — supplier/source and amount named — and the books are
unchanged until delivery lands as LOAD.

### Position 119 — c = 119 · world · substance · possible · self · to · out of — FORECAST

**Fresh proposal: FORECAST.** The behaviour that earns it: a future outlay from the
work's own store is forecast in the world — amount and purpose named, no delta, binding
nothing; the later EXPENSE (c=103) is judged against it. **Existing:** open — FILLS
OPEN SLOT. **Twin (c=55 PROJECT):** same verb in a different voice — PROJECT is the
record's written projection, FORECAST the world's spoken prediction; both predict,
neither binds. **Scene:** the foreman eyeing the fuel gauge — "we'll need twice this
next month". **Rule:** when a future outlay is forecast, the system may record the
forecast — amount and purpose named — and the forecast binds nothing; only a BUDGET
binds.

### Batch summary, 112–119

| c | Position | Existing name | Fresh proposal | Verdict | Twin (c−64) | Twin verdict |
|---|---|---|---|---|---|---|
| 112 | possible · self · in · into | — (open) | TRY | FILLS OPEN SLOT | REHEARSE | same voice |
| 113 | possible · self · in · out | — (open) | PARK | FILLS OPEN SLOT | MOTHBALL | different |
| 114 | possible · self · is · into | AIM (prop.) | AIM | AGREE | AUTOMATE | different |
| 115 | possible · self · is · out | — (open) | CONDEMN | FILLS OPEN SLOT | DEPRECATE | different |
| 116 | possible · self · may · into | — (open) | PETITION | FILLS OPEN SLOT | APPLY | same voice |
| 117 | possible · self · may · out | — (open) | LAPSE | FILLS OPEN SLOT | LAPSE | same voice |
| 118 | possible · self · to · into | — (open) | FETCH | FILLS OPEN SLOT | ORDER | different |
| 119 | possible · self · to · out | — (open) | FORECAST | FILLS OPEN SLOT | PROJECT | same voice |

---

## Batch 120–127 — world · substance · possible · other

### Position 120 — c = 120 · world · substance · possible · other · in · into — BOOK

**Fresh proposal: BOOK.** The behaviour that earns it: another's thing is booked into
the boundary — a slot reserved for it, terms named; if it passes it stays (ATTEND,
c=104), if not it leaves (DEPART, c=105). **Existing:** BOOK (proposed) — AGREE.
**Twin (c=56 TRIAL):** different verb — TRIAL tries another's thing against terms (it
judges); BOOK reserves a place for it (it holds a slot). **Scene:** booking a bay for a
visiting machine — the bay is theirs on Tuesday, the test comes later. **Rule:** when
another's thing is booked in, the system may record the booking with terms — and if it
passes it becomes ATTEND, if not DEPART.

### Position 121 — c = 121 · world · substance · possible · other · in · out of — RELEASE

**Fresh proposal: RELEASE.** The behaviour that earns it: another's thing is released
from the boundary — custody to be restored, the release recorded, the thing unchanged
until it leaves as DEPART/RETURN. **Existing:** RELEASE (proposed) — AGREE, but the
homonym is flagged: RELEASE is also our frame proposal at c=9 (a membership interval
closes); here it is a thing let go. Same word, two operands; see §5c. **Twin (c=57
RECLAIM):** different verb — RECLAIM is another stating they will take their thing
back (the claim); RELEASE is the boundary letting it go (the act). **Scene:** untying a
borrowed tool and setting it by the door. **Rule:** when another's thing is released,
the system may record the release — and custody is unchanged until the thing actually
leaves.

### Position 122 — c = 122 · world · substance · possible · other · is · into — AGREE

**Fresh proposal: AGREE.** The behaviour that earns it: a required property of another's
thing is agreed — both sides accept the specification, recorded with the agreers; the
thing is judged against it on delivery (INSPECT, c=106). **Existing:** AGREE (ZAKO) —
AGREE. **Twin (c=58 SPECIFY):** different verb — SPECIFY states a required property
unilaterally (a demand); AGREE accepts it bilaterally (a meeting of minds). **Scene:**
two people nodding over a spec sheet — "yes, that steel, that grade". **Rule:** when a
required property is agreed, the system has to record the agreement with both parties —
and the thing is judged against it on delivery.

### Position 123 — c = 123 · world · substance · possible · other · is · out of — COMPLETE

**Fresh proposal: COMPLETE.** The behaviour that earns it: another's thing is completed
— every required property met or waived, the completion recorded, the thing accepted as
done; the requirements leave standing once complete. **Existing:** COMPLETE (ZAKO) —
AGREE, narrowly: it earns the is·out slot only as the discharge of requirements; read
as gaining the property "complete" it belongs at is·into, and this slot would want
another verb. **Twin (c=59 WAIVE):** different verb — WAIVE lifts one requirement
before judgement; COMPLETE discharges all requirements at once by meeting them.
**Scene:** the last box ticked on the checklist. **Rule:** when another's thing is
completed, the system has to record the completion — and no requirement may be enforced
on a completed thing.

### Position 124 — c = 124 · world · substance · possible · other · may · into — ASSIGN

**Fresh proposal: ASSIGN.** The behaviour that earns it: work is assigned to another —
assignee, work and scope named, no interval until accepted as ATTEND/ADMIT
(c=104/108). **Existing:** ASSIGN (ZAKO) — AGREE. **Twin (c=60 OFFER):** different
verb — OFFER proposes a licence to another (they may take it); ASSIGN gives work to
another (they are to do it). **Scene:** handing a job card to someone — "this one's
yours". **Rule:** when work is assigned to another, the system may record the
assignment — and no interval opens until the assignment is accepted.

### Position 125 — c = 125 · world · substance · possible · other · may · out of — DELEGATE_EVENT

**Fresh proposal: DELEGATE_EVENT.** The behaviour that earns it: the ending of
another's permission over the work is delegated to an event — when the event occurs,
the permission ends; recorded with the event named. **Existing:** DELEGATE_EVENT (ZAKO)
— AGREE, narrowly: it earns this possible·may·out slot because it hands the ending to
a future event rather than ending anything now. **Twin (c=61 WARN):** different verb —
WARN tells the other their licence ends on a date; DELEGATE_EVENT arms a trigger.
**Scene:** "when the whistle blows, your turn ends". **Rule:** when another's
permission-ending is delegated to an event, the system has to record the event — and
the interval stays live until the event occurs.

### Position 126 — c = 126 · world · substance · possible · other · to · into — INVOICE

**Fresh proposal: INVOICE.** The behaviour that earns it: a named quantity is invoiced
to another — amount and cause named, no delta until paid as PAY (c=111); the invoice
is the claim the payment discharges. **Existing:** INVOICE (ZAKO) — AGREE. **Twin
(c=62 TENDER):** different verb — TENDER offers supply at a price (it proposes, before
delivery); INVOICE claims payment for supply given (it demands, after delivery).
**Scene:** the bill on the counter after the work is done. **Rule:** when a quantity is
invoiced to another, the system may record the invoice — amount and cause named — and
the invoice is the claim the later payment discharges.

### Position 127 — c = 127 · world · substance · possible · other · to · out of — QUOTE

**Fresh proposal: QUOTE.** The behaviour that earns it: a quantity's price is quoted to
another — amount and price named, no delta, no obligation; a later invoice may draw on
it. **Existing:** QUOTE (ZAKO) — AGREE. **Twin (c=63 BILL):** different verb — BILL
states what is owed (a claim); QUOTE states what it would cost (an estimate of a
claim). **Scene:** "that'll be forty, if you want it". **Rule:** when a quantity is
quoted to another, the system may record the quote — and the quote books no delta and
creates no obligation.

### Batch summary, 120–127

| c | Position | Existing name | Fresh proposal | Verdict | Twin (c−64) | Twin verdict |
|---|---|---|---|---|---|---|
| 120 | possible · other · in · into | BOOK (prop.) | BOOK | AGREE | TRIAL | different |
| 121 | possible · other · in · out | RELEASE (prop.) | RELEASE | AGREE | RECLAIM | different |
| 122 | possible · other · is · into | AGREE (ZAKO) | AGREE | AGREE | SPECIFY | different |
| 123 | possible · other · is · out | COMPLETE (ZAKO) | COMPLETE | AGREE | WAIVE | different |
| 124 | possible · other · may · into | ASSIGN (ZAKO) | ASSIGN | AGREE | OFFER | different |
| 125 | possible · other · may · out | DELEGATE_EVENT (ZAKO) | DELEGATE_EVENT | AGREE | WARN | different |
| 126 | possible · other · to · into | INVOICE (ZAKO) | INVOICE | AGREE | TENDER | different |
| 127 | possible · other · to · out | QUOTE (ZAKO) | QUOTE | AGREE | BILL | different |

---

## 5. Synthesis

### (a) The mirror verdict — counted

Across the 64 world positions, the twin comparison lands:

| Twin verdict | Count | Positions |
|---|---|---|
| Same verb in a different voice | **19** | 71 GIVE/SPEND, 72 JOIN/ADMIT, 73 LEAVE/RELEASE, 76 ALLOW/GRANT, 77 BAR/REVOKE, 78 RECEIVE/CREDIT, 79 SEND/DISBURSE, 84 ASK/REQUEST, 85 EXPIRE/EXPIRE, 97 PAUSE/SUSPEND, 100 UNLOCK/REINSTATE, 101 TRIP/LOCK, 108 ADMIT/LICENCE, 109 DENY/FORBID, 110 ACCEPT/DRAW, 112 TRY/REHEARSE, 116 PETITION/APPLY, 117 LAPSE/LAPSE, 119 FORECAST/PROJECT |
| Different verb | **45** | all the rest |
| The twin's inverse | **0** | — |

No world verb is its frame twin's inverse. That is itself a finding: the F bit
never inverts. Inversion is the D bit's job (into/out of); the frame/world flip
changes sides — record vs work — not direction. The nearest thing to an
opposition is DEFER (c=93) against RECALL (c=29): recall pulls an ending nearer,
defer pushes it later — opposite effects on the end date, but DEFER does not undo a
recall, so it is counted as different, not inverse.

The same-voice verdicts cluster. The fact·other·sign row (72–79) is nearly all
same-voice (6 of 8: JOIN, LEAVE, ALLOW, BAR, RECEIVE, SEND) — the record's
other-directed acts and the world's other-directed acts are one act seen from two
sides. The possible·other·substance row (120–127) is all different (0 of 8) — the
world's possible-other acts are entirely new verbs (BOOK, RELEASE, AGREE, COMPLETE,
ASSIGN, DELEGATE_EVENT, INVOICE, QUOTE), the commercial/contract row the frame half
never had. By batch: 64–71 same 1, 72–79 same 6, 80–87 same 2, 88–95 same 0,
96–103 same 3, 104–111 same 3, 112–119 same 4, 120–127 same 0. The possible row
overall is mostly different (only 6 of 32 same), the fact row more same-voice
(13 of 32 same): rehearsal in the world is a different kind of act than rehearsal
in the record — stagings, packings, trial runs, fetches — while facts in the world
are often the same facts the record books.

Against the existing names: **39 AGREE, 25 FILLS OPEN SLOT, 0 DIFFER, 0 RENAME,
0 SPLIT.** That contrasts sharply with the frame half — especially the substance
row, where six ZAKO names did not fit their positions (MODE_CHANGE, CALIBRATE,
GATE, POWER_CHANGE, ASSIGN_CLASS, RESTORE). The world row's ZAKO names survive
fresh asking. The likely reason: the world names were taken from observed work-acts
(SCHEDULE, PAY, INVOICE, ATTEND, INSPECT), while the frame substance names were
placed by association. Two of the 39 agreements are narrow (RESCHEDULE c=91, a
compound spanning 91+88; COMPLETE c=123, earning is·out only as the discharge of
requirements), and one is strained (QUERY c=94, a question at a to-position, earning
the slot only as the question *about* a quantity).

### (b) What the world half adds to the service-orchestration picture

1. **The received side of every service act.** The frame half is the administrator's
   side: admitting, granting, crediting, disbursing. The world half is the
   recipient's side: being admitted (JOIN vs ADMIT), being allowed (ALLOW vs GRANT),
   being credited (RECEIVE vs CREDIT), being barred (BAR vs REVOKE). A service
   orchestrated from the frame half alone can grant; only the world half says what
   it is like to be granted to — and the two records of one act (JOIN + ADMIT,
   LEAVE + RELEASE) are the two sides the orchestrator must reconcile. A join
   without an admission, or an admission without a join, is a half-record.
2. **The timing flips.** A frame act *is* the record, so its rule can demand the
   record before the act. A world act happens in the world and is recorded after —
   the wave comes before the record (ALLOW, c=76), the trip before the note
   (TRIP, c=101). A world rule that demands the record *before* the act is
   unworkable for acts that happen in the world; the honest rule shape for world
   positions is "record promptly after", not "record before".
3. **Physical rehearsal.** The possible row in the frame is paper plans: NEST,
   DECLARE, REQUEST, BUDGET. The possible row in the world is rehearsal you can
   trip over: STAGE (things set in place on tape marks), PACK (boxes by the door),
   TRY (a press run with no steel in it), FETCH (an apprentice sent to the yard).
   The rehearsal rule holds in both — no possible entry mutates actual membership,
   permission, or books — but the world rehearsals occupy space, which is a
   calculable difference the orchestrator can use: a staging can be seen, a nest
   cannot.
4. **Knowledge as a non-depleting quantity.** LEARN (c=70) takes knowledge in as a
   capability, and TEACH — the knowledge kind under GIVE (c=71) — is a spend that
   does not deplete: the master still has the trick after teaching it. That strains
   TO's conservation: if teaching books −q in the teacher and +q in the learner,
   the books no longer sum to zero. Either TO needs a non-depleting transfer kind,
   or knowledge sits outside the Books. See §5c.6.
5. **The commercial row.** Positions 120–127 (BOOK, RELEASE, AGREE, COMPLETE,
   ASSIGN, DELEGATE_EVENT, INVOICE, QUOTE) are the contract row — bookings,
   agreements, invoices, quotes. The frame half has no commercial verbs at all.
   The world half is where the service meets a customer, and it is the row with
   zero same-voice twins: the customer-facing acts are all new.
6. **Passive endings earn no new verb across F.** EXPIRE (c=85) and LAPSE (c=117)
   are the frame twins' own verbs, in a different voice. The F-flip is not
   uniformly productive: some positions are one event in two voices, and the
   honest answer there is the same verb twice, not a forced synonym. That sharpens
   the EXPIRE/LAPSE question from the frame half — see §5c.4.
7. **Homonyms, where the frame half showed splits.** ADMIT (c=8 and c=108),
   ACCEPT (c=6 and c=110), RELEASE (c=9 and c=121) each span two positions. The
   frame half's pattern was one verb splitting into two acts (AMEND, CALIBRATE);
   the world half's pattern is one word covering two acts. Both patterns are live,
   and the table now has to decide, per word, which it is.
8. **ACK's likely home.** The batch 12–63 open question (§5c.1) gets a candidate
   answer here: ACK acknowledges a receipt, carries a digest, moves no quantity —
   and RECEIVE (c=78) is the world's receipt act. ACK belongs as the sample-phase
   record of RECEIVE (c=78), not at any to-position. CANDIDATE, not decided.

### (c) Positions where the fresh ask forces a re-ask of the frame twin

Six, named explicitly. Each is a case where the world verb contradicts, collides
with, or generalises its frame twin in a way the frame twin cannot absorb without
being re-asked.

1. **c=108 ADMIT forces a re-ask of c=8 ADMIT.** The same word now sits at in·into
   (membership) and at may·into (permission). Is admission one act with two faces —
   admitting a member *is* permitting them — so that the coordinate splits one act
   across two positions? Or are they two homonyms that happen to share a word? If
   one act, "one position, one verb" fails for ADMIT and the admission act needs a
   two-position signature.
2. **c=110 ACCEPT forces a re-ask of c=6 ACCEPT.** ACCEPT now spans the self/other
   line (c=6 self, c=110 other) as well as the sign/substance line. Is accepting one
   act whoever's store it enters? And does that bear on the c=6 split — ACCEPT
   (quantity) vs BIND (named pack)? If ACCEPT is one act across self/other, the
   split's boundary needs re-drawing: is BIND the odd one out, or is ACCEPT?
3. **c=121 RELEASE forces a re-ask of c=9 RELEASE.** RELEASE now covers a membership
   interval closing (c=9) and a thing let go (c=121). One verb or two? The frame
   verdict at c=9 was RELEASE over REMOVE because the position is a membership act;
   the world twin shows the same word doing custody work, which re-opens the
   question the frame batch closed: is RELEASE the membership verb, the custody
   verb, or both?
4. **c=85 EXPIRE and c=117 LAPSE force a re-ask of c=21 EXPIRE vs c=53 LAPSE.**
   Both world twins are same-verb: the F-flip earns no new verb for passive
   endings. If the frame/world flip cannot distinguish EXPIRE from LAPSE, is the
   sign/substance split that produced them (a date passing vs an authority going)
   a real verb split, or one verb in two voices? The merge question from batch
   12–63 (§5c.3) is sharpened, not settled: a corpus entry using either word
   across the S-flip would now settle it.
5. **c=102 LOAD forces a re-ask of c=38 CHARGE.** LOAD generalises: it covers any
   quantity into the work's store, while CHARGE is energy-specific (a battery
   charges). Is CHARGE the general intake into the work's store, with energy as
   its usual kind — or is it energy-only, leaving the general to·into·substance·
   fact·self act unnamed in the frame? The world twin exposes the frame twin's
   narrowness.
6. **c=71 GIVE (TEACH) forces a re-ask of c=7 SPEND.** Teaching is a spend that
   does not deplete: the teacher keeps the knowledge. If TO's conservation is
   definitional (every −q has a paired +q, books sum to zero), a non-depleting
   transfer breaks it — so either SPEND's depletion is not essential to the
   to·out act (and TO needs a depleting/non-depleting distinction), or knowledge
   is not a conserved quantity and TEACH does not belong in TO at all. Note the
   DIGEST already lists TEACH as a variant of SEND (one of the 13 non-position
   verbs), which would place it in SEND's family (c=79), not at c=71 — the two
   placements disagree, and the disagreement is part of the re-ask.

Not forced, but recorded as gaps: c=74 NOTE raises whether the frame row is
missing an un-attested observation verb (the frame has ATTEST but no NOTE); c=91
RESCHEDULE is a compound (91+88) like AMEND, a world-side open item rather than a
frame re-ask; c=101 TRIP is workshop-narrow and may want a broader twin.

---

## Open items carried forward

1. **The six forced re-asks (§5c).** ADMIT (c=8), ACCEPT (c=6), RELEASE (c=9),
   EXPIRE/LAPSE (c=21/c=53), CHARGE (c=38), SPEND (c=7) — each needs its frame
   twin re-asked with the world twin on the table.
2. **ACK's home.** CANDIDATE: the sample-phase record of RECEIVE (c=78). Needs the
   phase question answered before it can be placed.
3. **The homonym/split decision.** ADMIT, ACCEPT, RELEASE each span two positions.
   The table needs a rule: when is one word at two positions a homonym (two acts),
   and when is it one act split across two positions?
4. **The half-record problem.** JOIN without ADMIT, LEAVE without RELEASE, ALLOW
   without GRANT — the same-voice twins are two records of one act. The orchestrator
   needs a rule for which record suffices, and what a half-record means.
5. **Corpus thinness, now total.** No world-half verb appears in the 75-entry corpus.
   Every verdict in this document rests on the coordinate and the earning rule. A
   corpus entry for any world verb — especially JOIN, SEND, PAY, INVOICE, SCHEDULE —
   would test its slot directly.
6. **The three candidate columns** (batch 4–11 §5c) — phase, crossing kinds, roles —
   still named, none adopted. The world half adds one argument for the roles column:
   the person/thing distinction (ATTEND vs INTAKE, DEPART vs RETURN) is carried by
   the verb in the world row, but it is really a fact about the *object role* — a
   roles column would carry it once instead of once per verb.
7. **The 128 are now fully asked.** Positions 0–127 all have fresh proposals. Next
   work is not more asking but the re-asks in §5c, the homonym/split decision, and
   the corpus test — in that order.
