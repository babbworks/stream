# STREAM v0.1b: how the whole system works

**Lab:** `2026-11-30-v0-1b-direction-claude` · **Date:** 2026-12-01 · **Status:** working draft; explains the direction in `master-design-note.md`, which nothing here overrides.

This is the plain-language account. `design-rationale.md` explains why each choice was made, and `mathematics.md` sets out the formal model.

---

## 1. What STREAM is

STREAM is a way of keeping a record that services, people and agents can all write to and trust. Everything that happens is written as a line in a **log**. Nothing is ever changed or deleted. Balances, boards, permissions and timelines are not stored anywhere; they are **worked out** from the log by reading it from the start.

Applications built on STREAM (a ledger, a task board, an inventory, a permissions screen, a notification feed) are different ways of reading the same log.

---

## 2. The parts

| Part | What it is |
|---|---|
| **Log** | An append-only file of lines, split into sealed segments. Each seal is a hash of the segment, chained to the previous one. |
| **Line (entry)** | One recorded act or report: a short header plus a body naming the things involved. |
| **Kernel** | A fixed description of how lines are read: the meaning of each header bit, the checks, and the effects. Its hash is its identity, and every log names it in its first line. |
| **Reader** | The program that reads the log line by line and keeps the current state. Writing a line and reading it back go through the same steps. |
| **State** | What the reader knows so far: things and their owners, memberships, property values, permissions, book balances, open items. |
| **Packs** | Optional bundles of shared vocabulary (units, kinds, verb labels) and policies, adopted by one line each. |
| **Views** | What applications show: balances, boards, notifications, drift between what was set and what was seen. |

---

## 3. Four kinds of relationship

Every line changes one of four kinds of relationship:

| Relation | What it records | Examples |
|---|---|---|
| **in** | membership: something is inside a boundary | a task on a board, a device on a host, an invoice tagged "urgent" |
| **is** | the value of a property | a status, a setting, a price, a measured temperature |
| **may** | a permission | who may record, approve, spend or use something |
| **to** | a quantity moving between books | a payment, a stock movement, energy used |

---

## 4. The six questions every line answers

A line's **position** is the answer to six questions. Each has exactly two answers, except "which relation", which has four.

| Question | Answers |
|---|---|
| Does the line **perform** the act, or **report** something seen outside? | enact / observe |
| Is the thing a **record** or a **resource**? | record / resource |
| Is it **committed**, or **pending** until a later line settles it? | fact / possible |
| Is the affected party **the one acting**, or **someone else**? | self / other |
| Which **relation**? | in / is / may / to |
| Does it **establish** something, or **undo** an earlier line? | into / out of |

Together these give 128 positions. A fifth detail, the **phase**, says how the act sits in time. It answers two more questions: does this line *open* a span of time, and does it *close* one?

| | doesn't close | closes |
|---|---|---|
| **doesn't open** | sample (a reading inside something ongoing) | end |
| **opens** | begin | instant (a complete act at one point) |

The 128 positions are what get verb names. Phase is like a verb's tense: the same verb started, completed, or read in progress. So 128 positions × 4 phases = 512 ways a line can be typed. Every relation can use every phase: even a permission can take time to take effect (begin, end) or be read from an outside system (sample). How long a permission lasts is not a phase; it is the permission's validity, and a one-off permission is one that can be used once.

In the header, the position takes one byte and the phase rides in a second byte, together with which roles are present and whether the value is an estimate. Two bytes say *what* happened and *how the record is shaped*.

**All six answers are written in the line's header**, with the phase. Three of them (committed or pending, relation, establish or undo) are simply read. **The other three can also be worked out by the reader, and are checked against what's written:**

- **perform or report:** does the line name a source (a sensor, a bank statement, a registry)? If so, it reports.
- **record or resource:** what kind of thing is it? The kind's class was fixed when the kind first appeared.
- **self or other:** who owns the affected thing, and is that the party acting?

A line whose written answers disagree with what the reader works out is refused. So the meaning of a line can't contradict what the log already knows, and a tool can still filter lines by any answer from the header alone, without the reader's state. (A compact form that leaves those three out of the header exists for links where every reader keeps state.)

---

## 5. How a line is read

1. Check the bytes are in canonical form and the segment's seal chain holds.
2. Read the header.
3. **Resolve every name** the line mentions: look up each thing in the reader's state. Anything never seen before is **born** here, owned by whoever is acting.
4. Work out the three remaining answers and assemble the position.
5. If the line undoes or settles an earlier line, check the link fits (§7).
6. Run the **guards**: the checks that must all pass for the line to be accepted.
7. Apply the **effect**: update memberships, values, permissions or balances.
8. Commit. If anything failed, record a refusal instead, with the reason, and nothing is born.

---

## 5b. Four operations underneath the four relations

Each relation is the effect of one basic operation, and each operation obeys one rule that the reader checks:

| Relation | Operation | Its rule |
|---|---|---|
| in | **enclose**: put something inside a boundary | inside of inside is inside; nothing is inside itself; a resource is in one place |
| is | **call**: give a thing a value under a name | giving the same value twice changes nothing |
| to | **cross**: move an amount from one side to the other | crossing back undoes it; what leaves one side enters the other |
| may | **apply the log's own rules to its later lines** | permissions are exactly what can be traced back to a root |

They build on each other in that order, starting from GENESIS, which draws the log's boundary. That boundary's outside is where `outside:EUR` lives: bringing a holding into the log is a crossing of the log's own boundary.

Reports from outside (lines with a source) are kept apart from what the log itself enacts. A view can compare the two: that comparison is **drift**.

## 6. Guards

A guard is a yes/no check. A line is accepted only if every guard passes. Examples:

