# Kernel model: the critical material

A digest of the inquiry of 23–25 November 2026, kept so the work can resume
without the conversation. [`OVERVIEW.md`](OVERVIEW.md) tells the story in
order; this file keeps the definitions, grids and results. Nothing here is
built into the Rust kernel yet.

## Shareable pages made along the way (claude.ai, private to the owner)

| Page | Link |
|---|---|
| *Big bang codebook* (the 32-position stage, BitPads first-40-bits proposal, source divergences) | https://claude.ai/artifact/KdACYsmftVWsBdwTkQPy5e |
| *Unfolding the Kernel* (infographic) | https://claude.ai/artifact/VuHAjPe2shu8af7vsdBh7y |
| *The Seed, Step by Step* (assembly-style stepper) | https://claude.ai/artifact/T5mypPEQqThUnfLXZTCQNt |
| *Loom* (language design draft) | https://claude.ai/artifact/5q1e769sHCn8h1G3LPQmL7 |

---

## 1. Primitives and operations

**Primitives**

| Primitive | Gives |
|---|---|
| boundary (distinction) | the four relations; direction into or out of |
| next (succession) | order, counting, addresses, quantities, phase |
| same (equality) | identity; self versus other |

Chosen constants: the character set (ASCII) and the hash (SHA-256).

**Operations**

| Operation | Does | *Laws of Form* root |
|---|---|---|
| cross | go from one side of a boundary to the other | crossing twice returns you |
| call | say which side: is / is not | marking twice is marking once |
| combine | take two distinctions together; answers multiply | marks side by side |
| re-enter | apply a distinction to the space that contains it | re-entry gives oscillation, and so time |

**The recursion.** Every distinction is a boundary, so it begets its own into
and out of. Applying one distinction to another begets a new distinction.

## 2. The derivation

| Step | Operation | Applied to | Produces | Count |
|---|---|---|---|---|
| 1 | given | nothing | the mark: marked / unmarked | 2 |
| 2 | cross | the mark | direction: into, out of | 2 |
| 3 | call | the mark | assertion: is, is not | 2 |
| 4 | combine | direction × assertion | the four relations: in, is, may, to | 4 |
| 5 | cross | each relation | acts: each relation into or out of | 8 |
| 6 | call | an act | fact / possible | 16 |
| 7 | re-enter | the log's own boundary | frame / world | 32 |
| 8 | call | what crosses | sign / substance | 64 |
| 9 | call `same` | subject and object | self / other | 128 |
| 10 | re-enter | time | phase: instant, begin, end, sample | ×4 |
| 11 | cross | each context line | crossings between rows: sensing, actuating, realising, anticipating, recording | +5 kinds |
| 12 | combine, inside a fact | direction × assertion | roles: subject, object, kind, measure | 4 per fact |
| 13 | call, repeated | a kind | kind trees | as deep as needed |

Grading: steps 1–5 and 10 forced; 6–8, 11, 12 strong; 9 promising but newest;
the naming of the step 4 pairing interpretive.

Candidates examined and collapsed: must/may (a kind of permission); authority
over authority (*may* within the frame); acts about acts (the frame rows);
information about information (a kind of sign).

## 3. The four relations

| | First question | Second question |
|---|---|---|
| how things stand | **in:** where is it? | **is:** what is it? |
| crossing | **may:** is it allowed to cross? | **to:** what actually crosses, and how much? |

| Relation | Logic | Fold keeps | Along containment |
|---|---|---|---|
| in | part-whole: transitive, asymmetric; intervals over time | structure | transitive |
| is | one value per property at a position; superseded, never erased | Register | inherits down, where declared |
| may | modal (deontic); not transitive unless delegated; traces to a root | authority | scopes down, where stated |
| to | directed; a quantity with a unit; conserved units balance | Books | rolls up |

## 4. The model

```
position   7 bits   F S M O R R D       one ASCII code, 0–127
                    F  frame / world          about the record, or the work
                    S  sign / substance       a record of something, or the thing itself
                    M  fact / possible        happened, or not yet
                    O  self / other           within the actor's own boundary, or another party's
                    RR in · is · may · to     the relation (0, 1, 2, 3)
                    D  into / out of          the direction
phase      2 bits   instant · begin · end · sample      in the entry head
fact       roles    subject · object · kind · measure
code = F×64 + S×32 + M×16 + O×8 + relation×2 + D
```

