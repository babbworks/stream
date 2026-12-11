STREAM · design note · working draft, 30 Nov 2026

# STREAM Verb Logic

The 128 positions read as one system once each bit has a single meaning. Three bits are stored in the entry's type. Three can be worked out from the entry and what the reader already holds. The rest follows by arithmetic: every undo, every pending item's outcome, and every transfer.

c = 64F + 32S + 16M + 8O + 2R + D · + phase (2 bits, outside c)

stored in the type fieldderived from roles and Registerweak cell, proposed empty

A · where the axes come from

## The kernel's moves, and the meaning each bit now carries

The derivation in the kernel model makes one cut at a time. Each cut doubles the positions. The counts are forced once the axes are chosen; what each bit means is a design choice, fixed here once for every relation.

Steps 2 and 3 are two binary cuts whose product is the four relations (thing / change × membership / evaluation). Step 5 adds direction, now read the same way for every relation: establish, or undo what an earlier entry did. F, S and O come from re-entry and calling, and the entry itself says which way they fall.

### The four containers of the fold become the four relations

Structure↓inmembership; transitive, part–whole

Register↓isone value per property

Authority↓mayevery permission traces to a root

Books↓tolegs sum to zero per book and unit

### The three core rules become three bit behaviours

**Append only.**→ D: an undo never edits. It cites the entry it reverses, and both stay in the log.

**Authority traces to a root.**→ O: when the affected party is someone else, the guard has to find a grant, a mandate or evidence.

**Positional reading.**→ M: a pending entry changes nothing now. A later fact at a later position cites it and lands it.

Grading, carried from the kernel modelSteps 1–5 and 10 are graded forced, 6–8 strong, 9 promising but newest. Naming the four relations is interpretive. The counts never depend on the names.docs/kernel-model/DIGEST.md §2

Phase sits outside cEach position takes four phases, so 128 × 4 = 512 fact-forms. Phase is stored with M, R and D in the 6-bit type field.

Four kinds of nothing

**∅**empty set**0**zero amount**⊥**undefined**?**not observed

WITHDRAW leaves a property at ⊥, not at its old value. A book reads ⊥ before its birth and 0 at its birth.note 06 · experiments/mark-boundary

The one executable anchorThe mark-boundary experiment runs entry and exit, \*() → (\*) → \*(). That is `in` with D as establish and undo.

B · one meaning per bit

## Six questions, one answer each, the same for every relation

Each bit asks one question of an entry. The meaning is fixed before any verb is named, so a name has to fit the cell rather than bend the bit.

F0 frame · 1 world

Enact or observe?Frame: the entry is the act, and the system is the authority. World: the entry reports something seen outside, so it carries a source. World facts can be contradicted later and are reconciled against frame facts.derived · has a source role?

S0 sign · 1 substance

Record or resource?Records are identities, claims, rights and ledger units. Resources are processes, devices, capacity, energy and stock. Resource books must not go negative; record books may be issuer books.derived · kind table

M0 fact · 1 possible

Committed or pending?Pending covers requests, offers, holds, plans and forecasts. It changes nothing until a fact cites it. Cancel, decline, void and expire all retire it, so none of them needs a cell.stored

O0 self · 1 other

Is the affected party the recorder?The affected party is the member (in), the bearer (is), the permission holder (may) or the source book (to). "Other" always needs a path through someone else's authority.derived · owner boundary

Rin · is · may · to

Which relation?Membership, standing of a property, a permission interval, a quantity flow.stored · 2 bits

D0 into · 1 out of

Establish or undo?Enter / exit, assert / withdraw, confer / withdraw, post / reverse. An undo cites what it undoes. Its cell is the mirror, c XOR 1.stored

W3C SOSA / SSNObservation, actuation and sampling are separate acts. That separation is what "world" means here: report, don't enact.[w3.org/TR/vocab-ssn-2023](https://www.w3.org/TR/vocab-ssn-2023/)

