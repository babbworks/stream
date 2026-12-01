# The verb question, afresh — batch of 8: positions 4–11

**Status:** Working document, 2026-11-29. Nothing here is decided. Claims are marked
**stipulated** (a convention we chose), **derived** (forced by what came before),
**strong** (well-supported but not forced), **promising** (newest, least tested), or
**interpretive** (a naming choice, not a derivation). Every fresh proposal is marked
**CANDIDATE** — none is adopted. Sources: `primitives-and-first-four.md` (the method
and the batch 0–3 verdicts), `workspace/your_files/stream-128-positions/stream-128-positions.md`
(the full 128 table), `design/stream/relations-and-matrix.md`, the slot-naming
candidates (`stream-unfolding-lab-prep/08`), and the 75-entry corpus
(`docs/kernel-model/test/corpus.json`) with `model.py`'s ZAKO position map (`POS`).

## A correction to the brief, stated first

The brief described positions 8–11 as "fact→possible (M=1)". That is wrong, and
the document corrects it rather than following it: in the coordinate
`c = 64F + 32S + 16M + 8O + 2R + D`, the M bit is worth 16, so the possible flip
of positions 0–3 is c=16–19, not c=8–11. Positions 8–11 are **fact · other**
(O=1, M=0): the same four relations and directions as 0–3, with the actor
flipped from self to other. This batch therefore tests two things at once: the
first MAY and TO positions (4–7), and the self→other flip of the IN/IS row
(8–11 against their twins 0–3). The possible-flip analysis — are the M=1 twins
the same verb in a rehearsal register, or different verbs (propose, promise,
trial, draft)? — belongs to the next batch, positions 16–19, and is predicted
in §5(b) rather than answered here.

The batch size is now 8, per Morgen's expansion, and the exercise is reframed
as he framed it: **playful** — what human verbs or actions naturally associate
with each position — with the table's purpose stated plainly: **to compose rules
for a system that harnesses these relations to orchestrate the performance of
services.** Each position therefore carries a playful association line and, in
§5(d), a draft orchestration rule.

The earning rule, from note 19 §7, still applies to every proposal: *two cases
alike in every other coordinate must differ in some calculable consequence.
Finding two different verbs is not enough.* Each proposal states the behaviour
that earns it, and a discriminator: a human action and a machine action at that
position.

### Where the ZAKO table stands for this batch

From `model.py`'s `POS` map: c=4 open, c=5 open, c=6 **BIND**, c=7 open, c=8 open,
c=9 **REMOVE**, c=10 **ATTEST**, c=11 **DISPUTE**. Four of the eight slots are
open — the ZAKO table has nothing to say about them, which is exactly where
asking afresh does its most useful work. The MAY positions are the most
striking gap: the corpus's permission acts (GRANT, 2 entries) all sit at c=12,
the *other* row — the system has never recorded a self-directed permission.
Corpus counts in this batch: GRANT 2 entries, BIND 2 entries, REVOKE 0, REMOVE
0, ATTEST 0, DISPUTE 0.

---

## Position 4 — c = 4 · frame · sign · fact · self · may · into

**In words:** a fact, about the record, stated as a sign, by the recorder about
its own boundary — a permission *coming into being inside* one's own boundary.

**Fresh proposal: AUTHORISE.** The behaviour that earns it: a permission
interval opens inside the boundary, granted by the boundary's own authority —
the boundary permits itself to do something. A human action: a workshop lead
signing the workshop's own mandate — "we may take on this kind of job" — the
permission is granted by the same body it binds. A machine action: a log's
genesis root granting itself record rights — the seed's root is exactly this
shape: the authority that authorises itself, from which every later grant
descends.

**Comparison with the existing name:** OPEN SLOT — no ZAKO verb, no candidate
in file 08 at this coordinate (DELEGATE is other, REQUEST and CONDITION are
possible). The fresh proposal fills an empty cell. The nearest neighbour that
would split it is **PERMIT**: a standing allowance — the boundary's own rule
that something is allowed — as against AUTHORISE, the *act* of granting. The
difference is calculable: AUTHORISE creates a permission interval with a
granter, a grantee, a scope and a beginning; PERMIT states a standing rule
with no interval and no granter. AUTHORISE earns the slot because the
position is an *act* (may · into is a crossing into permission), not a state.
PERMIT, if it earns anything, earns a rule slot, not this one.

