# How the kernel design evolved

An outline of the inquiry, 23–25 November 2026: five arcs, 26 phases, and how
each changed the kernel's identity, contents and loading order. The tables at
the end trace each design dimension through its versions. For the critical
material itself (definitions, grids, test results), see [`DIGEST.md`](DIGEST.md).

---

## Arc I: the kernel as built

1. **The inherited design.**
   - The kernel was a text file, `spec/kernel.descriptor`: 68 lines, 3,688 bytes, identified by its SHA-256.
   - Every log started with a preamble line naming that hash, then a genesis entry (OPEN, kind genesis) naming the log, root, clock and timezone.
   - Eight bootstrap verbs had kernel meaning: CREATE, BIND, GRANT, REVOKE, AMEND, OPEN, COMMIT, ACK.
   - The type byte was phase × 64 + block × 8 + index, over ZAKO's 64-verb codebook.
   - Payloads were canonical JSON. Seals and a hash chain closed segments.
   - Three core rules: append only; validity traced to a root; meaning by position.
2. **Recording what was agreed.** N15 and the lineage register added the kernel, packs, views, caches, relativity, the Books rules, and ZAK-13 (control characters belong to the wire, never the log), which superseded ZAK-11.
3. **The kernel in a browser.** The log rules were split from storage (folder or memory), compiled to WebAssembly, and drove the Now and Act screens. The first real launch gave the first close look at kernel start-up.

## Arc II: questioning the beginning

4. **The very beginning.** Testing found two holes: a log whose first entry isn't genesis opened without complaint, and a second genesis later in a file silently replaced the root. Gaps: the clock is one word, the root is a name not a key, log names aren't unique, several roots have no threshold.
5. **Mapping the kernel's contents.** The descriptor has ten parts in a dependency chain. "The kernel" was really two things: a one-line checker (kernel crate) and rules about sequences (log crate). Missing: genesis first and only once; retries and refusals; hash agility.
6. **A kernel that unfolds itself.** A tiny fixed seed reads kernel nodes in order and becomes the full reader: `Kernel = fold(extend, Seed, nodes)`. Nodes form a dependency tree with a Merkle root. Fixed-point test: the kernel must accept its own description. Partial unfolding for small devices. The risk is a dishonest seed; the defence is independent implementations.

## Arc III: deriving the codebook from logic

7. **One primitive: the boundary.** From a single distinction (the mark of *Laws of Form*) came four relations, in, is, may, to. Six yes-or-no questions gave 64 positions. The eight bootstrap verbs fell out as one block: the log acting on itself, as fact.
8. **First placement of ZAKO's 64.** Do-or-know collapsed into the sample phase: 5 bits, 32 positions, plus 4 phases. Synonyms collapsed into profiles, units and kinds. Two new verbs (PROPOSE, WITHDRAW), four holes. Bootstrap acts at 0x00–0x0E; genesis became the zero byte. BitLedger's 40-bit record already holds direction and past/future. A forked BitPads opening was proposed, and four inconsistencies in the BitPads sources found.
9. **Unfolding from the zero byte.** Each bit becomes usable only after the act it depends on. The kernel became segment 0, closed by a seal whose hash is its identity. The genesis hole closes by construction: 0x00 may only follow 0x02.
10. **The chain of distinctions.** in → is → may and to → direction → phase → possible → world → profile, each link graded forced, strong or convention.
11. **How the reader operates.** Parse, decode bits, check order, apply, hash. State `K` with tables. Two checks: self-acceptance and the conformance logs.
12. **Freed from any one encoding.** Three layers: logic (fixed), shape (fixed), spelling (free). The seed knows one plain text spelling; binary forms are optional declarations.
13. **Reader and kernel told apart.** The seed is the program; the kernel is data (segment 0) and a running thing once loaded.

## Arc IV: the absolute beginning

14. **What comes before the seed.** A physical difference, a machine, characters, a hash. `K` shrank to S0, four empty containers (structure, Register, authority, Books). Kernel tables became questions asked of the Register. The ordering rule could move into segment 0 (build, then self-check). The seed is named by its own hash.
15. **The seed needs a text.** Three ways to end the regress: a short text, test examples only, teaching from nothing (Lincos, the Arecibo message). Recommended: a short text plus test vectors, both hashed. The regress ends in people agreeing, as a log's authority ends in its root.
16. **Seeing it.** An infographic of the unfolding, and an assembly-style stepper that runs the seed from four empty containers through the first two lines.

## Arc V: a model built from distinctions

