# STREAM: A Kernel That Unfolds From One Mark

Nov 25, 2026 · @Suzyo

## Abstract

STREAM is an append-only log that is also its own operating record: every act, claim, permission and flow an organisation makes is one line, and everything else is computed from the lines. This paper sets out its kernel, the small fixed program that decides what a line may say and what it does to the state.

The kernel's central claim is that it needs no vocabulary. It begins from one primitive, a boundary, and unfolds four relations (**in**, **is**, **may**, **to**) and a 6-bit act type from it. Names, units, domains and rules arrive later, as data, in the log's own first segment and in label packs. The kernel's fingerprint therefore never changes when wording does.

The paper covers four things:

1. **The fundamentals:** the boundary, the four relations, and the fact as the unit of meaning.
2. **Initiation:** how a seed and a reader build a complete kernel from a short published text, shown as an assembly-style loop.
3. **Log line construction:** a grammar in which two glyphs, one head letter and a run of field letters carry a whole fact in 8 to 25 characters, readable by eye and exact for machines.
4. **Flows and domains:** how the line maps onto BitPads and BitLedger, so a single universal flow can print as money, energy or medicine.

Where a choice is still open, the paper says so in a boxed note with the competing options. The history of how the design arrived here is an appendix of references, not prose.

## 1. Introduction

Every system that records work ends up with two records: the work itself, and a second, weaker record about the work. Logs, ledgers, audit trails, permission tables and metrics each hold a slice, in their own format, under their own rules. They drift apart, and the truth becomes whichever one was checked last.

STREAM takes the opposite position. **There is one record, and it is a log.** The structure of the organisation, the names and properties of things, who may do what, and what moved between whom are all folds over that one log. Nothing is stored that cannot be recomputed from it.

### 1.1 The thesis

Three claims carry the design:

1. **Four relations are enough.** Every line says where something is (**in**), what it is (**is**), whether a crossing is allowed (**may**), or what crossed and how much (**to**). Each relation has a fixed logic and a fixed container in the state.
2. **The kernel holds logic, not words.** Verbs, field names, units and domains are labels on positions the logic already defines. They live in packs, outside the kernel's fingerprint.
3. **A line is a fact, and its meaning comes from order.** Once the type and the roles present are known, each following character's meaning is set by its position. No field names, no separators, no schema per line.

### 1.2 What STREAM is for

The first domain is the **agent operator**: a person or organisation running AI agents and machines that spend tokens, energy, CPU and money on tasks. The questions that matter there are the same ones any steward of resources asks:

- What is running now, and inside what?
- Who allowed it?
- What did it consume, and against which allowance?
- What is owed, and what was promised?

The design is not specific to agents. The same four relations describe a farm, a workshop, a clinic or a household. Only the packs change.

### 1.3 What exists today