**Playful association:** a person writing themselves a permission slip — or a
club voting to allow itself to meet. The scene is self-government: the same
hands that write the rule are the hands it binds.

**Discriminator:** a lead signing their own workshop's mandate (AUTHORISE —
an interval opens, with a granter and a scope) vs a lead granting a build host
the right to record (GRANT, c=12 — the granter and the grantee are different
parties). A machine's genesis root authorising itself vs the same root
authorising a host. Same shape of act, different parties — and the guard
differs: self-authorisation needs a root; other-granting needs a root *and* a
grantee within the root's scope.

## Position 5 — c = 5 · frame · sign · fact · self · may · out of

**In words:** a fact, about the record, stated as a sign, by the recorder about
its own boundary — a permission *leaving* one's own boundary.

**Fresh proposal: SURRENDER.** The behaviour that earns it: a permission the
boundary held is given up from the inside — the holder returns it, the
interval closes, and the permission is no longer held. A human action: a
member handing back the keys to the workshop at the end of the day — the keys
were theirs to hold, and they return them; nothing is taken from them. A
machine action: an agent relinquishing a lease it held — the lease interval
closes by the holder's act, recorded with the lease's address.

**Comparison with the existing name:** OPEN SLOT — no ZAKO verb here. The
neighbour is **REVOKE** (ZAKO, c=13, the other row): revocation is done *by*
the granter *to* another — a manager cancelling someone's access. SURRENDER
is done *by* the holder *to* the granter. The difference is calculable: in a
revocation the granter's authority is exercised against the holder; in a
surrender the holder's will closes the interval, and the granter merely
records it. The passive neighbour is **LAPSE**: a permission expiring on its
own, with no actor at all — and the table already places that reading
elsewhere, since EXPIRE sits at c=21 (possible · self · may · out of). The
pattern is neat and worth recording: the fact row holds the *active* ending
(SURRENDER), the possible row holds the *passive* ending (EXPIRE). If a
corpus entry ever shows a self-permission ending with no actor and no
surrender, LAPSE would split this slot; until then, SURRENDER earns it.

**Playful association:** handing back the keys. The scene is the end of the
day: the workshop is locked, the keys are on the hook, and nobody had to ask
for them back.

**Discriminator:** a member handing back their keys (SURRENDER — the holder
closes the interval) vs a manager cancelling their access (REVOKE, c=13 —
the granter closes it against the holder) vs a key-card expiring at midnight
(LAPSE/EXPIRE, c=21 — nobody closes anything). A machine relinquishing a
lease vs a root revoking a host's grant vs a grant's validity window simply
ending. Three endings, three actors — or none.

## Position 6 — c = 6 · frame · sign · fact · self · to · into

**In words:** a fact, about the record, stated as a sign, by the recorder about
its own boundary — a conserved quantity *entering* one's own boundary.

**Fresh proposal: ACCEPT.** The behaviour that earns it: a quantity offered
from outside is taken inside, and the Books record +q in the boundary's book
— the taking is booked, not merely done. A human action: a warehouse worker
signing for a delivery and wheeling it inside — the signature is the booking,
the wheeling is the movement, and the stock book gains the quantity. A
machine action: a node accepting a metered energy delivery into its own
account — the meter reading is the evidence, the book gains the amount.

**Comparison with the existing name:** AGREE IN BEHAVIOUR, DIFFER IN NAME —
with a split flagged. The slot holds **BIND** (ZAKO), and the corpus's two
BIND entries bind a *pack* into the log by name and hash
(`BIND log {"name":"si-units@1","pack":"sha256:42ce…"}`) — a named bundle
fastened to the log, verifiable against its hash. BIND names the *fastening*:
the thing is now part of the boundary, not merely inside it. ACCEPT names the
*booking*: the quantity is taken and the Books record it. The difference is
calculable: ACCEPT's effect is a Book delta (+q in a named book); BIND's
effect is a membership plus a hash binding (the pack's identity is now
verifiable against the log). BIND's corpus behaviour is about a *named pack*,
not a quantity — which suggests the slot holds two verbs, one per operand: a
quantity taken in (ACCEPT) and a named bundle fastened in (BIND). The honest
verdict is therefore a split-in-waiting: ACCEPT earns the quantity reading,
BIND keeps the fastening reading, and a future corpus entry will decide
whether they are one act or two — a BIND of an unmeasured quantity, or an
ACCEPT of a hash-named pack, would settle it.

