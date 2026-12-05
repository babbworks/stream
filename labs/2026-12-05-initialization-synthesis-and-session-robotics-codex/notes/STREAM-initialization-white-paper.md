# Stream initialization: from a first distinction to a recordable system

**Working white-paper draft | 5 December 2026**  
**Scope:** a candidate mathematical lineage, from a first distinction through frame/world, with competing paths and the work remaining before a first arbitrary entry.

Stream begins with a question: how little must be given before a system can begin to distinguish, relate, and act? The intention is to start with the fewest assumptions and operations that can do useful work, make each one visible, and follow their consequences as carefully as possible. A starting point is not claimed to be absolute nothing; it is a compact, explicit contract from which a reader can calculate.

From that beginning, the project seeks relationships that can themselves be related and reused. A distinction can become an input to another operation; a result can become a reference; a sequence of operations can form a pattern available to later calculations. Baskets and auxiliary formulas carry selected results along competing and complementary paths, allowing the construction to grow while keeping its dependencies inspectable.

The destination is a system that can **record what it knows and serve as an operational setting for action**: one in which membership, identity, capability, directed change, and their contexts can be expressed in compact forms and evaluated under explicit rules. A log and reconstructible views may preserve the system's relationships; a kernel and reader may use them to interpret, check, and process new entries. The work aims to make the same foundational structure useful both in bringing the system into being and in its continuing operation.

This paper presents the strongest continuous candidate path developed so far, together with its alternatives and the questions that remain. Its purpose is to make the unfolding tangible enough to examine on a whiteboard, test in code, revise when evidence demands it, and eventually specify with precision.

> **Reading key.** GIVEN identifies a premise or selected rule. CALCULATED follows inside the stated model. INTERPRETED assigns a role or label. RECORDED means information has been retained in a representation. OPEN identifies an unresolved bridge. A worked result is not an owner-approved kernel law.

## Abstract

Stream seeks a compact way to express relationships, operations, and their consequences in a system. This draft follows one coherent research path: a binary distinction is crossed; results are compared with selected references; four relation positions are formed; each position is paired with an act direction; claims about acts are distinguished; and the relationship between a modeled effect and a record is opened for analysis. The resulting calculations offer candidates for a reusable kernel, compact coordinates, and reconstructible views.

The path combines exact finite arithmetic with explicit design choices. Its principal achievement is not a finished derivation of every Stream meaning. It is an inspectable chain: at each stage we can state the inputs, the operation, the result, what must be carried, and where alternatives compete. It also exposes where a compact address needs additional context, and where a proposed effect needs a concrete state and rule. The practical destination is an initialization contract that makes a first arbitrary log entry possible; that contract is not yet complete.

## 1. The objective and the boundary of the model

The intended reader is a designer tracing initialization at whiteboard scale and later translating the account into a kernel and reader. The running example is deliberately small: two values, `0` and `1`. They are modeled states, not a claim that a physical machine starts with no state. A mark may be interpreted as a distinction; a physical boundary, container, metric space, clock, log, or English word is not required by the arithmetic below.

The chain distinguishes an available rule, a performed application, its result, an inspectable expression, and a retained record. Some operations can be derived or reconstructed under chosen assumptions; other inputs and laws must be specified. Implementations require a physical carrier and working state. This exploration does not establish computation without memory or a guarantee of erasure.

### Lineage map

```text
GIVEN:  B={0,1}, start 0, X(x)=1-x, equality, ordered roles
         │
         ├── X(0)=1 ── X(1)=0 ──> return to start
         │              │
         ├── first origin/destination as two references
         │              │
         └── compare each destination with each reference
                        ↓
            four positions (d,q), candidate labels
                        ↓
       four relations × two candidate act directions = eight
                        ↓
       eight acts × two claim modes = sixteen
                        ↓
       frame/world coordinate = candidate thirty-two positions
                        ↓
       sign/substance, self/other and subsequent contracts: OPEN
```

At each arrow, the count and the behavior are different questions. A product can enumerate positions without proving that every position is a useful independent operator.

## 2. First distinction, crossing, and return

**Given (binary witness).** Let `B={0,1}`, `S0=0`, and define crossing by `X(x)=1-x`. This rule is selected for the witness; it is not forced by the mere existence of a distinction.

```text
┌─ FIRST TRANSITION ─────────────────────┐
│ S0 = 0                                 │
│ S1 := X(S0) = 1 - 0 = 1               │
│ 0 ───────── X ─────────> 1            │
└────────────────────────────────────────┘

┌─ SECOND TRANSITION ────────────────────┐
│ S2 := X(S1) = 1 - 1 = 0               │
│ 1 ───────── X ─────────> 0            │
│ S2 = S0 as values                      │
└────────────────────────────────────────┘
```

The ordered sequence makes change and return available in the model. `S0` and `S2` have equal values but occupy different sequence positions. The equality does not retain an occurrence history by itself. The first crossing can be investigated as an `in`-like arrival, while the ordered arrow also has a `to`-like destination role; whether either interpretation becomes an operator is open.