- A report must name its source.
- A resource can be in only one place at a time, and its books never go negative.
- To undo something, it must still be in force, and not already undone.
- If the affected thing belongs to someone else, the actor must hold a permission (a grant, or for a payment taken from someone else's book, a mandate).
- If an agent writes on someone's behalf, it needs a grant to do so.
- Every policy adopted through a pack must hold. A pack can add checks but can never remove one.

A refused line is still recorded, as a refusal receipt. Asking again with the same line gets the same answer.

---

## 7. Lines that refer to earlier lines

There are two kinds of pointing back, like the difference in a paper ledger between a **correcting entry** ("reverses entry 12") and a **supporting document** ("see bank statement, page 4").

**Continuing the same act.**

Two kinds of line continue an earlier act:

- **An undo** reverses what an earlier line established: leave a group, withdraw a value, revoke a permission, reverse a payment. It has the same position as the original with only the establish/undo answer flipped.
- **A settlement** completes a pending line: a request answered, a hold posted, an offer accepted. It has the same position with "pending" changed to "committed". If the other party records it, the self/other answer also flips, because it is now written from their side.

Each pending line can be settled once, and each established line can be undone once.

**Based on another act.** A line can also say it is a new act that rests on an earlier one:

- **recorded from:** accepting a bank-statement or meter line into the log's own books (each statement line can be booked into an account only once);
- **outcome of:** what happened after a command was sent;
- **forecast from:** a forecast built from earlier facts;
- **realises:** a pending line completed, with the observation that shows it happened.

These don't have to mirror the earlier line. Accepting a *reported* line produces an *enacted* one, which a correcting entry could never do, and one earlier line can support many later ones. Each kind has its own short list of requirements. A pending line can also simply be **closed**: withdrawn, declined or timed out. That leaves nothing behind except the record that it closed.

---

## 8. Money and other quantities

- **One line per transfer.** It names the book the quantity leaves, the book it enters, the amount and the unit. The reader posts both sides, so every transfer balances by its form.
- **Units** are written the way people write them, `120 EUR`, `€120`, `5 kg`, and a new unit symbol is born the first time it is used.
- **Holdings brought into the log** ("this account holds 500 EUR") are a transfer from a book named `outside:EUR`, which stands for everything beyond the log.
- **Holds:** a pending transfer reserves the amount. Posting it later cites the hold; voiding it or letting it time out releases the reservation.
- **Push and pull:** sending from your own book needs nothing more. Taking from someone else's book needs their mandate.
- **Issuing:** only a book declared as an issuer can create a quantity of a record unit (credits, points). Resource units (kWh, kg) can never be issued; they can only enter from outside.

---

## 9. Starting a log

A log needs exactly two lines to begin:

1. **Preamble:** names the kernel by its hash.
2. **GENESIS:** names the log, its root principals, its clock and timezone, and its **setup policies**. The roots are trusted because they are named here; that trust comes from outside the log.

After that, a root can simply start writing. Names are born as they are mentioned. Further setup is only needed for what the use requires: other writers (a grant each), acting on behalf of others (a grant), taking payments (mandates), issuing credits (an issuer book), shared vocabulary (packs).

**Setup policies** decide how strict the log is: whether names can be born by first mention or must be declared first, whether ownership can be given away without acceptance, and so on. Packs can make a log stricter later, never looser.

Optionally, for audit, a log can begin with a printout of every step the reader took to start up. It is off by default, because that printout follows entirely from the kernel hash in line 1.

---

## 10. Ownership given to someone else

When a line creates something for someone other than the actor, the actor may lose control of it at once. A log can treat this four ways: assign it outright (needs the new owner's prior grant); offer it and wait for acceptance; assign it but keep some rights; or assign it under a standing agreement. Which one applies when nothing was agreed is a setup policy.

---

## 11. What applications see

| View | Worked out from |
|---|---|
| **Balances** | every transfer, with holds shown separately |
| **Boards and groups** | memberships open at a point in time |
| **Settings and status** | the latest value of each property |
| **Drift** | a value that was set compared with the value last reported from outside |
| **Permissions** | grants in force, traced back to a root |
| **Notifications** | lines that affect something of yours that you didn't write: done to yours; awaiting your response; undone; your request answered; reported from outside |
| **Timelines** | phases: begin and end of activities, samples of signals |

---

## 12. A short worked log

```
1  preamble          kernel = sha256:…
2  GENESIS           log: shop · roots: actor:owner · clock: ntp · tz: UTC · policies: default
3  to   from outside:EUR    to book:till       500 EUR            opening float (book:till born, owned by actor:owner)
4  in   member mug-01       boundary shelf:A   at: shop-floor     the mug is placed; born as an item (a resource: one place at a time)
5  is   subject mug-01      property price     12 EUR             a price is set on the same mug
6  may  holder agent:till-bot  action: record sales  for actor:owner   the till agent may record sales for the owner
7  to   from book:till      to book:supplier   pending, 200 EUR   a hold for a supplier payment
8  to   from book:till      to book:supplier   200 EUR, cites 7   the hold is posted
9  to   reverses 8                                                  a mistaken payment is reversed
```

Reading line 8: committed, relation `to`, establish; performed, not reported; EUR is a record unit; book:till is the owner's, so "self"; it cites the hold at 7, whose position differs only in pending → committed. Guards: the owner owns the source book; available funds cover 200 EUR. Effect: the reservation is released and both sides post. Line 9 differs from line 8 only in establish → undo, so it posts the exact opposite.

Order matters for births: the mug is first mentioned with a location in line 4, so it is born as an item, a resource. Had the price come first, the mug would have been born as a generic record, and the one-place rule would not apply to it until a pack or declaration said otherwise.