**Playful association:** a librarian accessioning a new book — stamping it
(BIND: now verifiably part of this library) and shelving it (ACCEPT: now
counted in this library's stock) are two moments of one arrival, and the
librarian does both without thinking of them as two acts.

**Discriminator:** signing for a delivery and booking it into stock (ACCEPT —
the Books move) vs bolting a plaque to the wall (BIND — an identity is
fastened, no quantity moves). A machine accepting an energy delivery into its
account vs a machine binding a content pack into its log by hash. Same
direction, same boundary — different operand, different evidence.

## Position 7 — c = 7 · frame · sign · fact · self · to · out of

**In words:** a fact, about the record, stated as a sign, by the recorder about
its own boundary — a conserved quantity *leaving* one's own boundary.

**Fresh proposal: SPEND.** The behaviour that earns it: a quantity leaves the
boundary for a named purpose, with a recipient or destination recorded, and
the Books record −q — the spending is booked, the balance falls, and the
quantity is now somewhere else. A human action: a shopkeeper handing change
across the counter — the till loses the amount, the customer gains it, and
the till roll records it. A machine action: a node drawing energy from its own
battery to do work — the battery book falls by the amount drawn, the work
account gains it.

**Comparison with the existing name:** OPEN SLOT — no ZAKO verb here. The
file-08 neighbour is **CONSUME** (to · out of · fact): a quantity leaving the
conserved system entirely — used up, with an explicit sink, not a
disappearance (fuel burned, material consumed in a job). SPEND and CONSUME
split the slot by destination: SPEND's quantity leaves *to a recipient*
(the customer, the work account — the paired +q exists somewhere); CONSUME's
quantity leaves *to a sink* (burned, used up — the paired +q is in the sink
account, which is the system's way of saying "gone, accounted for"). The
difference is calculable: a SPEND has a recipient boundary that can be named
and audited; a CONSUME has a sink account that exists precisely to close the
books on destruction. SPEND earns the primary reading because the position is
a *transfer* (to · out of, a directed quantity with two ends); CONSUME is
the degenerate transfer where the far end is a sink. Both are live candidates
for this slot, and the kind decides which one a given entry is — which is
itself a useful rule for the orchestrator: every to-out entry must name its
far end, recipient or sink.

**Playful association:** a courier leaving the depot with a parcel — or a
shopkeeper handing over change. The scene is the threshold: something that
was inside is now outside, and someone is counting.

**Discriminator:** paying cash from the till to a customer (SPEND — the
customer is the far end, auditable) vs burning fuel in a job (CONSUME — the
sink is the far end, and the books close on destruction). A machine drawing
its battery down to do work (SPEND — the work account gains it) vs a machine
venting heat (CONSUME — the sink account takes it). The test is always: can
you name the far end as a boundary, or only as a sink?

## Position 8 — c = 8 · frame · sign · fact · other · in · into

**In words:** a fact, about the record, stated as a sign, by the recorder about
another's boundary — something of another's *entering* a boundary of the
record. The self-twin is c=0 (OPEN).

**Fresh proposal: ADMIT.** The behaviour that earns it: a member enters a
boundary *by decision of the boundary* — admission as an act, distinct from a
thing merely moving in. Guard: the admitter may admit. Effect: membership
begins; interval rules apply. A human action: a doorkeeper checking a list
and letting a visitor in — the visitor does not merely walk in; someone with
the authority to admit decides, and the decision is recorded. A machine
action: a gate admitting a task into its queue — the queue's owner decides,
the task's membership in the queue begins, and the admission is logged.

**Comparison with the existing name:** OPEN SLOT — no ZAKO verb here. File 08
places ADMIT at in · into · fact · self/frame, which is this coordinate
family (the boundary is the recorder's own, the entrant is another). The
nearest neighbour is **JOIN** (ZAKO, c=72, world · sign · fact · other ·
in · into): JOIN is the same act seen from the *world* side and from the
*joiner's* side — the joiner joins. ADMIT is the same act seen from the
*frame* side and from the *boundary's* side — the boundary admits. The
difference is calculable: JOIN's effect is recorded by the joiner (the
joiner states their own membership); ADMIT's effect is recorded by the
boundary (the boundary states that it admitted). In a service system that
difference is the difference between self-service and gatekeeping, and it is
exactly the distinction the orchestrator needs: a member who joins needs no
admission; a member who is admitted needs a doorkeeper with the authority to
admit.

**Playful association:** the doorkeeper. The scene is a door with a list:
someone stands at it, checks a name, and opens it — or doesn't. Every
service has a doorkeeper somewhere, even when the door is a queue and the
doorkeeper is a program.

**Discriminator:** a visitor walking in unannounced (ENTER — no admission
act, no decision recorded) vs a doorkeeper checking a list and letting them in
(ADMIT — a decision, a decider, a record). A task arriving in a queue by
itself vs a gate admitting a task into its queue. The test is always: who
decided, and where is the decision recorded?

## Position 9 — c = 9 · frame · sign · fact · other · in · out of

**In words:** a fact, about the record, stated as a sign, by the recorder about
another's boundary — something of another's *leaving* a boundary of the
record. The self-twin is c=1 (SEAL/COMMIT).

**Fresh proposal: RELEASE.** The behaviour that earns it: a membership ends
by release — the interval closes, with an end record, and the member is no
longer inside, but the interval is not deleted. A human action: a member
leaving a project with their access closed — the project records that their
membership ended on a date, and the record of their having been a member
remains. A machine action: a task released from a queue — the queue records
the release, the task's membership interval closes, and the task itself is
untouched.

**Comparison with the existing name:** DIFFER IN NAME, with the behaviour
partly shared. The slot holds **REMOVE** (ZAKO), and there are no corpus
entries for it — no behavioural evidence either way. REMOVE names the
*extraction*: a thing taken out (a book taken off a shelf, a component pulled
from an assembly). RELEASE names the *membership ending*: an interval closed,
not deleted (a member leaving a project, a task leaving a queue). The
difference is calculable: REMOVE's effect is a thing no longer present, with
no interval to close; RELEASE's effect is a membership interval with an end
date, the member's history preserved. File 08's RELEASE candidate is exactly
this: "the inverse of ADMIT that is *not* assumed — membership ends by
release, with the interval closed (not deleted)." The fresh analysis agrees
with file 08 against the ZAKO name: the position is a membership act (in ·
out of · other, the mirror of ADMIT at c=8), and its verb should name the
interval closing, not the extraction. What would settle it: a corpus REMOVE
entry. If it shows a member's interval closing, REMOVE and RELEASE are the
same slot with two names; if it shows a thing extracted, they split — REMOVE
keeps the extraction, RELEASE keeps the membership ending.

**Playful association:** a host seeing a guest to the door — not throwing them
out, but ending the visit properly, with the guest's name struck from the
evening's list and the visit remembered.

**Discriminator:** taking a book off a shelf (REMOVE — a thing moved, no
interval) vs ending someone's membership in a project (RELEASE — an interval
closed, history kept). A machine pulling a component from an assembly vs a
machine releasing a task from its queue. The test is always: is there an
interval to close, or only a thing to move?

## Position 10 — c = 10 · frame · sign · fact · other · is · into

**In words:** a fact, about the record, stated as a sign, by the recorder about
another's boundary — a property or value *asserted into* the Register, about
something of another's. The self-twin is c=2 (CREATE).

**Fresh proposal: ATTEST.** The behaviour that earns it: a claim about
another's property is entered into the Register, attributed to the attester,
with evidence — the claim is not the recorder's own, and it carries its
provenance on its face. A human action: a reviewer attesting a measurement —
"I measured this weld, here is the reading, here is my name" — the claim
enters the book with its evidence attached. A machine action: an agent
attesting a peer's output — the attestation cites the output's address and
the evidence, and the Register records who attested it.

**Comparison with the existing name:** AGREE. The slot holds **ATTEST**
(ZAKO), and file 08 places it at exactly this coordinate ("an attributed
claim about another's property, with evidence — distinct from a self-claim").
The fresh analysis lands on the same verb for the same reason: the position
is precisely "a property asserted into the Register about another," and the
act that earns it is attestation — a claim with an attester and evidence. The
nearest neighbour that would split it is **DECLARE** (file 08: a claim about a
future state, stated as a possibility) — but DECLARE is possible, not fact,
so it belongs to the possible row (c=18), not here. The other neighbour is
**CERTIFY**, which names the same act from the institution's point of view
(the institution certifies) rather than the attester's (the attester
attests) — same calculable consequence, so the same slot, and ATTEST is the
better name because the act is the attesting, not the institution.

**Playful association:** a witness signing an affidavit — or a notary
stamping a document. The scene is a desk with a stamp: someone else's fact
becomes a recorded fact because a named person stood behind it with evidence.

**Discriminator:** writing your own name into the membership book (CREATE,
c=2 — a self-claim, no evidence needed beyond the act) vs attesting another's
measurement (ATTEST, c=10 — an other-claim, evidence required, attester
named). A machine creating an actor record vs a machine attesting a peer's
output. The guard differs too: CREATE requires that no entry with that
identity already exists; ATTEST requires evidence and a distinct attester.

## Position 11 — c = 11 · frame · sign · fact · other · is · out of

**In words:** a fact, about the record, stated as a sign, by the recorder about
another's boundary — a property or value *leaving* the Register's current
standing, about something of another's. The self-twin is c=3
(SUPERSEDE/WITHDRAW).

**Fresh proposal: DISPUTE.** The behaviour that earns it: a claim about
another is challenged — it leaves unquestioned standing, marked disputed,
without being erased, and its standing is suspended pending resolution. A
human action: disputing a charge on a bill — the charge stays on the bill,
flagged, and is not paid until the dispute is resolved. A machine action: an
agent flagging a peer's output as suspect — the output stays in the record,
marked disputed, and no downstream act may rely on it until the flag clears.

**Comparison with the existing name:** AGREE. The slot holds **DISPUTE**
(ZAKO), and there are no corpus entries for it — but the fresh analysis lands
on the same verb for a reason the corpus cannot yet test: the position is the
other-row mirror of c=3, and where the self-row *supersedes* (replaces a
claim of one's own), the other-row *disputes* (challenges a claim of
another's without replacing it — you cannot replace what is not yours to
assert). The pair ATTEST (c=10, into) / DISPUTE (c=11, out) mirrors the
self-row pair CREATE (c=2, into) / SUPERSEDE (c=3, out), but with a
different flavour: self-row acts replace, other-row acts challenge. The
nearest neighbour that would split it is **CONTEST**, which names the same
act in a legal register — same calculable consequence (a flag, a challenger,
a reason, a suspension of standing), so the same slot, and DISPUTE is the
better name because it is the everyday word. What would test the slot: a
corpus DISPUTE entry. If one appears and it *replaces* the disputed claim
rather than flagging it, the slot is SUPERSEDE's other-row twin and DISPUTE
is the wrong name; if it flags without replacing, DISPUTE is confirmed.

**Playful association:** a heckler in the gallery — or a customer disputing a
bill at the till. The scene is a raised hand: "that is not right," said out
loud, in the record, by someone who did not make the claim.

**Discriminator:** correcting your own ledger entry (SUPERSEDE, c=3 — the old
text is struck through, the new text stands beside it, both visible) vs
disputing someone else's charge (DISPUTE, c=11 — the charge is flagged, nothing
replaces it, and it is not paid until resolved). A machine amending a task
with a `ref` to the earlier entry vs a machine flagging a peer's output as
suspect. The first needs a successor; the second needs a challenger and a
reason.