**Roles decide the encoding.** subject and object: identities (addresses);
kind: a code in a declared tree; measure: a quantity, text or hash, as the
kind declares. An entry is a bundle: one main fact (from the code) plus
attached facts, each with its own modality (attached facts default to fact).

## 5. The 128 positions

Plain capitals are ZAKO verbs, unchanged. *Italics* are proposed names. · is
open: its meaning is set by row and column.

| Code | Context | in + | in − | is + | is − | may + | may − | to + | to − |
|---|---|---|---|---|---|---|---|---|---|
| 0x00 | frame · sign · fact · self | OPEN | COMMIT | CREATE | AMEND | *ROOT* | *RENOUNCE* | BIND | *PUBLISH* |
| 0x08 | frame · sign · fact · other | *ENROL* | REMOVE | ATTEST | DISPUTE | GRANT | REVOKE | *SUBMIT* | ACK |
| 0x10 | frame · sign · possible · self | *PREPARE* | *DUE* | *PROPOSE* | *RETRACT* | · | EXPIRE | *EXPECT* | · |
| 0x18 | frame · sign · possible · other | *INVITE* | · | · | · | DELEGATE ¹ | · | *REQUEST* | *PROMISE* |
| 0x20 | frame · substance · fact · self | RESUME | SUSPEND | MODE_CHANGE | CALIBRATE | RESTORE | GATE | POWER_CHANGE | ASSIGN ² |
| 0x28 | frame · substance · fact · other | *CONNECT* | *DISCONNECT* | *PAIR* | *UNPAIR* | · | *THROTTLE* | *DRAW* | *SUPPLY* |
| 0x30 | frame · substance · possible · self | *WAKE* | *SLEEP* | AUTOMATE | · | *RESERVE* | *THRESHOLD* | · | *BUDGET* |
| 0x38 | frame · substance · possible · other | · | · | · | · | · | · | · | · |
| 0x40 | world · sign · fact · self | CAPTURE | *DISCARD* | JOURNAL | · | *SHARE* | *RESTRICT* | LEARN | · |
| 0x48 | world · sign · fact · other | JOIN | LEAVE | NOTE | · | · | · | RECEIVE | SEND |
| 0x50 | world · sign · possible · self | · | · | ESTIMATE | · | · | · | · | · |
| 0x58 | world · sign · possible · other | SCHEDULE | CANCEL | RECOMMEND | RESCHEDULE | · | DEFER | QUERY | REMIND |
| 0x60 | world · substance · fact · self | ACT | · | START | FINISH | · | · | · | EXPENSE |
| 0x68 | world · substance · fact · other | ATTEND | · | INSPECT | *REJECT* | *ADMIT* | *DENY* | *ACCEPT* | PAY |
| 0x70 | world · substance · possible · self | · | · | *AIM* | · | · | · | · | · |
| 0x78 | world · substance · possible · other | *BOOK* | *RELEASE* | AGREE | COMPLETE | ASSIGN ³ | DELEGATE ⁴ | INVOICE | QUOTE |

¹ ZAKO 0x0A. ² 0x05 (STREAM's ASSIGN_CLASS). ³ 0x20. ⁴ 0x37 (STREAM's DELEGATE_EVENT).

Counts: 51 ZAKO verbs as positions; 35 proposed names; 42 open.

**The 13 ZAKO verbs that are not positions**

| Verb | What it is |
|---|---|
| MEASURE, OBSERVE, PROGRESS, COMPARE | sensing: the name of a position's sample phase |
| VERIFY | realising a claim: the sample of ATTEST |
| TRIGGER, RECUR | realising: possible becomes fact |
| ALERT | anticipating: a fact creates a need for future action |
| REPORT, RESPOND, TEACH | variants of SEND |
| TRAVEL | a variant of ACT, on a route |
| CLOSE | the end phase of OPEN |

## 6. Fields placed by role