> **Research lineage · George Spencer-Brown, *Laws of Form* (1969).** The earlier Stream lab explicitly identifies this work as a source for its mark, calling, crossing, and re-entry vocabulary. Spencer-Brown begins from distinction and develops a calculus of forms. Our binary witness is an exploratory model; its equivalence to that calculus has not been established. **Status:** direct lineage recorded in the lab; when it first entered the owner's thinking remains open. Sources: [*Laws of Form*, first chapter and initial laws](https://sites.ufpe.br/wp-content/uploads/sites/49/2021/10/Ciber-3a-29-out.-Spencer-Brown-Laws-of-Form.pdf#page=25); Muse lineage register L-010.

> **Research comparison · Charles Sanders Peirce, existential graphs.** Peirce's graphical logic uses a sheet of assertion and cuts in a formal logical system. The earlier lineage assessment considered this a significant comparison for Stream's early distinctions. A Peircean cut has defined logical meaning; it should not be equated automatically with our crossing rule. **Status:** retrospective comparison, prior influence unconfirmed. Source: [Stanford Encyclopedia of Philosophy, “Peirce's Deductive Logic”](https://plato.stanford.edu/entries/peirce-logic/); Muse lineage register L-012.

> **Research previously reviewed · Zundel, la Cour, and Dragsdahl Lauritzen.** Their chapter “Spencer Brown's Paradox” examines distinction and re-entry in an organizational and philosophical setting. The existing Stream review uses it to investigate broader implications while distinguishing that interpretive reading from a formal kernel proof. **Status:** previously reviewed and discussed; the chapter is an interpretation, not an adopted calculus. Sources: [published chapter record](https://doi.org/10.1108/S0733-558X2021000073b010) and the local [Stream review](https://github.com/babbworks/stream/blob/main/docs/creation/review/06-spencer-browns-paradox-and-stream.md).

**Competing and complementary paths.** The first identifiable referent may be the result, the occurrence, or a transition with input, operation, and result as aspects. A mark that maps both inputs to `1` is an alternative idempotent operation: `mark(0)=1`, `mark(1)=1`. It differs from the toggling crossing `X`. The spatial picture of two sides or a tour can guide interpretation, without adding physical space as a premise.

## 3. References, comparison, and the first four positions

Define the origin and destination of the first crossing as references: `rO:=S0=0` and `rD:=S1=1`. The assignment `:=` selects a role; the values come from the transition. Let `eq(a,b)` return `1` if `a=b`, otherwise `0`.

```text
┌─ COMPARISON LINEAGE ──────────────────────────────────┐
│ X(0)=1; compare 1 to rO=0: eq(1,0)=0                 │
│ X(0)=1; compare 1 to rD=1: eq(1,1)=1                 │
│ X(1)=0; compare 0 to rO=0: eq(0,0)=1                 │
│ X(1)=0; compare 0 to rD=1: eq(0,1)=0                 │
└───────────────────────────────────────────────────────┘
```

| Crossing | First origin `rO=0` | First destination `rD=1` |
|---|---:|---:|
| `0 -> 1` | `0` | `1` |
| `1 -> 0` | `1` | `0` |

The four positions come from two crossings crossed with two selected reference roles. They are not four distinct comparison values. If the reference remains fixed at `1`, only two of the four input cases are reached. Equality reports a relationship between supplied values; it does not itself prove that a physical event happened.

Write `d` for the crossing start, `r` for the reference, `after=1-d`, and `q=[after=r]`. In this binary witness `q=d XOR r`. The map `(d,r) -> (d,q)` is reversible because `r=d XOR q`.

```text
┌─ CANDIDATE BRIDGE TO THE EARLIER FORMAL TABLE ──────────┐
│ (d,q)=(0,1) -> in     first crossing; match            │
│ (d,q)=(1,1) -> is     second crossing; match           │
│ (d,q)=(0,0) -> may    first crossing; nonmatch         │
│ (d,q)=(1,0) -> to     second crossing; nonmatch        │
└─────────────────────────────────────────────────────────┘
```

This bridge **interprets** a match/nonmatch as the earlier assertion forms and the two crossings as direction forms. The earlier probe constructs `P(M,M)`, `P(M,X(M))`, `P(C(M),M)`, and `P(C(M),X(M))` and attaches those relation labels; its rewrite laws alone do not establish this interpretation. `may` as nonmatch does not establish permission, and `to` as nonmatch does not establish transfer. Calculation order can assign positions, but does not alone justify the English labels. See Appendix A for rival mappings.

## 4. From positions to operators and acts

A position selects or identifies a case; an operator takes inputs and produces an output; an address encodes an identity. These can be connected, but are not interchangeable. For a candidate membership condition `m` the following bit transformations are precise:

```text
┌─ THREE UPDATE PATHS ───────────────────────────────────┐
│ SET/CLEAR: set(m)=1; clear(m)=0                        │
│ TOGGLE:    toggle(m)=1-m                              │
│ WRITE:     write(m, desired)=desired                  │
│ set(m)=write(m,1); clear(m)=write(m,0)                 │
│ toggle(m)=write(m,1-m)                                 │
└────────────────────────────────────────────────────────┘
```

Set and clear are idempotent as state transformations; toggle is an involution. Their admissibility, authority, and occurrence are separate questions. A candidate `in` state can also be modeled as a set: `IN_test(B,x)=[x in B]` checks membership; `IN_add(B,x)=B union {x}` produces an updated set. Set operations are supplied in this witness and are not yet derived from the mark.

> **Research comparison · Carl Adam Petri, Petri nets.** Petri nets model states and transitions using places, tokens, and firing rules; they offer an established way to study concurrency and reachability. The Stream lineage assessment also flagged conservative nets as relevant to future questions about quantities. Our one-bit membership update is not a complete Petri net, and conservation has not been derived here. **Status:** retrospective comparison, early influence unconfirmed. Source: [TU Dortmund, Petri-net overview and formal definition](https://ls4-www.cs.tu-dortmund.de/APNN-TOOLBOX/petrinets/petrinets_en.html); Muse lineage register L-018.

For a selected binary condition, record `(before,after)` and calculate `change=before XOR after`. The four combinations are `00` unchanged absent, `01` rising, `10` falling, and `11` unchanged present. If `change=1`, the after bit distinguishes the two orientations under a selected convention. Conversely, `before=after XOR change`. Thus a separate direction bit can be inferred **when the required values and rule are available**. This does not prove that every Stream act is a binary state change, nor that all later direction meanings are identical.

The roadmap's next candidate is `4 relation positions x 2 act directions = 8`. The direction used to construct the candidate relation pair and the later act-direction coordinate occupy different roles; they must not be silently treated as the same bit.

### 4.1 Baskets and sidecar calculations: a central construction method

The basket is the carrier passed from one operation to the next. It may contain only a result, or it may contain selected references, differences, expressions, positions, or other information. Its contents are a design choice made according to what later operations must be able to calculate. A basket is a mathematical description of carried information; an implementation still needs working storage while it processes it.

A **sidecar formula** is a complementary calculation that receives information from the unfolding and supplies a result or retained summary to a later step. It need not be a sidecar *file*, and it need not be stored separately from the basket. The rule must exist in the reader or another available representation before it can process inputs. The following diagram names the mechanism without deciding its physical implementation:

```text
┌─ MAIN PATH ──────────────────────────────────────────────┐
│ basket Bn + applicable operation un                     │
│               ↓                                        │
│ primary result yn ───────────────────────────────┐       │
└─────────────────────────────────────────────────┼───────┘
                                                  ↓
┌─ SIDE PATH ──────────────────────────────────────────────┐
│ side state Kn + selected information from Bn,un,yn       │
│               ↓                                        │
│ Kn+1 = H(Kn,Bn,un,yn)                                   │
└──────────────────────────────────┬──────────────────────┘
                                   ↓
┌─ CARRY ──────────────────────────────────────────────────┐
│ Bn+1 = G(Bn,un,yn,Kn+1)                                │
└─────────────────────────────────────────────────────────┘
```

For a fully specified deterministic instance, write `yn=A(Bn,un)`, `Kn+1=H(Kn,Bn,un,yn)`, and `Bn+1=G(Bn,un,yn,Kn+1)`. `A`, `H`, `G`, the initial values, and the ordering are *parameters of a proposed model*, not three laws proved by the mark. Some paths use no side state, set `H` to a trivial rule, or pass the side result directly to a consumer rather than putting it in a durable basket. A side calculation can run conceptually alongside other calculations once its own inputs are available; that does not assert machine-level parallel execution.

> **Research connection · Leslie Lamport and Stephan Merz, auxiliary variables.** Their work studies history, prophecy, and stuttering variables in TLA+ specifications, including the conditions under which an augmented specification corresponds to the original. This is a comparison for our question of what side information tracks. Stream's baskets and sidecar formulas are broader design proposals and are not claimed to be the same construction. **Status:** newly consulted comparison; not adopted. Source: [“Auxiliary Variables in TLA+”](https://arxiv.org/abs/1703.05121).

#### First-crossing worked sidecar

Use the binary witness: `B0=0`, `X(x)=1-x`, and `y0=X(B0)=1`. Let a sidecar calculate the immediate difference:

```text
main:       B0=0 ── X ──> y0=1
sidecar:    k1 := B0 XOR y0 = 0 XOR 1 = 1
carry:      B1 := (y0,k1) = (1,1)
recover:    B0 = y0 XOR k1 = 1 XOR 1 = 0
```

The sidecar's `1` is the result of a specific difference calculation, not automatically a record, label, or proof of an occurrence. The reconstruction recovers the immediate before bit only under the specified binary XOR rule. If `B1` is passed onward, a later consumer can recover the bit without re-reading the initial seed value; it still needs the applicable reconstruction rule. Full earlier history cannot generally be recovered from one resulting pair.

#### Competing basket paths

| Carrier | Contents | Supports | Does not generally preserve |
|---|---|---|---|
| Result basket | `y` | Next operation that needs the result | Prior input or operation identity |
| Difference basket | `(y, before XOR y)` | Recover the immediate before bit in this binary model | Arbitrary earlier history |
| Expression basket | `(expression, y)` | Inspect the described application and result | Proof that the expression was executed |
| Identity basket | `(y, operation-ID)` | Distinguish operations under an available mapping | Prior input unless otherwise known |
| Context basket | `(y, selected references, context)` | Later comparisons and contextual classification | Uncarried inputs or unauthenticated claims |

A sidecar may, for example, maintain a selected reference, calculate a comparison, update a compact mask, or classify a claim from available typed context. These can be complementary to the main path or alternative decompositions of the same calculation. Multiple sidecars require explicit inputs, ordering/dependencies, and a rule for combining their outputs; a dependency graph avoids assuming that all paths can run simultaneously. Saving a side result is distinct from calculating it, and a cache is distinct from the source it summarizes.

## 5. Compact carriers and field alternatives

Four independent presence flags need four bits. With example weights `in=1, is=2, may=4, to=8`, the set `{in,may,to}` is `1101` binary, `13` decimal, `D` in hexadecimal notation. A test such as `has_may=[(mask AND 0100)!=0]` recovers that flag. One printable ASCII `D` is a byte encoding the character; the underlying nibble is four bits. A bit mask is a compact representation, not by itself an authorization or integrity proof.

> **Research connection · Claude E. Shannon, switching algebra (1938).** Shannon's analysis relates algebraic expressions to the behavior of relay and switching circuits. It provides historical mathematical context for using binary operations to calculate combinations. Our particular `in/is/may/to` assignments and byte layouts are Stream proposals, not Shannon's derivation. **Status:** consulted mathematical context; no claim of direct influence on the earlier opening. Source: [“A Symbolic Analysis of Relay and Switching Circuits”](https://www.cs.virginia.edu/~evans/greatworks/shannon38.pdf).

The owner's alternative uses a full byte as four fixed two-bit fields, one per primitive. Fixed field position identifies the primitive; each field can carry one of four codes. Four fields have `4^4=256` possible byte patterns. Several meanings compete:

| Path | Field meaning | Example `01` | What else is needed |
|---|---|---|---|
| A | Current state category | A selected “present” code | A rule for updating or interpreting the category |
| B | Selected bit transformation | A selected “set” code | Current state when the selected operation requires it |
| C | `(before, cross)` | `0` followed by crossing | A rule `after=before XOR cross` and a check of any supplied before |
| D | `(before, after)` | `0 -> 1` | A rule for accepting the transition and its supplied before |

For bits, C and D are interconvertible: `after=before XOR cross` and `cross=before XOR after`. An optional B encoding assigns `00` unchanged, `01` set, `10` clear, `11` toggle. Those four transformations cover all deterministic functions from one bit to one bit; they do not encode arbitrary operands, quantities or authority. A field's role, rather than its raw pattern alone, supplies its interpretation.

An illustrative two-byte allocation is `7-bit verb + 5-bit kind + 4-bit mask = 16 bits`. An illustrative three-byte allocation is `7 + 8 + 4 + 2 = 21 bits`, leaving three bits. These are budgets, not approved headers. A 128-position identity needs seven bits; two phase bits make nine before other fields. Two Braille glyphs can display two byte values, but Unicode glyph storage is not necessarily two bytes.

## 6. Fact, possible, and the operation boundary

An act description `(in,0,1)` can occur as a proposal, a performed modeled update, or a retained account. The pair `(0,1)` alone does not tell us which occurred. A candidate rule check is `possible_by_rule(x,y):=[set(x)=y]`; for `(0,1)` it returns `1`. Applying `set` to current state is a separate step, and retaining an entry is another role.

```text
┌─ COMPATIBLE PATHS ──────────────────────────────────────┐
│ PROPOSE:  (0,1) -> [set(0)=1] -> rule-compatible 1    │
│ APPLY:    current 0 -> set -> current 1                │
│ RECORD:   describe or retain e1=(in,0,1)               │
└─────────────────────────────────────────────────────────┘
```

The earlier fact/possible axis may identify the kind of claim an entry makes. An act that occurred can also have been possible, so actual and possible are not necessarily logical complements. Alternative paths are to carry a claim mode, infer it from a known operation context, or track possibility and application separately. A mode or a consistent entry is not proof of an external occurrence.

The coordinate count `8 x 2=16` is conditional on a usable two-valued distinction. An illustrative layer-only address `8P+2R+D` packs mode `P`, relation number `R` and direction `D`; it is not the full Stream header. The earlier full coordinate is `c=64F+32S+16M+8O+2R+D`, where `R` is four-valued. The differing weights reflect different packed fields.

> **Research connection · Leslie Lamport, the Temporal Logic of Actions.** TLA describes actions as relationships between states and supports reasoning about sequences of behavior. That perspective helps formulate our distinction between a possible transition, an applied update, and a claim about it. **Status:** consulted as a formalization resource; Stream's fact/possible axis is not derived from TLA. Sources: Lamport's [“The Temporal Logic of Actions”](https://www.microsoft.com/en-us/research/publication/the-temporal-logic-of-actions/) and [*Specifying Systems*](https://lamport.azurewebsites.net/tla/book.html), whose overview was previously consulted.

## 7. Frame/world: modeled effect and record

Let `m0=0`, `m1=set(m0)=1`, and `e1=(in,0,1)`. The modeled result `m1` and a description `e1` have different roles even if produced by one process. A record can be a transient value or an entry in an ordered sequence; it need not be a separate file.

```text
┌─ EFFECT AND RECORD ─────────────────────────────────────┐
│ modeled effect:     set(0) = 1                          │
│ description:        e1 = (in,0,1)                       │
│ retained sequence:  L1 = append([],e1)                  │
│ reconstruction:     fold(0,L1) = 1, under a chosen rule│
└─────────────────────────────────────────────────────────┘
```

One candidate `apply_entry(current,(in,b,a))` checks `current=b` and `set(b)=a`, then returns `a`. Alternatives store an operation or an after value and obtain the before value from current replay state. These forms retain different information and permit different checks. A cache or register-like view can be rebuilt from an ordered log **if** the initial state, rules, entries, and other needed inputs suffice.

> **Research lineage assessment · Martin Fowler and event sourcing.** Fowler describes rebuilding application state by replaying an event log. The earlier Stream lineage assessment identified this as prior art for a reconstructible fold; whether it directly influenced the earliest Stream work is unconfirmed. Stream's particular addressed relation model remains its own research question. **Status:** prior art / comparison, direct influence unconfirmed. Source: Fowler, [“Event Sourcing”](https://martinfowler.com/eaaDev/EventSourcing.html); Muse lineage register L-017 and correction L-024.

The earlier frame/world proposal concerns whether a claim is about the record/frame or about the modeled work. Our effect-versus-description example helps expose the issue, but it does not prove that writing a record always means frame or that every represented condition is world. An entry may describe the record itself. The next test is whether target, operands and established context determine the coordinate, and to construct a counterexample where they do not.

> **Research comparison · Niklas Luhmann, systems and environment.** Luhmann's social systems theory uses a system/environment distinction and treats communication as constitutive of social systems. The earlier assessment considered this relevant to Stream's boundary inquiry, while also identifying differences in the role of action. **Status:** retrospective comparison, direct influence unconfirmed; not a derivation of Stream's frame/world bit. Source: [*Unlocking Luhmann: A Keyword Introduction to Systems Theory*](https://www.ssoar.info/ssoar/bitstream/handle/document/81358/ssoar-2021-baraldi_et_al-Unlocking_Luhmann_A_Keyword_Introduction.pdf?isAllowed=y&lnkname=ssoar-2021-baraldi_et_al-Unlocking_Luhmann_A_Keyword_Introduction.pdf&sequence=1); Muse lineage register L-016.

## 8. Readiness and the research frontier

The current path reaches a concrete **frame/world inquiry**, not a completed initialization. The next stages in the earlier map include sign/substance and self/other, followed by phase, context crossings, and fact roles. Their coordinates and counts can be represented; their operational derivation and evidence requirements must be worked out.

A first-entry readiness predicate is not yet defined. It must eventually specify at least the applicable seed and rule versions, representable input, how an entry is delimited and interpreted, the state or references required for its checks, how a result or refusal is produced, and what—if anything—is retained durably. It must also settle the relationship between construction, initial records, replay and first arbitrary input. A kind registry, books, external descriptor, specific CLI, or separate files are not assumed here merely because an implementation might use them.

## 9. Candidate construction of frame/world and sign/substance

This section proposes a runnable *classification skeleton* for the two levels. It answers how the four context positions can be constructed and used once their input roles are available. It does not claim that a bit discovers what an untyped value refers to, that a model controls external reality, or that the earlier semantic readings are already proved.

### 9.1 Establish two independent questions

Take a claim or operation `e` and ask two distinct questions about its **intended target and treatment**:

```text
F(e): What is the claim about?
      0 = the record/frame                 1 = modeled work/world

S(e): What kind of operand is at issue?
      0 = a representation or sign        1 = a thing or condition
```

These are supplied definitions in the candidate contract. The second distinction is not a test of whether a statement is true. “Thing or condition” is a role in the model; it does not itself prove the existence of an external physical object. An event that appends a sign may still be about a world-targeted claim. The storage location of the entry is not enough to decide `F`.

### 9.2 Four positions from two binary inputs

For selected bits `F,S ∈ {0,1}`, calculate a local context index:

```text
context := 2*F + S

┌─ FOUR CANDIDATE CONTEXT POSITIONS ───────────────────────┐
│ F=0 S=0: context=0   frame / sign                       │
│ F=0 S=1: context=1   frame / substance                  │
│ F=1 S=0: context=2   world / sign                       │
│ F=1 S=1: context=3   world / substance                  │
└─────────────────────────────────────────────────────────┘
```

This is a bijection for the four pairs. Recover the inputs with `F=floor(context/2)` and `S=context mod 2`. Given two independently available binary roles, all four positions can be encoded. Their existence as addresses does not demonstrate four inhabited Stream behaviors.

### 9.3 A concrete four-case witness

The following examples use the same abstract word `membership`, and distinguish the *target* from the *role of the operand*. The examples are a proposed typing scheme; the reader must know what each operand denotes.

| F | S | Candidate operand / question | What the calculation concerns |
|---:|---:|---|---|
| 0 | 0 | A stored sign describing an entry's membership in a log segment | A representation whose referent is record-side |
| 0 | 1 | The modeled membership condition of that entry in that segment | A record-side condition itself |
| 1 | 0 | A stored sign describing an actor's membership in a group | A representation whose referent is work-side |
| 1 | 1 | The modeled membership condition of that actor in that group | A work-side condition itself |

All four can be associated with the same equality or membership test, such as `member(B,x)=[x∈B]`. The calculation's operands and the role they are assigned determine what that result is about. A bit pattern `1` by itself cannot choose between these cases. If the external world is involved, correspondence between the model and the external condition requires appropriate observations and trust; the model's result alone does not establish it.

### 9.4 Can the two bits be inferred?

**Candidate contextual inference.** Suppose each operand has a known, unambiguous type carrying `target ∈ {frame,world}` and `role ∈ {sign,substance}`. Then define `F:=target_bit(operand.type)` and `S:=role_bit(operand.type)`. A reader can calculate `context=2*F+S` without storing these two bits separately in each entry, provided the applicable type definition is available and its interpretation is stable.

**Counterexample.** Consider two entries with identical raw payload `1` and identical comparison `eq(1,1)=1`. One claims the value represents a log-segment membership; the other claims it represents a group's membership. Their raw calculation and payload are identical, but the intended targets differ. Without a supplied type, reference, established context, or other distinguishing information, no deterministic decoder of that raw input can select both targets correctly. Similarly, a raw `1` can be a sign describing membership or a modeled membership condition; its representation role is not determined by the bit alone.

Therefore the practical alternatives are: (1) carry the coordinates; (2) infer them from available, unambiguous typed operands or operation context; (3) reconstruct that context from prior state; or (4) report ambiguity when the available information does not determine them. These paths can coexist by entry type. A compact field may omit a coordinate only when the contract explains how the reader obtains it.

### 9.5 Connect the candidate to the existing coordinate

For the compact 16-position layer, let `R∈{0,1,2,3}` be the relation, `D∈{0,1}` the later act direction, and `M∈{0,1}` the candidate claim mode. Define a *local packed index*:

```text
base16 := 8*M + 2*R + D             range 0..15
frame32 := 16*F + base16            range 0..31
context64 := 32*F + 16*S + base16   range 0..63
```

These equations show the 16 -> 32 -> 64 cardinality path under the stated independent-input assumptions. They are local examples. The earlier full 128-coordinate proposal uses different bit positions:

```text
c = 64*F + 32*S + 16*M + 8*O + 2*R + D
```

Here `O` is the proposed self/other coordinate. Its two choices must be supplied or derived before the full equation enumerates 128 combinations. The earlier compact `base16` values cannot be inserted unchanged into `c`, because the full layout reserves the weight-8 position for `O`. Given all fields, `F=floor(c/64) mod 2` and `S=floor(c/32) mod 2`. Coordinates classify addresses; they do not alone establish an admissible operation, fact, authority or external evidence.

### 9.6 Proposed next test

Construct a tiny typed reader with four examples like those above, first with the context bits explicit and then inferred from supplied type metadata. Verify that both methods select the same four positions. Remove or conflict the metadata and require an explicit unresolved result instead of silently choosing a coordinate. Only after that test should we evaluate whether any bit can be omitted for a particular entry form. Next, investigate `O`/self-other and formulate the first-entry readiness contract.

> **Verification resource · Lean 4.** A proof assistant can express a precisely stated finite model and check proofs about it. For example, the four-pair context encoding and its inverse are candidates for an incremental Lean proof. Such a proof establishes the formalized claim under its assumptions; it does not automatically validate the mapping of those bits to real-world meaning. **Status:** owner welcomed incremental use; these proofs remain to be written. Source: [*Theorem Proving in Lean 4*, “Propositions and Proofs”](https://leanprover.github.io/theorem_proving_in_lean4/Propositions-and-Proofs/).

## Appendix A. Paths and unresolved alternatives

**A1 — First referent.** P-001 result-first, P-002 occurrence-first, and P-003 transition-as-related-aspects remain open. The explanatory triple `(before,operation,after)` is not automatically three created entities.

**A2 — Mark and crossing.** Idempotent marking, `mark(0)=mark(1)=1`, differs from crossing `X(x)=1-x`. `X(X(x))=x`; `mark(mark(x))=mark(x)`. They need not commute. Neither is asserted as the final kernel law.

**A3 — References.** Choose a side later; have the mark provide a distinguished side; or retain the first crossing destination. A reference fixed to the first destination differs from one reset to the latest destination. Comparing a value against itself is guaranteed, while later comparisons can distinguish values.

**A4 — Relation bridge.** The earlier formal model uses assertion forms `M,C(M)` and direction forms `M,X(M)`, with `P` an ordered constructor and an interpretive mapping to the four names. Our `(d,q)` table is a proposed interpretation, not a proof that its comparison test is the historical `call`. `to` may also denote the destination role of the first crossing; that early role and the later four-relation position need not be identical.

**A5 — Kind.** A rule may itself serve as a kind reference, be a property of a previously identifiable kind, or recognize instances of a kind. `k_r(x)=[x=r]` gives a test; calling it a kind is a role assignment. `k_r(k_r)` is not typed by its present bit-input definition. “Kind is kind” remains a possibility, not a required opening step.

**A6 — What carries forward.** Result only; result plus difference; application plus result; or result plus operation identity. Binary `before=after XOR difference` recovers one preceding bit under the stated rule, not arbitrary history. An expression can describe an application without proving it occurred.

**A7 — First occurrence.** In `0,1,0,1`, the first and second appearances of `1` have equal values. A step position, a retained indicator, or reconstructible history can distinguish occurrences. A fixed initialization procedure can itself provide step context; no separate file is implied.

**A8 — Permission and effect.** `MAY_rule(x,y)=[X(x)=y]` checks compatibility with a transition rule. `MAY_allowed(A,t)=[t in A]` checks a supplied allowed set. `TO_cross(x)=X(x)` calculates a destination. `TO_check(x,y)=[X(x)=y]` coincides numerically with `MAY_rule` in this toy witness. Authorization, applicability, actual update and quantities are distinct obligations.

## Appendix B. Evidence, source lineage, and claims

The continuous whiteboard account is a synthesis of the local logic log and the working lab. The historical finite probe and Muse analysis supply candidate forms and the earlier roadmap. The spreadsheet is the detailed working ledger; the research register separates consulted, adapted and adopted sources.

- [Logic document](STREAM-logic.md) and [condensed logic log](STREAM-logic-log.md).
- [Initialization master workbook, OpenDocument](../artifacts/stream-init-ledger.ods) and [Excel](../artifacts/stream-init-ledger.xlsx).
- [Research register, OpenDocument](../artifacts/stream-research-register.ods) and [Excel](../artifacts/stream-research-register.xlsx).
- [Finite seed workbook](https://github.com/babbworks/stream/blob/main/docs/creation/process/seed-workbook.md) and [finite seed process log](https://github.com/babbworks/stream/blob/main/docs/creation/process/2026-11-27-finite-seed-model.md).
- [Stream relations and coordinate model](https://github.com/babbworks/stream/blob/main/design/stream/relations-and-matrix.md); [kernel model digest](https://github.com/babbworks/stream/blob/main/docs/kernel-model/DIGEST.md).
- Muse research snapshot: `origin/lab/launch-vectors-muse` at `0123a81`, `labs/2026-11-30-primitives-verbs-lineage-muse/notes/primitives-and-first-four.md`.
- External source blocks throughout the paper distinguish documented lineage, work previously reviewed, retrospective comparison, and resources newly consulted on 5 December 2026. Their links lead to the cited texts or authoritative descriptions. Earlier notes record that STIT, dynamic logic and Kleene algebra were not in the owner's early purview; similarities must not be presented as original influence.

This document is a research draft for subsequent editing, formalization and testing. It does not claim a finished kernel, a proof that all 128 positions have distinct useful behaviors, or readiness for arbitrary first entries.

## Appendix C. Master formula, calculation inventory, and GTSR reductions

This appendix is a compact whiteboard notation for the **research model so far**. The master expression is a parametrized transition schema: its functions and initial conditions must be supplied or independently derived. It does not assert that the whole intended system, all behaviors, or a physical theory has been derived. The final reductions are candidate compressions to investigate, not established laws.

### C.1 One master unifying transition schema

```text
┌─ PARAMETRIZED MASTER TRANSITION ───────────────────────────────────┐
│ Given B0, K0, a rule family A,H,G and inputs u0,u1,...:           │
│                                                                    │
│ yn   := A(Bn,un)                                                   │
│ Kn+1 := H(Kn,Bn,un,yn)                                            │
│ Bn+1 := G(Bn,un,yn,Kn+1)                                          │
│                                                                    │
│ (Bn+1,Kn+1) := T_un(Bn,Kn)                                       │
│                                                                    │
│ (BN,KN) = T_u(N-1) ∘ ... ∘ T_u1 ∘ T_u0 (B0,K0)                  │
└────────────────────────────────────────────────────────────────────┘
```

`B` is the chosen basket, `K` optional side information, `u` an input or operation selection, `A` the primary calculation, `H` the side calculation, and `G` the carry rule. Function composition is applied from right to left. A retained log `L` can be one component of `B` or `K`, or omitted in a transient calculation. A future readiness predicate `Ready(B,K,L,contracts)` is unresolved and is not an implicit output of the schema.

### C.2 Calculation inventory

```text
 1  B = {0,1}                                      [selected carrier]
 2  S0 := 0                                        [selected start]
 3  X(x) := 1-x                                    [candidate crossing]
 4  S1 := X(S0) = 1
 5  S2 := X(S1) = 0
 6  X(X(x)) = x                                    [binary involution]
 7  rO := S0 = 0;  rD := S1 = 1                   [selected references]
 8  eq(a,b) := [a=b]
 9  q(d,r) := [1-d=r] = d XOR r                    [d,r in B]
10  relate(d,r) := (d,q(d,r))
11  r = d XOR q                                    [recover reference]
12  (d,q): (0,1),(1,1),(0,0),(1,0)               [candidate relation positions]
13  k_r(x) := [x=r]                                [candidate reusable test]
14  change := before XOR after
15  before := after XOR change                     [binary reconstruction]
16  set(m):=1; clear(m):=0; toggle(m):=1-m
17  write(m,w):=w; toggle(m)=write(m,1-m)
18  IN_test(B,x):=[x∈B]; IN_add(B,x):=B∪{x}       [supplied set operations]
19  MAY_rule(x,y):=[X(x)=y]                        [rule compatibility]
20  MAY_allowed(A,t):=[t∈A]                        [supplied allowed set]
21  TO_cross(x):=X(x); TO_check(x,y):=[X(x)=y]
22  mask := in + 2*is + 4*may + 8*to             [example flag weights]
23  includes := [(mask AND required)=required]      [bit-mask containment]
24  after := before XOR cross                       [two-bit field C]
25  cross := before XOR after                       [two-bit field D]
26  act := (R,D); |R×D|=4*2=8                    [candidate act layer]
27  base16 := 8*M + 2*R + D; |{base16}|=16       [local packed layer]
28  e1:=(in,0,1); L1:=append([],e1)
29  fold(0,L1)=1                                   [under specified entry rule]
30  frame32 := 16*F + base16                       [local packed layer]
31  context64 := 32*F + 16*S + base16              [local packed layer]
32  context4 := 2*F + S                            [target and operand role]
33  c := 64*F+32*S+16*M+8*O+2*R+D                  [full candidate coordinate]
34  F=floor(c/64) mod 2; S=floor(c/32) mod 2
35  |{c}|=2*2*2*2*4*2=128                        [when fields vary independently]
36  128*4=512                                      [four candidate phases]
37  7+5+4=16; 7+8+4+2=21                         [illustrative bit budgets]
38  Ready(B,K,L,contracts)=?                       [OPEN]
```

### C.3 GTSR reduction attempt I: one state-transition fold

```text
Z0 := (B0,K0)
Zn+1 := T_un(Zn)
ZN := fold(T,Z0,[u0,...,uN-1])
view := V(ZN)
```

This factors every specified step into a state `Z`, an input `u`, an update family `T`, and an optional view `V`. It can express the witnesses when `T` is defined to perform their operations. Its compression hides the content of those definitions: it does not derive the operation family, semantics, a log, evidence, or first-entry readiness. Views and sidecars may be calculated or carried as components of `Z`.

### C.4 GTSR reduction attempt II: distinction, transform, relation, carry

```text
seed/contract C
    -> select (state x, operation u, reference r)
    -> y := U_C(u,x)
    -> q := R_C(x,y,r)
    -> (x',k') := Carry_C(x,u,y,q,k)
    -> repeat; optionally encode/view as E_C(x',k')
```

For the binary witness choose `x=0`, `U_C(X,x)=1-x`, `r=0`, `R_C(x,y,r)=[y=r]`, and `Carry_C(...)= (y,(x XOR y))`. This yields `y=1`, `q=0`, and `(x',k')=(1,1)`. The schema makes reference selection, transformation, comparison, and retention visible. These are a proposed organizing language for a general theory of system relativity, not evidence that every system has been reduced to these operations or that all choices follow from one mark.