### Batch summary

| c | Position | Existing name | Fresh proposal | Verdict |
|---|---|---|---|---|
| 4 | frame · sign · fact · self · may · into | — (open) | AUTHORISE | FILLS OPEN SLOT — self-permission, the root act |
| 5 | frame · sign · fact · self · may · out of | — (open) | SURRENDER | FILLS OPEN SLOT — the holder closes the interval; REVOKE (c=13) is the granter's act |
| 6 | frame · sign · fact · self · to · into | BIND (ZAKO) | ACCEPT | AGREE IN BEHAVIOUR, DIFFER IN NAME — with a split flagged (quantity vs named pack) |
| 7 | frame · sign · fact · self · to · out of | — (open) | SPEND | FILLS OPEN SLOT — transfer to a recipient; CONSUME is the sink twin |
| 8 | frame · sign · fact · other · in · into | — (open) | ADMIT | FILLS OPEN SLOT — the boundary admits; JOIN (c=72) is the joiner's side |
| 9 | frame · sign · fact · other · in · out of | REMOVE (ZAKO) | RELEASE | DIFFER — extraction vs interval closing; no corpus evidence either way |
| 10 | frame · sign · fact · other · is · into | ATTEST (ZAKO) | ATTEST | AGREE |
| 11 | frame · sign · fact · other · is · out of | DISPUTE (ZAKO) | DISPUTE | AGREE |