| Field | Relation · role |
|---|---|
| `run`, `parent`, `scope`, `book`, `proj` (WW), `prof` (WW) | in · object |
| `ps`, `rk`, `seq`, `upto`, `n` | in · measure |
| `kind`, `class` | is · object |
| `label`, `name`, `title`, `log` | is · kind label, measure text |
| `status`, `tags`, `note`, `text`, `reason`, `method`, `dimension`, `conserved`, `base`, `tz`, `clock`, `iv` | is · kind + measure |
| `equals` | is: subject a unit, object another unit, measure the factor |
| `set` | is · kind + measure, repeated |
| `ref`, `reconciled` (WW) | is: subject this entry, object the earlier entry, kind supersedes |
| `sha256`, `chain`, `digest`, `balances` | is · kind fingerprint |
| `rec`, `to`/`may`/`for` (GRANT), `root`, `refused` | may |
| `pool`, `src` (WW), `account`, `u`, `q`, `use`, `legs`, `pack`, `basis` | to |
| `actor` | the subject of the main fact |
| `dir`, `op`, `tf`, `dur_s` | not fields: the type or time |

## 7. The seed and the unfolding

**Before anything is read:** a physical difference, a machine, characters, a
hash, and an agreed seed (a short text plus test vectors, both hashed).

**The seed holds:** the primitives as operations; the meaning of each type
bit; the fact shape and what each role holds; the four step rules (in →
structure, is → Register, may → authority, to → Books, with their behaviour
along containment); a small evaluator (equal, and, not, count, every, first,
previous); the seal check; one plain text spelling. No verb names, field
names, units or rules.

**S0:** four empty containers: structure, Register, authority, Books.

**Segment 0, in order:** boundary (0x00) → the kinds the rules look up
(permission kinds; conserved; segment and seal; fingerprint and count) →
rules (expressions over codes, including "first type is 0x00" and "0x00 only
after 0x02") → optional spellings → seal (0x01 in the 128 model). Names live
in separate label packs, so the kernel's fingerprint never changes for
wording.

**Checks:** the kernel re-reads segment 0 under its own rules; it judges the
conformance logs as `EXPECTED` says.

**Genesis of a log:** one bundle: in, into (the boundary); is (name, clock,
timezone); may (the root holds all authority inside it).

## 8. Test results (`test/`)

Corpus: 75 real entries (28 from the engine, 19 conformance, 18 pack lines,
10 from the owner's first log).

| Test | Result |
|---|---|
| Round trip byte for byte | 74 of 75; the exception is conformance case 04, non-canonical by design |
| Verb names recovered without labels | 75 of 75 |
| Keys given a role | all; 27 as `is` properties named by the key |
| Books from flow facts alone vs today's rules | identical |

**Refinements the test forced**
1. Names belong to a position and a phase (MEASURE is the sample of the power-flow position).
2. Fact or possible belongs to each fact; attached facts default to fact.
3. Three markers (`use`, `legs`, `set`) exist only to rebuild today's JSON.
4. Better roles needed for `equals`, `refused`, `class`.

**Bug found:** `web/sim.js` lines 66–71 write a parent task's use as the sum of
its children, against PAC-9; the Books double count tokens (14,300 posted,
7,150 used).

**Farm and workshop:** no new positions needed; 11 proposed or open positions
filled (REJECT, ACCEPT, ADMIT, DENY, BOOK, AIM, ADMIT for lending, and open
0x61, 0x66, 0x69). Soft spots: phase names that depend on kind (a moisture
reading vs PROGRESS); self versus other when one's own resources move between
one's own things.

## 9. Source divergences to raise with ZAKO's owner

| Topic | Architecture document | C headers |
|---|---|---|
| task code | 6 bits | 4-bit category |
| group separator | 6 bits | 4 bits |
| account pair 0110 | "Reservation / Escrow" | Non-Op Income / Asset |
| Outstack mode names | FULL, NORMAL, CONSERVE, CRITICAL, EMERGENCY | Full Power, Standard, Conservation, Critical Reserve, Emergency |

Also from earlier: ZAKO uses ASSIGN and DELEGATE twice (explained in the
model by row); COMMIT is 0x14 in Wire Conventions but 0x15 in the Codebook;
C0 signal slots are defined three ways.

## 10. Kernel v1 issues found (Rust, unchanged)

- A log whose first entry isn't genesis opens with no name and no roots.
- A second genesis later in an unsealed file replaces the root; verify doesn't notice.
- The Log panel on the web page shows only 14 entries and never the preamble line.