A working implementation exists in [`babbworks/stream`](https://github.com/babbworks/stream/tree/claude/stream-logging-handover-5juejo):

- a Rust workspace (`stream-kernel`, `stream-log`, `stream-books`, `stream-codec`, `stream-cli`);
- a WebAssembly build that runs the kernel in a browser, with IndexedDB storage and a simulated agent;
- conformance logs and packs.

That build (kernel v1) uses a text descriptor and JSON lines. **This paper describes the model that supersedes it:** the unfolding kernel and the packed line. The model has been tested against a 75-entry corpus but is not yet in the Rust code.

## 2. Fundamentals

The kernel rests on three primitives and four operations. Everything else is derived.

### 2.1 Primitives

| Primitive | What it gives |
| --- | --- |
| **boundary** (a distinction) | an inside and an outside; direction into or out of |
| **next** (succession) | order, counting, addresses, quantities, time |
| **same** (equality) | identity; self versus other |

Two constants are chosen rather than derived: the character set (printable ASCII) and the hash (SHA-256).

### 2.2 Operations

The operations follow Spencer-Brown's *Laws of Form*:

| Operation | Does | Law |
| --- | --- | --- |
| **cross** | go from one side of a boundary to the other | crossing twice returns you |
| **call** | say which side: is, or is not | marking twice is marking once |
| **combine** | take two distinctions together; their answers multiply | marks side by side |
| **re-enter** | apply a distinction to the space that holds it | re-entry gives oscillation, and so time |

**The recursion is the whole engine.** Every distinction is itself a boundary, so it has its own into and out of. Applying one distinction to another produces a new one.

### 2.3 The four relations

Crossing the mark gives direction. Calling it gives assertion. Combining the two gives four relations, arranged as two pairs of questions:

|  | First question | Second question |
| --- | --- | --- |
| **how things stand** | **in:** where is it? | **is:** what is it? |
| **what crosses** | **may:** is it allowed to cross? | **to:** what actually crossed, and how much? |

Each relation has its own logic, and the kernel keeps each in its own container:

| Relation | Logic | Container | Along containment |
| --- | --- | --- | --- |
| **in** | part and whole: transitive, asymmetric, held over intervals | structure | transitive |
| **is** | one value per property at a time; superseded, never erased | Register | inherits down, where declared |
| **may** | permission: not transitive unless delegated; traces to a root | authority | scopes down, where stated |
| **to** | a directed quantity with a unit; conserved units balance | Books | rolls up |

### 2.4 The fact

The unit of meaning is a **fact**: one relation, one direction, and up to four roles.

| Role | Holds | Encoded as |
| --- | --- | --- |
| **subject** | what the fact is about | an identity (an address) |
| **object** | what it relates the subject to | an identity |
| **kind** | which property, permission or unit | a code in a declared kind tree |
| **measure** | how much, or what value | a number, text or hash, as the kind declares |

**The role decides the encoding,** not the field name. That is why the kernel needs no schema: it knows how to read a subject, an object, a kind and a measure, and nothing else.

### 2.5 The entry

An **entry** is a bundle of facts written at one moment by one recorder. It has one main fact and any number of attached facts. Each fact carries its own modality (**fact** or **possible**). Attached facts default to fact.

A tool call ending, for example, is one entry with three facts: the agent leaves the task, energy flowed from the pool to the task, and CPU time flowed the same way.

### 2.6 Time and phase

Re-entering the log's own boundary gives time. Every fact sits in one of four **phases**: instant, begin, end, or sample. Begin and end bracket a span; a sample is one reading of something ongoing. Phase is part of the fact's type, not a separate field.

## 3. The kernel

The kernel is the fold `K = fold(step, S0, segment0)`: a step function applied to an empty state, over the log's first segment. Its result is the rulebook every later line is judged by.

### 3.1 What the kernel holds

| Part | Contents |
| --- | --- |
| **the step rules** | in → structure; is → Register; may → authority; to → Books; each with its behaviour along containment (section 2.3) |
| **the type** | the meaning of each of the 6 stored type bits (section 5) |
| **the fact shape** | the four roles and how each is encoded |
| **an evaluator** | equal, and, not, count, every, first, previous: enough to state rules over codes |
| **the seal check** | a count and a fingerprint closing each segment |
| **one spelling** | a plain text form, so a person can read segment 0 |

### 3.2 What the kernel refuses to hold

The kernel holds **no verb names, no field names, no units, no domains and no rules of its own.** Those come from:

- **segment 0:** the kinds the rules must look up (permission kinds, conserved units, segment and seal, fingerprint and count), and the rules themselves, written as expressions over codes;
- **label packs:** the words for positions, kinds and units, in any language, keyed by code, phase and kind;
- **domain packs:** how a flow prints and exports in finance, engineering, health and so on (section 7).

This separation is the kernel's most important property. **Rewording a verb or translating the interface never changes the kernel's fingerprint,** so it never invalidates a sealed log.

### 3.3 The four containers

The state is four containers, empty at the start (S0):

| Container | Fed by | Answers |
| --- | --- | --- |
| **structure** | in facts | what is open, and what sits inside what |
| **Register** | is facts | what each thing is: its kind, name, domain, properties |
| **authority** | may facts | who may do what, traced back to the root |
| **Books** | to facts | what moved, how much, and every balance |

Views (the Now screen, a balance sheet, a refusal list) are computed from these containers. Caches of views are allowed but never authoritative.

### 3.4 Genesis of a log

A log begins with one bundle:

1. **in, into:** the boundary of the log itself;
2. **is:** its name, clock and timezone;
3. **may:** the root holds all authority inside the boundary.

Every later permission traces back to that root. Every later thing sits somewhere inside that boundary.

> **Open: where the kernel ends and segment 0 begins**
>
> 1. **Minimal kernel (recommended).** The kernel holds only the step rules, the type bits, the roles, the evaluator and the seal. Every rule, including "the first entry is genesis", is a segment 0 expression.
> 2. **Kernel with fixed integrity rules.** Genesis order, one root, and seal placement are hard-coded. Safer against a hostile segment 0, but the kernel grows and can't be audited purely as data.
> 3. **Kernel per profile.** Each profile ships its own small kernel. Fastest to adapt, but logs from different profiles no longer share a fingerprint base.
>
> Kernel v1 shows why this matters: a log whose first entry isn't genesis still opens, and a second genesis mid-file replaces the root. Option 1 fixes both with two segment 0 rules; option 2 fixes them in code.

## 4. Initiation: the seed, the reader and the unfolding

A kernel that holds no vocabulary must still start somewhere. STREAM starts from a **seed**: a short published text plus test vectors, both hashed. A **reader** is any program that implements the seed. The reader folds segment 0 into a complete kernel, checks it, and from then on judges every line.

### 4.1 What comes before the first byte

Nothing is assumed silently. Before anything is read, five things must be agreed:

1. a physical difference that can hold a bit;
2. a machine that can follow steps;
3. a character set (printable ASCII);
4. a hash (SHA-256);
5. the seed itself, identified by its hash.

The seed states the primitives as operations, the meaning of each type bit, the fact shape and its roles, the four step rules, the small evaluator, the seal check, and one plain spelling. **It states no verb names, field names, units or rules.**

### 4.2 The unfolding, in order

| Stage | What exists afterwards |
| --- | --- |
| **seed loaded** | the operations, the type bits, the roles, the step rules |
| **S0** | four empty containers: structure, Register, authority, Books |
| **segment 0, the boundary** | the kernel's own boundary is open (in, into) |
| **segment 0, the kinds** | permission kinds, conserved units, segment and seal, fingerprint and count |
| **segment 0, the rules** | expressions over codes: "the first fact is a boundary", "a seal only after a boundary", the header policy |
| **segment 0, spellings** | optional: a plain spelling for people |
| **seal** | count and fingerprint checked; **K is complete** |
| **self-check** | K re-reads segment 0 under its own finished rules, then judges the conformance logs |
| **genesis** | a working log opens its boundary, names itself, and grants its root |

**Rules take effect from the line after they are declared.** That is what lets the kernel build itself: early lines are judged by the few rules that exist so far, and the self-check then confirms that the whole segment also passes the finished rulebook.

### 4.3 The reader as three nested loops

The clearest way to see how the system's logic and its line elements relate is to write the reader out as a small machine. The instruction set below is invented for illustration; it is not a real processor's. Each line of the log passes through three nested loops: **one line, one fact, one field.**

```
; ── stage 0: the seed is loaded; nothing has been read
seed:    CLR    S.in, S.is, S.may, S.to   ; S0: four empty containers
         HINIT  h                          ; empty fingerprint
         MOV    cnt, 0                     ; no entries read
         CLR    hdr                        ; no header in force

; ── loop 1: one line = one entry
line:    RDCH   c
         CMP    c, ':'                     ; a header line?
         JEQ    header
         TST    hdr                        ; a row under a header?
         JNZ    row
         CLR    t                          ; time not yet read for this entry

; ── loop 2: one fact
fact:    GLYPH1 rel, dir, c                ; [ ] + - ! | < >  → relation · direction
         RDCH   c
         GLYPH2 poss, phase, c             ; . ( ) * ? { } ^  → fact/possible · phase
         RDCH   hd                         ; the head letter
         BIT    isrow, hd, 5               ; case: capital = full line, small = row
         AND    roles, hd, 0x0F            ; subject 1 · object 2 · kind 4 · measure 8
         BIT    more, hd, 4                ; another fact follows on this line
         TST    t
         JNZ    roles_
         CALL   field, t                   ; time: first fact only
roles_:  TSTB   roles, 1  → CALL field, subj
         TSTB   roles, 2  → CALL field, obj
         TSTB   roles, 4  → CALL field, kind
         TSTB   roles, 8  → CALL measure, m, est
         DERIVE ctx, kind, subj, obj        ; frame/world · sign/substance · self/other
         POS    code, ctx, poss, rel, dir   ; a position 0–127, for labels only
         CHECK  rules, fact                 ; segment 0 rules so far; refuse or go on
         JTAB   rel, s_in, s_is, s_may, s_to

s_in:    JNZ    dir, leave
         PUSH   S.in, subj, obj            ; open a boundary, or enter one
         JMP    next
leave:   CALL   close_or_seal              ; out of: close a span, or seal a segment
         JMP    next
s_is:    PUT    S.is, subj, kind, m        ; assert; out of = supersede (never erase)
         JMP    next
s_may:   PUT    S.may, subj, obj, kind     ; allow; out of = withhold; trace to root
         JMP    next
s_to:    POST   S.to, subj, obj, kind, m   ; one fact is both legs: balanced by construction

next:    TST    more
         JNZ    fact                       ; loop 2 again, same line, same time
         EXPAND full, line                 ; rows and packed lines → canonical full line
         HUPD   h, full                    ; fingerprint the canonical form
         INC    cnt
         JMP    line                       ; loop 1 again

; ── loop 3: one field (called from loop 2)
field:   CLR    v
f1:      RDCH   c
         SHL    v, 5
         OR     v, c & 0x1F                ; 5 bits of value per letter
         BIT    small, c, 5
         JNZ    small → f1                   ; small letter: the field continues
         RET                               ; capital: the field ends

measure: RDDEC  m                          ; plain digits, in the kind's declared scale
         PEEK   c
         CMP    c, '~'                     ; an estimate?
         SETEQ  est
         RET

; ── header mode
header:  CALL   fact_template, hdr          ; type, fixed roles, step: said once
         JMP    line
row:     CALL   row_values, hdr             ; only what varies: usually the measure
         JMP    next                        ; '_' = a gap · ',' = this row's own time
```

### 4.4 What the loops show

The reader's structure is the model's structure. Seven correspondences carry the design:

| In the reader | In the model |
| --- | --- |
| **loop 1 contains loop 2 contains loop 3** | an entry contains facts; a fact contains fields: the **in** relation, applied to the line itself |
| **time is read once, in loop 1's first pass of loop 2** | time belongs to the entry, not the fact |
| **the role tests run in a fixed order** | meaning comes from position: time, subject, object, kind, measure |
| **JTAB on rel** | the four relations are four containers; nothing else decides where a fact goes |
| **CHECK before the dispatch** | rules are data from segment 0; the reader enforces them without knowing what they mean |
| **EXPAND before HUPD** | mode is presentation; only the canonical full line is hashed |
| **DERIVE and POS do not affect the state** | the 128 positions and the words are views; the stored type is 6 bits |

**Worked pass.** The line `[)SkQED>._HCX271>.OHCJ76~` (a tool call ending, with two flows) runs as follows:

1. Loop 1 begins an entry. Loop 2 reads `[)`: in, out of, fact, end. The head `S` is a capital (full line) with roles subject + object and the more bit set. Loop 3 reads `kQ` as the time (k continues, Q ends), then `E` and `D` as subject and object. The dispatch goes to `s_in`, leaving: the agent's span in the run closes.
2. `more` is set, so loop 2 runs again on `>.`: to, out of, fact, instant. Head `_` means all four roles, more follows. No time this pass. Fields `H`, `C`, `X`, then the measure `271`. `s_to` posts 27.1 CPU-seconds from the pool to the task.
3. Loop 2 runs a third time on `>.O`: all roles, last fact. `H C J`, measure `76`, then `~` marks an estimate. `s_to` posts about 76 J.
4. `more` is clear. The line is expanded, hashed and counted. Loop 1 moves to the next line.

> **Open: the form of the seed**
>
> 1. **A short published text plus test vectors (recommended).** Any competent programmer can implement it; the vectors prove an implementation agrees. Its trust rests on the text being public and its hash pinned.
> 2. **A fixed binary header,** such as a fork of the first 40 bits of BitPads. Very compact and machine-native, but it ties the beginning to one wire format, and the meaning of the bits still has to be published somewhere.
> 3. **A node tree the reader unfolds.** Elegant, but the tree's own reading rules become a second, hidden seed.
> 4. **A reference implementation as the seed.** Fastest to ship, but it carries Thompson's "trusting trust" problem: no one can check the seed without trusting the compiler that built it.

> **Open: how far segment 0 checks itself**
>
> 1. **Re-read under finished rules (recommended).** Cheap, and catches a segment whose later rules contradict its earlier lines.
> 2. **Re-read plus the conformance logs.** Also proves the kernel judges known-good and known-bad logs as expected. Costs a published conformance set per kernel version.
> 3. **No self-check.** Accept the seal alone. Simplest, but a bad segment 0 is found only when a later line is wrongly refused.

## 5. Positions and identity without names

Every act in STREAM has a numeric identity before it has a word. The word is attached later, by a pack, to a position the logic already defined.

### 5.1 How the positions multiply

Each step of the derivation applies one operation to what the last step produced:

| Step | Operation | Applied to | Produces | Count |
| --- | --- | --- | --- | --- |
| 1 | given | nothing | the mark | 2 |
| 2 | cross | the mark | direction: into, out of | 2 |
| 3 | call | the mark | assertion: is, is not | 2 |
| 4 | combine | direction × assertion | the four relations | 4 |
| 5 | cross | each relation | acts: each relation into or out of | 8 |
| 6 | call | an act | fact or possible | 16 |
| 7 | re-enter | the log's own boundary | frame (about the record) or world (about the work) | 32 |
| 8 | call | what crosses | sign (a record of a thing) or substance (the thing) | 64 |
| 9 | call *same* | subject and object | self or other | 128 |
| 10 | re-enter | time | phase: instant, begin, end, sample | ×4 |

Steps 1–5 and 10 are forced by the primitives. Steps 6–8 are strong. Step 9 is the newest and least tested.

### 5.2 Stored versus derived

**The kernel stores 6 bits per fact and derives the rest.**

| Bits | Stored or derived | Where it comes from |
| --- | --- | --- |
| relation (2), direction (1) | **stored** | glyph 1 |
| fact or possible (1), phase (2) | **stored** | glyph 2 |
| frame or world | derived | the kind: a seal or a grant is about the record |
| sign or substance | derived | the kind: a message versus energy |
| self or other | derived | whether subject and object sit inside the same owner |

The full 7-bit position (0–127) is a **map**, used to choose words and to state policy. It is never written to the log. This answers an early objection to the 128-cell grid: most of its cells had no use, and the kernel should not carry capacity that does nothing. Storing only the 6 bits means every stored combination is meaningful. Every one of the 64 glyph pairs has a reading.

The test corpus supports the positions themselves: with the full 7-bit position stored, 75 of 75 entries recovered their verb names with no labels in the log. **Whether the 3 context bits can always be derived is not yet tested.** That test, run over the same corpus, decides whether the 6-bit form is safe.

### 5.3 Names are keyed, not stored

A label pack maps **(position, phase, kind) → word**. That key is what lets one position carry several familiar words without ambiguity:

| Glyphs | Derived context | Kind | Word |
| --- | --- | --- | --- |
| `>.` | world · substance · other | money | PAY |
| `>.` | frame · sign · other | acknowledgement | ACK |
| `>*` | frame · substance · self | energy | MEASURE |
| `[(` / `[)` | world · substance · self | a run | ACT( / ACT) |
| `!.` / `\|.` | frame · sign | permission | GRANT / REVOKE |

Of ZAKO's 64 codebook verbs, 51 land directly on positions. The other 13 are phases of positions (MEASURE is the sample of a flow; CLOSE is the end of OPEN) or variants of another verb (REPORT and RESPOND are kinds of SEND).

### 5.4 Identity of things

Things are identified by **address, not name.** An address is the position of the entry and fact that created the thing, written as a backward distance from the current line in field letters. A name is an *is* fact about the thing, held in the Register, and can change without changing the thing.

> **Open: how strict the words are**
>
> 1. **Bounded synonym sets (recommended).** Each position, phase and kind has a small set of acceptable English words (PAY, REMIT, SETTLE). Packs choose one to print; any member parses. The logic constrains the meaning tightly, so the set stays small.
> 2. **One word per key.** Strict and simple to audit, but every domain fights over the one word.
> 3. **Free labels.** Any pack may print anything. Maximum flexibility, but two packs can make the same line read as different acts.

> **Open: how much of the 128 map is named**
>
> 1. **Name only what a domain uses (recommended).** Empty positions stay as code plus derived context. They print as their glyphs and are filled when a domain needs them.
> 2. **Name every position now.** Gives a complete vocabulary, but invites words with no use behind them.
> 3. **Drop the map entirely.** Keep only the 64 stored types and let packs key words on type plus kind. Simplest, but policy rules lose the frame/world and self/other distinctions they rely on.

## 6. Log line construction

A STREAM line carries a whole fact in 8 to 25 printable characters. A person can see what kind of act it is, where each field ends and how much moved. A machine reads the rest from character classes, bits and position. The same entry as today's JSON is 100 to 180 characters.

### 6.1 The fact's anatomy

```
>  .  O  kQ  cA  H  U  99  ~
│  │  │  │   │   │  │  │   └ estimate mark (optional)
│  │  │  │   │   │  │  └──── measure: plain digits
│  │  │  │   │   │  └─────── kind
│  │  │  │   │   └────────── object
│  │  │  │   └────────────── subject
│  │  │  └────────────────── time since the previous entry (first fact only)
│  │  └───────────────────── head letter: case = mode · low 5 bits = roles + more
│  └──────────────────────── glyph 2: fact or possible · phase
└─────────────────────────── glyph 1: relation · direction
```

Packed, that payment is `>.OkQcAHU99`: 11 characters.

### 6.2 Four character classes

A printable ASCII character has structure built in. Bit 7 is always 0. Bit 6 separates punctuation and digits from letters. Bit 5 is case. Bits 4–0 are the payload. The grammar gives each class one job:

| Class | Characters | Carries | Visible to people |
| --- | --- | --- | --- |
| **type glyphs** | `[ ] + - ! \| < >` and `. ( ) * ? { } ^` | the 6 stored type bits, 3 per glyph | yes: "flow out", "enter, begins" |
| **head letter** | `@`–`_` (full line) or `` ` ``–`~` (row) | case = mode; low 4 bits = roles present; bit 4 = another fact follows | the case |
| **field letters** | A–Z, a–z | 5 bits each; **small = the field continues, capital = it ends** | where fields end |
| **digits** | 0–9 | measures, in plain decimal | yes: amounts stay readable |

Two properties fall out of this. **Fields need no separators,** because a capital closes each one. **Facts need no separators,** because a type glyph can only begin a new fact.

### 6.3 The 64 types

Glyph 1 says what happens. Glyph 2 says when, and whether.

|  | `.` instant | `(` begin | `)` end | `*` sample | `?` possible | `{` possible, begins | `}` possible, ends | `^` possible, sampled |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **`[` in, into** | OPEN · JOIN | ACT( | ACT) | presence | SCHEDULE · INVITE | planned span |  |  |
| **`]` in, out of** | COMMIT · LEAVE |  |  |  | CANCEL · DUE |  |  |  |
| **`+` is, assert** | CREATE · NOTE | state begins | state ends | OBSERVE | AGREE · PROPOSE |  |  | ESTIMATE |
| **`-` is, supersede** | AMEND · FINISH |  |  |  | DISPUTE |  |  |  |
| **`!` may, allow** | GRANT · RESTORE |  |  | authority check | ASSIGN · DELEGATE |  |  |  |
| **`\|` may, withhold** | REVOKE · GATE |  |  |  | DEFER · EXPIRE |  |  |  |
| **`<` to, in** | BIND · RECEIVE |  |  |  | INVOICE · QUERY | QUERY( | QUERY) | forecast |
| **`>` to, out** | PAY · SEND · ACK | flow begins | flow ends | MEASURE | QUOTE · OFFER |  |  |  |

Empty cells are valid types with no common word yet. They print as their glyphs.

### 6.4 Order is meaning

Once the head letter says which roles are present, each field's meaning comes from its **position**, always in the order **time, subject, object, kind, measure**. Time appears on the first fact of an entry only. Everything a line must say has a fixed home:

| Need | Home |
| --- | --- |
| relation, direction | glyph 1 |
| fact or possible, phase | glyph 2 |
| frame/world, sign/substance, self/other | derived; not on the line |
| roles present, more follows, mode | head letter |
| time, subject, object, kind | field letters, in that order |
| measure | digits, in the kind's declared scale |
| estimate | `~` after the measure |
| text or a hash as the value | quoted `"…"` or `#…`; rare and visibly marked |
| recorder, references | attached facts, only when they differ from the defaults |
| the word for people | label packs; never on the line |

### 6.5 Two modes: full lines and header runs

**Full-line mode.** Every line stands alone. This is the canonical form and the only form that is hashed.

**Header mode.** A header line, marked `:`, states what a run of lines share. Rows below carry only what varies, usually the measure, until the next header or full line.

```
:>*h kI H J        header: flow sampled · rows give a measure · step kI · pool · J
35
38
41~                an estimate
_                  a sample that never arrived: a recorded gap
,G37               a row with its own time: arrived late
```

Rows cost 2–3 characters each, against about 110 in JSON. **Expansion is mechanical:** each row becomes a full line by copying the header's parts, and the expansion is what gets hashed. The mode a log was written in never changes a fingerprint.

### 6.6 Which entries may use header mode

The policy is a segment 0 rule over codes, so a reader enforces it without guessing:

| Policy | Applies to | Why |
| --- | --- | --- |
| **full lines only** | every frame act (the kernel's own: OPEN, COMMIT, CREATE, AMEND, GRANT, REVOKE, BIND, ACK) | integrity: each must be checkable alone |
| **full lines only** | every possible act except sampled estimates (claims, offers, plans) | evidence: each may be cited or disputed alone |
| **full lines only** | any flow instant between two parties for value (PAY, INVOICE, QUOTE) | audit |
| **full lines only** | any fact whose value is text or a hash | text doesn't repeat usefully |
| **may use headers** | world samples; begin and end of work in a run; flows within a run; estimates in a series | many, regular, and differing only in value |

### 6.7 Sizes

| Entry | JSON today | Full line | As a row |
| --- | --- | --- | --- |
| a meter sample | \~110 | \~13 | 2–3 |
| a token flow in a run | \~160 | \~15 | 4–5 |
| a payment | \~170 | 11 | full lines only |
| a grant | \~100 | 8 | full lines only |
| a tool call ending with two flows | \~180 | 25 | full lines only |

> **Open: the 16 glyphs**
>
> 1. **The mnemonic set above (recommended).** Brackets for in, plus and minus for is, `!` and `|` for may, angle brackets for to, parentheses for phase. Reads at a glance.
> 2. **Any other pair of 8-symbol sets.** Equally exact; only readability differs.
> 3. **A dense single character** from a 64-symbol alphabet for the whole type. Saves one character per fact but loses the visible meaning. It can coexist with option 1 as a storage form, since both decode to the same 6 bits.
>
> Whichever is chosen must be fixed before anything is hashed under it.

> **Open: how values are spelled**
>
> 1. **Field letters for identities and time; digits for measures (recommended).** Amounts stay checkable by eye; identities pack at 5 bits a letter.
> 2. **Field letters for high-volume machine measures too.** `7150` becomes 3 characters instead of 4. Worth it for meter streams, not for money.
> 3. **Base-64 value characters everywhere.** About 6 bits a character, but field ends need a separate marker, and lines stop being readable.

> **Open: marking a header**
>
> 1. **A leading `:` (recommended for now).** Explicit and easy to scan.
> 2. **The head letter's third band.** Capitals for full lines, small letters for rows, punctuation for headers. Saves a character per header and makes the head letter carry all three modes, at some cost in readability.

> **Open: where the header policy lives**
>
> 1. **A segment 0 rule (recommended).** Every reader enforces it; it is part of the kernel's fingerprint.
> 2. **A pack recommendation.** Domains can loosen it, but a reader can no longer rely on it.

## 7. Flows, archetypes and domains

A flow is a **to** fact: a quantity of one kind moving from a subject to an object. STREAM records every flow in one universal form. How it reads as money, energy or medicine is a matter of **domain**, and the domain belongs to the things at either end, recorded once when they are created.

### 7.1 One fact is both legs

Double-entry bookkeeping writes two legs and checks that they balance. STREAM writes one fact whose subject is the credited end and whose object is the debited end. **A flow balances by construction.** The Books' check becomes a check that no fact was half-written, which the fact shape already rules out.

### 7.2 The universal archetypes

BitLedger's Universal Domain names 16 relationship archetypes for any conserved quantity. **All 16 can be derived from facts STREAM already records,** with no account classes and no extra characters on the line:

| Code | Archetype | Derived from |
| --- | --- | --- |
| 0000 | source → sink | the default: a to fact between two things |
| 0001 | parent → child | the object sits in the subject |
| 0010 | debtor → creditor | a possible flow (`?`) to another party |
| 0011 | mutual exchange | a bundle of opposite flows between the same two parties |
| 0100 | loss / dissipation | the object is outside every boundary |
| 0101 | generation / input | the subject is outside every boundary |
| 0110 | reservation / escrow | a possible flow within one's own boundary |
| 0111 | repayment / return | a fact flow that settles an earlier possible one |
| 1000 | transformation | the legs of a bundle differ in kind |
| 1001 | distribution | a bundle: one subject, several objects |
| 1010 | aggregation | a bundle: several subjects, one object |
| 1011 | internal transfer | both ends inside the same owner |
| 1100 | obligation transfer | a supersede (`-`) of a possible flow that changes the party |
| 1101 | state commit | glyph `\|`, or a seal |
| 1110 | correction / void | glyph `-` |
| 1111 | compound continuation | the previous head letter's "more follows" bit |

**This table is the kernel's universal layer.** It names nothing, it is computed from in, may, to and the glyphs, and it is what the Books balance on.

### 7.3 Domains are recorded at creation

BitPads gives every session a 2-bit domain (financial, engineering, general, custom) and, for custom domains, an extension byte (health, academy, place, social, legal, schedule, media, sensor; 0xF0–0xFF for distributions). The wire format never changes. **The domain changes how the 4-bit pair and the 6-bit quantity type are read,** and so how a record prints.

In STREAM, the domain is an **is** fact about a thing, written on its creation line:

```
+.  battery-01     domain eng
+.  cash           domain fin    class asset
+.  patient-file   domain health
```

Three rules keep the cost to roughly one field letter per root thing:

1. **Inherited by containment.** A thing created inside something with a domain takes that domain unless it says otherwise.
2. **Defaulted from its unit.** Quantity types are per domain in BitPads, so USD implies financial, J implies engineering, mmHg implies health.
3. **Classes only where the domain needs them.** Financial accounts carry a class (asset, liability, equity, income, expense). Nothing else does.

The domain is a fact like any other: a later AMEND applies from that line on. Printing and export use the domain in force at each line's time, so a sealed segment always exports the same way.

### 7.4 A purchase is two legs, not a hybrid

Every purchase exchanges two different things: money for cows, money for electricity. There is no need for a hybrid domain. **A purchase is a mutual exchange: a bundle of two flows in opposite directions, each in its own kind.**

```
<._  kQ  supplier → you    electricity  kJ  3600     goods leg: all roles, more follows
>.O      you → supplier    cash         USD 54       money leg: same entry, same time
```

Electricity is named the way any purchased good is named: a kind in the Register (electricity) with its measurement unit (kJ), not "1 electricity". Each leg carries the domain of its own kind:

- the goods leg reads in engineering terms;
- the money leg reads in financial terms;
- the bundle as a whole derives **mutual exchange**;
- on export, each leg becomes its own BitPads record in its own domain, joined by compound continuation.

One mechanism covers cows, kilojoules, compute hours and contract labour. The general domain (10) remains for records with no conserved quantity, such as work notes and journal entries.

### 7.5 One line, many printouts

The same line prints differently depending on the domain of its ends. The archetype never changes:

| Ends | Archetype (kernel) | Printout (domain pack) | BitPads export |
| --- | --- | --- | --- |
| battery → CPU | source → sink | "Battery-01 supplied \~76 J to CPU" | domain 01, pair 0000, quantity J |
| cash → supplier | source → sink | "Paid supplier $76 from cash" | domain 00, pair per the financial table, quantity USD |
| pharmacy → patient | source → sink | "Dispensed 76 mg to patient" | domain 11 + 0x03, quantity mg |

### 7.6 From a line to a BitLedger record

Every field of BitLedger's 40-bit record comes from the line or the Register:

| BitLedger field | Taken from |
| --- | --- |
| value, 25 bits (N = A × 2^S + r) | the measure, in the kind's declared scale |
| rounding flags | `~` |
| direction | glyph 1 |
| status: past or future | glyph 2: fact or possible |
| debit or credit primary | which end is the subject |
| account pair, 4 bits | derived archetype, then the domain pack's table |
| completeness | the head letter's "more follows" bit |
| session domain and quantity type | the domain and unit of the ends |

**Export is lossless** for any flow within BitLedger's limits.

> **Open: a thing whose domain cannot be derived**
>
> 1. **Default to general (recommended).** Matches ZAKO's practice for work and journal records. Nothing is refused for lack of a label.
> 2. **Refuse at creation.** Forces clean records, at the cost of friction for every new kind of thing.
> 3. **Infer it at print time** from the kinds that flow through the thing. Convenient, but the reading of an old record could change as new flows arrive.

> **Open: the financial table**
>
> The ZAKO codebook's financial pairs (receivable / income, tax / payable and so on) differ from the 14 pairs in the original BitLedger specification. Only three codes agree across domains: state commit, correction and compound continuation.
>
> 1. **Follow the ZAKO codebook (recommended).** It is the table BitPads implementations in this ecosystem use.
> 2. **Follow the original BitLedger table.** Better for exchange with BitLedger-only counterparts.
> 3. **Carry both as separate financial packs.** The archetype is the same; only the export table differs.
>
> Either way, archetypes with no direct financial code (transformation, aggregation, mutual exchange) need a written rule, most likely export as a compound.

> **Open: what flows point at**
>
> 1. **Accounts, with a default account per party and unit (recommended).** Precise where it matters, short where it doesn't.
> 2. **Accounts always.** Every party must declare an account before its first flow.
> 3. **Parties always,** with classes inferred from kind. Shortest lines, but internal transfers and receivables can't be told apart.

## 8. Packs, views, the Register and the Books

Everything above the kernel is either a **pack** (data the log adopts) or a **view** (a computation over the containers). Neither can change what a sealed line means.

### 8.1 Packs

A pack is a small, versioned, hashed set of declarations that a log adopts by reference:

| Pack | Declares | Example |
| --- | --- | --- |
| **label** | words for (position, phase, kind), in one language | `en@1`: `>.` + money = PAY |
| **kind** | kind trees and units, with scale and whether they are conserved | tokens, J, USD, mmHg |
| **domain** | how a domain prints flows and maps archetypes to its pair codes | `fin@1` with account classes; `eng@1`; `health@1` |
| **policy** | rules beyond segment 0: limits, required approvals | "tasks over 10,000 tokens need a grant" |
| **interface** | screens and controls, written in Loom | the agent operator's Now screen |

Adopting a pack is itself a line, so every log states exactly which wording and rules it was read under.

### 8.2 The Register

The Register holds every **is** fact in force: names, kinds, domains, classes, units, properties. A value is never erased. A later fact supersedes it, and the Register can answer what a thing was at any past moment.

### 8.3 The Books

The Books hold every **to** fact, rolled up along containment. With domains and, for money, account classes, they print as statements in **any** conserved unit:

- **a balance sheet per unit:** what each pool holds, what is committed or owed, what remains to the owner;
- **an income statement per unit:** what was produced, granted or received, and what each task consumed.

A task's energy use and a supplier payment are two lines of the same statement form, in different units. The kernel model's Books test rebuilt today's Books from flow facts alone and matched them exactly.

### 8.4 Views and caches

A view is a pure function of the containers at a moment: the Now screen (what is open, what just closed, recent samples, refusals, gaps), the authority trace for a grant, a statement. Caches of views are allowed for speed but are never authoritative; a reader can always throw one away and recompute it.

### 8.5 Interfaces as a pack: Loom

Loom is a small language for interfaces built on STREAM, written by operators rather than developers. A Loom program declares views, the forms that write lines, the rules that refuse or flag, and automations that **propose** lines rather than write them. An automation submits only with a grant. Loom programs are packs: adopted by a line, hashed, and judged by the same kernel.

> **Open: how a log pins its packs**
>
> 1. **By hash, at adoption (recommended).** A line names the pack and its fingerprint; any later change is a new pack and a new adoption line.
> 2. **By name and version only.** Shorter, but two readers with different copies of `en@1` can print the same log differently.
> 3. **Embedded in segment 0.** Fully self-contained, but every wording change reseals the kernel, which defeats section 3.2.

## 9. Integrity: canonical form, seals and verification

A log is trustworthy only if any reader, anywhere, computes the same state and the same fingerprints from it. Three mechanisms guarantee that.

### 9.1 One canonical form

Every line has exactly one canonical spelling: the expanded full line. Header rows, packed and spaced spellings, and any dense storage form all decode to it. **Only the canonical form is hashed.** A log can be re-spelled for reading or storage without changing a single fingerprint.

### 9.2 Segments and seals

A log is cut into segments. Each segment ends with a seal: an **in, out of** fact (`].`) whose kind is the seal and whose measures are the line count and the SHA-256 of the segment's canonical lines. Each seal also covers the previous seal's fingerprint, so the segments form a chain. Altering, inserting or dropping any line breaks every later seal.

Segment 0 is sealed the same way. Its fingerprint **is** the kernel's identity.

### 9.3 Verification

To verify a log, a reader:

1. folds segment 0 and checks its seal, then re-reads it under the finished rules (section 4.2);
2. checks the genesis bundle is the first entry of the working log, and the only one;
3. folds every later line, checking each against the rules in force and each seal against its segment;
4. recomputes the views it needs, ignoring any caches.

Refusals are recorded, not hidden. A refused submission becomes a line saying what was refused and why, so the log shows attempts as well as acts.

### 9.4 Known gaps in kernel v1

The current Rust build predates this model and has three integrity gaps that the model closes with segment 0 rules:

| Gap | Fix in the model |
| --- | --- |
| a log whose first entry isn't genesis still opens | rule: the first fact is a boundary into the log |
| a second genesis mid-file replaces the root | rule: one root per log; genesis only at position 0 |
| verify doesn't catch either | verification step 2 above |

> **Open: when to seal**
>
> 1. **By count or time, whichever comes first (recommended).** Bounded verification cost and a bounded window of unsealed lines.
> 2. **At every commit.** Strongest, but a busy agent log seals hundreds of times a minute.
> 3. **On demand only.** Cheapest, but an unsealed tail can be long and quietly altered.

> **Open: text or binary as the canonical form**
>
> 1. **Text full lines (recommended).** Any person can inspect what was hashed; any language can reproduce it.
> 2. **Binary fact words** (a 16-bit fact header plus values). Denser and faster, with the 8th bit free for "more follows". The text becomes a rendering, and a reader must trust its decoder.
> 3. **Both, hashed separately.** Maximum flexibility, but two fingerprints per segment invite disagreement.

## 10. Open work and conclusion

### 10.1 The work that decides the design

In order, each step either confirms the model or forces a change before anything is built on it:

1. **The derivability test.** Over the 75-entry corpus, derive frame/world, sign/substance and self/other from kind and roles alone. If all derive, the 6-bit stored type stands.
2. **Fix the glyphs and the head letter.** Freeze the 16 glyphs and the head letter's bit layout, since every later fingerprint depends on them.
3. **Write the seed and its test vectors.** The short published text of section 4, with vectors for segment 0, the conformance logs and a set of packed lines.
4. **The line grammar as a spec.** Full lines, header mode, expansion and the header policy, with a round-trip test from today's JSON.
5. **The archetype derivation and two domain packs.** `eng@1` and `fin@1`, with a BitLedger 40-bit exporter and a round-trip test.
6. **Rebuild the Rust kernel on the model.** Replace the text descriptor with the seed reader, and close the v1 genesis gaps.
7. **Record the decisions** in the lineage register, so each choice above carries an ID and a reason.

### 10.2 Conclusion

STREAM's kernel starts from one distinction and four relations, and it holds no words. Its acts are 6-bit types, its facts have four roles, and its state is four containers. A short seed and a reader of three nested loops are enough to build it, check it and run it.

On that base, a log line becomes something close to a sentence in a very small language. Two glyphs say what happened and when, one letter says what follows, and position says the rest. The result is 8 to 25 characters a person can read and a machine can verify. Flows join the wider world of BitPads and BitLedger without a single added field, because the domain belongs to the things, not the lines.

What remains is to fix the symbols, publish the seed, and prove on real logs that nothing the line leaves out is ever needed.

## Appendix A. Lineage of the design

Each row is one step in how the design arrived here, with the document and section that records it. Links point at the `claude/stream-logging-handover-5juejo` branches of [`babbworks/stream`](https://github.com/babbworks/stream/tree/claude/stream-logging-handover-5juejo) and [`babbworks/ww-standard`](https://github.com/babbworks/ww-standard/tree/claude/stream-logging-handover-5juejo), and at [`babbworks/mobileos`](https://github.com/babbworks/mobileos) for the ZAKO sources. The steps in A.4 are not yet in any repository; this paper is their only written record.

### A.1 Origins: the journal, the act, the books

| Step | One line | Reference |
| --- | --- | --- |
| Origin | Why a single log, and what problem it answers | [creation/analysis/01-origin.md](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/creation/analysis/01-origin.md) |
| Journal draft and trial | The first notation and a trial run against real work | [02-journal-draft-and-trial.md](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/creation/analysis/02-journal-draft-and-trial.md) |
| The act and the byte budget | One act per line, and how many bytes it may cost | [03-the-act-and-the-byte-budget.md](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/creation/analysis/03-the-act-and-the-byte-budget.md) |
| Verbs as the type | The verb, not the field set, types a line | [04-verbs-as-the-type.md](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/creation/analysis/04-verbs-as-the-type.md) |
| Lineage concepts | The inventors and ideas the lenses are named after | [05](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/creation/analysis/05-lineage-concepts-bundy-to-pacioli.md) and [06](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/creation/analysis/06-lineage-concepts-burroughs-to-lovelace.md) |
| Traceability | Every act traces to an authority and a root | [07-traceability.md](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/creation/analysis/07-traceability.md) |
| Single letters and profiles | Short codes, and profiles as the home for domain words | [08-single-letters-and-profiles.md](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/creation/analysis/08-single-letters-and-profiles.md) |
| ASCII and control characters | Control characters belong to the wire, never the log | [09-ascii-and-control-characters.md](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/creation/analysis/09-ascii-and-control-characters.md); decision ZAK-13 |
| Verbs and phases | Instant, begin, end and sample as part of the type | [10-verbs-and-phases.md](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/creation/analysis/10-verbs-and-phases.md) |
| Formulas | Derived values as formulas over the log | [11-formulas.md](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/creation/analysis/11-formulas.md) |
| The Books | Flows, pools and conservation as a fold | [12-the-books.md](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/creation/analysis/12-the-books.md) |
| Relativity of data | Every view is relative to a frame; the log is the one fixed thing | [13-relativity-of-data.md](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/creation/analysis/13-relativity-of-data.md); [overview](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/overview/the-relativity-of-data.md) |
| Everything is an entry | Packs, rules and interfaces are entries too | [14-everything-is-an-entry.md](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/creation/analysis/14-everything-is-an-entry.md) |
| Language and first build | Rust for the kernel; the first implementation | [15](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/creation/analysis/15-language-choice.md) and [16](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/creation/analysis/16-first-implementation.md) |
| Interface design | The Now and Act screens for the agent operator | [17-interface-design.md](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/creation/analysis/17-interface-design.md) |
| N15: kernel, packs, views | The agreed vocabulary: kernel, pack, Register, view, cache, Books, frame | [STREAM-NOTATION-v0.1-DRAFT.md, N15](https://github.com/babbworks/ww-standard/blob/claude/stream-logging-handover-5juejo/proposals/stream-journal/STREAM-NOTATION-v0.1-DRAFT.md#n15-kernel-packs-views-and-the-relativity-of-data) |
| Decisions register | 85 decisions and 44 terms, each with ID and reason | [LINEAGE.md](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/creation/LINEAGE.md) |
| Handover | Vocabulary, decisions, open questions, conventions | [HANDOVER.md, §2–§9](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/creation/HANDOVER.md) |

### A.2 The kernel model: 26 phases

| Phase | One line | Reference |
| --- | --- | --- |
| 1. The inherited design | A 3,688-byte text descriptor, eight bootstrap verbs, JSON payloads | [OVERVIEW, Arc I](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/OVERVIEW.md#arc-i-the-kernel-as-built); [DIAGRAMS §1](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/DIAGRAMS.md#1-kernel-v1-the-text-descriptor-as-built) |
| 2. Recording what was agreed | N15 and the lineage register | [OVERVIEW, Arc I](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/OVERVIEW.md#arc-i-the-kernel-as-built) |
| 3. The kernel in a browser | Storage split out, WebAssembly build, Now and Act screens | [OVERVIEW, Arc I](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/OVERVIEW.md#arc-i-the-kernel-as-built); [web/README.md](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/web/README.md) |
| 4. The very beginning | Two genesis holes found in kernel v1 | [OVERVIEW, Arc II](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/OVERVIEW.md#arc-ii-questioning-the-beginning); [DIGEST §10](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/DIGEST.md#10-kernel-v1-issues-found-rust-unchanged) |
| 5. Mapping the kernel's contents | Ten parts in a chain; the kernel was really two things | [OVERVIEW, Arc II](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/OVERVIEW.md#arc-ii-questioning-the-beginning) |
| 6. A kernel that unfolds itself | Kernel = fold(extend, Seed, nodes), with a fixed-point test | [OVERVIEW, Arc II](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/OVERVIEW.md#arc-ii-questioning-the-beginning); [DIAGRAMS §2](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/DIAGRAMS.md#2-iteration-2-a-kernel-that-unfolds-itself-from-a-node-tree) |
| 7. One primitive: the boundary | Four relations and 64 positions from one distinction | [OVERVIEW, Arc III](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/OVERVIEW.md#arc-iii-deriving-the-codebook-from-logic) |
| 8. First placement of ZAKO's 64 | 32 positions plus phases; a forked BitPads opening proposed | [OVERVIEW, Arc III](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/OVERVIEW.md#arc-iii-deriving-the-codebook-from-logic); [DIGEST §9](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/DIGEST.md#9-source-divergences-to-raise-with-zakos-owner) |
| 9. Unfolding from the zero byte | The kernel becomes segment 0, closed by a seal | [OVERVIEW, Arc III](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/OVERVIEW.md#arc-iii-deriving-the-codebook-from-logic); [DIAGRAMS §3](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/DIAGRAMS.md#3-iteration-3-unfolding-from-the-zero-byte-32-positions) |
| 10. The chain of distinctions | Each link graded forced, strong or convention | [OVERVIEW, Arc III](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/OVERVIEW.md#arc-iii-deriving-the-codebook-from-logic) |
| 11. How the reader operates | Parse, decode, check order, apply, hash | [OVERVIEW, Arc III](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/OVERVIEW.md#arc-iii-deriving-the-codebook-from-logic) |
| 12. Freed from any one encoding | Logic and shape fixed; spelling free | [OVERVIEW, Arc III](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/OVERVIEW.md#arc-iii-deriving-the-codebook-from-logic) |
| 13. Reader and kernel told apart | The seed is the program; the kernel is data | [OVERVIEW, Arc III](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/OVERVIEW.md#arc-iii-deriving-the-codebook-from-logic) |
| 14. What comes before the seed | S0 as four empty containers | [OVERVIEW, Arc IV](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/OVERVIEW.md#arc-iv-the-absolute-beginning) |
| 15. The seed needs a text | A short text plus test vectors ends the regress | [OVERVIEW, Arc IV](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/OVERVIEW.md#arc-iv-the-absolute-beginning); [DIGEST §7](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/DIGEST.md#7-the-seed-and-the-unfolding) |
| 16. Seeing it | An infographic and the assembly-style seed stepper | [OVERVIEW, Arc IV](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/OVERVIEW.md#arc-iv-the-absolute-beginning); [DIGEST, shareable pages](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/DIGEST.md#shareable-pages-made-along-the-way-claudeai-private-to-the-owner) |
| 17. The theory of the four relations | The 2×2 of standing and crossing, and each relation's logic | [DIGEST §3](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/DIGEST.md#3-the-four-relations) |
| 18. Identity without names | Identity is the address of the act that made a thing | [OVERVIEW, Arc V](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/OVERVIEW.md#arc-v-a-model-built-from-distinctions) |
| 19. The ASCII-sized type | The type tree reaches 7 bits, ASCII's 128 codes | [OVERVIEW, Arc V](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/OVERVIEW.md#arc-v-a-model-built-from-distinctions) |
| 20. Four roles and the fact shape | Subject, object, kind, measure; the role decides the encoding | [DIGEST §4 and §6](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/DIGEST.md#4-the-model); [DIAGRAMS §5](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/DIAGRAMS.md#5-current-anatomy-of-one-entry-a-tool-call-ending) |
| 21. The unfolding rebuilt on facts | Seed contents, segment 0 order, genesis as a bundle | [DIGEST §7](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/DIGEST.md#7-the-seed-and-the-unfolding); [DIAGRAMS §7](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/DIAGRAMS.md#7-current-the-loading-sequence-step-by-step) |
| 22. Names out of the kernel | Names move to label packs; the fingerprint ignores wording | [OVERVIEW, Arc V](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/OVERVIEW.md#arc-v-a-model-built-from-distinctions); [DIAGRAMS §4](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/DIAGRAMS.md#4-current-architecture-seed-segment-0-label-packs-logs-the-four-containers) |
| 23. The recursion | Every distinction begets its own into and out of | [DIGEST §1](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/DIGEST.md#1-primitives-and-operations) |
| 24. Mapping the multiplication | Four operations, twelve steps, four candidates collapsed | [DIGEST §2](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/DIGEST.md#2-the-derivation); [DIAGRAMS §6](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/DIAGRAMS.md#6-current-how-the-model-multiplies-from-one-boundary) |
| 25. The 128-position model | Self versus other; 51 ZAKO verbs placed, 35 proposed, 42 open | [DIGEST §5](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/DIGEST.md#5-the-128-positions) |
| 26. Testing the model | 74 of 75 round trip; Books identical; four refinements | [DIGEST §8](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/DIGEST.md#8-test-results-test); [test/](https://github.com/babbworks/stream/tree/claude/stream-logging-handover-5juejo/docs/kernel-model/test) |
| Comparing the iterations | Every design dimension traced version by version | [OVERVIEW, dimensions table](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/OVERVIEW.md#the-main-design-dimensions-version-by-version); [DIAGRAMS §8](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/kernel-model/DIAGRAMS.md#8-comparing-the-iterations) |

### A.3 External sources

| Source | One line | Reference |
| --- | --- | --- |
| ZAKO codebook | The 64 verbs, domain declarations, and the financial and engineering pair tables | [ZAKO-Codebook-Standard-v1.md, §3–§6](https://github.com/babbworks/mobileos/blob/HEAD/ZAKO/CORE/ZAKO-Codebook-Standard-v1.md) |
| ZAKO wire conventions | The BitPads session header, its domain field and compound patterns | [ZAKO-Wire-Conventions-v1.md, §4](https://github.com/babbworks/mobileos/blob/HEAD/ZAKO/CORE/ZAKO-Wire-Conventions-v1.md) |
| BitPads as accounting core | BitLedger's Universal Domain and the 16 engineering archetypes | [BitPads-as-ZAKO-Accounting-Core.md, §1.3 and §2](https://github.com/babbworks/mobileos/blob/HEAD/ZAKO/ACCOUNTING/BitPads-as-ZAKO-Accounting-Core.md) |
| Loom | The interface language, its pack format and run form | [LOOM-DESIGN-v0.1.md](https://github.com/babbworks/stream/blob/claude/stream-logging-handover-5juejo/docs/loom/LOOM-DESIGN-v0.1.md); [spec/loom/](https://github.com/babbworks/stream/tree/claude/stream-logging-handover-5juejo/spec/loom) |

### A.4 After the kernel model: not yet in a repository

| Step | One line | Where it is written up |
| --- | --- | --- |
| 27. Idle capacity rejected | Most of the 128 cells had no use; capacity should not sit idle | this paper, §5.2 |
| 28. Six bits stored, three derived | The 128 grid becomes a map; only relation, direction, modality and phase are stored | §5.2 |
| 29. Naming criteria | Words keyed by position, phase and kind; bounded synonym sets | §5.3 |
| 30. The journey diagram | An integrative picture of the unfolding from one mark | [From One Mark](https://claude.ai/artifact/KVQy9vBC2aovthf2yBy5Sb) (private) |
| 31. Logs in the new meanings | Real entries rewritten as fact bundles | §2.5, §6.1 |
| 32. Two glyphs for 64 types | Relation and direction in one symbol; modality and phase in another | §6.3 |
| 33. Full lines and header runs | Two modes, one canonical form, and a policy of which types may use headers | §6.5, §6.6 |
| 34. Order is meaning | Head letter, field letters ended by capitals, fields by position | §6.2, §6.4 |
| 35. The bits of an ASCII character | Why a field letter carries 5 bits, and where more can be squeezed | §6.2, §6 boxes |
| 36. BitLedger's account pairs | The pair mixes questions the model keeps separate | §7.2, §7.6 |
| 37. Flows between accounts | Accounts declared once; classes for finance only | §7.3, §7 boxes |
| 38. Domains from BitPads | The domain belongs to the thing at creation; the engineering archetypes are the universal layer | §7.2, §7.3, §7.5 |
| 39. Purchases as two legs | No hybrid domain: a purchase is a mutual exchange of two kinds | §7.4 |
| 40. The reader as three loops | Line, fact and field loops mirror containment, roles and order | §4.3, §4.4 |