Four of eight fill open slots, two agree cleanly, one renames with a split
flagged, one differs. The pattern from batch 0–3 holds: asking afresh keeps
finding structure the table alone does not state — here, the self/other split
between constitutive acts (0–3) and relational acts (8–11), and the empty
self-permission row.

---

## 5. Synthesis

### (a) MAY and TO as service-orchestration verbs

Read together, the eight positions say what a service *is*, in this system.
MAY is the gatekeeping half: AUTHORISE, SURRENDER, GRANT, REVOKE, DELEGATE,
REQUEST, REFUSE — permission as a service act, an interval with a granter, a
grantee, a scope and an end. TO is the moving half: ACCEPT, SPEND, BIND,
ALLOCATE, EXCHANGE, SETTLE, PAY — conservation as the service's accounting,
every movement a booked delta with two ends. A service, on this reading, is a
**permissioned movement**: nothing moves without a MAY, and every movement is
a TO booked in the Books. The two halves meet at the guard: a TO act is
allowed only if a MAY act permits it, and the MAY act's scope names the TO
acts it covers. That is the shape of an orchestration rule — not "the system
does X" but "the system does X only when a permission of kind Y is live, and
records the movement in book Z."

The gap is as informative as the pattern: the self-row MAY slots (4, 5) are
empty in the corpus, and the only recorded permission acts are other-directed
(GRANT at c=12). The system's own self-permission — the root authorising
itself, the boundary permitting itself — is assumed and never recorded. For a
service orchestrator that is a live question, not a detail: who authorises the
authoriser, and where is that authorisation recorded? The root act (c=4) is
the answer's address.