17. **The theory of the four relations.** A 2×2: how things stand (where: in; what: is) against crossing (allowed: may; done: to). Containment is transitive; being holds one value at a time; permission is modal and traces to a root; flow is directed and conserved.
18. **Identity without names.** Two givens: distinction and succession. A thing's identity is the address of the act that made it, plus its containment path. Along containment, properties inherit, permission scopes, flows roll up. Names are `is` facts applied last.
19. **The ASCII-sized type.** The type tree came to 7 bits, ASCII's 128 codes; genesis on NUL. ASCII's control characters are largely acts of the four relations on the wire. Fields as 16 relation slots; nouns from roles; sizes of 1, 2 and 5 bytes.
20. **Four roles and the fact shape.** Uniform roles: subject, object, kind, measure. About 50 real fields placed with no fifth role. The role decides the encoding. An entry is a bundle of facts; legs and implied postings become ordinary flow facts. Parallels: RDF triples, Datomic datoms.
21. **The unfolding rebuilt on facts.** Seed: primitives, bit meanings, the fact shape, four step rules, an evaluator, the seal check, one spelling. Segment 0: boundary, kinds, names, rules, spellings, seal. Genesis as a bundle setting three relations at once.
22. **Names out of the kernel.** The seed never reads a word. New order: boundary → the kinds the rules look up → rules → spellings → seal. Names move to label packs, so the kernel's fingerprint never changes for wording.
23. **The recursion.** Every distinction is a boundary with its own into and out of; applying one distinction to another begets a new one. Sign versus substance gave 8 acts × 8 contexts = 64. ZAKO's System block filled one row; duplicate names were told apart by row; leftovers were crossings between rows.
24. **Mapping the multiplication.** Four operations (cross, call, combine, re-enter), twelve derivation steps, and a grid of operations against everything made so far, with four candidates: must/may, authority over authority, acts about acts, information about information.
25. **The 128-position model.** A seventh bit, self versus other, from applying *same*. The four candidates collapsed into existing bits or kinds. 51 ZAKO verbs hold positions; 13 are crossings, variants or phase names; 35 positions have proposed names; 42 are open. The kernel's own acts are the first 16 codes, on the control-character range.
26. **Testing the model.** Round trip 74 of 75 real entries byte for byte (the exception is invalid by design). Books from flow facts alone match today's rules exactly. Four refinements: names attach to a position and a phase; modality belongs to each fact; three markers only rebuild today's JSON; better roles for `equals`, `refused` and `class`. A double-counting bug found in the simulator. A farm and a workshop filled 11 proposed or open positions with no new ones needed.

---

## The main design dimensions, version by version

**What the kernel is, and how it's identified**

| Phase | Kernel | Identity |
|---|---|---|
| 1 | a prose text file | hash of the file |
| 6 | a tree of nodes unfolded by a seed | Merkle root |
| 9 | segment 0: entries closed by a seal | the seal's hash |
| 14 | the four containers after segment 0 | the seal's hash, plus the seed's own hash |
| 22 | logic only: kinds, rules, seal; names in separate packs | a fingerprint that never changes for wording |

**The loading sequence**

| Phase | Order |
|---|---|
| 1 | read the preamble, trust the descriptor, read genesis |
| 6 | seed → kernel nodes in dependency order → self-check |
| 9 | 0x00 → bits enabled in dependency order → seal 0x02 |
| 14 | physics → characters and hash → agreed seed → four empty containers → segment 0 |
| 21 | boundary → the naming kind → kinds → names → rules → spellings → seal |
| 22 | boundary → the kinds the rules look up → rules → spellings → seal; label packs afterwards |

**The type**

| Phase | Layout | Space |
|---|---|---|
| 1 | phase (2) + ZAKO block and index (6) | 64 verbs × 4 phases |
| 7 | six questions | 64 |
| 8 | phase (2) + frame, possible, relation, direction (5) + spare (1) | 32 positions × 4 phases |
| 19 | the same 7 bits read as ASCII | 128 |
| 23 | 8 acts × 8 contexts, adding sign/substance | 64 positions + 4 phases |
| 25 | frame, sign, possible, self/other, relation, direction (7) + phase in the head (2) | 128 positions |

**Fields and payloads**

| Phase | Form |
|---|---|
| 1 | canonical JSON with named keys |
| 8 | BitPads presence bits, plus fields declared in packs |
| 11 | fields declared one by one in segment 0 |
| 12 | no declared fields: the text spelling carries names |
| 19 | 16 relation slots |
| 20 | four uniform roles; an entry is a bundle of facts; the role decides the encoding |
| 26 | tested: every field placed, round trip exact |

**What the seed holds**

| Phase | Contents |
|---|---|
| 6 | a JSON reader, grammar and check engines, the close |
| 10 | head layout, bit meanings, three fields, the ordering rule, a hash, an evaluator |
| 14 | one spelling, bit meanings, generic step rules, evaluator, seal check; ordering rule optional |
| 21 | primitives, bit meanings, the fact shape, four step rules, evaluator, seal check, one spelling |

**Genesis**

| Phase | Treatment |
|---|---|
| 1 | first entry by convention, not enforced |
| 4 | two holes found by testing |
| 9 | the zero byte, enforced by the ordering rule |
| 18 | a single act that sets three of the four relations |
| 21 | a bundle: boundary, name, clock, timezone, the root's authority |

---

## Still open

- Whether self versus other holds as the seventh bit. It's the newest and softest.
- Phase names that depend on kind (MEASURE versus PROGRESS for different samples).
- Writing the seed text and its test vectors.
- The round trip run against Workwarrior v1 logs.
- Updating the Rust kernel to the fact model once the design settles.
- Fixing the simulator's double counting (`web/sim.js`, lines 66–71).