Kubernetes spec / statusSpec is desired and authoritative; status is observed. Here that is frame·is against world·is on one property. Drift is a lens, not a verb.[kubernetes.io · controllers](https://kubernetes.io/docs/concepts/architecture/controller/)

DEMO transaction patternRequest → promise → execute → state → accept. Coordination acts are kept apart from production acts. That is the M split.[Dietz · DEMO](https://en.wikipedia.org/wiki/Design_%26_Engineering_Methodology_for_Organizations)

FIPA ACLRefuse and cancel leave the same state: a pending item closes. One state change, one cell; the actor is a role.[FIPA communicative acts](https://www.dca.fee.unicamp.br/projects/sapiens/Resources/Agents/Platforms/FIPA/specs/fipa00037/PC00037E.html)

C · reading one entry

## Three bits are stored, three are read off the entry

A reader that holds the kind table and the owner boundary can answer F, S and O for any entry. Only M, R, D and phase need to travel in the type field. Storing all seven anyway becomes a cheap check: the stored bits must match the derived ones.

Same entry, recorded by the other side: if book:acme's owner records it, the source book is no longer theirs, so O becomes 1 and the cell is 30, PREAUTHORISE (a pull). The bit follows the recorder, not the verb.

Why derive_context v2 scored 6 of 75It was given exactly these three inputs. It failed because the ZAKO corpus fixed F, S and O per verb, so the entry could not decide them. Under these meanings the entry decides every time.DERIVE-CONTEXT-V2-REPORT · lemmas L1–L4

What the 6-bit claim becomesType field: R (2) + D (1) + M (1) + phase (2) = 6 bits, now honest. The three context bits are a function of the entry, the kind table and the owner boundary.

W3C PROV-OEntity, activity, agent, and `actedOnBehalfOf`. Who acted, and for whom, are roles on the entry. That is the material O is read from.[w3.org/TR/prov-o](https://w3.org/TR/prov-o/)

D · moving between cells

## Undo is XOR 1. Landing is −16. The counterparty flips bit 8.

Every cell has a mirror that undoes it, and every pending cell has a fact twin it lands on. When the other party records the outcome, O flips, because O is relative to whoever writes the entry.

Two checks on every name: a cell's mirror must read as its undo, and a pending cell's twin must read as its outcome. 64 mirror pairs and 64 twins hold across the table.

Hohfeld's correlativesRight ↔ duty, power ↔ liability: one relation, seen from each side. lands-as = (c − 16) ⊕ 8 is that rule written as arithmetic.[Hohfeld's legal relations](https://www.ics.uci.edu/~alspaugh/cls/shr/hohfeld.html)

ODRL: duty has no cellPermission, prohibition, duty. A duty is a pending act the duty-holder owes (a HOLD, an accepted OFFER); its fact twin discharges it. A prohibition is a guard: no `may`, plus policy.[ODRL 2.2](https://w3.org/TR/odrl-model/)

Explains corpus lemma L2The same actor is "self" for one verb and "other" for another. O was never a property of the verb.

E · transfers, kept trim

## One entry per transfer, eight cells for every case

Transfers are the most frequent activity, so they get the leanest shape. One entry names from, to, quantity and unit, and the Books post both legs. O, M and D cover push or pull, two-phase, and reversal. Void, timeout and exchange add no cells.

Pending transfers reserve on both books, then post by citing the hold. Void and timeout retire the hold; that is a seed operation, so it takes no cell. Reversals post the exact inverse and cite the original, so corrections stay visible.

|  | committed | pending |
| --- | --- | --- |
| push · source mine | 6 SEND · 7 REVERSE | 22 HOLD · 23 RECALL |
| pull · source theirs, mandate | 14 COLLECT · 15 REFUND | 30 PREAUTHORISE · 31 CREDIT-MEMO |

The same eight shapes repeat for resources (S = 1: DISPATCH, DRAW, RESERVE, REQUISITION…) and for observation (F = 1: DEBITED, RECEIVED, PAYABLE, RECEIVABLE…).

TigerBeetleA transfer is one record with a debit account and a credit account. Two-phase: pending reserves, then a follow-up record posts or voids it by `pending_id`, or a timeout expires it. The original is never edited.[two-phase transfers](https://docs.tigerbeetle.com/coding/two-phase-transfers/) · [transfer](https://docs.tigerbeetle.com/reference/transfer)

REA dualityAn exchange is a pair of events, give and take, of different resources, which must balance. Here that is two linked transfers committed together. No EXCHANGE verb.[Resources, Events, Agents](https://en.wikipedia.org/wiki/Resources,_Events,_Agents)

v1 implied postings stayAn end-phase entry with `use` and `pool` moves pool → activity at zero extra bytes. It is an internal SEND where both books have one owner.

F · primitives

## Primitives build and run the matrix. They are not cells in it.

Two levels are kept apart. The meta level supplies the axes, the operations that open and close occurrences, and the framing of the log. The object level is the matrix: recorded changes in relationships between services, resources and principals.

Each small square is one position, 16 per row (row = c ÷ 16). The matrix stays a full 7-cube for masking even where a cell has no verb.

### Folded into existing cells or into the seed

- AMENDDECLARE citing the prior value. `is` holds one value, so a new value replaces the old.
- DELEGATEGRANT whose granter's own authority was granted: attenuation guard plus depth.
- EXPIRE · LAPSE · VOID · CANCEL · DECLINEretire on a pending item; the cause (clock, refusal) is a role.
- RESUME · SUSPENDSTART / STOP with `preserve-state`.
- MODE_CHANGE · CALIBRATESET, with the property as a role.
- EXCHANGE · split · feelinked transfers committed together.

Object capabilitiesAuthority can be narrowed but never widened, and revocation goes through a caretaker. That is the guard for granting from a grant, and the meaning of REVOKE.[object-capability model](https://en.wikipedia.org/wiki/Object-capability_model)

Why OPEN and COMMIT leave the matrixThey open and seal segments, and BIND and ACK act on the Register and the journal. They shape the log every fact sits in, so they stay in the kernel descriptor.

Open for the ownerAccept F = enact / observe and O = affected party is the recorder? Name or empty the 13 weak cells?

Working draft, 30 Nov 2026. Candidates only; nothing here is adopted. Built from `verb-table-128-fresh.md`, which holds the full 128-cell table.

[TigerBeetle](https://docs.tigerbeetle.com/coding/two-phase-transfers/) [REA](https://en.wikipedia.org/wiki/Resources,_Events,_Agents) [DEMO](https://en.wikipedia.org/wiki/Design_%26_Engineering_Methodology_for_Organizations) [Hohfeld](https://www.ics.uci.edu/~alspaugh/cls/shr/hohfeld.html) [FIPA ACL](https://www.dca.fee.unicamp.br/projects/sapiens/Resources/Agents/Platforms/FIPA/specs/fipa00037/PC00037E.html) [ODRL 2.2](https://w3.org/TR/odrl-model/) [SOSA / SSN](https://www.w3.org/TR/vocab-ssn-2023/) [PROV-O](https://w3.org/TR/prov-o/) [Object capabilities](https://en.wikipedia.org/wiki/Object-capability_model) [Kubernetes controllers](https://kubernetes.io/docs/concepts/architecture/controller/)