### (b) The self→other flip: constitutive vs relational

Positions 8–11 mirror 0–3 with one bit flipped (O: self→other), and the verbs
change character, not just actor:

| Self (0–3) | Other (8–11) | What changes |
|---|---|---|
| OPEN — creates a boundary with its first member | ADMIT — a boundary admits another | creating → gatekeeping |
| SEAL — closes a boundary's contents | RELEASE — closes a membership interval | closing a thing → closing a relation |
| CREATE — brings a new identity into the Register | ATTEST — asserts a claim about another, with evidence | asserting one's own → vouching for another's |
| SUPERSEDE — replaces a claim of one's own | DISPUTE — challenges a claim of another's without replacing it | replacing → flagging |

The self-row verbs are **constitutive**: the recorder constitutes its own
boundary and its own Register. The other-row verbs are **relational**: the
recorder deals with another party, and every act carries its provenance — a
decider, an attester, a challenger, evidence. That is a useful rule for the
orchestrator: self-acts need no evidence beyond the act; other-acts always
carry a witness.

The possible-flip (M=1, positions 16–19) is still to come, and the pattern
above predicts its shape: if the self→other flip changes constitutive to
relational, the fact→possible flip should change *performance* to *rehearsal*.
The candidates already waiting in file 08 fit that prediction — NEST (a
proposed containment), DECLARE (a claim about a future state), REQUEST (a
recorded ask, not a grant), CONDITION (a grant with a condition), RESERVE (a
planned transfer). The prediction to test in the next batch: the possible
twins are the same verbs in a rehearsal register — propose, promise, trial,
draft — and the test is whether a possible entry can ever *mutate* actual
membership, permission, or books. If it cannot, the rehearsal reading is
confirmed; if it can, the fact/possible line is not a line at all.

### (c) Other system elements worth including as the table grows

Morgen invited this: the 128 positions are built from frame, sign, fact,
self, relation and direction — but the derivation has more elements, and the
table's purpose (orchestration rules) may want them as columns. Three
candidates, named without adopting them:

1. **Phase as a register (step 10: instant / begin / end / sample).** What it
   would add: a verb's phase changes its meaning — OPEN at end phase is
   CLOSE; a sample of ATTEST is VERIFY. A service rule needs to say not only
   *what* act, but *when in its life* the act is: beginning a service, ending
   one, sampling one. Without phase, the table can name acts but cannot name
   their lifecycle. Cost: 128 × 4 = 512 rows, and the phase names are
   themselves interpretive (the 13 non-position verbs live here).
2. **The five crossing kinds (step 11: sensing, actuating, realising,
   anticipating, recording).** What it would add: the act's *mode* — is this
   act observing, doing, making-real, foreseeing, or recording? A service
   orchestrator needs to know whether an act changes the world (actuating),
   changes the record (recording), or changes a possibility into a fact
   (realising). Without the crossing kind, the table cannot distinguish a
   measurement from a movement. Cost: the five kinds are a list, not a
   derivation (see the primitives document §3) — adding them as a column
   imports that un-derived list into the table's foundation.
3. **The four roles (step 12: subject, object, kind, measure).** What it
   would add: the act's *arguments* — who does it, to what, of what kind,
   how much. A service rule is not complete until it can say "the *subject*
   may do *this kind* of act to the *object* up to *this measure*." The roles
   are the grammar of the rule; without them the table is a dictionary of
   verbs with no way to write a sentence. Cost: the roles' connection to the
   crossings is the unclosed 11→12 gap (four conditions, primitives
   document §3) — the column would inherit that gap.

Each of the three is worth a column only if the table's purpose stays in
view: the orchestrator needs phase for lifecycle, crossings for mode, roles
for arguments. A fourth candidate, deliberately *not* recommended: Books/kind
as the measured thing — it is already inside the roles (kind and measure),
and adding it separately would double-count.

### (d) The emerging rule shape — one draft rule per position

The table starts to read as orchestration rules, not just a dictionary, when
each position carries a rule of the form "when X is in state Y, the system
may/has to do Z":

- **c=4 AUTHORISE:** when a boundary has no live permission for an act it
  needs to perform, the boundary's own root may authorise itself — and that
  authorisation must be recorded, with its scope, before any act under it is
  performed.
- **c=5 SURRENDER:** when a holder no longer needs a permission it holds,
  the holder may surrender it — the interval closes by the holder's act, the
  granter records the close, and no act under that permission may be
  performed after the surrender is recorded.
- **c=6 ACCEPT:** when a conserved quantity is offered to a boundary, the
  boundary may accept it — and the acceptance must book +q in the named book,
  with the source and the amount as evidence, before the quantity is treated
  as held.
- **c=7 SPEND:** when a boundary spends a conserved quantity, the system has
  to book −q in the spending boundary's book and name the far end — a
  recipient boundary, or a sink account — and the spend is refused if the
  balance does not cover it.
- **c=8 ADMIT:** when another seeks membership in a boundary, the boundary
  may admit them — and the admission must record the admitter, the admitted,
  and the interval's beginning; membership without an admission record is
  invalid.
- **c=9 RELEASE:** when a membership ends, the system has to close the
  interval with an end record — the member is no longer inside, the interval
  is not deleted, and no act may be performed under that membership after the
  release is recorded.
- **c=10 ATTEST:** when a claim about another is asserted into the Register,
  the system has to record the attester and the evidence with the claim — an
  unattributed claim about another is invalid.
- **c=11 DISPUTE:** when a claim about another is disputed, the system has to
  mark it disputed with the challenger and the reason — and no downstream act
  may rely on a disputed claim until the flag clears.

---

## Open items carried forward

1. **The possible-flip batch (16–19).** Positions 16–19 are the M=1 twins of
   0–3; the prediction (§5b) is rehearsal-register verbs. Test: can a possible
   entry mutate actual membership, permission, or books? If not, the
   rehearsal reading is confirmed.
2. **The MAY other-row (12–15).** GRANT (c=12, corpus-backed), REVOKE (c=13),
   and the open slots c=14 (to·into·other) and c=15 (to·out·other, ACK sits
   at 0x0F — note ACK is a *to* position in the ZAKO map, which deserves its
   own fresh question: is acknowledging a receipt really a conserved-quantity
   act?). Next batch of 8 is naturally 12–19.
3. **BIND's split (c=6).** ACCEPT (quantity) vs BIND (named pack): a corpus
   entry binding an unmeasured quantity, or accepting a hash-named pack,
   would settle whether they are one act or two.
4. **REMOVE vs RELEASE (c=9).** No corpus evidence either way; a REMOVE entry
   showing an interval closing would merge them, one showing an extraction
   would split them.
5. **The empty self-permission row.** The root's self-authorisation (c=4) is
   assumed, never recorded. For the orchestrator, the question stands: who
   authorises the authoriser, and where is it recorded?
6. **The three candidate columns (§5c).** Phase, crossing kinds, roles — each
   named, none adopted. The decision is whether the table grows columns or
   stays a 128-row dictionary with the rest carried elsewhere.
